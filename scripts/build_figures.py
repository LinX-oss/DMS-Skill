"""从核读记录和匹配的本地 PDF 生成逐图对读页。用法见 references/figure-index.md。"""
import argparse
import hashlib
import json
from pathlib import Path
import re
from collections import Counter
from urllib.parse import quote
import fitz

import build_catalog as catalog

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
INDEX = ROOT / "references" / "figure-index.md"
CARDS = INDEX.parent / "figure-atlas"
TITLE = "课题组论文逐图对读.html"
MEDIA = "逐图对读资源"
MANIFEST = "index.json"
MODE = {"direct": "正文点名", "group": "合引", "scan": "扫描页人工定位", "related": "相关段落", "follow": "跨栏或结论续读"}
COLUMN = {"L": "左栏", "R": "右栏", "S": "通栏"}
FORMATS = {"image": (4.9, 96), "thumb": (1.1, 79), "body": (3.85, 94), "page": (1.56, 85)}
TAGS = ("role", "compare", "layout")


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(buf):
    return hashlib.sha256(buf).hexdigest()


def address(name):
    return quote(name, safe="") + "#page="


def people(row):
    flags = []
    if "明列通讯" in row["authors"]:
        flags.append("通讯样本")
    if "Chang He" in row["authors"]:
        flags.append("Chang He 一作" if row["first"] == "Chang He" else "Chang He 合著")
    return flags


def load(folder):
    src = json.loads((ASSETS / "figure-atlas.json").read_text(encoding="utf8"))
    require(src["schema"] == 1, "标注版本不兼容")
    records = {r["key"]: r for r in catalog.read_records()}
    seen = set()
    for obj in src["papers"]:
        key = obj["key"]
        require(re.fullmatch(r"R\d{2,}", key) and key in records and key not in seen, key + " 缺记录或重复")
        seen.add(key)
        rec = records[key]
        require(obj["digest"] == rec["digest"], key + " 需重新对照原文")
        require(len(obj["paper"]) == 4 and all(obj["paper"]), key + " 缺整篇图序")
        pages, figs, tables = map(int, re.findall(r"\d+", rec["size"]))
        keys = [f"F{n+1}" for n in range(figs)] + [f"T{n+1}" for n in range(tables)]
        require([*obj["rows"], *obj["tables"]] == keys and
                set(keys) == obj["frames"].keys() == obj["links"].keys(), key + " 图表号未对齐")
        for k, row in obj["rows"].items():
            require(len(row) == 7 and all(row) and all(row[0][j] in src["legend"][t] for j, t in enumerate(TAGS))
                    and row[0][3:].isdigit(), key + k + " 缺分析或未定义标签")
        for k, row in obj["tables"].items():
            require(len(row) == 2 and all(row), key + k + " 缺表说明")
        require(set(obj.get("caps", {})) <= set(keys) and set(obj.get("facets", {})) <= set(keys), key + " 附图无归属")
        used = set()
        for k, links in obj["links"].items():
            require(links and len({a for a, _, _ in links}) == len(links), key + k + " 正文定位缺失或重复")
            for anchor, kind, label in links:
                require(kind in MODE and label and anchor in obj["anchors"], key + k + " 正文入口无效")
                used.add(anchor)
        require(used == set(obj["anchors"]), key + " 存在孤立正文选段")
        with fitz.open(folder / rec["name"]) as doc:
            require(len(doc) == pages, key + " 页数有变")
            bounds = [page.rect for page in doc]
            obj["pages"] = {str(n): [bounds[n-1].width, bounds[n-1].height]
                            for n in sorted({b[0] for b in obj["frames"].values()})}
            for k, box in {**obj["frames"], **obj["anchors"]}.items():
                if k in obj["anchors"]:
                    p, x, y, X, Y, line = box
                    require(re.fullmatch(fr"{p}[LRS]{line}", k) and y - 5 <= line <= Y, key + k + " 引文坐标不一致")
            for dest, box, clips, _ in assets(obj):
                p, *xy = box
                rect = fitz.Rect(*xy)
                require(1 <= p <= len(doc) and bounds[p-1].contains(rect) and not rect.is_empty,
                        key + dest + " 原图越界")
                for clip in clips:
                    area = fitz.Rect(*clip)
                    require(rect.contains(area) and not area.is_empty, key + dest + " 分区越界")
        obj["meta"] = {x: rec[x] for x in ("first", "item", "year", "cat", "subject", "family", "authors",
                                            "title", "venue", "size", "doi", "name")}
        obj["meta"]["flags"] = people(rec)
        obj["meta"]["url"] = address(rec["name"])
    # 目录可先收入新 PDF，逐图研读须经独立核对。
    catalog.check([records[p["key"]] for p in src["papers"]], folder)
    return src


def assets(obj):
    for page, (w, h) in obj["pages"].items():
        yield "P" + page, [int(page), 0, 0, w, h], [], "page"
    for k, box in obj["frames"].items():
        shape = obj.get("facets", {}).get(k, [])
        yield k, box, shape, "image"
        yield k + "-sm", box, shape, "thumb"
    for k, box in obj.get("caps", {}).items():
        yield k + "-cap", box, [], "image"
    for k, box in obj["anchors"].items():
        yield "A" + k, box[:5], [], "body"


def picture(doc, box, facets, kind):
    p, x, y, X, Y = box
    scale, quality = FORMATS[kind]
    if kind == "image":
        scale = min(max(scale, 1030 / (X - x)), 2450 / (X - x), 2950 / (Y - y))
    mat = fitz.Matrix(scale, scale)
    if facets:
        # 相邻图的分界线有折角。各分块保持在 PDF 原坐标，无缩放或挪动。
        with fitz.open() as canvas:
            page = canvas.new_page(width=X-x, height=Y-y)
            for a, b, c, d in facets:
                page.show_pdf_page(fitz.Rect(a-x, b-y, c-x, d-y), doc, p-1, clip=fitz.Rect(a, b, c, d))
            pix = page.get_pixmap(matrix=mat, alpha=False)
    else:
        pix = doc[p-1].get_pixmap(matrix=mat, clip=fitz.Rect(x, y, X, Y), alpha=False)
    require(pix.width > 30 and pix.height > 12, "图片尺寸异常 " + str(box))
    return pix.pil_tobytes(format="WEBP", quality=quality, method=3), pix.width, pix.height


def commit(path, buf, check=False):
    if isinstance(buf, str):
        buf = buf.encode("utf8")
    if path.is_file() and path.read_bytes() == buf:
        return
    if check:
        raise ValueError("文件缺失或已改变，请重新生成 " + str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".writing")
    part.write_bytes(buf)
    part.replace(path)


def render_media(src, folder, check=False):
    media = folder / MEDIA
    path = media / MANIFEST
    old = json.loads(path.read_text(encoding="utf8")) if path.is_file() else {}
    fresh = {}
    changed = 0
    for obj in src["papers"]:
        key = obj["key"]
        before = changed
        with fitz.open(folder / obj["meta"]["name"]) as doc:
            for dest, box, clips, kind in assets(obj):
                pathkey = key + "/" + dest + ".webp"
                target = media / pathkey
                signature = sha(json.dumps([2, obj["digest"], box, clips, kind, FORMATS[kind]]).encode())
                info = old.get(pathkey)
                if (info and info[0] == signature and target.is_file() and sha(target.read_bytes()) == info[1]):
                    fresh[pathkey] = info
                    continue
                require(not check, "资源缺失或有改动 " + pathkey)
                buf, width, height = picture(doc, box, clips, kind)
                commit(target, buf)
                fresh[pathkey] = [signature, sha(buf), width, height]
                changed += 1
        if changed > before:
            print(key, "渲染", changed - before, flush=True)
            commit(path, json.dumps({**old, **fresh}, sort_keys=True) + "\n")
        fitz.TOOLS.store_shrink(70)
    commit(path, json.dumps(fresh, sort_keys=True) + "\n", check)
    print(len(fresh), "个资源，更新", changed, flush=True)
    return fresh

def load_lessons(src):
    ex = json.loads((ASSETS / "figure-lessons.json").read_text(encoding="utf8"))
    papers = {p["key"]: p for p in src["papers"]}
    available = {p["key"] + "-" + k for p in papers.values() for k in p["frames"]}
    grouped = [k for keys, _ in ex["types"].values() for k in keys]
    require(Counter(grouped) == Counter(papers.keys()), "按论文任务归类时缺篇或重复")
    require(set(ex["venues"]) == {p["meta"]["venue"] for p in papers.values()}, "分刊会笔记与论文不符")
    for kind, (keys, _) in ex["types"].items():
        for k in keys:
            papers[k]["meta"]["kind"] = kind
    for aid, lesson in ex["lessons"].items():
        require(len(lesson) == 6 and all(lesson) and aid in available and lesson[1] in available, "仿写定位 " + aid)
    require(set(ex["lessons"]) == set(ex["phrases"]), "原文短语与改写案例需要逐一关联")
    for aid, (cap, body, anchor, note) in ex["phrases"].items():
        key, k = aid.split("-")
        require(all((cap, body, note)) and any(site == anchor for site, _, _ in papers[key]["links"][k]),
                aid + " 起句没有对应的正文选段")
    focus = {p["key"] for p in papers.values() if p["meta"]["flags"]}
    require({a.split("-")[0] for a in ex["lessons"]} == focus, "重点样本与示范不齐")
    for a, b, title, note in ex["pairs"]:
        require(a in available and b in available and a != b and title and note, "并读定位 " + a)
    return ex


def location(code):
    p, col, line = re.fullmatch(r"(\d+)([LRS])(\d+)", code).groups()
    return f"p{p} {COLUMN[col]} y{line}"


def pm(p, fld):
    return p["meta"][fld]


def detail(p, k):
    if k.startswith("F"):
        return "图 " + k[1:], p["rows"][k][1]
    return "表 " + k[1:], p["tables"][k][0]


def local(folder, aid, label, *, card_page=False):
    depth = "../../" if card_page else "../"
    return f"[{label}](<{depth}assets/library.html#{aid}/{TITLE}>)"


def summary_line(p):
    return f'{p["key"]}　{pm(p, "item")} · {pm(p, "venue")} {pm(p, "year")}'


def card(p, src, ex, folder):
    key = p["key"]
    m = p["meta"]
    first = local(folder, key + "-F1", "逐图与原文", card_page=True) + " · " + local(folder, key + "-pages", "逐页看排布", card_page=True)
    pdf = m["name"]
    out = [f'# {summary_line(p)}', "",
           f'[逐图索引](../figure-index.md) · [绘图步骤](../figures.md) · {first} · [原始 PDF](<../../assets/library.html#open/{pdf}>)',
           "", m["title"], "",
           f'{m["cat"]} ｜ {m["subject"]} ｜ {m["kind"]} ｜ {m["size"]}',
           "", f'第一作者 {m["first"]}。相关署名 {m["authors"]}。', "",
           "## 从全篇看", ""]
    for label, text in zip(("论文要回答", "图序", "决定结论的证据", "迁移到新稿"), p["paper"]):
        out.extend([f"**{label}**　{text}", ""])
    out.extend(["**同刊会的版面取舍**　" + ex["venues"][m["venue"]], "",
                "下列图号与表号按原文顺序分别列出，表号统一以数字检索。p 指 PDF 文件页。正文位置选取有代表性的回指，y 为从页顶向下的约略点数。同一行合并。点击图名对读原图、原注和选段。中文为分析及迁移建议。", ""])
    out += ["**按页看图表**　" + "　".join("p" + page + " " + "、".join(
        detail(p, k)[0].replace(" ", "") for k, box in p["frames"].items() if str(box[0]) == page
    ) for page in p["pages"]) + "。", ""]
    for k in p["frames"]:
        aid = key + "-" + k
        label, title = detail(p, k)
        page = p["frames"][k][0]
        out += [f'## {label}　{local(folder, aid, title, card_page=True)}', ""]
        line = f'[原件 p{page}](<../../assets/library.html#page={page}/{pdf}>)'
        if k in p["rows"]:
            code, title, *notes = p["rows"][k]
            line += " ｜ " + " ｜ ".join(src["legend"][t][code[j]] for j, t in enumerate(TAGS))
            if int(code[3:]):
                line += " ｜ " + code[3:] + " 个主分组"
        if k in p.get("caps", {}):
            line += " ｜ 原注单独定位"
        out += [line, ""]
        if k in p["rows"]:
            for head, text in zip(("为何画", "子图与读序", "比较与边界", "图注", "正文与衔接"), notes):
                out += [f"- **{head}**　{text}"]
        else:
            out += [p["tables"][k][1]]
        marks = "、".join(location(a) + "（" + MODE[st] + "）" for a, st, _ in p["links"][k])
        out += ["", "正文选段　" + marks + "。", ""]
        if aid in ex["lessons"]:
            anchor = aid.lower()
            out += [f'[此图的图注与正文仿写](../figure-focus.md#{anchor})', ""]
    return "\n".join(out).rstrip() + "\n"


def counts(papers):
    nfig = sum(len(p["rows"]) for p in papers)
    ntab = sum(len(p["tables"]) for p in papers)
    multi = sum(int(row[0][3:]) > 1 for p in papers for row in p["rows"].values())
    return len(papers), nfig, ntab, multi


def index(src, ex, folder):
    ps = src["papers"]
    lookup = {p["key"]: p for p in ps}
    out = ["# 逐图索引　按研究问题、稿型和出版物选范文", "",
           local(folder, "R12-F5", "打开原图、原注与正文对读") +
           " · [主图设计](figures.md) · [各类面板与图文写法](figure-planning.md) · [重点图英文示范](figure-focus.md) · [投稿要求](venues.md)", "",
           "先问新稿最大的疑问是什么，再按下表选论证任务。点编号只读一篇的全套图序。再按同刊会与稿型挑一篇比较密度、分面、表格和图注位置。最后回到论文的数据与当届官方模板。", "",
           "## 按论文要证明什么来选", "",
           "| 主要任务 | 期刊 | 会议 | 先做的判断 |", "|---|---|---|---|"]
    def refs(keys, family):
        return "、".join(f"[{k}](figure-atlas/{k}.md)" for k in keys if pm(lookup[k], "family") == family) or "—"
    for kind, (keys, note) in ex["types"].items():
        out += [f'| {kind} | {refs(keys,"期刊")} | {refs(keys,"会议")} | {note} |']
    out += ["", "每篇按主要论证任务列一次。主题和稿型沿用[原始文献目录](corpus.md)，可在对读页交叉筛选。", "",
            "## 阅读范围与标注口径", "",
            "| 组别 | 篇数 | 编号图 | 编号表 | 有两个以上主分组的图 |", "|---|---:|---:|---:|---:|"]
    groups = {"全部": ps}
    for f in ("期刊", "会议"):
        groups[f] = [p for p in ps if pm(p, "family") == f]
    groups.update({"Xufeng Kou 明列通讯或通讯邮箱": [p for p in ps if "通讯样本" in pm(p, "flags")],
                   "Chang He 署名": [p for p in ps if "Chang He" in pm(p, "authors")],
                   "重点去重": [p for p in ps if pm(p, "flags")]})
    for name, group in groups.items():
        out += ["| " + name + " | " + " | ".join(map(str, counts(group))) + " |"]
    out += ["", "重点组存在交集。R12、R35 为 Chang He 第一作者，其余署名记录见各篇。署名用于选样，无法推定每幅图的执笔者。导师明确给出的意见优先于从样本概括的观察。", "",
            "图号是分析单位。主分组按原图或图注中可辨认的 a、b 等外层分组记录，嵌套坐标、插图和无字母拼图按文字描述。一个图号可有多项用途，任务、比较和布局各选一个主要标签供检索。计数用于定位，不能推成刊会标准。表独立列出。", "",
            "正文位置按页、栏、从上边起的近似 PDF 点数记录。选段与引文次数不同，同一行可服务多图，合引保留整组。“续读”补充跨栏的解释或结论，和正文点名分列。R18 为扫描页手工定位。R19 图 7、R29 图 18、R35 图 6 只连相关段落。R39 表 I 相关处写 Table II，按原件分别保留。", ""]
    for f in ("期刊", "会议"):
        out += [f"## {f}　按出版物和稿型", ""]
        for venue, note in ex["venues"].items():
            rows = [p for p in groups[f] if pm(p, "venue") == venue]
            if not rows:
                continue
            out += [f"### {venue}", "", note, "", "| 逐图笔记 | 稿型与方向 | 作者与重点 | 图表分布 | 全篇读序 |",
                    "|---|---|---|---|---|"]
            for p in rows:
                k, m = p["key"], p["meta"]
                pages = sorted({v[0] for v in p["frames"].values()})
                meta = m["first"] + (" · " + "、".join(m["flags"]) if m["flags"] else "")
                link = local(folder, k + "-F1", f'{len(p["rows"])} 图 · {len(p["tables"])} 表')
                out += [f'| [{k} {m["item"]}](figure-atlas/{k}.md) | {m["year"]} {m["cat"]} · {m["subject"]} | {meta} | {link} · p' +
                        "、".join(map(str,pages)) + " | " + p["paper"][1] + " |"]
            out += [""]
    out += ["## 检索时怎样读标签", ""]
    for j, (kind, head) in enumerate(zip(TAGS, ("这张图的首要任务", "主要参照关系", "主布局"))):
        counter = Counter(row[0][j] for p in ps for row in p["rows"].values())
        out += [f"**{head}**　" + "，".join(f"{src['legend'][kind][v]} {n}" for v,n in counter.most_common()) + "。", ""]
    out += ["标签相互独立。例如 R13 图 4 的任务是直接比较，参照关系是两种模型相对同一实测，排布是规则阵列。只筛“同条件对照”会漏掉这类优势图。", "",
            "分析与本地原图分开保存。迁移、重建与新增范文见[分刊归档步骤](venue-examples.md)。"]
    return "\n".join(out) + "\n"


def focus(src, ex, folder):
    lookup = {p["key"]: p for p in src["papers"]}
    out = ["# 重点图精读　从看图顺序到英文句子", "",
           "[逐图索引](figure-index.md) · [面板设计](figure-planning.md) · " + local(folder, "R12-F5", "原图与选段"), "",
           "先看图，遮住分析写下读到的差别与条件。再查图注有没有给全比较条件，最后看正文在哪一句改用另一种参照或给出量化。标作“原注短语”和“正文短语”的英文来自原件，其余成段英文为自拟教学改写，有时补入原注未明说的比较条件。正文中的 Fig. 编号属于范文。用于新稿时重写对象、数值、图号与图源。", "",
           "## Chang He 署名样本", ""]
    comm = False
    for aid, (title, pair, guide, cap, body, use) in ex["lessons"].items():
        k, fig = aid.split("-")
        p = lookup[k]
        if not comm and "Chang He" not in pm(p, "authors"):
            comm = True
            out += ["## 其他通讯样本", ""]
        qcap, qbody, code, read = ex["phrases"][aid]
        label = detail(p, fig)[0]
        out += [f'<a id="{aid.lower()}"></a>', "", f'### {k} {pm(p,"venue")} {label}　{title}', "",
                f'[{pm(p,"item")}全篇图序](figure-atlas/{k}.md) · ' + local(folder, aid, "看原图与正文") +
                " · " + local(folder, aid + "~" + pair, "与 " + pair + " 并看"), "",
                guide, "", f'**原注短语**　p{p["frames"][fig][0]}　*{qcap}*  ',
                f'**正文短语**　{location(code)}　*{qbody}*', "", read, "",
                "**图注改写**", "", "> " + cap, "", "**正文改写**", "", "> " + body, "",
                "**句子怎样接**　" + use, ""]
    out += ["## 跨图对读　换一项条件后重写结果句", ""]
    for a, b, title, note in ex["pairs"]:
        out += ["- " + local(folder, a + "~" + b, title + " · " + a + " / " + b) + "　" + note]
    return "\n".join(out) + "\n"


def make_reader(src, ex, media):
    template = (ASSETS / "figure-reader.html").read_text(encoding="utf8")
    require(template.count("@@ATLAS@@") == 1, "对读模板数据位错误")
    payload = dict(**src, **ex, mode=MODE, column=COLUMN, media=MEDIA, sizes={k: v[2:] for k, v in media.items()})
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return template.replace("@@ATLAS@@", data)


def build(folder, check=False):
    src = load(folder)
    ex = load_lessons(src)
    media = render_media(src, folder, check)
    commit(folder / TITLE, make_reader(src, ex, media), check)
    for p in src["papers"]:
        commit(CARDS / (p["key"] + ".md"), card(p, src, ex, folder), check)
    commit(INDEX, index(src, ex, folder), check)
    commit(INDEX.parent / "figure-focus.md", focus(src, ex, folder), check)
    n, nf, nt, _ = counts(src["papers"])
    print("校验" if check else "生成", n, "篇", nf, "幅图", nt, "张表", len(ex["lessons"]), "组写法",
          len(ex["pairs"]), "组并读", folder / TITLE)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--check", action="store_true", help="核对校验和、标注和全部输出，只读")
    args = parser.parse_args()
    build(args.folder.resolve(), args.check)
