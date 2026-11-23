"""
Check every video game insight on the hidden half of the games.

    python evaluate_vg.py                 # every run in runs_vg/
    python evaluate_vg.py runs_vg/2026... # one run

For each insight the analyst reported, it shows:
  half A    the group's hit rate vs. everyone else's, on the data the agents saw
  half B    the same, on the hidden half they never saw
  holds up  yes if the gap points the same way in half B and is unlikely to be
            chance (one-sided two-proportion z-test, p < 0.05, at least 10 games)
  focus     yes if the group uses Genre or Platform, the variables the team asked about
  reviewer  what the reviewer decided: keep, revise or drop

Unlike evaluate.py (simulated songs), there's no "real" column: with real data, nobody
knows the true effects, so "holds up" is the best check there is.

A `*` after "holds up" means the group uses a sales column (Rank, *_Sales). Those ARE
the outcome, so the insight "explains" hits but can't help decide what to make.
"""

import sys
from pathlib import Path

import pandas as pd

from evaluate import gap, holds_up, in_group, last_json

HERE = Path(__file__).parent
AFTER_THE_FACT = {"Rank", "NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales"}
FOCUS = {"Genre", "Platform"}


def check(insight, a, b):
    group = insight.get("group") or []
    row = {"insight": (insight.get("statement") or "")[:48]}
    masks = [in_group(d, group) for d in (a, b)]
    if not group or any(m is None for m in masks):
        return {**row, "half A": "can't check", "half B": "", "holds up": "", "focus": ""}
    (na, pa, qa), (nb, pb, qb) = [gap(d, m) for d, m in zip((a, b), masks)]
    claimed = (insight.get("hit_rate_in_group") or 0) - (insight.get("hit_rate_elsewhere") or 0)
    sign = 1 if (claimed or pa - qa) >= 0 else -1
    cols = {c[0] for c in group}
    flag = " *" if AFTER_THE_FACT & cols else ""
    return {**row,
            "n (A)": na,
            "half A": f"{pa:.0%} vs {qa:.0%}",
            "half B": f"{pb:.0%} vs {qb:.0%}" if nb else "no games",
            "holds up": ("yes" if holds_up(nb, pb, len(b) - nb, qb, sign) else "no") + flag,
            "focus": "yes" if FOCUS & cols else "no"}


def score_run(folder, a, b):
    analyst = last_json(folder / "vg_analyst" / "report.md").get("insights", [])
    review = last_json(folder / "vg_reviewer" / "report.md")
    verdicts = {d.get("id"): d.get("verdict", "?") for d in review.get("decisions", [])}
    revised = {i.get("id"): i for i in review.get("insights", [])}

    print(f"=== {folder.name}")
    if not analyst:
        print("No insights found in vg_analyst/report.md.\n")
        return
    rows = []
    for k, ins in enumerate(analyst, 1):
        rows.append({"#": k, **check(ins, a, b), "reviewer": verdicts.get(k, "-")})
        if verdicts.get(k) == "revise" and k in revised:
            rows.append({"#": f"{k}r", **check(revised[k], a, b), "reviewer": "(revised)"})
    df = pd.DataFrame(rows).astype(object).fillna("")
    df["n (A)"] = [int(n) if n != "" else "" for n in df.get("n (A)", [""] * len(df))]
    print(df.to_string(index=False))

    def tally(rs):
        n, h = len(rs), sum(r["holds up"].startswith("yes") for r in rs)
        return f"{n} insight{'' if n == 1 else 's'}, {h} hold{'s' if h == 1 else ''} up on half B"
    final = [r for r in rows if str(r["#"]).endswith("r") or verdicts.get(r["#"]) == "keep"]
    print(f"\nAnalyst:      {tally([r for r in rows if not str(r['#']).endswith('r')])}")
    print(f"After review: {tally(final)}" if verdicts else "After review: no reviewer decisions found")
    if any("*" in r["holds up"] for r in rows):
        print("* uses a sales column, which is the outcome itself")
    print()


def main():
    a = pd.read_csv(HERE / "data" / "vg_games.csv")
    b = pd.read_csv(HERE / "holdout" / "holdout_vg_games.csv")
    folders = [Path(p) for p in sys.argv[1:]] or sorted(
        p.parent.parent for p in (HERE / "runs_vg").glob("*/vg_analyst/report.md"))
    if not folders:
        print("No runs yet. Try: python run_vg_demo.py")
        return
    pd.set_option("display.width", 200)
    for f in folders:
        score_run(f, a, b)


if __name__ == "__main__":
    main()
