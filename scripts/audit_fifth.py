"""复核第五部分、收尾、句序、页区和关键比较。只读本机原件与离线页。"""
from __future__ import annotations

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
from urllib.parse import quote

import fitz

import build_catalog as catalog
from audit_fourth import compact, page_text, require
from build_closing import blocks, last_sentences, render

REFS = catalog.ROOT / "references"
ASSETS = catalog.ROOT / "assets"


def anchors(file, position, phrase):
    match = re.fullmatch(r"p?(\d+)(左|右|通栏)", position)
    require(match, "页栏格式错误 " + position)
    page, side = match.groups()
    text, xy = page_text(file, int(page))
    head = compact(phrase)
    require(len(head) >= 10, "段首太短 " + phrase)
    hits = [xy[m.start()] for m in re.finditer(re.escape(head), text)]
    return [p for p in hits if side == "通栏" or p[1] == int(side == "右")]


def ordered(old, new, detail):
    require(old is None or old <= new, f"读序错误 {detail} {old} {new}")
    return new


def verify_later(paths, paragraphs):
    """用原段页栏核对长文正文处于第五节和结论之间，同时复算跨节引用的关键值。"""
    known = {"R06": (16, 18), "R07": (11, 18), "R16": (17,)}
    by_key = dict(blocks("section-six-seven"))
    totals = {}
    for key, text in by_key.items():
        before = [pos for (paper, _), pos in paragraphs.items() if paper == key]
        require(len(before) >= 2, "缺少前后原段 " + key)
        # 这三篇的末项各为一段结论，前一项为第五节末段。
        previous = before[-2] if key in known else None
        nums = []
        for part in re.split(r"^### ", text, flags=re.M)[1:]:
            rows = [s for s in part.splitlines() if s.startswith("| V")]
            nums.append(len(rows))
            for row in rows:
                label, lead, body, figs, note = row[2:-2].split(" | ")
                where = label.split(" · ")[1].split("→")[0]
                hits = anchors(paths[key], where, lead)
                require(len(hits) == 1 and (previous is None or previous < hits[0]),
                        ("长文页栏或读序错误", key, label, hits))
                previous = hits[0]
                if re.search(r"\b(Figs?\.|Tab\.|Table)\s", figs):
                    require("〔图表页 " in figs, ("缺少原图位置", key, label))
        require(nums and previous < before[-1], "未在结论之前 " + key)
        totals[key] = tuple(nums)
    require(all(totals.get(k) == v for k, v in known.items()), ("长文段落数变动", totals))

    def page(key, number):
        with fitz.open(paths[key]) as doc:
            return " ".join(doc[number-1].get_text().split())

    r6 = page("R06", 12)
    require("26/128" in r6 and "12/64" in r6 and "8/64" in r6, "R06 分母与对照")
    require(f"{100*(26/128 - 12/64):.2f} 个百分点" in by_key["R06"], "R06 按字长归一")
    require(f"{98e3/139:.0f} 倍" in by_key["R06"] and f"{100*(1-44.16/47.3):.1f}%" in by_key["R06"],
            "R06 保持和能量")
    r7 = page("R07", 10)
    require(all(x in r7 for x in ("27.63", "23.63", "1.47", "0.41")), "R07 频率或能量")
    require(all(x in by_key["R07"] for x in (f"{100*(1-23.63/27.63):.1f}%", f"{18e3/56:.0f} 倍",
                                            f"{100*(1-71/99):.1f}%", f"{128**2*1.58/0.0135/1e6:.2f} Mb/mm²")),
            "R07 保持、能量、操作数和密度")
    r16 = page("R16", 10)
    for a, b in zip((342.3, 392.2, 426.3), (406.9, 451.1, 505.4)):
        require(str(a) in r16 and str(b) in r16 and f"{100*(1-a/b):.1f}%" in by_key["R16"],
                "R16 计算与实测的相对偏差")
    print("长文技术正文段数", totals, "共", sum(sum(v) for v in totals.values()), "段。已校验段首、读序和部分比较。")


def verify_text(folder, records):
    paths = {r["key"]: folder / r["name"] for r in records}
    locators = json.loads((ASSETS / "section-five-locators.json").read_text(encoding="utf-8-sig"))
    require(set(locators) <= set(paths), "原文与段首清单不匹配")
    paragraphs = {}
    scanned = []
    for key, entries in locators.items():
        previous = None
        for n, (where, cue) in enumerate(entries):
            hits = anchors(paths[key], where, cue)
            if key == "R18" and where == "4右" and not hits:
                with fitz.open(paths[key]) as pdf:
                    # 此页的频谱有可搜文字，结论主体为图像，须人工回读。
                    part = pdf[3].get_pixmap(clip=fitz.Rect(301, 410, 571, 646))
                    require(part.color_topusage()[0] < 0.98, "R18 原段页区为空")
                scanned.append(key)
                continue
            require(len(hits) == 1, f"段首须在指定页栏唯一 {key} {where} {cue} {hits}")
            previous = ordered(previous, hits[0], (key, cue))
            paragraphs[key, n] = previous
    print("原件段首与页栏", len(paragraphs), "处。扫描正文按原页另核", scanned)
    verify_later(paths, paragraphs)

    clips = json.loads((ASSETS / "section-five-clips.json").read_text(encoding="utf-8-sig"))
    by_type, sentences = Counter(), Counter()
    end_notes = last_sentences()
    end_counts = Counter()
    for group in ("he", "kou"):
        for key, body in blocks("sentence-five-" + group):
            previous = None
            sections = re.split(r"^### ", body, flags=re.M)[1:]
            for n, para in enumerate(sections):
                label = para.split(" · ")[0]
                pages = [int(p) for p in re.findall(r"(?:p|→)(\d+)", para.splitlines()[0])]
                lines = [l for l in para.splitlines() if l.startswith("| S")]
                by_type[label[0]] += 1
                for j, line in enumerate(lines):
                    start, cue, _, _ = line[2:-2].split(" | ")
                    serial, loc = start.split(" · ")
                    matches = anchors(paths[key], loc, cue)
                    detail = f"{key} {label} {serial} {loc} {cue}"
                    require(serial == "S" + str(j + 1) and len(matches) == 1, detail)
                    at = matches[0]
                    require(pages[0] <= at[0] <= pages[-1], "跨页出界 " + detail)
                    if j == 0:
                        require(at == paragraphs[key, n], "段首与首句位置不同 " + detail)
                    previous = ordered(previous, at, detail)
                    sentences[label[0]] += 1
                    if any(s["block"] == label and s["number"] == serial for s in end_notes[key]):
                        require(any(p == at[0] and x-1 <= at[3] <= x2+1 and y-1 <= at[2] <= y2+1
                                    for p, x, y, x2, y2 in clips[key]["ending"]),
                                "原段页区未包含句首 " + detail)
                        end_counts[key] += 1
    require(dict(end_counts) == {k: len(v) for k, v in end_notes.items()}, "结尾覆盖不完整")
    print("逐句段数", dict(by_type), "句数", dict(sentences), "合计", sum(sentences.values()),
          "原段页区中可定位", sum(end_counts.values()), "句，含 R10 资助句")


def verify_values(folder, records):
    by_key = {r["key"]: folder / r["name"] for r in records}

    def paragraph(key, page):
        with fitz.open(by_key[key]) as doc:
            return " ".join(doc[page - 1].get_text().split())

    # 原图和图像表的标值由第四部分的已录入数据交叉核验。这里不把复算写成底层数据复现。
    known = json.loads((ASSETS / "section-four-data.json").read_text(encoding="utf-8-sig"))
    cases = dict(blocks("section-five-focus"))
    power = known["R12"]
    r12 = 100 * (1 - power[1][0] / power[0][0])
    require(f"{r12:.2f}%" in cases["R12"] and "37%" in paragraph("R12", 3), "R12 图文差异")
    clocks = known["R10"]
    require(clocks[-1][1] is None, "R10 最高频率无配对项")
    for _, old, new, *_ in clocks[:-1]:
        require(f"{100*(1-new/old):.2f}%" in cases["R10"], "R10 定频功耗")
    for j in [0, 2]:
        off, on = known["R22"][j:j+2]
        require(off[2] == on[2] and f"{off[1]/on[1]:.1f}" in cases["R22"], "R22 误码率口径")
    c = paragraph("R15", 12)
    m = re.search(r"from ([\d.]+) fs \(w/o P-OSNSC\) to ([\d.]+) fs", c)
    require(m and "114.7 fs" in c, "R15 主结果口径")
    a, b = map(float, m.groups())
    require(f"{100*(1-b/a):.1f}%" in cases["R15"], "R15 含杂散降幅")
    c = paragraph("R17", 4)
    m = re.search(r"([\d.]+) mV.+?pulse \(IN\) to a ([\d.]+) mV", c)
    require(m and f"{20*math.log10(float(m[2])/float(m[1])):.2f} dB" in cases["R17"], "R17 瞬态幅值比")
    c = paragraph("R16", 8)
    for part, total in zip((270.1, 302.3, 323.5), (342.3, 392.2, 426.3)):
        ratio = f"{100*(part/total)**2:.1f}%"
        require(str(part) in c and str(total) in c and ratio in c, "R16 方差占比 " + ratio)
    # R18 的表身为扫描图像。显示值和脚注由人工核读，区间仅考虑 ENOB 末位。
    estimate = lambda enob: 860e-6 / (75e6 * 2**enob) * 1e15
    low, middle, high = estimate(9.85), estimate(9.8), estimate(9.75)
    note = (REFS / "section-five-conferences.md").read_text(encoding="utf-8-sig")
    require(11.7 < low < 12.7 < high and f"{middle:.2f}" in note, "R18 扫描表脚注复算")
    require("II. CONCLUSION" in paragraph("R27", 30), "R27 标题编号")
    print("已核对 R10、R12、R15、R16、R17、R18、R22 的选定读数或复算及 R27 结论编号。")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder", type=Path)
    folder = ap.parse_args().folder
    records = catalog.read_records()
    catalog.check(records, folder)
    verify_text(folder, records)
    verify_values(folder, records)
    front = (folder / "课题组论文分类.html").read_text(encoding="utf-8-sig")
    require(front == catalog.render(records), "目录需要重建")
    require((folder / catalog.CLOSING_FILE).read_text(encoding="utf-8-sig") == render(folder, records),
            "原图与原段页需要重建")
    refs = {r["key"]: r for r in records if r["fifth"] != "待精读"}
    pages = Counter()
    for key, article in re.findall(r'id="paper-(R\d+)">(.*?)</article>', front, flags=re.S):
        _, tag, section = article.partition('data-unit="five">')
        if not tag:
            continue
        require(key not in pages and key in refs, "第五部分索引重复 " + key)
        rec = refs[key]
        pages[key] = 0
        for path, num in re.findall(r'href="([^"#]+)#page=(\d+)"', section):
            require(path == quote(rec["name"]) and 0 < int(num) <= int(rec["size"].split()[0]), (key, num))
            pages[key] += 1
    require(set(pages) == set(refs) and min(pages.values()) > 0, "页面导航缺项")
    print("首尾", len(pages), "篇，页内回原件链接", sum(pages.values()), "处。目录和对读页与来源一致。")


if __name__ == "__main__":
    main()
