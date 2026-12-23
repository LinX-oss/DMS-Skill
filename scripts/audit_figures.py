"""仅核验逐图索引、页框、正文回指与本地资源。执行方法见 references/venue-examples.md。"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import unicodedata

import fitz
from PIL import Image

import build_figures as atlas

require = atlas.require


def normalized(text):
    return unicodedata.normalize("NFKC", text).lower().replace("\xad", "")


def stripped(text):
    return re.sub("[^a-z0-9]", "", normalized(text))


def roman(n):
    s = ""
    for amount, token in ((100, "c"), (90, "xc"), (50, "l"), (40, "xl"), (10, "x"),
                          (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        k, n = divmod(n, amount)
        s += token * k
    return s


def number_pattern(k):
    n = int(k[1:])
    if k.startswith("F"):
        return rf"fig(?:ure)?s?\s*\.?\s*{n}(?!\d)"
    return rf"tab(?:le)?s?\s*\.?\s*(?:{n}(?!\d)|{roman(n)}(?![ivx]))"


def source_checks(folder, src):
    checked = Counter()
    phrases = json.loads((atlas.ASSETS / "figure-lessons.json").read_text(encoding="utf8"))["phrases"]
    indirect, scans, anchor_count = [], [], 0
    for paper in src["papers"]:
        rid = paper["key"]
        with fitz.open(folder / paper["meta"]["name"]) as doc:
            anchor_count += len(paper["anchors"])
            text = {}
            def read(box):
                p, x, y, X, Y = box[:5]
                if p not in text:
                    text[p] = doc[p-1].get_textpage()
                return normalized(text[p].extractTextbox(fitz.Rect(x, y, X, Y)))
            for k, box in paper["frames"].items():
                aid = rid + "-" + k
                if paper.get("scan"):
                    scans.append(aid)
                else:
                    caption = read(paper.get("caps", {}).get(k, box))
                    require(re.search(number_pattern(k), caption), aid + " 图注或表头没有找到相应编号")
                    checked["caption"] += 1
                    if aid in phrases:
                        cap, body, code, _ = phrases[aid]
                        require(stripped(cap) in stripped(caption), aid + " 图注短语有变")
                        require(stripped(body) in stripped(read(paper["anchors"][code])), aid + " 正文短语有变")
                        checked["phrases"] += 1
                for code, kind, tag in paper["links"][k]:
                    region = paper["anchors"][code]
                    if kind == "related":
                        indirect.append(aid)
                        require(read(region).strip(), aid + " 相关段落为空")
                    elif kind == "follow":
                        require(read(region).strip(), aid + " 续读段落为空")
                    elif kind == "scan":
                        require(paper.get("scan"), aid + " 扫描页标记不一致")
                    elif kind == "group":
                        require(stripped(tag) in stripped(read(region)), aid + " 合引无法定位 " + code)
                    else:
                        require(re.search(number_pattern(k), read(region)), aid + " 引文无法定位 " + code)
                    checked[kind] += 1
    require(checked["phrases"] == len(phrases), "未核对全部英文示例来源")
    print("原件图注与正文短语", checked["phrases"], "组")
    print("图注及表头的可检索编号", checked["caption"], "个，扫描页人工核读", len(scans), "个")
    print("正文选段", anchor_count, "处，直接回指", checked["direct"], "合引关联", checked["group"],
          "扫描页关联", checked["scan"], "相关段落关联", checked["related"], "续读关联", checked["follow"])
    print("只连相关段落", sorted(set(indirect)), "扫描页样本", sorted({a.split("-")[0] for a in scans}))


def readouts(folder, src):
    lookup = {p["key"]: p for p in src["papers"]}
    checks = {("R05", 4): ("109.58", "55.58", "53.84", "34.51"),
              ("R10", 4): ("7.1%", "10.8%"), ("R12", 3): ("4.59", "2.23", "0.71", "37%", "610 MHz"),
              ("R14", 2): ("178.9",), ("R14", 3): ("73.6",),
              ("R15", 9): ("126.9", "2.06"), ("R15", 12): ("619", "127.8", "114.7"),
              ("R17", 3): ("22.3", "31.5"), ("R35", 3): ("0.06", "200 epochs"),
              ("R35", 4): ("10%", "101-stage")}
    for (rid, p), tokens in checks.items():
        if rid not in lookup:
            continue
        with fitz.open(folder / lookup[rid]["meta"]["name"]) as doc:
            text = " ".join(normalized(doc[p-1].get_text()).split())
            for value in tokens:
                require(value.lower() in text, f"{rid} p{p} 数值待核 {value}")
    # 端点和各列关系已另外看图。算式只检验教学改写的口径，不从位图自动判读数值。
    cases = json.loads((atlas.ASSETS / "figure-lessons.json").read_text(encoding="utf8"))["lessons"]
    reduction = 100 * (1 - (2.23 + .71) / 4.59)
    delta, relative = 178.9 - 105.3, 100 * (178.9 / 105.3 - 1)
    for aid, expressions in {"R12-F6": (f"{reduction:.2f}%", "37%"),
                             "R14-F2": (f"{delta:.1f} percentage points", f"{relative:.1f}%"),
                             "R15-F24": ("619", "127.8", "114.7")}.items():
        if aid in cases:
            require(all(x in " ".join(cases[aid]) for x in expressions), aid + " 数值口径或改写有变")
    print(f"R12 同频总功耗降幅 {reduction:.2f}%，R14 差值 {delta:.1f} 个百分点，相对变化 {relative:.1f}%")


def outputs(folder, src):
    reader = (folder / atlas.TITLE).read_text(encoding="utf8")
    catalog = (folder / "课题组论文分类.html").read_text(encoding="utf-8-sig")
    for paper in src["papers"]:
        rid = paper["key"]
        for suffix in ("", "-F1", "-pages"):
            require(f'href="{atlas.TITLE}#{rid}{suffix}"' in catalog, rid + suffix + " 缺目录入口")
        require(rid in reader, rid + " 缺对读内容")
    folder = folder / atlas.MEDIA
    manifest = json.loads((folder / atlas.MANIFEST).read_text(encoding="utf8"))
    for path, (_, _, width, height) in manifest.items():
        with Image.open(folder / path) as img:
            require(img.size == (width, height), "尺寸有误 " + path)
            img.draft("L", (192, 192))
            tiny = img.convert("L")
            low, high = tiny.getextrema()
            require(high - low > 15, "图像可能为空 " + path)
    print("已解码并检查", len(manifest), "幅图、表、缩略图、独立图注、原页和正文选段。")
    print("检查范围止于来源、编号、定位、文件、部分数字与算式。图意、图内标值及统计解释依原件人工复核。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    base = args.folder.resolve()
    atlas.build(base, check=True)
    data = atlas.load(base)
    readouts(base, data)
    source_checks(base, data)
    outputs(base, data)
