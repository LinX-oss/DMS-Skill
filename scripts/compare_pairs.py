"""Draw paired measurements and disclose the complete task set. See references/figure-production.md."""
import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from io import StringIO
import math
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
import warnings

FIELDS = ["id", "baseline_status", "proposed_status", "baseline_value", "proposed_value"]
GROUPS = ("Both pass", "Proposed only", "Baseline only", "Neither passes", "Missing status")
DEMO = """id,baseline_status,proposed_status,baseline_value,proposed_value
EX-01,pass,pass,4.3,3.2
EX-02,pass,pass,2.8,2.8
EX-03,pass,pass,2.3,3.7
EX-04,pass,fail,4.5,6.1
EX-05,fail,pass,6.4,3.9
EX-06,timeout,pass,,4.2
EX-07,fail,pass,7.1,4.0
EX-08,fail,fail,6.9,5.4
"""


@dataclass(frozen=True)
class Task:
    key: str
    bs: str
    ps: str
    b: Decimal | None
    p: Decimal | None

    @property
    def group(self):
        if "missing" in (self.bs, self.ps):
            return 4
        return 2 * int(self.ps != "pass") + int(self.bs != "pass")

    def delta(self, scope):
        if self.b is None or self.p is None or (scope == "passed" and self.group != 0):
            return None
        return self.p - self.b


def number(raw, field):
    try:
        x = Decimal(raw)
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"Invalid number in {field}") from exc
    if not x.is_finite() or not math.isfinite(float(x)) or (x != 0 and float(x) == 0):
        raise ValueError(f"Nonfinite number in {field}")
    return x


def value(key, status, raw, secondary):
    if status not in {"pass", "fail", "timeout", "missing"}:
        raise ValueError(f"{key} needs pass, fail, timeout or missing for each method")
    if status == "pass" and not raw and not secondary:
        raise ValueError(f"{key} passed without a value. Use --secondary only for a separately collected metric.")
    if (status == "missing" or (status == "timeout" and not secondary)) and raw:
        raise ValueError(f"{key} has a value for an unavailable measurement")
    return number(raw, key) if raw else None


def tasks(stream, secondary=False):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("Expected columns " + ",".join(FIELDS))
    seen = set()
    rows = []
    for line in reader:
        if len(line) != 5:
            raise ValueError(f"Expected five fields at line {reader.line_num}")
        key, bs, ps, b, p = [x.strip() for x in line]
        if not key or key in seen or key.startswith(("=", "+", "-", "@")) or any(ord(c) < 32 for c in key):
            raise ValueError(f"Use a unique, spreadsheet-safe text ID at line {reader.line_num}")
        seen.add(key)
        rows.append(Task(key, bs, ps, value(key, bs, b, secondary), value(key, ps, p, secondary)))
    if not rows:
        raise ValueError("Empty task list")
    return rows


def check_limit(rows, args):
    if args.limit is None:
        return
    if args.secondary:
        raise ValueError("A secondary measure does not determine the primary pass status")
    for t in rows:
        for status, x in [(t.bs, t.b), (t.ps, t.p)]:
            if x is not None:
                accepted = x <= args.limit if args.direction == "lower" else x >= args.limit
                if accepted != (status == "pass"):
                    raise ValueError(f"{t.key}: status contradicts the declared single-metric acceptance limit")


def outcome(delta, args):
    if delta is None:
        return "excluded"
    if abs(delta) <= args.tolerance:
        return "within"
    return "better" if (delta > 0) == (args.direction == "higher") else "worse"


def fmt(x):
    if x is None:
        return "NA"
    return format(x.normalize(), "f") if x.adjusted() in range(-4, 6) else f"{x.normalize():E}"


def summaries(rows, args):
    counts = Counter(t.group for t in rows)
    pairs = [t for t in rows if t.delta(args.scope) is not None]
    delta = [t.delta(args.scope) for t in pairs]
    wins = Counter(outcome(d, args) for d in delta)
    n, k = len(rows), len(pairs)
    j_known = n - counts[4]
    title = "Teaching example · synthetic data" if args.demo else "Matched comparison"
    note = [
        "# " + title, "", args.condition, "",
        f"B = {args.baseline}. P = {args.proposed}. {args.metric} ({args.unit}), {args.direction} is better.",
        f"Scheduled tasks N = {n}. Both outcomes known J = {j_known}. Both passed H = {counts[0]}. "
        f"Valid measurement pairs K = {k} ({args.scope}).",
        "The status table uses every scheduled task. A timeout is a known non-pass under the stated cutoff.",
        *(['This is a secondary metric. The pass criterion refers to the primary task outcome.'] if args.secondary else []),
        "", "| Joint status | Count |", "|---|---:|",
        *[f"| {label} | {counts[j]} |" for j, label in enumerate(GROUPS)], "",
    ]
    margins = []
    for attr, label in (("bs", "B"), ("ps", "P")):
        status = Counter(getattr(t, attr) for t in rows)
        margins.append(status)
        note.append(f"- {label} — passed {status['pass']}, failed {status['fail']}, "
                    f"timed out {status['timeout']}, missing {status['missing']}.")
    if j_known:
        net = counts[1] - counts[2]
        note += ["", "## Paired outcomes", "",
                 "| Known outcomes | B passes | P passes | Net change | Change (percentage points) |",
                 "|---:|---:|---:|---:|---:|",
                 f"| {j_known} | {counts[0]+counts[2]}/{j_known} | {counts[0]+counts[1]}/{j_known} | "
                 f"{net:+d} | {100 * net / j_known:+.2f} |",
                 "", f"On tasks with known outcomes for both methods, {args.proposed} met the criterion "
                 f"in {counts[0]+counts[1]} of {j_known} cases, compared with {counts[0]+counts[2]} for {args.baseline}. "
                 f"The counts passing only with {args.proposed} and only with {args.baseline} were "
                 f"{counts[1]} and {counts[2]}, respectively."]
    else:
        note += ["", "No jointly known outcomes. A paired pass rate is unavailable."]
    if counts[4]:
        b, p = margins
        observed = p['pass'] - b['pass']
        low, high = observed - b['missing'], observed + p['missing']
        note += ["", f"On all {n} scheduled tasks, the net difference in pass counts (P − B) could range "
                 f"from {low:+d} to {high:+d} if each missing outcome were resolved as a pass or a non-pass. "
                 "These are bounds from missing outcomes, not a confidence interval. "
                 "See pairs.csv for the recorded side of each incomplete pair."]
    rule = ""
    if args.limit is not None:
        sign = "≤" if args.direction == "lower" else "≥"
        rule = f" The dotted lines mark the pass criterion ({args.metric} {sign} {fmt(args.limit)} {args.unit})."
        note += ["", f"Acceptance criterion for a recorded value — {args.metric} {sign} {fmt(args.limit)} {args.unit}."]
    if k:
        note += ["", f"| {args.metric} ({args.unit}) | B median | P median | Median of P − B |",
                 "|---|---:|---:|---:|",
                 f"| {k} pairs | {fmt(median(t.b for t in pairs))} | {fmt(median(t.p for t in pairs))} | {fmt(median(delta))} |",
                 "", f"Relative to B, P performed better on {wins['better']} of {k} matched units and worse on {wins['worse']}. "
                 f"Within the absolute tolerance of {fmt(args.tolerance)} {args.unit}, the count was {wins['within']}.",
                 "This is a descriptive comparison. A tolerance is not a statistical equivalence test.",
                 "Medians use the same K tasks in both columns. Median of P − B is calculated after pairing.",
                 "", "## Caption draft", "",
                 f"Comparison of {args.baseline} and {args.proposed} ({args.condition.rstrip('.')}). "
                 f"(a) {args.metric} ({args.unit}) for paired tasks (K = {k}) with " + ("two recorded values" if args.scope == "measured" else "two passes and two recorded values") +
                 f" among {n} tasks. Each marker represents one task. Repeated coordinates can overlap. "
                 f"The diagonal denotes equality.{rule} "
                 + (f"The shaded band denotes differences of at most {fmt(args.tolerance)} {args.unit} in magnitude. "
                    if args.tolerance else "Squares denote ties. ") +
                 f"(b) Outcomes for the full task list (N = {n}). "
                 f"Both outcomes were known for {j_known} tasks, of which {counts[0]} passed with both methods. "
                 f"Unknown outcomes are shown separately."]
    else:
        note += ["", "No eligible measurement pairs. Only task outcomes can be described.",
                 "", "## Caption draft", "",
                 f"Outcomes for {args.baseline} and {args.proposed} across {n} tasks under the following condition — "
                 f"{args.condition}. No paired {args.metric} values met the inclusion rule ({args.scope})."]
    note += ["", "Check the common protocol, sample independence, exclusions and cost basis against the source records."]
    if args.demo:
        note += ["", "**Teaching example only. These values do not describe any experiment.**"]
    return pairs, counts, wins, "\n".join(note) + "\n"


def render(args, rows, pairs, counts, wins, folder):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.ticker import MaxNLocator
    from matplotlib.font_manager import FontProperties, findfont
    from PIL import Image

    matplotlib.rcParams.update({
        "font.family": args.font, "font.size": 8.4, "axes.labelsize": 8.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": 0.8, "axes.axisbelow": True, "xtick.labelsize": 8,
        "ytick.labelsize": 8, "legend.fontsize": 8, "pdf.fonttype": 42,
        "ps.fonttype": 42, "svg.fonttype": "none", "savefig.bbox": None,
        "text.parse_math": False,
    })
    findfont(FontProperties(family=[args.font]), fallback_to_default=False)
    warnings.filterwarnings("error", message=r"Glyph .* missing from font.*")
    warnings.filterwarnings("error", message=r"[Cc]onstrained[_ ]layout not applied.*")
    blue, grey, rust = "#0F4D92", "#535D68", "#AC4722"
    wide = args.width_mm >= 152
    width = args.width_mm / 25.4
    height = ((3.10 if wide else 5.55) if pairs else 2.72) + 0.19 * args.demo
    fig = plt.figure(figsize=(width, height), layout="constrained")
    objects = []
    fig.get_layout_engine().set(w_pad=0.075, h_pad=0.09, wspace=0.07, hspace=0.05)
    if args.demo:
        objects.append(fig.suptitle("TEACHING EXAMPLE  /  SYNTHETIC DATA", fontsize=8, color=rust, weight="bold"))
    if pairs:
        ax, bars = fig.subplots(1, 2) if wide else fig.subplots(2, 1)
        vs = [float(x) for t in pairs for x in (t.b, t.p)]
        if args.limit is not None:
            vs.append(float(args.limit))
        extra = (max(vs) - min(vs)) * 0.09 or (abs(vs[0]) * 0.1 or 1.0)
        low, high = min(vs) - extra, max(vs) + extra
        if args.tolerance:
            tol = float(args.tolerance)
            ax.fill_between([low, high], [low-tol, high-tol], [low+tol, high+tol], color="#EEF1F4")
        if args.limit is not None:
            mark = float(args.limit)
            ax.axvline(mark, lw=1, color="#687988", ls=":", zorder=1)
            ax.axhline(mark, lw=1, color="#687988", ls=":", zorder=1)
        ax.plot([low, high], [low, high], ls="--", lw=0.9, color=grey)
        for tag, label, marker, color in [
            ("better", "Better", "o", blue), ("within", "In band" if args.tolerance else "Tie", "s", grey), ("worse", "Worse", "x", rust)
        ]:
            data = [t for t in pairs if outcome(t.delta(args.scope), args) == tag]
            ax.plot([float(t.b) for t in data], [float(t.p) for t in data], ls="none",
                    marker=marker, markersize=5.2, color=color, markeredgewidth=1.1,
                    markerfacecolor="white" if tag == "within" else color,
                    label=f"{label} ({wins[tag]})")
        ax.set(xlim=(low, high), ylim=(low, high), aspect="equal",
               xlabel=f"{args.baseline} ({args.unit})", ylabel=f"{args.proposed} ({args.unit})")
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_locator(MaxNLocator(nbins=4, min_n_ticks=2))
        trend = "↓" if args.direction == "lower" else "↑"
        objects.append(ax.set_title(f"(a)  {args.metric} {trend} · K = {len(pairs)}",
                                    loc="left", weight="bold", fontsize=9, pad=22))
        legend = ax.legend(frameon=False, ncols=3, loc="lower center", bbox_to_anchor=(0.5, 1.0),
                           borderaxespad=0, borderpad=0.2, handlelength=0.8, handletextpad=0.3, columnspacing=0.85)
    else:
        bars = fig.subplots()
    labels = ["Both pass", f"{args.proposed} only", f"{args.baseline} only", "Neither passes", "Missing status"]
    n = len(rows)
    objects.append(bars.set_title(("(b)  " if pairs else "") + f"Outcomes · N = {n}",
                                  loc="left", fontsize=9, weight="bold", pad=22 if wide and pairs else 9))
    top = max(counts.values())
    marks = bars.barh(range(5), [counts[i] for i in range(5)], height=0.57,
                      color=["#B7CDDC", blue, "#D3AE9E", "#DCE1E6", "#FFFFFF"],
                      edgecolor=[grey, blue, rust, grey, grey], linewidth=0.75)
    for b, hatch in zip(marks, ["", "", "///", "..", "xx"]):
        if b.get_width():
            b.set_hatch(hatch)
        else:
            b.set_visible(False)
    for j in range(5):
        objects.append(bars.text(counts[j] + 0.035*top, j, str(counts[j]), va="center", size=8))
    bars.set(yticks=list(range(5)), yticklabels=labels, xlabel="Number of tasks", xlim=(0, top*1.27))
    bars.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=4))
    bars.invert_yaxis()
    bars.tick_params(axis="y", length=0)
    bars.spines["left"].set_visible(False)
    bars.grid(axis="x", color="#DEE5EA", linewidth=0.5)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    for ax in fig.axes:
        objects.extend([ax.xaxis.label, ax.yaxis.label, ax.xaxis.get_offset_text(), ax.yaxis.get_offset_text()])
        for axis in (ax.xaxis, ax.yaxis):
            lo, hi = sorted(axis.get_view_interval())
            visible = [t.label1 for t in axis.get_major_ticks() if lo <= t.get_loc() <= hi
                       and t.label1.get_visible() and t.label1.get_text()]
            objects.extend(visible)
            inside = [a.get_window_extent(renderer) for a in visible]
            if any(x.overlaps(y) for x, y in zip(inside, inside[1:])):
                raise ValueError("Tick labels overlap. Rescale the metric or use a wider canvas.")
    if pairs:
        objects.append(legend)
    boxes = []
    for obj in objects:
        box = obj.get_window_extent(renderer)
        if not box.width or not box.height:
            continue
        if any(box.overlaps(other) for other in boxes):
            raise ValueError("Overlapping labels. Shorten names, rescale the metric or adjust --width-mm.")
        boxes.append(box)
        if not (fig.bbox.contains(*box.min) and fig.bbox.contains(*box.max)):
            raise ValueError("Label outside the figure. Shorten names or increase --width-mm.")
    for ext in ["pdf", "svg", "png"]:
        fig.savefig(folder / f"comparison.{ext}", dpi=600, facecolor="white")
    plt.close(fig)
    with Image.open(folder / "comparison.png") as preview:
        preview.convert("L").save(folder / "comparison-gray.png", dpi=(600, 600))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--input", type=Path)
    src.add_argument("--demo", action="store_true")
    parser.add_argument("--out", type=Path, required=True, help="New output directory")
    parser.add_argument("--metric")
    parser.add_argument("--unit")
    parser.add_argument("--direction", choices=["lower", "higher"])
    parser.add_argument("--scope", choices=["measured", "passed"])
    parser.add_argument("--condition")
    parser.add_argument("--secondary", action="store_true",
                        help="A separate metric such as overshoot. Allow missing values on passes and measured values on timeouts.")
    parser.add_argument("--baseline", default="Baseline")
    parser.add_argument("--proposed", default="Proposed")
    parser.add_argument("--font", default="DejaVu Sans")
    parser.add_argument("--width-mm", type=float, default=88.9)
    parser.add_argument("--tolerance", default="0")
    parser.add_argument("--limit", help="Inclusive pass threshold when the recorded metric alone defines acceptance")
    args = parser.parse_args()
    try:
        args.tolerance = number(args.tolerance, "tolerance")
        if args.limit is not None:
            args.limit = number(args.limit, "limit")
        if args.tolerance < 0 or not math.isfinite(args.width_mm) or args.width_mm <= 0:
            raise ValueError("Tolerance must be nonnegative and width must be positive")
        if args.out.exists():
            raise ValueError("Choose a new output directory")
        if args.demo:
            if args.secondary or args.limit is not None:
                raise ValueError("--demo models a primary metric with a fixed limit of 5 mV")
            args.limit = Decimal(5)
            args.metric, args.unit, args.direction = "MAE", "mV", "lower"
            args.condition = "Synthetic tasks with a 5 mV acceptance limit"
            args.scope = args.scope or "measured"
            rows = tasks(StringIO(DEMO))
        else:
            if not all([args.metric, args.unit, args.direction, args.scope, args.condition]):
                raise ValueError("Supply --metric, --unit, --direction, --scope and --condition")
            with args.input.open(encoding="utf-8-sig", newline="") as f:
                rows = tasks(f, args.secondary)
        for attr in ("metric", "unit", "baseline", "proposed", "condition", "font"):
            s = getattr(args, attr).strip()
            if not s or any(ord(c) < 32 for c in s) or "|" in s:
                raise ValueError(f"Use nonempty, single-line text without vertical bars for --{attr}")
            setattr(args, attr, s)
        if args.baseline == args.proposed:
            raise ValueError("Choose two distinct method labels")
        check_limit(rows, args)
        pairs, counts, wins, note = summaries(rows, args)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=args.out.parent) as temp:
            folder = Path(temp)
            render(args, rows, pairs, counts, wins, folder)
            with (folder / "pairs.csv").open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([*FIELDS, "outcome", "proposed_minus_baseline", "interpretation"])
                for t in rows:
                    diff = t.delta(args.scope)
                    writer.writerow([t.key, t.bs, t.ps, t.b, t.p, GROUPS[t.group], diff, outcome(diff, args)])
            (folder / "report.md").write_text(note, encoding="utf-8")
            args.out.mkdir(exist_ok=False)
            for path in folder.iterdir():
                path.rename(args.out / path.name)
        print(f"N={len(rows)}, J={len(rows)-counts[4]}, H={counts[0]}, K={len(pairs)}. Saved {args.out}")
    except (ValueError, OSError, csv.Error, ImportError, UserWarning) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
