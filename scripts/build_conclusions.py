"""从原 PDF 和逐句判读生成结论专题。仅本地读写，--check 不写文件。"""
from __future__ import annotations

import argparse
import base64
import json
import re
import statistics
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

import fitz

import build_catalog as catalog

ROOT = catalog.ROOT
ASSETS = ROOT / "assets"
REFS = ROOT / "references"
READER = "论文结论专项对读.html"
ATLAS = "课题组论文逐图对读.html"
RESEARCH = "独立研究结论"
EMBEDDED = "正文兼收尾"


def check(value, msg):
    if not value:
        raise ValueError(msg)


def read_json(name):
    return json.loads((ASSETS / (name + ".json")).read_text(encoding="utf-8-sig"))


def normalized(s):
    return unicodedata.normalize("NFKC", s)


def plain(s):
    return re.sub("[^a-z0-9]", "", normalized(s).lower())


def original_chars(doc, boxes):
    """沿页区给定的阅读顺序记录字符位置，允许跨栏、跨页及技术上下标。"""
    flags = fitz.TEXTFLAGS_RAWDICT & ~fitz.TEXT_PRESERVE_IMAGES
    chars = []
    for index, (page, *bounds) in enumerate(boxes):
        sheet = doc[page - 1]
        clip = fitz.Rect(*bounds)
        check(clip in sheet.rect and not clip.is_empty, (page, bounds))
        for block in sheet.get_text("rawdict", clip=clip, flags=flags)["blocks"]:
            for line in block.get("lines", []):
                for run in line["spans"]:
                    for ch in run["chars"]:
                        if ch["c"].strip():
                            chars.append((index, ch["bbox"], ch["c"]))
    return chars


def marker(i, bounds, boxes):
    _, left, top, right, bottom = boxes[i]
    x, y, X, Y = bounds
    rect = [(x-left)/(right-left), (y-top)/(bottom-top),
            (X-left)/(right-left), (Y-top)/(bottom-top)]
    a, b, c, d = [min(1.0, max(0.0, val)) for val in rect]
    check(a < c and b < d, ("高亮坐标错误", i, bounds))
    return [i] + [round(v*100, 3) for v in (a, b, c-a, d-b)]


def line_marks(part, boxes):
    # 句子可以从行中间起止。按同一行的字符范围标亮，不盖住相邻句。
    spans = []
    for index, (x, y, X, Y), _ in part:
        if X <= x or Y <= y:
            continue
        for span in reversed(spans[-3:]):
            j, ax, ay, bx, by = span
            if index == j and min(Y, by)-max(y, ay) > 0.52*min(Y-y, by-ay):
                span[1:] = [min(ax, x), min(ay, y), max(bx, X), max(by, Y)]
                break
        else:
            spans.append([index, x, y, X, Y])
    return [marker(idx, rest, boxes) for idx, *rest in spans]


def scan_marks(ex):
    # R18 p4 为影像。手工核定起点以 777 × 642 的原裁区表示，纵坐标用行号。
    check(ex["key"] == "R18" and ex["clips"] == [[4, 307, 411, 566, 625]], "扫描页需重新目读")
    starts = ex["scanStarts"] + [[465, 15]]
    check(len(starts) == len(ex["sentences"]) + 1, "R18 句数")
    for sn, ((x, start), (X, end)) in zip(ex["sentences"], zip(starts, starts[1:])):
        sn["marks"] = []
        for line in range(start, end+1):
            left = x if line == start else 13
            right = X - 4 if line == end else 769
            if left < right:
                m = marker(0, (left, 65 + line*36, right, 98 + line*36), [[4, 0, 0, 777, 642]])
                sn["marks"].append(m)


def locate(doc, ex):
    key, boxes, sentences = ex["key"], ex["clips"], ex["sentences"]
    chars = original_chars(doc, boxes)
    if ex.get("scanStarts"):
        scan_marks(ex)
        return
    text = "".join(t for _, _, t in chars)
    raw, offsets = [], []
    for i, (_, _, t) in enumerate(chars):
        for c in plain(t):
            raw.append(c)
            offsets.append(i)
    compact = "".join(raw)
    starts, offset = [], 0
    for sn in sentences:
        needle = plain(sn["cue"])
        found = compact.find(needle, offset)
        check(needle and found >= 0, (key, "句首不匹配", sn["cue"]))
        starts.append(offsets[found])
        offset = found + len(needle)
    expected = "" if ex["form"] == EMBEDDED else plain(ex["heading"])
    check(plain(text[:starts[0]]) == expected, (key, "结论题头", text[:starts[0]]))
    end = len(text)
    if key == "R10":
        end = text.index("Thisworkwassupported", starts[-1])
    if key == "R27":
        end = text.rindex(".") + 1
    starts.append(end)
    for sn, start, stop in zip(sentences, starts, starts[1:]):
        excerpt = normalized(text[start:stop])
        check(excerpt.endswith(".") and not re.search(r"[a-z)\]]\.[A-Z]", excerpt[:-1]),
              (key, "请核实句界", sn["cue"], excerpt[-60:]))
        nums = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6}
        fig = {"F"+m for m in re.findall(r"Fig\.(\d+)", excerpt)}
        tab = {"T"+str(nums[m]) for m in re.findall(r"Table([IV]+)", excerpt)}
        check(fig | tab == set(sn.get("cites", [])), (key, "图表直引需复查", sn, fig | tab))
        sn["marks"] = line_marks(chars[start:stop], boxes)
        check(sn["marks"], (key, sn["cue"], "未定位"))


def excerpt_image(doc, box, detached=False):
    page, *bounds = box
    if detached:
        # R03 的标签结构树损坏。仅在内存中复制这一页，像素已和直接渲染结果比对。
        with fitz.open() as single:
            single.insert_pdf(doc, from_page=page-1, to_page=page-1, links=False, annots=False)
            return excerpt_image(single, [1, *bounds]) | {"p": page}
    clip = fitz.Rect(*bounds)
    factor = min(4, 1480 / clip.width)
    shot = doc[page - 1].get_pixmap(matrix=fitz.Matrix(factor, factor), clip=clip,
                                    alpha=False, annots=False)
    check(shot.color_topusage()[0] < 0.998, ("空白", box))
    code = base64.b64encode(shot.tobytes("png")).decode("ascii")
    return dict(p=page, w=shot.width, h=shot.height, src="data:image/png;base64," + code)


def lessons():
    src = (REFS / "conclusion-focus.md").read_text(encoding="utf-8-sig")
    result = {}
    for section in re.split(r"(?m)^## (?=R\d+　)", src)[1:]:
        first, link, why, long, short, choice = section.strip().split("\n\n")
        key, name = first.split("　")
        check(key not in result and f"library.html#{key}/{READER}>" in link and why.startswith("**读法**　")
              and choice.startswith("**取舍**　") and long.startswith("> ") and short.startswith("> "), key)
        result[key] = dict(name=name, why=why.split("　", 1)[1],
                           full=re.sub(r"(?m)^> ?", "", long),
                           short=short[2:], choice=choice.split("　", 1)[1])
    return result


def check_sequence(ex, atlas, folder):
    key = ex["key"]
    pn, sn = 1, 0
    details = {}
    for row in ex["sentences"]:
        if row["p"] == pn + 1:
            pn, sn = pn+1, 0
        sn += 1
        check(row["p"] == pn and row["s"] == sn and row["note"] and row["move"], (key, row))
        check(set(row.get("cites", [])) <= set(row["proof"]), (key, row))
        for tag in row["proof"]:
            check(tag in atlas["frames"], (key, "无图表", tag))
            if tag in details:
                continue
            if tag.startswith("F"):
                _, title, purpose, panel, test, caption, body = atlas["rows"][tag]
            else:
                title, test = atlas["tables"][tag]
            media = folder / "逐图对读资源" / key / (tag + ".webp")
            check(media.is_file() and media.stat().st_size > 300, ("需先生成逐图资源", media))
            details[tag] = [title, test]
    ex["evidence"] = details


def load(folder):
    source = read_json("conclusion-data")
    check(source["schema"] == 1, "标注格式")
    examples = source["examples"]
    records = catalog.read_records()
    catalog.check(records, folder)
    check((folder / ATLAS).is_file(), "请先构建逐图页")
    check([x["key"] for x in examples] == [r["key"] for r in records], "标注需与原件编号逐一对应")
    atlas = {x["key"]: x for x in read_json("figure-atlas")["papers"]}
    groups = read_json("figure-lessons")["types"]
    tasks = {k: g for g, (ids, note) in groups.items() for k in ids}
    check(len(tasks) == sum(len(ids) for ids, note in groups.values()), "文章类型有重复")
    variants = lessons()
    focus = {r["key"] for r in records if "明列通讯" in r["authors"] or "Chang He" in r["authors"]}
    check(focus == set(variants), ("重点样本缺改写", focus ^ set(variants)))
    for ex, r in zip(examples, records):
        key = ex["key"]
        check(r["digest"] == atlas[key]["digest"], key+" 原文与图册版本不同")
        ex.update({f: r[f] for f in ("first", "venue", "year", "title", "family", "cat",
                                      "item", "abstract", "authors")})
        ex.update(task=tasks[key], variant=variants.get(key), pdf=quote(r["name"]),
                  focus=key in focus, kou="明列通讯" in r["authors"], he="Chang He" in r["authors"])
        check_sequence(ex, atlas[key], folder)
        with fitz.open(folder / r["name"]) as doc:
            locate(doc, ex)
            ex["images"] = [excerpt_image(doc, box, key == "R03") for box in ex["clips"]]
        for s in ex["sentences"]:
            n = s["marks"][0][0]
            p, x, y, X, Y = ex["clips"][n]
            col = "通栏" if X-x > 380 else ("左" if x < 255 else "右")
            s["where"] = f"p{p}{col}"
        ex["direct"] = list(dict.fromkeys(c for s in ex["sentences"] for c in s.get("cites", [])))
        ex["pars"] = ex["sentences"][-1]["p"]
    return examples


def stat(rows):
    counts = [len(r["sentences"]) for r in rows]
    return [len(rows), sum(r["pars"] for r in rows), sum(counts),
            int(sum(bool(r["direct"]) for r in rows)), statistics.median(counts)]


def groups(rows, name):
    out = defaultdict(list)
    for r in rows:
        out[r[name]].append(r)
    return out


def link(folder, label, dest=""):
    return f'[{label}](<../assets/library.html#{dest or "open"}/{READER}>)'


def article_link(ex):
    name = "journals" if ex["family"] == "期刊" else "conferences"
    return f'[{ex["key"]}](conclusion-{name}.md#{ex["key"]})'


def index_md(rows, folder):
    research = [r for r in rows if r["form"] == RESEARCH]
    reg = groups(research, "family")
    out = ["# 结论选篇与统计", "", "[写法与练习](conclusion.md) · [15 篇英文双版本](conclusion-focus.md) · "
           + link(folder, "逐句高亮与主图回查") + " · [期刊](conclusion-journals.md) · [会议](conclusion-conferences.md)",
           "", "按任务选内容，再按同一刊会、稿型和版面检查篇幅。本页只描述本批公开版本。"
           "标题、是否必须设节、是否允许引用、字数和版式依[目标投稿文件](venues.md)确定。", "",
           "## 样本边界", "", "科研句按英文句界计，分号、缩写和图表编号不另切。按真实段落计，跨栏和跨页不另起段。"
           "“直引篇数”统计收尾页区内明写原论文自身图号或表号的文章，不含教学配读和文献引用。"
           "R10 资助句不计，R18 扫描页按图像目读。R27 保留题头所印罗马数字。", "",
           "| 分组 | 篇 | 段 | 句 | 直引篇数 | 每篇句数中位数 |", "|---|---:|---:|---:|---:|---:|"]
    sets = [(RESEARCH, research), ("其中期刊", reg["期刊"]), ("其中会议", reg["会议"]),
            ("综述结论", [r for r in rows if r["form"] == "综述结论"]),
            (EMBEDDED, [r for r in rows if r["form"] == EMBEDDED]),
            ("重点样本并集", [r for r in rows if r["focus"]]),
            ("Xufeng Kou 明列通讯或通讯邮箱", [r for r in rows if r["kou"]]),
            ("Chang He 署名", [r for r in rows if r["he"]]),
            ("全部收尾页区", rows)]
    for label, items in sets:
        if items:
            out.append("| "+label+" | "+" | ".join(f"{v:g}" for v in stat(items))+" |")
    freq = Counter(len(r["sentences"]) for r in research)
    out += ["", "作者分组有重叠，按并集选重点。署名无法确定个人执笔。正文兼收尾的统计包含相邻实验段，"
            "其中 R34 第二段仅一句作应用判断。比较篇幅时只取独立研究结论。", "",
            "## 独立研究结论的取舍", "",
            "句数分布为 "+"，".join(f"{k} 句 {v} 篇" for k, v in sorted(freq.items()))+"。",
            f"其中 {sum(r['pars']==1 for r in research)} 篇一段写完。"
            f"以 In conclusion 起句的有 {sum(r['sentences'][0]['cue'].startswith('In conclusion') for r in research)} 篇。"
            "遇到新稿，先看解释和验证需要几步，再定句数。", "",
            "直接点名图表的独立研究结论有 "+"、".join(article_link(r)+"（"+"/".join(r["direct"])+"）"
            for r in research if r["direct"])+"。明写图号常有两种任务，分别是切换到横向比较和核对不同观测量。"
            "其他文章可沿原文问题回查证据。F 是图，T 是表，数字按本篇编号。", "",
            "## 按文章类型选", "", "| 主要任务 | 期刊 | 会议 |", "|---|---|---|"]
    for group, part in groups(rows, "task").items():
        out.append("| "+group+" | "+" | ".join("、".join(article_link(r) for r in part if r["family"]==f) or "—"
                   for f in ("期刊", "会议"))+" |")
    out.extend(["", "## 按稿件需要的最后判断选", ""])
    for name, part in groups(rows, "recommend").items():
        out.append("- **"+name+"**　"+"、".join(article_link(r) for r in part))
    for family in ("期刊", "会议"):
        out += ["", "## 按"+family+"选", "", "| 刊会 | 样本与本版科研句数 | 可对读的写法 |", "|---|---|---|"]
        part = [r for r in rows if r["family"] == family]
        for venue, items in sorted(groups(part, "venue").items()):
            anchors = [article_link(r)+" "+str(len(r["sentences"]))+" 句"+("（"+r["form"]+"）" if r["form"]!=RESEARCH else "")
                       for r in items]
            out.append("| "+venue+" | "+"、".join(anchors)+" | "+"。".join(x["lead"] for x in items)+" |")
    return "\n".join(out)+"\n"


def cases_md(rows, family, folder):
    local = [r for r in rows if r["family"] == family]
    out = ["# "+family+"结论逐篇逐句　"+str(len(local))+" 篇", "",
           "[按任务和刊会选样](conclusion-index.md) · [写法](conclusion.md) · [重点改写](conclusion-focus.md) · "
           + link(folder, "回原文高亮看图"), "",
           "P 和 S 分别是收尾选段中的段序和段内句序。句首定位词来自原页，排版断词、空格和上下标可能有差异。"
           "点击句序回查对应原文。“明引”只列该句实际指向的图和表，“配读”是教学选择。"
           "F 为图，T 为表。表号在这里统一写为阿拉伯数字。空栏表示该句不另配图，涉及推论时回查上一项已证实结果。"]
    for venue, items in sorted(groups(local, "venue").items()):
        out.extend(["", "## "+venue, ""])
        for r in items:
            key = r["key"]
            name = key+"　"+r["item"]+" · "+r["year"]
            where = "、".join(dict.fromkeys("p"+str(b[0]) for b in r["clips"]))
            orig = link(folder, "原段与逐句高亮", key)
            flags = (" · [改写](conclusion-focus.md)" if r["focus"] else "")
            out += [f'<a id="{key}"></a>', "", "### "+name, "",
                    f'{r["task"]} · {r["cat"]} · {r["form"]} · {r["heading"]} · {where} · '
                    f'{r["pars"]} 段 {len(r["sentences"])} 句 · {r["authors"]}', "",
                    orig + " · [整篇图序](figure-atlas/"+key+".md)"+flags, "",
                    "**"+r["lead"]+"。** "+r["opening"], "",
                    "**上一段如何接来**　"+r["bridge"], "",
                    "**留与删**　"+r["conclusion"], "",
                    "| 原句位置 | 句首 | 动作 | 明引 | 配读 | 如何写、怎样接下句 |", "|---|---|---|---|---|---|"]
            for j, s in enumerate(r["sentences"], 1):
                label = f'P{s["p"]} S{s["s"]}'
                cite = s.get("cites", [])
                others = [k for k in s["proof"] if k not in cite]
                out.append("| "+link(folder, label, key+"-"+str(j))+" "+s["where"]+
                           " | "+s["cue"]+" | "+s["move"]+" | "+("、".join(cite) or "—")+
                           " | "+("、".join(others) or "—")+" | "+s["note"]+" |")
            out += ["", "**写进新稿前**　"+ r["guard"], ""]
    return "\n".join(out).rstrip()+"\n"


def reader(rows):
    template = (ASSETS / "conclusion-reader.html").read_text(encoding="utf-8")
    check(template.count("@@ANNOTATIONS@@") == 1, "缺少页面内容位置")
    payload = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    return template.replace("@@ANNOTATIONS@@", payload)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder", type=Path, help="包含语料 PDF 和逐图资源的目录")
    ap.add_argument("--check", action="store_true", help="只读复算，核对已有成品")
    args = ap.parse_args()
    folder = args.folder.resolve()
    rows = load(folder)
    files = {
        REFS / "conclusion-index.md": index_md(rows, folder),
        REFS / "conclusion-journals.md": cases_md(rows, "期刊", folder),
        REFS / "conclusion-conferences.md": cases_md(rows, "会议", folder),
        folder / READER: reader(rows)
    }
    for path, content in files.items():
        if args.check:
            check(path.is_file() and path.read_text(encoding="utf-8-sig") == content, ("请重建或复核", path))
        elif not path.exists() or path.read_text(encoding="utf-8-sig") != content:
            path.write_text(content, encoding="utf-8")
    n, p, s, cite, _ = stat(rows)
    scanned = sum(len(r["sentences"]) for r in rows if r.get("scanStarts"))
    print(("核对通过" if args.check else "已生成"), f"{n} 篇 · {p} 段 · {s} 句 · {cite} 篇直引图表")
    print(f"{s-scanned} 句核对题头、句首、句界、顺序与直引。{scanned} 句采用扫描件人工位置。")
    print(sum(bool(r["variant"]) for r in rows), "篇双版本改写，",
          sum(len(r["images"]) for r in rows), "处原页，",
          sum(len(s["proof"]) for r in rows for s in r["sentences"]), "处句图对应。")


if __name__ == "__main__":
    main()
