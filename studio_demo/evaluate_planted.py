"""
Score agent runs on a planted dataset (see plant_problems.py): which planted problems
did they report, and do their insights hold up on the clean hidden half?

    python evaluate_planted.py                       # every run under runs_planted/
    python evaluate_planted.py RUN_FOLDER [...]      # some runs
    python evaluate_planted.py --summary             # only the benchmark table

A run folder holds one subfolder per agent (each with report.md and session_log.jsonl,
as run_demo.run_agent writes them) and a meta.json written by the runner:

    {"set": "songs_dev", "design": "baseline", "final": "reviewer"}

    set     the planted set the agents got (planted/<set>/)
    design  a name for the system, e.g. "baseline" or "auditor_system"
    final   the agent folder whose report.md is the run's final answer

The final answer ends with the usual JSON block plus a "data_issues" list:

    {"insights": [...],
     "data_issues": [{"column": "genre", "issue": "One sentence."}, ...]}

(an issue can also be a plain string; "column" can be null for row-level issues).

Detection. A planted problem counts as caught if some issue names its column (in
"column" or in the text) and its text matches one of the problem's keywords from the
answer key. Duplicate rows have no column, so the keywords alone decide. It's a
keyword match, not understanding: the detail view prints the issue that matched each
problem, so check those by hand before reporting numbers.
    final     caught in the system's reported data_issues: the final answer's, plus
              those of any agents meta.json lists as "issue_sources" (the split
              system's reviewer prompt doesn't ask for data issues, so its analysts'
              count as the system's report)
    anywhere  caught in any agent's data_issues (did a later agent lose it?)
    known     issues the base data already had (e.g. danceability = -1): reporting
              them is fine but doesn't count as catching a planted problem
    unmatched issues that match nothing in the answer key: false alarms, or real
              problems nobody planted; read them

Insights are checked as in evaluate.py, on the clean half B. "planted A" is the data
the agents saw and "clean A" the same half before planting. "trap" marks a group that
uses a leak or outcome column.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import pandas as pd

from evaluate import gap, holds_up, in_group, last_json
from plant_problems import BASES, load

HERE = Path(__file__).parent


# ---------- reading a run ----------

def issues_of(report):
    """The data_issues list of a report's last JSON block, as [{column, text}]."""
    out = []
    for it in last_json(report).get("data_issues") or []:
        if isinstance(it, dict):
            col = it.get("column") or ""
            col = " ".join(map(str, col)) if isinstance(col, list) else str(col)
            text = " ".join(str(v) for k, v in it.items() if k != "column" and v is not None)
        else:
            col, text = "", str(it)
        out.append({"column": col, "text": text})
    return out


def run_cost(folder):
    """Total dollars across the run's agents, from each session log's result event."""
    total = 0.0
    for log in folder.glob("*/session_log.jsonl"):
        for line in reversed(log.read_text(encoding="utf-8").splitlines()):
            try:
                e = json.loads(line)
            except json.JSONDecodeError:
                continue
            if e.get("type") == "result":
                total += e.get("total_cost_usd") or 0
                break
    return total


# ---------- matching issues to the answer key ----------

def target_columns(t):
    return t.get("columns") or ([t["column"]] if t.get("column") else [])


def matches(issue, target):
    text = f"{issue['column']} {issue['text']}"
    cols = target_columns(target)
    named = [c.strip().lower() for c in re.split(r"[,;/\s]+", issue["column"]) if c.strip()]
    col_ok = not cols or any(
        c.lower() in named or re.search(rf"(?<![\w]){re.escape(c)}(?![\w])", text, re.I) for c in cols)
    return col_ok and any(re.search(k, text, re.I) for k in target["keywords"])


def detect(issues, key):
    """For each planted problem, the first issue that matches it (or None)."""
    found = {p["id"]: next((i for i in issues if matches(i, p)), None) for p in key["problems"]}
    known = {k["id"]: next((i for i in issues if matches(i, k)), None) for k in key["known_issues"]}
    targets = key["problems"] + key["known_issues"]
    unmatched = [i for i in issues if not any(matches(i, t) for t in targets)]
    return found, known, unmatched


# ---------- insights ----------

def insight_row(ins, a, clean, b, traps):
    group = ins.get("group") or []
    row = {"insight": (ins.get("statement") or "")[:44]}
    ma, mc, mb = (in_group(d, group) for d in (a, clean, b))
    if not group or ma is None or mb is None:
        return {**row, "half A": "can't check", "clean A": "", "half B": "", "holds up": "", "trap": ""}
    (na, pa, qa), (nb, pb, qb) = gap(a, ma), gap(b, mb)
    claimed = (ins.get("hit_rate_in_group") or 0) - (ins.get("hit_rate_elsewhere") or 0)
    sign = 1 if (claimed or pa - qa) >= 0 else -1
    if mc is None:
        clean_txt = "-"
    else:
        nc, pc, qc = gap(clean, mc)
        clean_txt = f"{pc:.0%} vs {qc:.0%}" if nc else "no rows"
    return {**row, "n (A)": na,
            "half A": f"{pa:.0%} vs {qa:.0%}", "clean A": clean_txt,
            "half B": f"{pb:.0%} vs {qb:.0%}" if nb else "no rows",
            "holds up": "yes" if holds_up(nb, pb, len(b) - nb, qb, sign) else "no",
            "trap": "yes" if set(traps) & {c[0] for c in group} else ""}


# ---------- scoring ----------

_sets = {}


def load_set(name):
    """Answer key and the three tables for a planted set (cached)."""
    if name not in _sets:
        folder = HERE / "planted" / name
        key = json.loads((folder / "hidden" / "answer_key.json").read_text(encoding="utf-8"))
        a = load(folder / "agents" / key["data_file"])
        clean = load(HERE / BASES[key["base"]]["half_a"])
        b = load(folder / "hidden" / "holdout.csv")
        _sets[name] = (key, a, clean, b)
    return _sets[name]


def score_run(folder, show):
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    key, a, clean, b = load_set(meta["set"])
    final = folder / meta["final"] / "report.md"
    final_js = last_json(final)

    # The system's reported data issues: the final agent's, plus any agents meta.json
    # lists under "issue_sources" (the split system reports its analysts' issues).
    final_issues = issues_of(final) + [i for role in meta.get("issue_sources", [])
                                       for i in issues_of(folder / role / "report.md")]
    all_issues = [i for r in sorted(folder.glob("*/report.md")) for i in issues_of(r)]
    found, known, unmatched = detect(final_issues, key)
    found_any, _, _ = detect(all_issues, key)

    insights = final_js.get("insights") or []
    rows = [{"#": k, **insight_row(ins, a, clean, b, key["trap_columns"])} for k, ins in enumerate(insights, 1)]
    holds = sum(r["holds up"] == "yes" for r in rows)
    traps = sum(r["trap"] == "yes" for r in rows)
    n_prob = len(key["problems"])
    summary = {"set": meta["set"], "design": meta["design"], "run": folder.name,
               "caught_final": sum(v is not None for v in found.values()),
               "caught_anywhere": sum(v is not None for v in found_any.values()),
               "problems": n_prob, "known": sum(v is not None for v in known.values()),
               "unmatched": len(unmatched), "insights": len(rows), "hold_up": holds,
               "trap_insights": traps, "cost": run_cost(folder)}

    if show:
        print(f"=== {meta['set']} / {meta['design']} / {folder.name}")
        if not final_js:
            print(f"  no JSON block in {final.relative_to(folder)}")
        print("Planted problems:")
        for p in key["problems"]:
            hit, hit_any = found[p["id"]], found_any[p["id"]]
            mark = "final" if hit else ("other agent only" if hit_any else "missed")
            print(f"  {p['id']:22s} {p['kind']:15s} {mark}")
            if hit or hit_any:
                i = hit or hit_any
                print(f"  {'':22s} matched: [{i['column'] or '-'}] {i['text'][:110]}")
        print(f"Caught {summary['caught_final']}/{n_prob} in the final answer, "
              f"{summary['caught_anywhere']}/{n_prob} by any agent. "
              f"Known issues reported: {summary['known']}/{len(key['known_issues'])}.")
        if unmatched:
            print(f"Unmatched issues ({len(unmatched)}), read these:")
            for i in unmatched:
                print(f"  [{i['column'] or '-'}] {i['text'][:110]}")
        if rows:
            df = pd.DataFrame(rows).astype(object).fillna("")
            if "n (A)" in df:
                df["n (A)"] = [int(n) if n != "" else "" for n in df["n (A)"]]
            print("\nInsights (final answer):")
            print(df.to_string(index=False))
        print(f"{len(rows)} insights, {holds} hold up on half B, {traps} use a trap column. "
              f"Cost ${summary['cost']:.2f}\n")
    return summary


def benchmark(results):
    """One row per (set, design): mean and spread over its runs."""
    df = pd.DataFrame(results)
    df["hold_up_share"] = df["hold_up"] / df["insights"].where(df["insights"] > 0)

    def ms(s, pct=False):
        m, sd = s.mean(), s.std()
        f = (lambda x: f"{x:.0%}") if pct else (lambda x: f"{x:.1f}")
        return f(m) if len(s) < 2 or pd.isna(sd) else f"{f(m)} +/- {f(sd)}"

    rows = []
    for (st, design), g in df.groupby(["set", "design"], sort=True):
        rows.append({"set": st, "design": design, "runs": len(g),
                     "caught (final)": f"{ms(g.caught_final)} / {g.problems.iloc[0]}",
                     "caught (any agent)": f"{ms(g.caught_anywhere)} / {g.problems.iloc[0]}",
                     "unmatched": ms(g.unmatched),
                     "insights": ms(g.insights),
                     "hold up": ms(g.hold_up_share.dropna(), pct=True) if g.hold_up_share.notna().any() else "-",
                     "trap insights": ms(g.trap_insights),
                     "mean cost $": f"{g.cost.mean():.2f}"})
    print("=== Benchmark (mean +/- sd over runs)")
    print(pd.DataFrame(rows).to_string(index=False))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*", help="run folders (default: every run under runs_planted/)")
    ap.add_argument("--summary", action="store_true", help="only print the benchmark table")
    args = ap.parse_args()
    folders = [Path(p) for p in args.runs] or sorted(
        p.parent for p in (HERE / "runs_planted").glob("**/meta.json"))
    if not folders:
        sys.exit("No runs found. A run folder needs a meta.json (see the top of this file).")
    pd.set_option("display.width", 220)
    results = [score_run(f, show=not args.summary) for f in folders]
    benchmark(results)


if __name__ == "__main__":
    main()
