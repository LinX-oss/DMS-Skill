"""Check internal routes without any PDFs. External source checks and rebinding are opt-in."""
from argparse import ArgumentParser
from collections import defaultdict
from html import escape, unescape
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import unquote

from build_catalog import ROOT, read_records, check

ASSETS = ROOT / "assets"
NAV = ASSETS / "library.html"
FIG = "课题组论文逐图对读.html"
END = "论文结论专项对读.html"
PAGES = {FIG, END, "课题组论文分类.html", "第四部分对比图练习.html", "第五部分与结论对读.html"}
META = re.compile(r'<meta name="dms-library" content="([^"]*)">')
DOC_LINK = re.compile(r'\]\((<[^>\n]+>|[^)\n]+)\)')
LOCAL = re.compile(r'(?i)(?:file:/{2,}|(?<![a-z0-9])[a-z]:[/\\](?!/)|/(?:Users|home)/[^/\s]+/)')


def read(path):
    return path.read_text(encoding="utf-8-sig")


def ensure(ok, msg):
    if not ok:
        raise ValueError(msg)


def current_library():
    values = META.findall(read(NAV))
    ensure(len(values) == 1 and values[0], "Missing library setting")
    return Path(unescape(values[0]))


def load_index():
    records = read_records()
    pdfs = {p["name"]: int(p["size"].split()[0]) for p in records}
    fig = json.loads(read(ASSETS / "figure-atlas.json"))["papers"]
    ends = json.loads(read(ASSETS / "conclusion-data.json"))["examples"]
    keys = {r["key"] for r in records}
    ensure({p["key"] for p in fig} == {p["key"] for p in ends} == keys, "Corpus ID mismatch")
    frames = {p["key"]: set(p["frames"]) for p in fig}
    sentences = {p["key"]: len(p["sentences"]) for p in ends}
    focus = set(re.findall(r"^## (R\d+)　", read(ROOT / "references/conclusion-focus.md"), re.M))
    return pdfs, frames, sentences, focus


def route(fragment, index):
    pdfs, frames, sentences, focus = index
    action, sep, name = fragment.partition("/")
    ensure(sep and (name in PAGES or name in pdfs), "Unknown source " + fragment)
    if action == "open":
        return name, ""
    if name in pdfs:
        page = re.fullmatch(r"page=([1-9]\d*)", action)
        ensure(page and int(page[1]) <= pdfs[name], "Invalid PDF page " + fragment)
    elif name == FIG:
        parts = action.split("~")
        ensure(len(parts) in (1, 2), fragment)
        for part in parts:
            key, _, loc = part.partition("-")
            ensure(key in frames and (loc in frames[key] or (len(parts) == 1 and loc in ("", "pages"))), fragment)
    elif name == END:
        parts = action.split("~")
        ensure(len(parts) in (1, 2), fragment)
        for part in parts:
            key, _, loc = part.partition("-")
            ensure(key in sentences and (not loc or (len(parts) == 1 and (
                loc in {"open", "solo"} or (loc == "write" and key in focus)
                or (loc.isdigit() and 0 < int(loc) <= sentences[key])))), fragment)
    else:
        raise ValueError("Unexpected fragment " + fragment)
    return name, action


def internal(index):
    docs = {p.resolve(): read(p) for p in ROOT.rglob("*.md")}
    anchors = {}
    graph = defaultdict(set)
    nlinks = 0
    nsources = 0
    templates = {ASSETS / s for s in ["figure-reader.html", "conclusion-reader.html",
                                       "section-four-lab.html", "section-five-reader.html"]}
    for p, text in docs.items():
        if LOCAL.search(re.sub(r"https?://[^\s)<>]+", "", text)):
            raise ValueError("Host-specific path in " + p.name)
        prose = re.sub(r"`{3}[\s\S]*?`{3}|`[^`\n]*`", lambda m: re.sub(r"[^\n]", " ", m[0]), text)
        for m in DOC_LINK.finditer(prose):
            dest = m[1].strip("<>")
            if dest.startswith(("https://", "http://", "mailto:")):
                continue
            nlinks += 1
            local, _, arg = unquote(dest).partition("#")
            target = (p.parent / local).resolve() if local else p
            where = f"{p.name} line {text.count(chr(10), 0, m.start()) + 1}: {dest}"
            ensure(target.is_relative_to(ROOT) and target.is_file(), "Broken link " + where)
            ensure(target not in templates, "Raw template linked as a finished reader " + where)
            graph[p].add(target)
            if target == NAV:
                if arg:
                    route(arg, index)
                    nsources += 1
            elif arg:
                if target not in anchors:
                    anchors[target] = set(re.findall(r'\bid=["\x27]([^"\x27]+)["\x27]', read(target)))
                ensure(arg in anchors[target], "Unknown anchor " + where)
    visited = set()
    todo = [ROOT / "SKILL.md"]
    while todo:
        here = todo.pop()
        if here not in visited:
            visited.add(here)
            todo.extend(graph[here] - visited)
    ensure(not (docs.keys() - visited), "Unreachable docs " + str([p.name for p in docs.keys()-visited]))
    for p in (ROOT / "scripts").glob("*.py"):
        compile(read(p), str(p), "exec")
    print(f"OK · {len(docs)} Markdown files, {nlinks} local links, {nsources} source links. No remote checks.")


def verify_library(folder):
    ensure(folder.is_dir(), "Library directory not found")
    check(read_records(), folder)
    for name in sorted(PAGES):
        page = folder / name
        ensure(page.is_file(), f"Missing built reader {name}")
        with page.open(encoding="utf-8-sig") as stream:
            head = stream.read(1200).lower()
        ensure("<html" in head, f"Not a reader {name}")
    ensure((folder / "逐图对读资源").is_dir(), "Missing figure media directory")
    print(f"OK · Original PDF hashes, {len(PAGES)} built pages present, media directory present.")


def bind(folder):
    path = folder.as_posix()
    ensure(not path.startswith("//") and not any(x in path for x in '#?<>"|*\r\n'), "Use a local library path")
    verify_library(folder)
    html = read(NAV)
    updated, n = META.subn(lambda m: f'<meta name="dms-library" content="{escape(path, quote=True)}">', html)
    ensure(n == 1, "Unexpected local library setting")
    if updated != html:
        with tempfile.NamedTemporaryFile(dir=ASSETS, suffix=".tmp", delete=False) as tmp:
            tmp.write(updated.encode("utf-8"))
        try:
            os.replace(tmp.name, NAV)
        finally:
            Path(tmp.name).unlink(missing_ok=True)
    print("Library", current_library())


def main():
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--sources", action="store_true", help="Read and check the configured source directory")
    group.add_argument("--library", type=Path, help="Check another directory without changing the setting")
    group.add_argument("--bind", type=Path, help="Verify, then update only the library.html setting")
    group.add_argument("--locate", help="Print a path, e.g. R12, R12:3, fig:R12-F5, end:R35-write or catalog")
    args = parser.parse_args()
    index = load_index()
    if args.locate:
        q = args.locate.strip()
        records = {p["key"]: p["name"] for p in read_records()}
        if q in ("catalog", "fourth", "fifth"):
            name = {"catalog": "课题组论文分类.html", "fourth": "第四部分对比图练习.html",
                    "fifth": "第五部分与结论对读.html"}[q]
            frag = "open/" + name
        else:
            k, sep, a = q.partition(":")
            if k in ("fig", "end"):
                frag = (a or "open") + "/" + (FIG if k == "fig" else END)
            elif k in records:
                frag = ("page=" + a if sep else "open") + "/" + records[k]
            else:
                parser.error("Unknown identifier")
        name, anchor = route(frag, index)
        print((current_library() / name).as_posix() + ("#" + anchor if anchor else ""))
        return
    internal(index)
    if args.bind:
        bind(args.bind.resolve())
    elif args.sources or args.library:
        verify_library(args.library.resolve() if args.library else current_library())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc))
