"""
Score the single-agent baseline and the split system (2 analysts + reviewer) on the
clean data, and compare them with each other and with the demo's two-agent runs.

    python evaluate_single.py                   # every run in runs_single/ and runs_split/, then the comparison
    python evaluate_single.py RUN_FOLDER [...]  # detail for these runs, then the comparison
    python evaluate_single.py --summary         # only the comparison

Each insight is checked as in evaluate.py / evaluate_vg.py: the group's hit rate vs.
everyone else's on the data the design saw ("seen") and on a test set it never saw
("test"), with "holds up" from the same z-test. Songs also get the "real" check
(200,000 simulated songs). Runs on planted sets live in runs_planted/ and are scored
by evaluate_planted.py instead.

Each design is scored on the data it did NOT see (see make_full_data.py):
    design       saw                                  test set
    single       songs: all 3,000                     3,000 fresh simulated songs
    split        (the same rows, divided: analysts     (the same test sets)
                 one half, reviewer the other)
                 games: 80% (by title)                the other 20%
    two-agent    half A (50%)                         half B (the demo's holdout)

The comparison has one row per dataset and design, as mean +/- sd over runs:
    two-agent: analyst / final   the demo: analyst's insights, then what survives review
    single                       the single agent's insights
    split: analysts / final      both analysts' insights together, then what survives review
"Final" = insights the reviewer kept, or its revision of them.
"""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

import evaluate
import evaluate_vg
import make_full_data as full
from evaluate import last_json
from evaluate_planted import issues_of, run_cost
from make_data import simulate

HERE = Path(__file__).parent

# Two-agent demo runs: folder, analyst role, reviewer role.
TWO_AGENT = {"songs": ("runs", "analyst", "reviewer"), "vg": ("runs_vg", "vg_analyst", "vg_reviewer")}

# (data the design saw, test set, label) per dataset and split.
SPLITS = {
    ("songs", "full"): (full.SONGS_FULL, full.SONGS_FRESH, "3,000 fresh songs"),
    ("vg", "full"): (full.VG_80, full.VG_20, "20% of games"),
    ("songs", "demo"): (HERE / "data" / "songs.csv", HERE / "holdout" / "holdout_songs.csv", "half B"),
    ("vg", "demo"): (HERE / "data" / "vg_games.csv", HERE / "holdout" / "holdout_vg_games.csv", "half B"),
}
ORDER = ["two-agent: analyst", "two-agent: final", "single", "split: analysts", "split: final"]

_data, _pop = {}, []


def data(dataset, split):
    """(seen, test, simulated population or None), cached."""
    if (dataset, split) not in _data:
        seen, test, _ = SPLITS[dataset, split]
        if split == "full" and not (seen.exists() and test.exists()):
            full.main()
        if dataset == "songs" and not _pop:
            _pop.append(simulate(200_000, np.random.default_rng(1)))
        _data[dataset, split] = (pd.read_csv(seen), pd.read_csv(test), _pop[0] if dataset == "songs" else None)
    return _data[dataset, split]


def check_all(dataset, split, insights):
    a, b, pop = data(dataset, split)
    if dataset == "songs":
        rows = [evaluate.check(i, a, b, pop) for i in insights]
    else:
        rows = [evaluate_vg.check(i, a, b) for i in insights]
    return [{("seen" if k == "half A" else "test" if k == "half B" else "n (seen)" if k == "n (A)" else k): v
             for k, v in r.items()} for r in rows]


def tally(dataset, split, design, run, rows, cost, issues=None):
    t = {"dataset": dataset, "design": design, "test set": SPLITS[dataset, split][2], "run": run,
         "insights": len(rows),
         "hold_up": sum(str(r.get("holds up", "")).startswith("yes") for r in rows),
         "trap": sum("*" in str(r.get("holds up", "")) + str(r.get("real", "")) for r in rows),
         "cost": cost, "issues": issues}
    if dataset == "songs":
        t["real"] = sum(str(r.get("real", "")).startswith("yes") for r in rows)
    return t


def reviewed(analyst, review):
    """The insights that survive review: kept as written, or replaced by the revision."""
    verdicts = {d.get("id"): d.get("verdict") for d in review.get("decisions", [])}
    revised = {i.get("id"): i for i in review.get("insights", [])}
    final = [revised[k] if verdicts.get(k) == "revise" and k in revised else ins
             for k, ins in enumerate(analyst, 1) if verdicts.get(k) in ("keep", "revise")]
    return final, verdicts


def show_run(title, rows, t, dataset, issues=(), extra=""):
    print(f"=== {title}")
    if rows:
        df = pd.DataFrame([{"#": r.pop("_id", k), **r} for k, r in enumerate(rows, 1)]).astype(object).fillna("")
        df["n (seen)"] = [int(n) if n != "" else "" for n in df.get("n (seen)", [""] * len(df))]
        print(df.to_string(index=False))
    else:
        print("No insights found.")
    print(extra + f"{t['insights']} insights, {t['hold_up']} hold up on the test set ({t['test set']})"
          + (f", {t['real']} are real" if dataset == "songs" else "") + f". Cost ${t['cost']:.2f}")
    if issues:
        print(f"Data issues reported ({len(issues)}):")
        for i in issues:
            print(f"  [{i['column'] or '-'}] {i['text'][:110]}")
    print()


def two_agent_runs(dataset):
    """Tallies for every demo two-agent run: the analyst's insights and the final ones."""
    folder, ar, rr = TWO_AGENT[dataset]
    out = []
    for run in sorted((HERE / folder).glob(f"*/{ar}/report.md")):
        run = run.parent.parent
        analyst = last_json(run / ar / "report.md").get("insights", [])
        final, verdicts = reviewed(analyst, last_json(run / rr / "report.md"))
        cost = run_cost(run)
        out.append(tally(dataset, "demo", "two-agent: analyst", run.name, check_all(dataset, "demo", analyst), cost))
        if verdicts:
            out.append(tally(dataset, "demo", "two-agent: final", run.name, check_all(dataset, "demo", final), cost))
    return out


def single_run(folder, meta, show):
    dataset, report = meta["dataset"], folder / meta["final"] / "report.md"
    insights, issues = last_json(report).get("insights", []), issues_of(report)
    rows = check_all(dataset, "full", insights)
    t = tally(dataset, "full", "single", folder.name, rows, run_cost(folder), len(issues))
    if show:
        show_run(f"{dataset} / single / {folder.name}", rows, t, dataset, issues)
    return [t]


def split_run(folder, meta, show):
    """Both analysts' insights (numbered 1.. across both, as the reviewer sees them), then the final ones."""
    dataset = meta["dataset"]
    analyst, issues, source = [], [], []
    for k, role in enumerate(meta["analysts"], 1):
        ins = last_json(folder / role / "report.md").get("insights", [])
        analyst += ins
        source += [f"A{k}"] * len(ins)
        issues += issues_of(folder / role / "report.md")
    final, verdicts = reviewed(analyst, last_json(folder / meta["final"] / "report.md"))
    cost = run_cost(folder)
    rows_a = check_all(dataset, "full", analyst)
    t_a = tally(dataset, "full", "split: analysts", folder.name, rows_a, cost, len(issues))
    t_f = tally(dataset, "full", "split: final", folder.name, check_all(dataset, "full", final), cost, len(issues))
    if show:
        for k, r in enumerate(rows_a, 1):
            r["_id"] = k
            r["from"] = source[k - 1]
            r["reviewer"] = verdicts.get(k, "-")
        show_run(f"{dataset} / split / {folder.name}", rows_a, t_a, dataset, issues, extra="Analysts: ")
        print(f"After review: {t_f['insights']} insights, {t_f['hold_up']} hold up"
              + (f", {t_f['real']} are real" if dataset == "songs" else "") + "\n")
    return [t_a, t_f]


def score(folder, show):
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    return (split_run if meta["design"] == "split" else single_run)(folder, meta, show)


def comparison(tallies):
    df = pd.DataFrame(tallies)
    df["hold_up_share"] = df["hold_up"] / df["insights"].where(df["insights"] > 0)
    if "real" in df:
        df["real_share"] = df["real"] / df["insights"].where(df["insights"] > 0)

    def ms(s, pct=False):
        s = s.dropna()
        if s.empty:
            return "-"
        f = (lambda x: f"{x:.0%}") if pct else (lambda x: f"{x:.1f}")
        return f(s.mean()) if len(s) < 2 else f"{f(s.mean())} +/- {f(s.std())}"

    rows = []
    for (ds, design), g in sorted(df.groupby(["dataset", "design"]), key=lambda x: (x[0][0], ORDER.index(x[0][1]))):
        rows.append({"dataset": ds, "design": design, "test set": g["test set"].iloc[0], "runs": len(g),
                     "insights": ms(g.insights), "hold up": ms(g.hold_up_share, pct=True),
                     "real": ms(g.real_share, pct=True) if ds == "songs" else "n/a",
                     "trap insights": ms(g.trap),
                     "data issues": ms(g.issues.astype(float)) if g.issues.notna().any() else "-",
                     "mean cost $": f"{g.cost.mean():.2f}"})
    print("=== Comparison (mean +/- sd over runs)")
    print(pd.DataFrame(rows).to_string(index=False))
    print("Same model for all. single and split share data, test sets and total budget cap;"
          "\nthe two-agent demo saw half the data and is tested on its own half B.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*", help="run folders (default: all in runs_single/ and runs_split/)")
    ap.add_argument("--summary", action="store_true", help="only print the comparison")
    args = ap.parse_args()
    pd.set_option("display.width", 220)

    every = sorted(p.parent.resolve() for d in ("runs_single", "runs_split")
                   for p in (HERE / d).glob("*/*/meta.json"))
    picked = [Path(p).resolve() for p in args.runs] or every
    folders = every + [f for f in picked if f not in every]
    tallies = [t for f in folders for t in score(f, show=not args.summary and f in picked)]

    datasets = sorted({t["dataset"] for t in tallies} or TWO_AGENT)
    two = [t for ds in datasets for t in two_agent_runs(ds)]
    comparison(two + tallies)


if __name__ == "__main__":
    main()
