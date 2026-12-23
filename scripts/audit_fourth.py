"""核对第四部分的句首页栏、第三节衔接和两张误差表。仅供这组本机范文复核。"""
from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import re
import statistics
import unicodedata

import fitz

import build_catalog as catalog


def require(value, detail):
    if not value:
        raise ValueError(detail)


def compact(text):
    return re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKC", text).lower())


@lru_cache(maxsize=6)
def page_text(path, number):
    # 句首跨行时忽略断词和上下标间距，保留每个字母所在栏及纵坐标。
    with fitz.open(path) as pdf:
        page = pdf[number - 1]
        chunks, coords = [], []
        for word in page.get_text("words"):
            token = compact(word[4])
            chunks.append(token)
            right = int(word[0] > page.rect.width / 2 - 2)
            coords.extend([(number, right, round(word[1], 1), round(word[0], 1))] * len(token))
    return "".join(chunks), coords


def check_sentences(folder, by_id):
    totals, positions = Counter(), Counter()
    source = catalog.ROOT / "references"
    seen = set()
    for group in ("he", "kou"):
        path = source / ("sentence-four-" + group + ".md")
        text = path.read_text(encoding="utf-8-sig")
        for part in re.split(r"^## (?=R\d+　)", text, flags=re.M)[1:]:
            key = part.split("　")[0]
            require(key not in seen, "重复编号 " + key)
            seen.add(key)
            article = folder / by_id[key]["name"]
            last = None
            for block in re.split(r"^### ", part, flags=re.M)[1:]:
                first, *lines = block.splitlines()
                pages = list(map(int, re.findall(r"(?:p|→)(\d+)", first)))
                require(pages, "缺少段落页 " + key + first)
                refs = []
                pattern = r"^\| S(\d+) · p(\d+)(左|右|通栏) \| ([^|]+) \|"
                for line in lines:
                    if not line.startswith("| S"):
                        continue
                    m = re.match(pattern, line)
                    require(m, "句子格式错误 " + key + line)
                    sn, page, side, head = m.groups()
                    page = int(page)
                    detail = f"{key} {first} S{sn} {head}"
                    require(pages[0] <= page <= pages[-1], "句首超出段落 " + detail)
                    content, coords = page_text(article, page)
                    excerpt = compact(head)
                    require(excerpt and content.count(excerpt) == 1, "句首不唯一或未找到 " + detail)
                    pos = coords[content.index(excerpt)]
                    require(side == "通栏" or pos[1] == int(side == "右"), "栏位有误 " + detail)
                    require(last is None or pos[:3] >= last[:3], "请查阅读顺序 " + detail)
                    last = pos
                    totals[group] += 1
                    refs.append(int(sn))
                require(refs and refs == list(range(1, len(refs) + 1)), "句序有误 " + key + first)
                positions[group] += 1
    for group in ("he", "kou"):
        print(group, positions[group], "段", totals[group], "句")
    print("重点样本", len(seen), "篇，句首定位通过", sum(totals.values()), "句")


def verify_scan(doc, page_number, scan, symbol):
    # 原件的表格依照从左到右的列顺序排版，每列均为线性基线在先。
    words = doc[page_number - 1].get_text("words", sort=False)
    rows = {}
    for x, y, _, _, word, *_ in words:
        rows.setdefault(round(y, 1), []).append((x, word))
    rows = [[w for _, w in sorted(row)] for _, row in sorted(rows.items())]
    n = len(scan["x"])
    heads = [row for row in rows if row == ["[8]", "Ours"] * n]
    axis = [row[1:] for row in rows if row and row[0] == "Benchmark" and len(row) == n + 1]
    require([symbol] in rows and len(heads) == 1 and any(list(map(float, r)) == scan["x"] for r in axis), "检查参数横轴 " + symbol)
    body = [r for r in rows if len(r) == 2 * n + 1 and all(re.fullmatch(r"\d+\.\d+%", x) for x in r[1:])]
    require([r[0] for r in body] == [str(i) for i in range(1, 20)] + ["Average"], "检查原表行列 " + symbol)
    values = [[float(x[:-1]) for x in row[1:]] for row in body]
    printed = values.pop()
    for col, actual in enumerate(printed):
        mean = statistics.fmean(row[col] for row in values)
        # 明细与汇总均仅显示到 0.001 个百分点。二次舍入允许合计一格误差。
        require(abs(actual - mean) <= 0.0010001, "均值超过表列精度 " + symbol + str(col))
    require(scan["baseline"] == printed[::2] and scan["method"] == printed[1::2], "练习均值有误 " + symbol)
    wins, ties = [], []
    for j in range(0, n * 2, 2):
        wins.append(sum(row[j + 1] < row[j] for row in values))
        ties.append(sum(row[j + 1] == row[j] for row in values))
    require(scan["win"] == wins and scan["tie"] == ties, "逐项比较有误 " + symbol)
    print("R25", symbol, "每个条件的网络误差更小项数", wins, "总数均为 19")
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    records = catalog.read_records()
    by_id = {r["key"]: r for r in records}
    catalog.check(records, folder)
    check_sentences(folder, by_id)
    source = catalog.ROOT / "assets" / "section-four-data.json"
    examples = json.loads(source.read_text(encoding="utf-8-sig"))
    with fitz.open(folder / by_id["R25"]["name"]) as doc:
        values = verify_scan(doc, 3, examples["R25"]["alpha"], "α")
        verify_scan(doc, 4, examples["R25"]["beta"], "β")
        require(values[4][6:8] == [1.407, 2.381], "检查 α=1.85 的第 5 项")
        require(values[5][-1] > values[5][-2], "检查 α=2 的第 6 项")
    for file, expected in (("课题组论文分类.html", catalog.render(records)),
                           (catalog.LAB_FILE, catalog.render_lab(records))):
        require((folder / file).read_text(encoding="utf-8-sig") == expected, "目录待重建 " + file)
    print("本地目录和练习与来源一致。其余图示标值与物理判断须回原件核读。")


if __name__ == "__main__":
    main()
