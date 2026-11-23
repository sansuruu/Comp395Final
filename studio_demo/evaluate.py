"""
Check every insight on the hidden half of the songs.

    python evaluate.py              # every run in runs/
    python evaluate.py runs/2026... # one run

For each insight the analyst reported, it shows:
  half A    the group's hit rate vs. everyone else's, on the data the agents saw
  half B    the same, on the hidden half they never saw
  holds up  yes if the gap points the same way in half B and is unlikely to be
            chance (one-sided two-proportion z-test, p < 0.05, at least 10 songs)
  real      yes if the gap is true in the simulation itself, measured on 200,000
            fresh songs (at least 2 percentage points, same direction)
  reviewer  what the reviewer decided: keep, revise or drop

With your own real data, you only get "holds up". "real" is a bonus of simulating.
"""

import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from make_data import simulate

HERE = Path(__file__).parent
AFTER_THE_FACT = {"playlist_adds"}  # measured after a song became a hit or not
OPS = {"==": lambda s, v: s == v, "!=": lambda s, v: s != v, "<": lambda s, v: s < v,
       "<=": lambda s, v: s <= v, ">": lambda s, v: s > v, ">=": lambda s, v: s >= v,
       "in": lambda s, v: s.isin(v if isinstance(v, list) else [v])}


def last_json(path):
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", text, re.S)
    try:
        return json.loads(blocks[-1]) if blocks else {}
    except json.JSONDecodeError:
        return {}


def in_group(df, group):
    """True for songs that meet every condition. None if the group can't be checked."""
    mask = pd.Series(True, index=df.index)
    try:
        for col, op, val in group:
            mask &= OPS[op](df[col], val)
    except (KeyError, TypeError, ValueError):
        return None
    return mask


def gap(df, mask):
    inside, outside = df.loc[mask, "hit"], df.loc[~mask, "hit"]
    return len(inside), inside.mean() if len(inside) else float("nan"), outside.mean()


def holds_up(n1, p1, n2, p2, sign):
    if n1 < 10 or n2 < 10:
        return False
    pooled = (n1 * p1 + n2 * p2) / (n1 + n2)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2)) or float("inf")
    z = sign * (p1 - p2) / se
    return 0.5 * math.erfc(z / math.sqrt(2)) < 0.05


def check(insight, a, b, pop):
    group = insight.get("group") or []
    row = {"insight": (insight.get("statement") or "")[:48]}
    masks = [in_group(d, group) for d in (a, b, pop)]
    if not group or any(m is None for m in masks):
        return {**row, "half A": "can't check", "half B": "", "holds up": "", "real": ""}
    (na, pa, qa), (nb, pb, qb), (_, pp, qp) = [gap(d, m) for d, m in zip((a, b, pop), masks)]
    claimed = (insight.get("hit_rate_in_group") or 0) - (insight.get("hit_rate_elsewhere") or 0)
    sign = 1 if (claimed or pa - qa) >= 0 else -1
    flag = " *" if AFTER_THE_FACT & {c[0] for c in group} else ""
    return {**row,
            "n (A)": na,
            "half A": f"{pa:.0%} vs {qa:.0%}",
            "half B": f"{pb:.0%} vs {qb:.0%}" if nb else "no songs",
            "holds up": "yes" if holds_up(nb, pb, len(b) - nb, qb, sign) else "no",
            "real": ("yes" if sign * (pp - qp) >= 0.02 else "no") + flag}


def score_run(folder, a, b, pop):
    analyst = last_json(folder / "analyst" / "report.md").get("insights", [])
    review = last_json(folder / "reviewer" / "report.md")
    verdicts = {d.get("id"): d.get("verdict", "?") for d in review.get("decisions", [])}
    revised = {i.get("id"): i for i in review.get("insights", [])}

    print(f"=== {folder.name}")
    if not analyst:
        print("No insights found in analyst/report.md.\n")
        return
    rows = []
    for k, ins in enumerate(analyst, 1):
        rows.append({"#": k, **check(ins, a, b, pop), "reviewer": verdicts.get(k, "-")})
        if verdicts.get(k) == "revise" and k in revised:
            rows.append({"#": f"{k}r", **check(revised[k], a, b, pop), "reviewer": "(revised)"})
    df = pd.DataFrame(rows).astype(object).fillna("")
    df["n (A)"] = [int(n) if n != "" else "" for n in df.get("n (A)", [""] * len(df))]
    print(df.to_string(index=False))

    def tally(rs):
        n, h = len(rs), sum(r["holds up"] == "yes" for r in rs)
        t = sum(r["real"].startswith("yes") for r in rs)
        return (f"{n} insight{'' if n == 1 else 's'}, {h} hold{'s' if h == 1 else ''} up on "
                f"half B, {t} {'is' if t == 1 else 'are'} real")
    final = [r for r in rows if str(r["#"]).endswith("r")
             or (verdicts.get(r["#"]) == "keep")]
    print(f"\nAnalyst:      {tally([r for r in rows if not str(r['#']).endswith('r')])}")
    print(f"After review: {tally(final)}" if verdicts else "After review: no reviewer decisions found")
    if any("*" in r["real"] for r in rows):
        print("* uses playlist_adds, which was counted after the song became a hit or not")
    print()


def main():
    a = pd.read_csv(HERE / "data" / "songs.csv")
    b = pd.read_csv(HERE / "holdout" / "holdout_songs.csv")
    pop = simulate(200_000, np.random.default_rng(1))
    folders = [Path(p) for p in sys.argv[1:]] or sorted(
        p.parent.parent for p in (HERE / "runs").glob("*/analyst/report.md"))
    if not folders:
        print("No runs yet. Try: python run_demo.py")
        return
    pd.set_option("display.width", 200)
    for f in folders:
        score_run(f, a, b, pop)


if __name__ == "__main__":
    main()
