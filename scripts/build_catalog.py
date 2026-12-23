"""从技能的原文导航生成论文目录。用法见 references/venue-examples.md。"""
import argparse
import hashlib
import json
import re
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]


def read_records():
    source = (ROOT / "references/corpus.md").read_text(encoding="utf-8-sig")
    records = []
    for part in re.split(r"^## (?=R\d+　)", source, flags=re.M)[1:]:
        head, link, tags, note, ids = part.strip().split("\n\n")
        key, by, size = head.split("　")
        first, where = by.split(" · ")
        venue, year = where.rsplit(" ", 1)
        title, path = re.fullmatch(r"\[(.+)\]\(<(.+)>\)", link).groups()
        cat, subject, item, abstract, authors = tags.split(" ｜ ")
        if cat[:2] not in ("期刊", "会议"):
            raise ValueError("未识别的出版类型 " + key)
        doi, digest = re.findall(chr(96) + "([^" + chr(96) + "]+)" + chr(96), ids)
        records.append(dict(key=key, first=first, venue=venue, year=year, size=size,
                            title=title.replace("<sub>", "").replace("</sub>", ""),
                            name=Path(path).name, family=cat[:2], cat=cat, subject=subject, item=item,
                            abstract=abstract, authors=authors, note=note, doi=doi,
                            digest=digest))
    if not records:
        raise ValueError("原文导航为空，请检查标题和分隔符。")
    for field in ("key", "name", "doi", "digest"):
        if len({r[field].casefold() for r in records}) != len(records):
            raise ValueError("重复记录，检查 " + field)
    return records


def check(data, folder):
    docs = {f.name: f for f in folder.iterdir() if f.suffix.lower() == ".pdf" and f.is_file()}
    missing = {r["name"] for r in data} - set(docs)
    if missing:
        raise ValueError("缺少原文或文件名有变化 " + str(sorted(missing)))
    for r in data:
        if hashlib.sha256(docs.pop(r["name"]).read_bytes()).hexdigest() != r["digest"]:
            raise ValueError("文件有变化，请复核版本 " + r["key"])
    for doc in sorted(docs):
        print("尚未归档", doc)


def options(data, key, heading):
    counts = Counter(r[key] for r in data)
    return (f'<label>{heading}<select id="{key}"><option value="">全部</option>'
            + "".join(f'<option value="{escape(k)}">{escape(k)} · {counts[k]}</option>'
                      for k in sorted(counts, reverse=key == "year")) + "</select></label>")


def introduction_notes(data):
    """将逐篇笔记和目录对齐，保留导入段与贡献条目的区别。"""
    index = {r["key"]: r for r in data}
    notes = {}
    for kind, filename in (("期刊", "introduction-journals.md"), ("会议", "introduction-conferences.md")):
        source = (ROOT / "references" / filename).read_text(encoding="utf-8-sig")
        for part in re.split(r"^## ", source, flags=re.M)[1:]:
            venue = part.splitlines()[0].split("　", 1)[0]
            for case in re.split(r"^### ", part, flags=re.M)[1:]:
                key = case.split("　", 1)[0]
                rec = index.get(key)
                if (not rec or key in notes or rec["family"] != kind or rec["venue"] != venue
                        or rec["name"] + ">)" not in case):
                    raise ValueError("引言编号、来源或文件不匹配 " + key)
                lines = re.findall(r"^\| ((?:P\d+|条\d+|导入\d+) · [^|\n]+) \| ([^|\n]+) \| ([^|\n]+) \|$", case, re.M)
                title = re.search(r"^\*\*(.+?)\*\*　(?:无独立节名，导入 )?(\d+) 段", case, re.M)
                end = re.search(r"^\*\*回到证据。\*\* (.+)$", case, re.M)
                count = sum(not x[0].startswith("条") for x in lines)
                if (not lines or not title or not end or int(title[2]) != count
                        or len(lines) != len(re.findall(r"^\| ", case, re.M)) - 1):
                    raise ValueError("请核对引言表格与段数 " + key)
                rows = []
                for pos, body, bridge in lines:
                    page = re.search(r" · p([0-9]+)", pos)
                    if not page:
                        raise ValueError("引言行缺少 PDF 页码 " + key)
                    anchor = quote(rec["name"]) + "#page=" + page[1]
                    rows.append(f'<div class="paragraph"><strong><a href="{anchor}">{escape(pos)}</a></strong>'
                                f'<span>{escape(body)}</span><span>{escape(bridge)}</span></div>')
                label = "导入" if lines[0][0].startswith("导入") else "引言"
                notes[key] = (f'<details id="{escape(key)}"><summary>{label}逐段拆解 · {count} 段</summary>'
                              f'<p><strong>{escape(title[1])}</strong></p>'
                              '<div class="paragraph legend"><span>PDF 页与栏</span><span>本段写什么</span>'
                              '<span>怎样过渡到下一步</span></div>' + "".join(rows)
                              + f'<p class="evidence"><strong>回到证据　</strong>{escape(end[1])}</p></details>')
    return notes


def figure_pages(rec, note):
    """图表页与正文页分别定位，保留前节引用和推荐配读。"""
    body, sep, suffix = note.partition("〔图表页 ")
    if not sep:
        return escape(note)
    if not re.fullmatch(r"p[0-9]+(?:、p[0-9]+)*〕", suffix):
        raise ValueError("图页格式有误 " + rec["key"] + " " + suffix)
    pages = suffix[:-1].split("、")
    if len(pages) != len(set(pages)):
        raise ValueError("图页重复 " + rec["key"] + " " + suffix)
    buttons = []
    for value in pages:
        page = int(value[1:])
        if not 1 <= page <= int(rec["size"].split()[0]):
            raise ValueError("图页超出原件 " + rec["key"] + " " + value)
        dest = quote(rec["name"]) + "#page=" + str(page)
        buttons.append(f'<a href="{dest}" aria-label="{rec["key"]} 图表第 {page} 页">{value}</a>')
    return escape(body.rstrip()) + '<small class="fig-links">图表页 ' + ' '.join(buttons) + '</small>'


LAB_KEYS = ("R12", "R35", "R22", "R10", "R25")
LAB_FILE = "第四部分对比图练习.html"


def render_lab(records):
    """在本地生成带有原文链接的教学图，保留取自图表的可见精度。"""
    assets = ROOT / "assets"
    template = (assets / "section-four-lab.html").read_text(encoding="utf-8-sig")
    values = json.loads((assets / "section-four-data.json").read_text(encoding="utf-8-sig"))
    papers = {r["key"]: {"file": quote(r["name"]), "venue": escape(r["venue"])}
              for r in records if r["key"] in LAB_KEYS}
    if set(LAB_KEYS) != set(values) or set(LAB_KEYS) != set(papers):
        raise ValueError("请核对读图练习的样本和原件")
    for name, source in (("@papers@", papers), ("@values@", values)):
        if template.count(name) != 1:
            raise ValueError("练习模板字段有误 " + name)
        template = template.replace(name, json.dumps(source, ensure_ascii=False, allow_nan=False)
                                    .replace("<", "\\u003c").replace(">", "\\u003e"))
    if not template.rstrip().endswith("</html>"):
        raise ValueError("练习模板尾部缺失")
    return template


def comparison_notes(data, third):
    """将每篇的一组主对照定位到前节实际末段和可单独打开的图页。"""
    index = {r["key"]: r for r in data}
    source = (ROOT / "references/section-four-comparisons.md").read_text(encoding="utf-8-sig")
    result = {}
    for group in re.split(r"^## ", source, flags=re.M)[1:]:
        kind = group.splitlines()[0]
        for line in group.splitlines():
            if not line.startswith("| R"):
                continue
            key, method, proof, before, figure, claim = line[2:-2].split(" | ")
            if key not in third or key in result or method != kind or not proof or not claim:
                raise ValueError("实验对照编号或分组错误 " + key)
            rec = index[key]
            end, question = before.split("　", 1)
            anchors = re.findall(r'<div class="body-row"><strong><a href="([^"]+)">([^<]+)</a>', third[key])
            if not anchors or anchors[-1][1] != escape(end) or "〔图表页 " not in figure:
                raise ValueError("请核对第三部分末段或对照图页 " + key + " " + end + " " + str(anchors[-1:]))
            rec["compare"], rec["proof"] = method, proof
            link_lab = (f'<a href="{LAB_FILE}#{key}">换条件读图 ↗</a>' if key in LAB_KEYS else "")
            result[key] = (f'<div class="comparison"><div class="pair-head"><strong>{escape(method)} · {escape(proof)}</strong>{link_lab}'
                           f'<button type="button" class="open-pair" aria-label="{key} 展开第三、四部分">从第三部分末段读起 ↓</button></div>'
                           f'<div class="pair-grid"><div><a class="last-page" href="{anchors[-1][0]}">第三单元 {escape(end)}</a>'
                           f'<p>{escape(question)}</p></div><div><strong>主图与控制条件</strong>'
                           f'<p>{figure_pages(rec, figure)}</p></div><div><strong>能写到哪一步</strong>'
                           f'<p>{escape(claim)}</p></div></div></div>')
    for rec in data:
        rec.setdefault("compare", "待精读")
        rec.setdefault("proof", "待精读")
    return result


CLOSING_FILE = "第五部分与结论对读.html"
CONCLUSIONS = ROOT / "assets/conclusion-data.json"
CONCLUSION_KEYS = {r["key"] for r in json.loads(CONCLUSIONS.read_text(encoding="utf-8-sig"))["examples"]} if CONCLUSIONS.is_file() else set()


def closing_notes(data, fourth):
    """从首段问题追到结尾位置。末段、图版和文末资料各自使用原页。"""
    by_key = {r["key"]: r for r in data}
    source = (ROOT / "references/section-five-endings.md").read_text(encoding="utf-8-sig")
    covered = json.loads((ROOT / "assets/section-five-clips.json").read_text(encoding="utf-8-sig"))
    result = {}
    for item in re.split(r"^## ", source, flags=re.M)[1:]:
        group = item.splitlines()[0].split(" · ")[0]
        for line in item.splitlines():
            if not line.startswith("| R"):
                continue
            key, last, opening, ending, source_figure, back = line[2:-2].split(" | ")
            if key in result or key not in fourth or "〔图表页 " not in source_figure:
                raise ValueError("首尾笔记与正文不符 " + key)
            rec = by_key[key]
            book = quote(rec["name"])
            maxpage = int(rec["size"].split()[0])
            rec["route"] = group
            anchors = re.findall(r'<div class="body-row"><strong><a href="([^"]+)">([^<]+)</a>', fourth[key])
            if not anchors:
                raise ValueError("缺少第四部分或末段 " + key)

            def page_links(note):
                def replace(m):
                    low, high = int(m[1]), int(m[2] or m[1])
                    if not 1 <= low <= high <= maxpage:
                        raise ValueError("文末页超出原件 " + key + " " + note)
                    return "、".join(f'<a href="{book}#page={p}">p{p}</a>' for p in range(low, high + 1))
                if not re.search(r'p\d+', note):
                    raise ValueError("文末缺页码 " + key)
                return re.sub(r'p(\d+)(?:–(\d+))?', replace, escape(note))

            focus = key in covered
            lab = f'<a href="{CLOSING_FILE}#{key}">图与结论逐句对读 ↗</a>' if focus else ""
            prior = "第四部分末段" if group.startswith("第五") else "原收尾"
            text = "从第四部分末段读起 ↓" if group.startswith("第五") else "对照两次读法 ↓"
            intro = "开篇" if rec["abstract"] == "正文起笔" else "题目与摘要"
            result[key] = (
                f'<div class="closing"><div class="pair-head"><strong>{escape(group)}　{page_links(last)}</strong>{lab}'
                f'<button type="button" class="open-last" aria-label="{key} 查看前后衔接">{text}</button></div>'
                f'<div class="pair-grid"><div><a class="last-page" href="{book}#page=1">{intro}提出的问题</a>'
                f'<p>{escape(opening)}</p></div><div><strong>回到证据</strong><p>{figure_pages(rec, source_figure)}</p></div>'
                f'<div><strong>结尾如何取舍</strong><p>{escape(ending)}</p></div></div>'
                f'<div class="backmatter"><a href="{anchors[-1][0]}">{prior}　{anchors[-1][1]}</a>'
                f'<span>收尾后　{page_links(back)}</span></div></div>')
    for rec in data:
        rec.setdefault("route", "待精读")
    return result


def later_sections(index):
    """接在第五部分之后的技术正文，段数和结论分别计算。"""
    source = (ROOT / "references/section-six-seven.md").read_text(encoding="utf-8-sig")
    extra = {}
    for block in re.split(r"^## (?=R\d+　)", source, flags=re.M)[1:]:
        head, *parts = re.split(r"^### ", block, flags=re.M)
        key = head.split("　")[0]
        rec = index.get(key)
        if not rec or key in extra or rec["name"] + ">)" not in head or not parts:
            raise ValueError("长文原件与目录不符 " + key)
        output, count = [], 0
        for part in parts:
            title, intro, table, example, reason = part.strip().split("\n\n")
            numeral = title.split(". ")[0]
            items = []
            for line in table.splitlines()[2:]:
                pos, lead, body, figs, note = line[2:-2].split(" | ")
                number, loc = pos.split(" · ")
                m = re.fullmatch(r"p(\d+)[左右](?:→(\d+)[左右])?", loc)
                if (number != f"{numeral}-{len(items) + 1}" or not m or
                        not 1 <= int(m[1]) <= int(m[2] or m[1]) <= int(rec["size"].split()[0])):
                    raise ValueError("长文段序或页码无效 " + key + " " + pos)
                href = quote(rec["name"]) + "#page=" + m[1]
                items.append(f'<div class="body-row later-row"><strong><a href="{href}">{escape(pos)}</a>'
                             f'<small class="lead" lang="en">{escape(lead)}…</small></strong><span>{escape(body)}</span>'
                             f'<span>{figure_pages(rec, figs)}</span><span>{escape(note)}</span></div>')
            if not items or not example.startswith("**自拟英文**　") or not reason.startswith("**落句理由**　"):
                raise ValueError("长文缺少段落或示范 " + key)
            count += len(items)
            output.append(f'<div class="later-block"><h4>{escape(title)} · {len(items)} 段</h4>'
                          f'<p>{escape(intro)}</p><div class="body-row legend"><span>PDF 页与栏</span>'
                          '<span>段落内容</span><span>图表怎么读</span><span>优势与衔接</span></div>' + "".join(items)
                          + '<div class="later-example"><b>自拟英文</b><p lang="en">'
                          + escape(example.split("　", 1)[1]) + '</p><b>落句理由</b>　'
                          + escape(reason.split("　", 1)[1]) + '</div></div>')
        extra[key] = (count, '<div class="later">' + "".join(output)
                      + '<button class="open-last" type="button">从第四部分读到结论 ↑</button></div>')
    return extra


def body_notes(data, unit="two", comparisons=None):
    """按论证顺序对齐原节、自然段、编号条目和逐句笔记。"""
    field, heading = {"two": ("role", "第二部分"), "three": ("task", "第三部分"),
                      "four": ("fourth", "第四部分"), "five": ("fifth", "第五部分与收尾")}[unit]
    cue = "英文主干意译" if unit == "two" else "英语句法提示"
    prefix = "sentence-cases-" if unit == "two" else "sentence-" + unit + "-"
    comparisons = comparisons or {}
    refs = ROOT / "references"
    index = {r["key"]: r for r in data}
    sentences = {}
    later = later_sections(index) if unit == "five" else {}
    locators = (json.loads((ROOT / "assets/section-five-locators.json").read_text(encoding="utf-8-sig"))
                if unit == "five" else {})
    counts = Counter()
    for name in (prefix + "he", prefix + "kou"):
        source = (refs / (name + ".md")).read_text(encoding="utf-8-sig")
        for part in re.split(r"^## ", source, flags=re.M)[1:]:
            head, *pars = re.split(r"^### ", part, flags=re.M)
            key = head.split("　")[0]
            if key not in index or index[key]["name"] + ">)" not in head or key in counts:
                raise ValueError("逐句笔记来源不符 " + key)
            for para in pars:
                label = para.splitlines()[0]
                sid = (key, label)
                if sid in sentences:
                    raise ValueError("逐句段落重复 " + str(sid))
                rows = []
                for line in para.splitlines():
                    if not line.startswith("| S"):
                        continue
                    seq, start, core, comment = line[2:-2].split(" | ")
                    number, location = seq.split(" · ")
                    start_page = re.fullmatch(r"p([0-9]+)(左|右|通栏)", location)
                    if (number != "S" + str(len(rows) + 1) or not start_page
                            or not 1 <= int(start_page[1]) <= int(index[key]["size"].split()[0])):
                        raise ValueError("句序有误 " + str(sid))
                    article = quote(index[key]["name"]) + "#page=" + start_page[1]
                    rows.append(f'<div class="sentence"><span><a href="{article}"><b>{seq}</b></a> {escape(start)}…</span>'
                                f'<em>{escape(core)}</em><span>{escape(comment)}</span></div>')
                if not rows:
                    raise ValueError("逐句批注缺失 " + str(sid))
                counts[key] += len(rows)
                sentences[sid] = (f'<details class="syntax"><summary>{len(rows)} 句 · 查看句法</summary>'
                                  f'<div class="sentence legend"><span>原文开头</span><span>{cue}</span>'
                                  '<span>这句如何推进</span></div>' + "".join(rows) + "</details>")
    result = {}
    for kind, name in (("会议", "conferences"), ("期刊", "journals")):
        source = (refs / ("section-" + unit + "-" + name + ".md")).read_text(encoding="utf-8-sig")
        for part in re.split(r"^## ", source, flags=re.M)[1:]:
            venue = part.splitlines()[0]
            for chapter in re.split(r"^### ", part, flags=re.M)[1:]:
                key = chapter.split("　")[0]
                rec = index.get(key)
                if (key in result or not rec or rec["venue"] != venue or rec["family"] != kind
                        or rec["name"] + ">)" not in chapter):
                    raise ValueError(heading + "笔记与目录不符 " + key)
                header = re.search(r"^\*\*(.+?)\*\*　(.+)$", chapter, re.M)
                if not header:
                    raise ValueError(heading + "缺少标题 " + key)
                role, title = header.groups()
                overview = chapter.strip().split("\n\n")[-2]
                rows = []
                seen = Counter()
                for line in chapter.splitlines():
                    if not line.startswith("| ") or line.startswith("| 段与位置"):
                        continue
                    pos, body, figs, takeaway = line[2:-2].split(" | ")
                    match = re.match(r"(P|补|假设|模式|条|附|终)(\d+) · p(\d+)", pos)
                    if not match:
                        raise ValueError("没有页码 " + pos)
                    prefix, number, page = match.groups()
                    seen[prefix] += 1
                    if int(number) != seen[prefix] or not 1 <= int(page) <= int(rec["size"].split()[0]):
                        raise ValueError("段序或页码无效 " + key + " " + pos)
                    anchor = quote(rec["name"]) + "#page=" + page
                    sample = sentences.pop((key, pos), "")
                    if key in counts and not sample and not (unit == "five" and prefix == "附"):
                        raise ValueError("逐句笔记未对齐 " + key + " " + pos)
                    tip = ""
                    if unit == "five":
                        lookup = locators.get(key, [])
                        if len(lookup) <= len(rows):
                            raise ValueError("缺少段首 " + key + " " + pos)
                        location, lead = lookup[len(rows)]
                        if "p" + location != pos.split(" · ")[1].split("→")[0] or not lead:
                            raise ValueError("段首页栏不符 " + key + " " + pos)
                        tip = f'<small class="lead" lang="en">{escape(lead)}…</small>'
                    rows.append(f'<div class="body-row"><strong><a href="{anchor}">{escape(pos)}</a>{tip}</strong>'
                                f'<span>{escape(body)}</span><span>{figure_pages(rec, figs)}</span>'
                                f'<span>{escape(takeaway)}</span>{sample}</div>')
                if not rows:
                    raise ValueError(heading + "缺少段落 " + key)
                rec[field] = role
                pieces = []
                if seen["P"]:
                    pieces.append(f'{seen["P"]} 段')
                extra = len(rows) - seen["P"] - seen["补"] - seen["终"] - seen["附"]
                if key in later:
                    if not seen["终"] or not seen["P"]:
                        raise ValueError("长文缺少前后节 " + key)
                    count, extra_body = later.pop(key)
                    pieces.append(f'中间正文 {count} 段')
                    rows.insert(len(rows) - seen["终"], extra_body)
                if seen["终"]:
                    pieces.append(f'后续结论 {seen["终"]} 段')
                if extra:
                    pieces.append(f'{extra} 条')
                if seen["补"]:
                    pieces.append(f'补读 {seen["补"]} 段')
                if seen["附"]:
                    pieces.append(f'附录 {seen["附"]} 组')
                if unit == "five" and len(locators[key]) != sum(seen.values()):
                    raise ValueError("段首总数不符 " + key)
                if unit == "five" and rec.get("route"):
                    group = rec["route"]
                    if ((group.startswith("第五") != bool(seen["P"])) or
                            (group == "第五部分后另有结论") != bool(seen["终"]) or
                            (not group.startswith("第五")) != bool(seen["补"])):
                        raise ValueError("第五部分分类不符 " + key)
                label = f'{heading} · {escape(role)} · ' + " ＋ ".join(pieces)
                if key in counts:
                    label += f' · {counts[key]} 句'
                comparison = comparisons.get(key, "")
                result[key] = (f'<details class="body-notes" data-unit="{unit}"><summary>{label}</summary>'
                               f'<p><strong>{escape(title)}</strong></p><p>{escape(overview)}</p>{comparison}'
                               '<div class="body-row legend"><span>PDF 页与栏</span><span>段落内容</span>'
                               '<span>图表怎么读</span><span>优势与衔接</span></div>' + "".join(rows)
                               + "</details>")
    if later:
        raise ValueError("长文缺少第五部分 " + str(list(later)))
    if unit == "five" and set(result) != set(locators):
        raise ValueError("段首与文章未匹配 " + str(set(result) ^ set(locators)))
    if sentences:
        raise ValueError("段落未匹配 " + str(list(sentences)[:3]))
    for rec in data:
        rec.setdefault(field, "待精读")
    return result


def card(row, notes, body, third, fourth, fifth, atlas):
    a = {k: escape(v) for k, v in row.items()}
    tags = " ".join(f'data-{k}="{a[k]}"' for k in ("venue", "year", "subject", "cat", "authors", "family", "role", "task", "fourth", "compare", "proof", "fifth", "route"))
    link = quote(row["name"])
    rid = row["key"]
    go = ""
    if rid in atlas and atlas[rid]["digest"] == row["digest"]:
        ending = (f'<a class="finish-link" href="论文结论专项对读.html#{rid}">结论逐句精读</a>'
                  if rid in CONCLUSION_KEYS else "")
        go = (f'<div class="paper-links"><span class="atlas-links"><a href="课题组论文逐图对读.html#{rid}-F1">逐图与原文 ↗</a>'
              f'<a href="课题组论文逐图对读.html#{rid}">全篇图序</a>'
              f'<a href="课题组论文逐图对读.html#{rid}-pages">看整页排布</a></span>{ending}</div>')
    return f'''<article {tags} id="paper-{a['key']}"><div class="record">
    <div class="meta"><b>{a['key']}</b> {a['venue']} · {a['year']}　{a['cat']}　{a['subject']}</div>
    <h3><a href="{link}">{a['item']}</a></h3>
    <a class="en" href="{link}" lang="en">{a['title']}</a>
    <p>{a['note']}</p>
    <small>首位 {a['first']}　·　{a['abstract']}　·　{a['size']}</small>{go}
    <div class="foot"><small>{a['authors']}</small>
    <a class="doi" href="https://doi.org/{a['doi']}">{a['doi']}</a></div></div>{notes.get(row["key"], "<small>引言待精读</small>")}{body.get(row["key"], "")}{third.get(row["key"], "")}{fourth.get(row["key"], "")}{fifth.get(row["key"], "")}</article>'''


def render(data, notes=None):
    if notes is None:
        notes = introduction_notes(data)
    body = body_notes(data)
    third = body_notes(data, "three")
    comparisons = comparison_notes(data, third)
    fourth = body_notes(data, "four", comparisons)
    endings = closing_notes(data, fourth)
    fifth = body_notes(data, "five", endings)
    atlas = {p["key"]: p for p in json.loads((ROOT / "assets/figure-atlas.json").read_text(encoding="utf8"))["papers"]}
    num_figs = sum(len(p["rows"]) for p in atlas.values())
    num_tables = sum(len(p["tables"]) for p in atlas.values())
    sections = []
    nav = []
    for family in ["期刊", "会议"]:
        group = [r for r in data if r["cat"].startswith(family)]
        for venue in sorted({r["venue"] for r in group}):
            batch = sorted((r for r in group if r["venue"] == venue),
                           key=lambda r: (-int(r["year"]), r["key"]))
            target = "v" + str(len(sections))
            nav.append(f'<a href="#{target}">{escape(venue)} {len(batch)}</a>')
            sections.append(f'<section id="{target}"><h2>{family}　{escape(venue)}</h2>'
                            + '<div class="grid">' + "".join(card(row, notes, body, third, fourth, fifth, atlas) for row in batch) + "</div></section>")
    controls = "".join(options(data, k, t) for k, t in [
        ("family", "出版类型"), ("venue", "期刊或会议"), ("cat", "稿型"), ("subject", "研究主题"), ("year", "年份"), ("role", "第二部分类型"), ("task", "第三部分类型"),
        ("fourth", "第四部分类型"), ("compare", "第四节比较方式"), ("proof", "第四节主证据"),
        ("route", "收尾位置"), ("fifth", "第五部分与收尾类型")])
    direct = sum(r["route"].startswith("第五") for r in data)
    early = sum(r["route"] in ("第四部分已收束", "正文末段兼结论") for r in data)
    focus_count = len(json.loads((ROOT / "assets/section-five-clips.json").read_text(encoding="utf-8-sig")))
    return (PAGE.replace("@filters@", controls).replace("@nav@", "".join(nav))
            .replace("@direct@", str(direct)).replace("@early@", str(early)).replace("@focus@", str(focus_count))
            .replace("@figures@", str(num_figs)).replace("@tables@", str(num_tables))
            .replace("@cards@", "\n".join(sections)).replace("@n@", str(len(data))))


PAGE = '''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>DMS · 课题组论文分类</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f5f6f3;color:#152f3f;font:16px/1.6 "Microsoft YaHei",sans-serif}
main{max-width:1300px;margin:auto;padding:28px clamp(15px,4vw,52px) 60px}
header{border-top:5px solid #155765;padding-top:18px}h1{margin:6px 0;font-size:clamp(26px,4vw,38px);letter-spacing:.03em}
header p{margin:0 0 18px;color:#47616b}small,.meta,.doi,label{font-size:13px;color:#445f6b}
a{color:#115e64;text-underline-offset:4px;text-decoration:none}a:hover,a:focus{text-decoration:underline}
form{margin:14px 0;display:flex;align-items:end;gap:9px;flex-wrap:wrap}
label{flex:1 1 125px;min-width:0}.query{flex:2 1 202px}label:has(#family),label:has(#year){flex:0.7 1 101px}input,select,button{font:inherit;font-size:14px;width:100%;color:#143f49;display:block;padding:9px;background:white;border:1px solid #becbc9;border-radius:6px;height:41px}
button{width:auto;color:white;background:#155765;cursor:pointer;padding-inline:16px}
nav{display:flex;gap:6px;flex-wrap:wrap;margin:14px 0}nav a{font-size:13px;background:#e5edeb;padding:4px 10px;border-radius:4px}
h2{font-size:17px;letter-spacing:.05em;font-weight:600;margin:26px 0 10px;border-bottom:1px solid #c5d4d2;padding-bottom:6px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,415px),1fr));gap:14px}
article{padding:18px 22px;background:#fff;border:1px solid #d9e3e1;border-radius:8px;overflow-wrap:anywhere}
h3{margin:10px 0 5px;line-height:1.45;font-size:20px}.en{color:#293f52;font:17px/1.38 Georgia,serif}
b{display:inline-block;padding:0 6px;background:#174558;color:#fff;border-radius:3px;margin-right:6px}
.foot{display:flex;justify-content:space-between;gap:6px;flex-wrap:wrap;border-top:1px solid #edf0ee;margin-top:8px;padding-top:7px}
article p{font-size:15px;margin:10px 0}output{font-weight:600}section{scroll-margin-top:15px}
[hidden]{display:none!important}@media print{form,nav,button{display:none}article{break-inside:avoid}}
article:has(>details[open]:not([hidden])){grid-column:1/-1}
details{margin-top:12px;border-top:1px solid #d6e4e1;padding-top:9px}
summary{color:#146062;font-weight:bold;cursor:pointer;font-size:15px}
.paragraph{display:grid;grid-template-columns:9em 1fr 1fr;gap:16px;padding:10px 4px;border-bottom:1px solid #e2eae7;font-size:15px}
.paragraph a{text-decoration:underline;text-decoration-color:#9bbfba}.paragraph strong,.legend{font-size:14px;color:#235d61}
.legend,.evidence{background:#f0f6f5}.evidence{padding:12px}
#toggle{display:inline-block;width:auto;background:white;color:#155765;margin-left:12px;height:auto;padding:4px 10px}
@media(max-width:760px){.paragraph{grid-template-columns:1fr;gap:5px}.legend{display:none}.paragraph span:last-child{color:#166063}.paragraph span:last-child:before{content:"衔接　";font-weight:bold}}
.body-row,.sentence{display:grid;grid-template-columns:8.5em 1.05fr .9fr 1fr;gap:12px;padding:12px 4px;border-bottom:1px solid #e1e8e8;font-size:15px}
.body-row a{text-decoration:underline;text-decoration-color:#9bbfba;font-size:14px}
.body-row>span:nth-child(3){color:#235d61}
.lead{display:block;margin-top:6px;color:#586b74;font:14px/1.4 Georgia,serif}
@media(max-width:900px){.lead{display:inline;margin-left:9px}}
.fig-links{display:block;margin-top:7px}
.fig-links a{display:inline-block;background:#e5f3ee;border-radius:4px;padding:1px 7px;text-decoration:none;margin-left:3px}
.fig-links a:hover,.fig-links a:focus{color:white;background:#155765}
.syntax{grid-column:2/-1;padding:4px 12px;margin:0;background:#f5f8f6;border:none}
.syntax summary{font-size:14px}.sentence{grid-template-columns:1fr 1fr 1.5fr;font-size:14px}
.sentence em{color:#85501a;font:16px/1.4 Georgia,serif}.sentence b{font-size:12px}.sentence a:hover b,.sentence a:focus b{background:#24765d}
.actions{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.actions button,#toggle{margin:0;background:white;color:#155765;padding:5px 10px;height:auto}
label:has(#route),label:has(#fifth),label:has(#unit),label:has(#task),label:has(#fourth),label:has(#compare),label:has(#proof),label:has(#role),label:has(#people){flex:1 1 160px}
#unit{background:#e5f3ee;border-color:#69a69a;font-weight:600}
.actions #expandBody{background:#155765;color:white}
@media(max-width:900px){.body-row,.sentence{grid-template-columns:1fr;gap:6px}
.body-row.legend,.sentence.legend{display:none}.syntax{grid-column:1}
.body-row>span:nth-child(3):before{content:"图表　";font-weight:bold}
.body-row>span:nth-child(4):before{content:"写法　";font-weight:bold}
.sentence em:before{content:"意译　";font:13px sans-serif}
[data-unit="three"] .sentence em:before,[data-unit="four"] .sentence em:before,[data-unit="five"] .sentence em:before{content:"句法　"}}
.read-tools{display:flex;flex-wrap:wrap;gap:7px 20px;border:1px solid #c9dfda;background:#e9f2ef;padding:10px 13px;border-radius:6px;align-items:center}
.read-tools a,.pair-head a{font-weight:600;font-size:14px}
.paper-links{display:flex;flex-wrap:wrap;gap:5px 15px;font-size:13px;margin:8px 0 3px}
.atlas-links{display:contents}
.paper-links a{font-weight:600;color:#126254;text-decoration:underline;text-underline-offset:3px}
.closing,.comparison{padding:15px 18px;margin:15px 0;background:#f2f7f6;border-left:3px solid #186568;border-radius:0 6px 6px 0}
.pair-head{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;padding-bottom:10px;border-bottom:1px solid #c9dfdc}
.pair-head>strong{font-size:16px;color:#124e56}
.pair-grid{display:grid;grid-template-columns:1fr 1.2fr 1.3fr;gap:22px;margin:13px 0 0}
.pair-grid p{font-size:15px;margin:4px 0 0}.pair-grid strong,.last-page{font-size:14px;color:#385a63}
.last-page{font-weight:600;text-decoration:underline;text-decoration-color:#7aada5}
.pair-grid div:last-child strong{color:#905319}
.open-last,.open-pair{color:#155765;background:white;height:auto;padding:5px 10px}
.open-last:hover,.open-pair:hover,.actions button:hover{background:#e1f0ec}
.compare-only .body-notes[data-unit="four"]>:not(.comparison),.compare-only article>details[id],.compare-only .record .foot,.compare-only .record .en,.compare-only .record>p,.compare-only .record>small{display:none}
.compare-only .body-notes[data-unit="four"]{border:0;margin:0;padding:0}
.compare-only .record h3{display:inline-block;margin:4px 0}
.compare-only .comparison{margin:6px 0}
.body-row{scroll-margin-top:12px}
.closing{background:#f4f6f2;border-left-color:#906229}
.closing a{text-decoration:underline;text-decoration-color:#a4bfb8;white-space:normal}
@media(max-width:600px){form{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.query,label:has(#unit),label:has(#fifth){grid-column:1/-1}form select,form input{min-width:0;padding:5px;margin-top:2px;font-size:13px}
article{padding:14px}.actions button,#toggle{padding:6px 8px;font-size:13px}}
.backmatter{display:flex;gap:8px 18px;flex-wrap:wrap;justify-content:space-between;border-top:1px solid #d4ded7;padding-top:9px;margin-top:14px;font-size:14px;color:#45605e}
.ends-only .body-notes[data-unit="five"]>:not(.closing),.ends-only article>details[id],.ends-only .record .foot,.ends-only .record .en,.ends-only .record>p,.ends-only .record>small{display:none}
.ends-only .body-notes[data-unit="five"]{border:0;margin:0;padding:0}
.ends-only .record h3{display:inline-block;margin:4px 0}
.ends-only .closing{margin:6px 0}
@media(max-width:840px){.pair-grid{grid-template-columns:1fr;gap:11px}.closing,.comparison{padding:12px}.pair-head{gap:6px}}
.later h4{font-size:17px;color:#16545c;margin:24px 0 4px;line-height:1.45}.later{padding-bottom:16px}
.later-example{padding:15px 18px;background:#f0f6f4;border-left:3px solid #44837c;line-height:1.65;break-inside:avoid}
.later-example p[lang]{font:17px/1.5 Georgia,serif;margin:6px 0 10px}.later .open-last{display:none}
.later-only .body-notes[data-unit="five"]>:not(.later),.later-only article>details[id],.later-only .record .foot,.later-only .record>p,.later-only .record>small{display:none}
.later-only .body-notes[data-unit="five"]{border:0;margin:0;padding:0}.later-only .later .open-last{display:block}
.later-only #expandBody,.later-only #expandSyntax,.later-only #toggle{display:none}
@media print{.open-last,.open-pair,.later-only .later .open-last{display:none}.closing,.comparison,.body-row{break-inside:avoid}}
</style>
<main id="top"><header><small>DMS-SKILL　/　研究写作</small>
<h1>课题组论文分类</h1>
<p>选“四、五部分对读”看上一节如何过渡，或选“只看首尾与主图”比较摘要和结论。@direct@ 篇有第五部分，@early@ 篇按实际收尾复读。点段号、句序或图表页回原文。“引”指本段明引，“承”沿用前图，“参”供配读。</p>
</header>
<div class="read-tools"><a href="课题组论文逐图对读.html">逐图对读 · @figures@ 图与 @tables@ 表 ↗</a><a href="论文结论专项对读.html">结论专项 · 逐句与主图 ↗</a><a href="第五部分与结论对读.html">第五节与收尾 · @focus@ 篇重点对读 ↗</a><a href="第四部分对比图练习.html">第四部分 · 切换五组比较条件 ↗</a></div>
<form id="filter"><label class="query">搜索<input id="q" type="search" placeholder="编号、题名、首位作者、DOI 或写法"></label>
<label>阅读范围<select id="unit"><option value="five">第五部分与收尾</option><option value="fourfive">四、五部分对读</option><option value="endings">只看首尾与主图</option><option value="later">长文第六、七节</option><option value="four">第四部分</option><option value="threefour">第三、四部分对读</option><option value="comparisons">只看实验对照</option><option value="three">第三部分</option><option value="two">第二部分</option><option value="both">第二、三部分对读</option></select></label>
@filters@<label>重点署名<select id="people"><option value="">全部</option><option value="focus">重点对读</option><option>Chang He</option><option value="明列通讯">Xufeng Kou 通讯</option></select></label>
</form>
<div class="actions"><output id="count" aria-live="polite">@n@ 篇</output><button type="button" id="toggle">展开当前引言</button><button id="expandBody">展开第五部分与收尾</button><button id="expandSyntax">展开逐句批注</button><button form="filter" type="reset">重置</button></div>
<nav aria-label="跳转到出版物">@nav@</nav>
@cards@<p><a href="#top">回到检索区 ↑</a></p></main>
<script>
const el = id => document.getElementById(id);
const cards = Array.from(document.querySelectorAll('article'));
function selected(){return cards.filter(r=>!r.hidden).map(r=>r.querySelector('details')).filter(Boolean)}
function group(selector){
 return Array.from(document.querySelectorAll('article:not([hidden]) '+selector))
   .filter(d=>!d.closest('.body-notes')?.hidden);
}
function changeGroup(selector){
 const shown=group(selector);
 const state=shown.some(d=>!d.open);
 for(const d of shown){
   if(state && d.classList.contains('syntax'))d.closest('.body-notes').open=true;
   d.open=state;
   if(!state && d.classList.contains('body-notes'))for(const s of d.querySelectorAll('.syntax'))s.open=false;
 }
 updateLabel();
}
el('expandBody').onclick=()=>changeGroup('.body-notes');
el('expandSyntax').onclick=()=>changeGroup('.syntax');
let pendingFrame=false;
document.addEventListener('toggle',()=>{
 if(!pendingFrame){pendingFrame=true;requestAnimationFrame(()=>{pendingFrame=false;updateLabel()})}
},true);
function updateLabel(){
 for(const [id,sel,title] of [['expandBody','.body-notes',({two:'第二部分',three:'第三部分',four:'第四部分',five:'第五部分与收尾',fourfive:'两节正文',later:'长文后续',endings:'首尾',comparisons:'对照',both:'两节正文',threefour:'两节正文'})[el('unit').value]],['expandSyntax','.syntax','逐句批注']]){
   const matches=group(sel);
   el(id).hidden=!matches.length || ['comparisons','endings'].includes(el('unit').value);
   el(id).textContent=(matches.every(d=>d.open)?'收起':'展开')+title;
 }
 const shown=selected();
 el('toggle').hidden=!shown.length || ['comparisons','endings'].includes(el('unit').value);
 el('toggle').textContent=shown.every(d=>d.open)?'收起当前引言':'展开当前引言';
}
el('toggle').onclick=()=>{
 const shown=selected(), state=shown.some(d=>!d.open);
 for(const d of shown) d.open=state;
 updateLabel();
};
function filter(){
 const person = el('people').value;
 const unit=el('unit').value;
 const slim=unit==='comparisons', short=unit==='endings', later=unit==='later';
 const units=({both:['two','three'],threefour:['three','four'],comparisons:['four'],fourfive:['four','five'],endings:['five'],later:['five']})[unit]||[unit];
 document.documentElement.classList.toggle('compare-only',slim);
 document.documentElement.classList.toggle('ends-only',short);
 document.documentElement.classList.toggle('later-only',later);
 const keys=['family','subject','cat','venue','year'];
 for(const [id,section] of Object.entries({role:'two',task:'three',fourth:'four',compare:'four',proof:'four',route:'five',fifth:'five'})){
   el(id).parentElement.hidden=!units.includes(section);
   if(units.includes(section))keys.push(id);
 }
 const words = el('q').value.trim().toLowerCase().split(/\\s+/);
 let n = 0;
 for (const r of cards){
   for(const note of r.querySelectorAll('.body-notes')){
     note.hidden=!units.includes(note.dataset.unit);
     if(['four','five'].includes(note.dataset.unit)){
       const force=(slim && note.dataset.unit==='four') || ((short || later) && note.dataset.unit==='five');
       if(force && !('wasOpen' in note.dataset))note.dataset.wasOpen=note.open?'1':'0';
       if(force)note.open=true;
       else if('wasOpen' in note.dataset){note.open=note.dataset.wasOpen==='1';delete note.dataset.wasOpen}
     }
   }
   const ok = (!later || r.querySelector('.later')) && keys.every(k=>!el(k).value || el(k).value===r.dataset[k])
       && (person==='focus' ? /明列通讯|Chang He/.test(r.dataset.authors) : r.dataset.authors.includes(person))
       && words.every(w=>!w || r.querySelector(".record").textContent.toLowerCase().includes(w)
           || (!/^r\d\d$/.test(w) && [...r.querySelectorAll(slim?'.comparison':short?'.closing':later?'.later':'.body-notes:not([hidden])')].some(d=>d.textContent.toLowerCase().includes(w))));
   r.hidden = !ok;
   if(ok) n++;
 }
 for(const s of document.querySelectorAll('section')){
    const visible = s.querySelectorAll('article:not([hidden])');
    const jump = document.querySelector('nav a[href="#'+s.id+'"]');
    jump.hidden = s.hidden = visible.length === 0;
    if(visible.length) jump.textContent = visible[0].dataset.venue+' '+visible.length;
 }
 updateLabel();
 el('count').textContent = n ? n+' / '+cards.length+' 篇' : '没有匹配的论文，请调整条件或重置。';
}
el('filter').oninput=filter;
el('filter').onchange=filter;
el('filter').onreset=()=>{for(const d of document.querySelectorAll("details")){d.open=false;delete d.dataset.wasOpen}requestAnimationFrame(filter)};
document.addEventListener('click',evt=>{
 const btn=evt.target.closest('.open-pair,.open-last');
 if(!btn)return;
 const card=btn.closest('article');
 const ending=btn.classList.contains('open-last');
 el('unit').value=ending?'fourfive':'threefour';
 for(const id of (ending?['fourth','compare','proof']:['task'])){
   if(el(id).value && el(id).value!==card.dataset[id])el(id).value='';
 }
 filter();
 for(const d of card.querySelectorAll('.body-notes:not([hidden])'))d.open=true;
 const before=ending?'four':'three';
 const last=[...card.querySelectorAll('[data-unit="'+before+'"] .body-row:not(.legend)')].pop();
 (last||card).scrollIntoView({block:'start'});last?.querySelector('strong a')?.focus({preventScroll:true});updateLabel();
});
el('filter').onsubmit=e=>e.preventDefault();
const params=new URLSearchParams(location.search);
for(const id of ['unit','q','people','compare','proof','fourth','venue','fifth','route','subject','family','year','cat','task','role']){
 const value=params.get(id),target=el(id);
 if(value && (id==='q' || [...target.options].some(o=>o.value===value)))target.value=value;
}
filter();
if(params.get('open')==='pair' && ['threefour','fourfive','five'].includes(el('unit').value)){
 for(const d of group('.body-notes'))d.open=true;
 updateLabel();
}
</script></html>'''


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--check", action="store_true", help="只校验文件")
    args = parser.parse_args()
    records = read_records()
    check(records, args.folder)
    notes = introduction_notes(records)
    body = body_notes(records)
    third = body_notes(records, "three")
    comparisons = comparison_notes(records, third)
    fourth = body_notes(records, "four", comparisons)
    endings = closing_notes(records, fourth)
    fifth = body_notes(records, "five", endings)
    if set(endings) != set(fifth) or not set(fifth) <= set(fourth):
        raise ValueError("第五部分须与收尾索引对齐，并能定位前一节")
    if set(comparisons) != set(fourth):
        raise ValueError("第四部分与实验对照索引须同时更新 " + str(set(comparisons) ^ set(fourth)))
    print("已校验", len(records), "篇原文，", len(notes), "篇引言，", len(body), "篇第二部分，",
          len(third), "篇第三部分，", len(fourth), "篇第四部分或合并补读，", len(comparisons), "组图文对照，",
          len(fifth), "篇第五部分或收尾，", len(endings), "组首尾索引")
    lab = render_lab(records)
    for r in records:
        if r["key"] not in notes:
            print("引言待精读", r["key"])
        if r["key"] not in fifth:
            print("第五部分与收尾待精读", r["key"])
    if not args.check:
        target = args.folder / "课题组论文分类.html"
        target.write_text(render(records, notes), encoding="utf-8")
        (args.folder / LAB_FILE).write_text(lab, encoding="utf-8")
        print(target.resolve())
        print((args.folder / LAB_FILE).resolve())
