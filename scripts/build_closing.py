"""用原件指定页区和写作笔记生成离线对读页，全部内容保留在文献目录。"""
from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
import re
from urllib.parse import quote

import fitz
import build_catalog as catalog

ROOT = catalog.ROOT
REFS = ROOT / "references"


def ensure(ok, error):
    if not ok:
        raise ValueError(error)


def blocks(name):
    data = (REFS / (name + ".md")).read_text(encoding="utf-8-sig")
    for block in re.split(r"^## (?=R\d+　)", data, flags=re.M)[1:]:
        key, rest = block.split("　", 1)
        yield key, rest


def local_excerpt(doc, entry):
    p, *bounds = entry
    page = doc[p - 1]
    clip = fitz.Rect(bounds)
    ensure(clip in page.rect and not clip.is_empty, (p, bounds))
    # 按 PDF 本来的排版显示图、图注和脚注。保留原文的跨栏读序。
    scale = max(2.6, min(4.6, 1380 / clip.width))
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), clip=clip, alpha=False, annots=False)
    ensure(pix.color_topusage()[0] < 0.999, ("空白页区", p, bounds))
    image = base64.b64encode(pix.tobytes("png")).decode("ascii")
    return {"p": p, "image": "data:image/png;base64," + image, "width": pix.width, "height": pix.height}


def last_sentences():
    result = {}
    for source in ("he", "kou"):
        for key, part in blocks("sentence-five-" + source):
            lines = re.split(r"^### ", part, flags=re.M)[1:]
            last = [s for s in lines if s.startswith("终")] or lines
            notes = []
            for block in last:
                section = block.split(" · p")[0]
                for line in block.splitlines():
                    if not line.startswith("| S"):
                        continue
                    num, cue, english, why = line[2:-2].split(" | ")
                    number, where = num.split(" · ")
                    notes.append(dict(block=section, number=number, where=where, cue=cue,
                                      english=english, comment=why))
            ensure(key not in result and notes, "缺少结尾句或重复 " + key)
            result[key] = notes
    return result


def render(folder, records):
    clips = json.loads((ROOT / "assets/section-five-clips.json").read_text(encoding="utf-8-sig"))
    index = {rec["key"]: rec for rec in records}
    focus = {r["key"] for r in records if "明列通讯" in r["authors"] or "Chang He" in r["authors"]}
    last = last_sentences()
    ensure(set(last) == set(clips) and set(clips) <= focus, "须同步维护重点署名、逐句记录和原图位置")
    lessons = []
    for count, (key, chapter) in enumerate(blocks("section-five-focus")):
        this = index[key]
        filename = this["name"]
        ensure(filename + ">)" in chapter and key in clips, "图文来源错误 " + key)
        question = chapter.splitlines()[0].split("　")[-1]
        parts = dict(re.findall(r'^\*\*([^*\n]+)\*\*　(.+)$', chapter, flags=re.M))
        required = {"接上段", "可支持", "越界例", "判断", "自拟英文", "迁移"}
        ensure(set(parts) == required, "练习文字缺项 " + key)
        cues = re.findall(r"^- p(\d+)　([^。\n]+)。(.+)$", chapter, flags=re.M)
        positions = clips[key]
        ensure(len(cues) == len(positions["panels"]), "图数不符 " + key)
        images = []
        with fitz.open(folder / filename) as doc:
            for (p, label, hint), (title, page_num, *rect) in zip(cues, positions["panels"]):
                ensure(title == label and int(p) == page_num, ("图号或页码不符", key, p, label))
                images.append(dict(label=label, hint=hint, **local_excerpt(doc, [page_num, *rect])))
            ending = [local_excerpt(doc, box) for box in positions["ending"]]
        ensure({s["where"][1:-1] for s in last[key]} <= {str(b["p"]) for b in ending},
               "末段与原页不符 " + key)
        choices = [parts["可支持"], parts["越界例"]]
        correct = (sum(map(ord, key)) + count // 3) % 2
        if correct:
            choices.reverse()
        lessons.append(dict(key=key, item=this["item"], title=this["title"], venue=this["venue"],
                            year=this["year"], first=this["first"], authors=this["authors"],
                            link=quote(filename), question=question, before=parts["接上段"],
                            panels=images, ending=ending, notes=last[key],
                            options=choices, answer=correct, why=parts["判断"],
                            example=parts["自拟英文"], move=parts["迁移"]))
    ensure(len(lessons) == len(clips) and {r["key"] for r in lessons} == set(clips), "重点样本与练习不一致")
    template = (ROOT / "assets/section-five-reader.html").read_text(encoding="utf-8-sig")
    payload = json.dumps(lessons, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    ensure(template.count("@LESSONS@") == 1, "离线页数据位置有误")
    return template.replace("@LESSONS@", payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    records = catalog.read_records()
    catalog.check(records, args.folder)
    target = args.folder / catalog.CLOSING_FILE
    html = render(args.folder, records)
    if args.check:
        ensure(target.read_text(encoding="utf-8-sig") == html, "对读页需要重建")
    else:
        target.write_text(html, encoding="utf-8")
    print("原图与原段", html.count("data:image/png;base64,"), "处，文件", target.resolve())


if __name__ == "__main__":
    main()
