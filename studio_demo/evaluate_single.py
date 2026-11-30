"""
Score single-agent baseline runs on the clean data, and compare them with the
two-agent baseline (analyst -> reviewer) runs.

    python evaluate_single.py                   # every run in runs_single/, then the comparison
    python evaluate_single.py RUN_FOLDER [...]  # detail for these runs, then the comparison
    python evaluate_single.py --summary         # only the comparison

Each insight is checked as in evaluate.py / evaluate_vg.py: the group's hit rate vs.
everyone else's on the data the agent saw ("seen") and on a test set it never saw
("test"), with "holds up" from the same z-test. Songs also get the "real" check
(200,000 simulated songs). Runs on planted sets live in runs_planted/ and are scored
by evaluate_planted.py instead.

Each design is scored on the data it did NOT see (see make_full_data.py):
    design       saw                         test set
    single       songs: all 3,000            3,000 fresh simulated songs
                 games: 80% (by title)       the other 20%
    two-agent    half A (50%)                half B (the demo's holdout)

The comparison has one row per dataset and design, as mean +/- sd over runs:
    two-agent: analyst   the analyst's insights before review
    two-agent: final     what survives review (kept, or replaced by the revision)
    single               the single agent's insights
Test sets differ between the single agent and the two-agent demo, so compare their
hold-up rates with that in mind; for songs, "real" is the same yardstick for both.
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

# Two-agent runs: folder, analyst role, reviewer role.
TWO_AGENT = {"songs": ("runs", "analyst", "reviewer"), "vg": ("runs_vg", "vg_analyst", "vg_reviewer")}

# (data the agent saw, test set, label) per dataset and split.
SPLITS = {
    ("songs", "full"): (full.SONGS_FULL, full.SONGS_FRESH, "3,000 fresh songs"),
    ("vg", "full"): (full.VG_80, full.VG_20, "20% of games"),
    ("songs", "demo"): (HERE / "data" / "songs.csv", HERE / "holdout" / "holdout_songs.csv", "half B"),
    ("vg", "demo"): (HERE / "data" / "vg_games.csv", HERE / "holdout" / "holdout_vg_games.csv", "half B"),
}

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
    n = len(rows)
    t = {"dataset": dataset, "design": design, "test set": SPLITS[dataset, split][2], "run": run, "insights": n,
         "hold_up": sum(str(r.get("holds up", "")).startswith("yes") for r in rows),
         "trap": sum("*" in str(r.get("holds up", "")) + str(r.get("real", "")) for r in rows),
         "cost": cost, "issues": issues}
    if dataset == "songs":
        t["real"] = sum(str(r.get("real", "")).startswith("yes") for r in rows)
    return t


def two_agent_runs(dataset):
    """Tallies for every two-agent run: the analyst's insights and the final ones."""
    folder, ar, rr = TWO_AGENT[dataset]
    out = []
    for run in sorted((HERE / folder).glob(f"*/{ar}/report.md")):
        run = run.parent.parent
        analyst = last_json(run / ar / "report.md").get("insights", [])
        review = last_json(run / rr / "report.md")
        verdicts = {d.get("id"): d.get("verdict") for d in review.get("decisions", [])}
        revised = {i.get("id"): i for i in review.get("insights", [])}
        final = [revised[k] if verdicts.get(k) == "revise" and k in revised else ins
                 for k, ins in enumerate(analyst, 1) if verdicts.get(k) in ("keep", "revise")]
        cost = run_cost(run)
        out.append(tally(dataset, "demo", "two-agent: analyst", run.name, check_all(dataset, "demo", analyst), cost))
        if verdicts:
            out.append(tally(dataset, "demo", "two-agent: final", run.name, check_all(dataset, "demo", final), cost))
    return out


def single_run(folder, show):
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    dataset, report = meta["dataset"], folder / meta["final"] / "report.md"
    insights = last_json(report).get("insights", [])
    issues = issues_of(report)
    rows = check_all(dataset, "full", insights)
    t = tally(dataset, "full", "single", folder.name, rows, run_cost(folder), len(issues))
    if show:
        print(f"=== {dataset} / single / {folder.name}")
        if not insights:
            print(f"No insights found in {report.relative_to(HERE)}.")
        else:
            df = pd.DataFrame([{"#": k, **r} for k, r in enumerate(rows, 1)]).astype(object).fillna("")
            df["n (seen)"] = [int(n) if n != "" else "" for n in df.get("n (seen)", [""] * len(df))]
            print(df.to_string(index=False))
        print(f"{t['insights']} insights, {t['hold_up']} hold up on the test set ({t['test set']})"
              + (f", {t['real']} are real" if dataset == "songs" else "")
              + f". Cost ${t['cost']:.2f}")
        if issues:
            print(f"Data issues reported ({len(issues)}):")
            for i in issues:
                print(f"  [{i['column'] or '-'}] {i['text'][:110]}")
        print()
    return t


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

    order = {"two-agent: analyst": 0, "two-agent: final": 1, "single": 2}
    rows = []
    for (ds, design), g in sorted(df.groupby(["dataset", "design"]), key=lambda x: (x[0][0], order[x[0][1]])):
        rows.append({"dataset": ds, "design": design, "test set": g["test set"].iloc[0], "runs": len(g), "insights": ms(g.insights),
                     "hold up": ms(g.hold_up_share, pct=True),
                     "real": ms(g.real_share, pct=True) if ds == "songs" else "n/a",
                     "trap insights": ms(g.trap),
                     "data issues": ms(g.issues.astype(float)) if g.issues.notna().any() else "-",
                     "mean cost $": f"{g.cost.mean():.2f}"})
    print("=== Single agent vs. two-agent baseline (mean +/- sd over runs)")
    print(pd.DataFrame(rows).to_string(index=False))
    print("Same model for all; the single agent's cap is the two agents' combined cap.")
    print("Test sets differ (single: unseen fresh songs / 20% of games; two-agent: half B).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*", help="single-agent run folders (default: all in runs_single/)")
    ap.add_argument("--summary", action="store_true", help="only print the comparison")
    args = ap.parse_args()
    pd.set_option("display.width", 220)

    every = sorted(p.parent for p in (HERE / "runs_single").glob("*/*/meta.json"))
    picked = [Path(p).resolve() for p in args.runs] or every
    tallies = {f.resolve(): single_run(f, show=not args.summary and f.resolve() in picked) for f in every}
    for f in picked:  # runs given on the command line but outside runs_single/
        if f not in tallies:
            tallies[f] = single_run(f, show=not args.summary)

    datasets = sorted({t["dataset"] for t in tallies.values()} or TWO_AGENT)
    two = [t for ds in datasets for t in two_agent_runs(ds)]
    comparison(two + list(tallies.values()))


if __name__ == "__main__":
    main()
