"""
Aggregate every clean-data run into tables, a summary of how the designs differ and how
consistent their runs are, and regressions that test the single agent vs. the split system.

    python analyze_runs.py               # print everything, save it to analysis/
    python analyze_runs.py --out DIR     # save to another folder

Spends nothing: it only reads finished runs (runs_single/, runs_split/, and the demo's
runs/ and runs_vg/ for reference). Insights are scored exactly as evaluate_single.py
scores them. Planted-set runs (runs_planted/) are scored by evaluate_planted.py instead.

What it produces (all saved in analysis/):
    insights.csv            one row per insight: columns used, gap on the data it saw and
                            on the test set, whether it holds up (and is real, for songs)
    runs.csv                one row per run and design: counts, shares, effect sizes,
                            reviewer verdicts, data issues, cost, turns, minutes
    summary.csv             mean +/- sd per dataset and design
    issues.csv              every data issue reported, for reading by hand
    regression_runs.csv     run-level regressions (below)
    regression_insights.csv insight-level regressions (below)
    report.txt              everything printed, including the written summary

Regressions. Only "single" vs "split: final" are compared: the two designs that see the
same data, are tested on the same test sets and have the same budget cap.
    Run level      y = b0 + b1*split + b2*vg  for each metric, one row per run. b1 is the
                   split system's difference from the single agent, adjusted for dataset.
                   Also fitted per dataset (then b1 = difference in means). OLS with HC3
                   robust standard errors and t-test p-values, plus an exact permutation
                   p-value (design labels shuffled within each dataset), which doesn't
                   assume normal errors and is the better guide with 3-4 runs per design.
    Insight level  holds_up = b0 + b1*split + b2*vg + b3*log10(n) + b4*conditions
                   + b5*|gap on seen data|  (and the same for "real" on songs).
                   A linear probability model with standard errors clustered by run
                   (insights from one run aren't independent). Linear rather than
                   logistic because some cells hold up 100% of the time, where logistic
                   estimates run off to infinity, and scipy/statsmodels aren't installed.
"""

import argparse
import html
import itertools
import json
import math
import re
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

import evaluate_single as es
from evaluate import gap, in_group, last_json
from evaluate_planted import issues_of

HERE = Path(__file__).parent
MAIN = ["single", "split: final"]  # the comparison the regressions test
SONG_REAL = {"artist_followers", "major_label", "featured_artist", "danceability",
             "duration_sec", "genre", "explicit"}  # make_data.py's real effects
SONG_NOISE = {"energy", "tempo_bpm", "key", "mode", "release_month", "release_day"}
VG_FOCUS = {"Genre", "Platform"}

_lines = []


def say(*parts):
    """Print and keep the text for report.txt."""
    text = " ".join(str(p) for p in parts)
    print(text)
    _lines.append(text)


def show(df):
    say(df.to_string(index=False) if len(df) else "(nothing)")


# ---------- reading runs ----------

def log_stats(folder):
    """Cost, turns and minutes summed over a run's agents, from each session log's result event."""
    cost = turns = ms = 0.0
    failed = 0
    for log in sorted(folder.glob("*/session_log.jsonl")):
        res = None
        for line in reversed(log.read_text(encoding="utf-8").splitlines()):
            try:
                e = json.loads(line)
            except json.JSONDecodeError:
                continue
            if e.get("type") == "result":
                res = e
                break
        if res is None or res.get("is_error"):
            failed += 1
        if res:
            cost += res.get("total_cost_usd") or 0
            turns += res.get("num_turns") or 0
            ms += res.get("duration_ms") or 0
    return {"cost": cost, "turns": int(turns), "minutes": ms / 60000, "failed_agents": failed}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def score_insights(dataset, split, insights):
    """The official check (evaluate_single.check_all) plus the numbers behind it."""
    a, b, _ = es.data(dataset, split)
    rows = []
    for ins, off in zip(insights, es.check_all(dataset, split, insights)):
        group = ins.get("group") or []
        cols = sorted({str(c[0]) for c in group if isinstance(c, (list, tuple)) and c})
        held, real = str(off.get("holds up", "")), str(off.get("real", ""))
        r = {"statement": (ins.get("statement") or "")[:70], "columns": " + ".join(cols),
             "conditions": len(group), "checkable": off.get("seen") != "can't check",
             "holds_up": held.startswith("yes"), "trap": "*" in held + real}
        if dataset == "songs":
            r["real"] = real.startswith("yes")
        ma, mb = (in_group(d, group) if group else None for d in (a, b))
        if r["checkable"] and ma is not None and mb is not None:
            (na, pa, qa), (nb, pb, qb) = gap(a, ma), gap(b, mb)
            hi, lo = num(ins.get("hit_rate_in_group")), num(ins.get("hit_rate_elsewhere"))
            claimed = (hi or 0) - (lo or 0)
            sign = 1 if (claimed or pa - qa) >= 0 else -1  # as in evaluate.check
            r.update(n_seen=na, n_test=nb,
                     seen_gap_pp=100 * sign * (pa - qa),   # positive = in the claimed direction
                     test_gap_pp=100 * sign * (pb - qb),
                     claimed_gap_pp=100 * claimed if hi is not None and lo is not None else np.nan)
            r["shrink_pp"] = r["seen_gap_pp"] - r["test_gap_pp"]
            r["claim_error_pp"] = abs(r["claimed_gap_pp"] - 100 * (pb - qb))
        rows.append(r)
    return rows


def run_record(dataset, design, test_set, run, rows, stats, issues, verdicts):
    d = pd.DataFrame(rows)
    n = len(d)
    col_sets = [set(c.split(" + ")) - {""} for c in d.get("columns", [])]
    used = set().union(*col_sets) if col_sets else set()
    rec = {"dataset": dataset, "design": design, "test set": test_set, "run": run,
           "insights": n, "hold_up": int(d.holds_up.sum()) if n else 0,
           "hold_up_pct": 100 * d.holds_up.mean() if n else np.nan,
           "trap": int(d.trap.sum()) if n else 0,
           "columns_used": len(used), "column_set": used,
           "test_effect_pp": d["test_gap_pp"].mean() if "test_gap_pp" in d else np.nan,
           "shrink_pp": d["shrink_pp"].mean() if "shrink_pp" in d else np.nan,
           "claim_error_pp": d["claim_error_pp"].mean() if "claim_error_pp" in d else np.nan,
           "issues": len(issues) if issues is not None else np.nan}
    if dataset == "songs":
        real = d["real"] if n else pd.Series(dtype=bool)
        rec["real"] = int(real.sum())
        rec["real_pct"] = 100 * real.mean() if n else np.nan
        rec["real_columns"] = len(set().union(set(), *[s for s, ok in zip(col_sets, real) if ok]) & SONG_REAL)
        rec["noise_insights"] = sum(bool(s & SONG_NOISE) for s in col_sets)
    else:
        rec["focus_pct"] = 100 * np.mean([bool(s & VG_FOCUS) for s in col_sets]) if n else np.nan
    if verdicts is not None:
        v = list(verdicts.values())
        rec.update(kept=v.count("keep"), revised=v.count("revise"), dropped=v.count("drop"))
    return {**rec, **stats}


def collect():
    runs, insights, issue_rows = [], [], []

    def add(dataset, split, design, run, ins, stats, issues=None, verdicts=None, ids=None, source=None):
        rows = score_insights(dataset, split, ins)
        for k, r in enumerate(rows):
            r.update(dataset=dataset, design=design, run=run, id=ids[k] if ids else k + 1)
            if source:
                r["from"] = source[k]
            if verdicts is not None and not design.endswith("final"):
                r["verdict"] = verdicts.get(r["id"], "-")
        insights.extend(rows)
        runs.append(run_record(dataset, design, es.SPLITS[dataset, split][2], run, rows, stats, issues, verdicts))

    def kept_ids(analyst, verdicts):
        return [k for k in range(1, len(analyst) + 1) if verdicts.get(k) in ("keep", "revise")]

    def note_issues(dataset, design, run, issues):
        issue_rows.extend({"dataset": dataset, "design": design, "run": run,
                           "column": i["column"], "issue": i["text"]} for i in issues)

    # The demo's two-agent runs (half the data, tested on half B), for reference.
    for dataset, (folder, ar, rr) in es.TWO_AGENT.items():
        for rep in sorted((HERE / folder).glob(f"*/{ar}/report.md")):
            run = rep.parent.parent
            analyst = last_json(rep).get("insights", [])
            final, verdicts = es.reviewed(analyst, last_json(run / rr / "report.md"))
            stats = log_stats(run)
            add(dataset, "demo", "two-agent: analyst", run.name, analyst, stats, verdicts=verdicts)
            if verdicts:
                add(dataset, "demo", "two-agent: final", run.name, final, stats,
                    verdicts=verdicts, ids=kept_ids(analyst, verdicts))

    # The single agent and the split system (same data, same test sets).
    for meta_path in sorted(p for d in ("runs_single", "runs_split") for p in (HERE / d).glob("*/*/meta.json")):
        folder = meta_path.parent
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        dataset, stats = meta["dataset"], log_stats(folder)
        if meta["design"] == "split":
            analyst, issues, source = [], [], []
            for k, role in enumerate(meta["analysts"], 1):
                ins = last_json(folder / role / "report.md").get("insights", [])
                analyst += ins
                source += [f"A{k}"] * len(ins)
                issues += issues_of(folder / role / "report.md")
            review = last_json(folder / meta["final"] / "report.md")
            final, verdicts = es.reviewed(analyst, review)
            add(dataset, "full", "split: analysts", folder.name, analyst, stats, issues, verdicts, source=source)
            ids = kept_ids(analyst, verdicts)
            add(dataset, "full", "split: final", folder.name, final, stats, issues, verdicts,
                ids=ids, source=[source[k - 1] for k in ids])
            runs[-1]["final_json_ok"] = bool(review)
            note_issues(dataset, "split: final", folder.name, issues)
        else:
            report = folder / meta["final"] / "report.md"
            issues, js = issues_of(report), last_json(report)
            add(dataset, "full", "single", folder.name, js.get("insights", []), stats, issues)
            runs[-1]["final_json_ok"] = bool(js)
            note_issues(dataset, "single", folder.name, issues)

    order = {d: k for k, d in enumerate(es.ORDER)}
    runs = pd.DataFrame(runs)
    runs = runs.sort_values(["dataset", "design", "run"], key=lambda s: s.map(order) if s.name == "design" else s)
    return runs.reset_index(drop=True), pd.DataFrame(insights), pd.DataFrame(issue_rows)


# ---------- statistics (numpy only) ----------

def betainc(a, b, x):
    """Regularized incomplete beta I_x(a, b), by continued fraction (Numerical Recipes)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    if x > (a + 1) / (a + b + 2):
        return 1 - betainc(b, a, 1 - x)
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
    tiny = 1e-300
    c, d = 1.0, 1 - (a + b) * x / (a + 1)
    d = 1 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 500):
        for num_ in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)),
                     -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 + num_ * d
            d = 1 / (d if abs(d) > tiny else tiny)
            c = 1 + num_ / c
            c = c if abs(c) > tiny else tiny
            h *= d * c
        if abs(d * c - 1) < 1e-13:
            break
    return front * h / a


def t_p(t, df):
    """Two-sided p-value of a t statistic."""
    if df <= 0 or not np.isfinite(t):
        return np.nan
    return betainc(df / 2, 0.5, df / (df + t * t))


def t_crit(df, alpha=0.05):
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_p(mid, df) > alpha else (lo, mid)
    return (lo + hi) / 2


def ols(y, X, cluster=None):
    """Coefficients, standard errors (HC3, or clustered CR1) and degrees of freedom."""
    n, k = X.shape
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ X.T @ y
    e = y - X @ beta
    if cluster is None:
        h = np.einsum("ij,jk,ik->i", X, XtXi, X)
        w = np.where(np.abs(e) < 1e-12, 0.0, (e / np.clip(1 - h, 1e-8, None)) ** 2)
        meat, df = (X * w[:, None]).T @ X, n - k
    else:
        g = pd.factorize(pd.Series(cluster))[0]
        G = g.max() + 1
        meat = np.zeros((k, k))
        for j in range(G):
            s = X[g == j].T @ e[g == j]
            meat += np.outer(s, s)
        meat *= G / max(G - 1, 1) * (n - 1) / max(n - k, 1)
        df = G - 1
    se = np.sqrt(np.clip(np.diag(XtXi @ meat @ XtXi), 0, None))
    return beta, se, df


def fmt_p(p):
    return "-" if p is None or not np.isfinite(p) else ("<0.001" if p < 0.001 else f"{p:.3f}")


def design_effect(sub, col):
    """Split minus single on `col`, adjusted for dataset when both are present."""
    sub = sub[np.isfinite(sub[col].astype(float))]
    datasets = sorted(set(sub.dataset))
    if any(sub[sub.dataset == d].design.nunique() < 2 for d in datasets):
        return None
    y = sub[col].astype(float).to_numpy()
    s = (sub.design == "split: final").astype(float).to_numpy()
    X = np.column_stack([np.ones(len(sub)), s] + [(sub.dataset == d).astype(float).to_numpy() for d in datasets[1:]])
    beta, se, df = ols(y, X)
    b, sb = beta[1], se[1]
    # Exact permutation test: every way to relabel which runs are "split" within each dataset.
    strata = [np.flatnonzero(sub.dataset.to_numpy() == d) for d in datasets]
    choices = [list(itertools.combinations(idx, int(s[idx].sum()))) for idx in strata]
    total = math.prod(len(c) for c in choices)
    rng = np.random.default_rng(0)
    combos = (itertools.product(*choices) if total <= 20000 else
              (tuple(c[rng.integers(len(c))] for c in choices) for _ in range(20000)))
    hits = count = 0
    for combo in combos:
        Xp = X.copy()
        Xp[:, 1] = 0
        for c in combo:
            Xp[list(c), 1] = 1
        bp = np.linalg.lstsq(Xp, y, rcond=None)[0][1]
        hits += abs(bp) >= abs(b) - 1e-9
        count += 1
    ok = sb > 0
    tc = t_crit(df) if df > 0 else np.nan
    return {"single": y[s == 0].mean(), "split": y[s == 1].mean(), "difference": b,
            "ci_low": b - tc * sb if ok else np.nan, "ci_high": b + tc * sb if ok else np.nan,
            "p (t, HC3)": t_p(b / sb, df) if ok else np.nan, "p (permutation)": hits / count,
            "permutations": count, "runs": f"{int((s == 0).sum())} + {int((s == 1).sum())}"}


RUN_OUTCOMES = [("insights", "insights per run", 1), ("hold_up", "insights that hold up", 1),
                ("hold_up_pct", "% that hold up", 0), ("real", "real insights", 1),
                ("real_pct", "% real", 0), ("real_columns", "real-effect columns found (of 7)", 1),
                ("columns_used", "distinct columns used", 1), ("test_effect_pp", "mean gap on test set (pp)", 1),
                ("shrink_pp", "mean gap shrinkage seen->test (pp)", 1),
                ("claim_error_pp", "mean |claimed - test gap| (pp)", 1), ("issues", "data issues reported", 1),
                ("cost", "cost per run ($)", 3), ("turns", "agent turns per run", 1),
                ("minutes", "minutes per run", 1)]


def run_regressions(runs):
    sub = runs[runs.design.isin(MAIN)]
    rows = []
    for col, label, nd in RUN_OUTCOMES:
        if col not in sub:
            continue
        for scope in ["both datasets"] + sorted(set(sub.dataset)):
            part = sub if scope == "both datasets" else sub[sub.dataset == scope]
            part = part[part[col].notna()]
            if part.dataset.nunique() == 0 or (scope == "both datasets" and part.dataset.nunique() < 2):
                continue
            r = design_effect(part, col)
            if r:
                rows.append({"outcome": label, "scope": scope, **{k: (round(v, nd + 1) if isinstance(v, float) else v)
                                                                  for k, v in r.items()}})
    return pd.DataFrame(rows)


def insight_regressions(ins):
    d = ins[ins.design.isin(MAIN) & ins.checkable & (ins.get("n_seen", 0) > 0)].copy()
    out = []
    for y_col, scope in [("holds_up", "both datasets"), ("real", "songs")]:
        part = d if scope == "both datasets" else d[d.dataset == "songs"]
        if y_col not in part or part.empty:
            continue
        part = part[part[y_col].notna()]
        y = part[y_col].astype(float).to_numpy()
        if y.std() == 0:
            out.append({"model": f"{y_col} ({scope})", "term": "-",
                        "note": f"every insight has {y_col} = {int(y[0])}: nothing to explain"})
            continue
        terms = {"intercept": np.ones(len(part)),
                 "split (vs single)": (part.design == "split: final").astype(float).to_numpy()}
        if scope == "both datasets" and part.dataset.nunique() > 1:
            terms["vg (vs songs)"] = (part.dataset == "vg").astype(float).to_numpy()
        terms["log10(n in group)"] = np.log10(part.n_seen.astype(float).to_numpy())
        terms["conditions in group"] = part.conditions.astype(float).to_numpy()
        terms["|gap on seen data|, per 10 pp"] = np.abs(part.seen_gap_pp.astype(float).to_numpy()) / 10
        X = np.column_stack(list(terms.values()))
        beta, se, df = ols(y, X, cluster=(part.dataset + "/" + part.run).to_numpy())
        tc = t_crit(df) if df > 0 else np.nan
        for (name, _), b, s in zip(terms.items(), beta, se):
            out.append({"model": f"{y_col} ({scope})", "term": name, "estimate": round(b, 3),
                        "ci_low": round(b - tc * s, 3) if s > 0 else np.nan,
                        "ci_high": round(b + tc * s, 3) if s > 0 else np.nan,
                        "p": t_p(b / s, df) if s > 0 else np.nan,
                        "insights": len(part), "runs (clusters)": df + 1, "note": ""})
    return pd.DataFrame(out)


# ---------- summary tables ----------

def ms(s, nd=1, pct=False):
    s = pd.to_numeric(s, errors="coerce").dropna()
    if s.empty:
        return "-"
    f = (lambda x: f"{x:.0f}%") if pct else (lambda x: f"{x:.{nd}f}")
    return f(s.mean()) if len(s) < 2 else f"{f(s.mean())} +/- {f(s.std())}"


def jaccard(sets):
    pairs = [len(a & b) / len(a | b) for a, b in itertools.combinations(sets, 2) if a | b]
    return np.mean(pairs) if pairs else np.nan


def summarize(runs):
    res, proc = [], []
    for (ds, design), g in runs.groupby(["dataset", "design"], sort=False):
        base = {"dataset": ds, "design": design, "runs": len(g)}
        r = {**base, "test set": g["test set"].iloc[0], "insights": ms(g.insights),
             "hold up": ms(g.hold_up), "hold up %": ms(g.hold_up_pct, pct=True)}
        if ds == "songs":
            r.update({"real %": ms(g.real_pct, pct=True), "real cols /7": ms(g.real_columns),
                      "noise insights": ms(g.noise_insights)})
        else:
            r.update({"real %": "n/a", "real cols /7": "n/a", "noise insights": "n/a"})
        r.update({"trap": ms(g.trap), "gap on test (pp)": ms(g.test_effect_pp)})
        res.append(r)
        cv = 100 * g.insights.std() / g.insights.mean() if len(g) > 1 and g.insights.mean() else np.nan
        # verdicts belong to the analysts' insights, so show them on the analyst rows only
        verdicts = design in ("split: analysts", "two-agent: analyst") and "kept" in g and g.kept.notna().any()
        proc.append({**base, "columns used": ms(g.columns_used),
                     "column overlap": f"{jaccard(list(g.column_set)):.2f}" if len(g) > 1 else "-",
                     "insights CV": f"{cv:.0f}%" if np.isfinite(cv) else "-",
                     "shrink (pp)": ms(g.shrink_pp), "claim error (pp)": ms(g.claim_error_pp),
                     "reviewer keep/revise/drop": (f"{g.kept.mean():.1f} / {g.revised.mean():.1f} / {g.dropped.mean():.1f}"
                                                   if verdicts else "-"),
                     "data issues": ms(g.issues), "cost $": ms(g.cost, 3), "turns": ms(g.turns),
                     "minutes": ms(g.minutes)})
    return pd.DataFrame(res), pd.DataFrame(proc)


def usage_table(runs, ds, designs, attr="column_set"):
    """Columns x designs: in how many runs each column appears."""
    rows = {}
    for des in designs:
        g = runs[(runs.dataset == ds) & (runs.design == des)]
        for cols in g[attr]:
            for c in cols:
                rows.setdefault(c, {d: 0 for d in designs})[des] += 1
    n = {des: int(((runs.dataset == ds) & (runs.design == des)).sum()) for des in designs}
    df = pd.DataFrame([{"column": c, **{d: f"{v[d]}/{n[d]}" for d in designs}, "_t": sum(v[d] / max(n[d], 1) for d in designs)}
                       for c, v in rows.items()])
    return (df.sort_values(["_t", "column"], ascending=[False, True]).drop(columns="_t") if len(df) else df), rows, n


def recurring(ins, ds, design, top=8):
    d = ins[(ins.dataset == ds) & (ins.design == design) & (ins["columns"] != "")]
    n_runs = d.run.nunique()
    g = d.groupby("columns").agg(runs=("run", "nunique"), insights=("run", "size"), held=("holds_up", "mean"))
    g = g.sort_values(["runs", "insights"], ascending=False).reset_index()
    show_ = g.head(top).assign(runs=lambda x: x.runs.astype(str) + f"/{n_runs}",
                               held=lambda x: (100 * x.held).round().astype(int).astype(str) + "%")
    return show_.rename(columns={"columns": "columns in the group", "held": "hold up"}), int((g.runs == 1).sum()), len(g)


def issue_columns(issues, ds, design):
    d = issues[(issues.dataset == ds) & (issues.design == design)] if len(issues) else issues
    per_run = {}
    for _, r in d.iterrows():
        cols = [c.strip() for c in re.split(r"[,;/]", r["column"] or "") if c.strip()] or ["(no column)"]
        per_run.setdefault(r["run"], set()).update(cols)
    return per_run


# ---------- the written summary ----------

def narrative(runs, ins, issues, reg, notes=()):
    say("\n=== Summary")
    for ds in sorted(set(runs.dataset)):
        S, P = (runs[(runs.dataset == ds) & (runs.design == d)] for d in MAIN)
        A = runs[(runs.dataset == ds) & (runs.design == "split: analysts")]
        if S.empty or P.empty:
            continue
        say(f"\n{ds} ({len(S)} single runs, {len(P)} split runs):")
        say(f"- Output: the split system kept {P.insights.mean():.1f} insights per run vs {S.insights.mean():.1f} "
            f"for the single agent; {P.hold_up.mean():.1f} vs {S.hold_up.mean():.1f} hold up on the test set "
            f"({P.hold_up_pct.mean():.0f}% vs {S.hold_up_pct.mean():.0f}%).")
        if ds == "songs":
            say(f"- Real effects: {P.real_columns.mean():.1f} vs {S.real_columns.mean():.1f} of the 7 real-effect "
                f"columns found per run; insights on pure-noise columns: {P.noise_insights.mean():.1f} vs "
                f"{S.noise_insights.mean():.1f}.")
        else:
            say(f"- Focus: {P.focus_pct.mean():.0f}% vs {S.focus_pct.mean():.0f}% of insights use Genre or Platform.")
        say(f"- Effect size: the average insight's gap on the test set is {P.test_effect_pp.mean():.1f} pp (split) "
            f"vs {S.test_effect_pp.mean():.1f} pp (single); gaps shrink by {P.shrink_pp.mean():.1f} vs "
            f"{S.shrink_pp.mean():.1f} pp from the data the agents saw to the test set.")
        a_ins = ins[(ins.dataset == ds) & (ins.design == "split: analysts")]
        if len(A) and "verdict" in a_ins:
            drop = a_ins[a_ins.verdict == "drop"]
            kept = a_ins[a_ins.verdict.isin(["keep", "revise"])]
            say(f"- Reviewer: of {A.insights.mean():.1f} analyst insights per run it kept {A.kept.mean():.1f}, revised "
                f"{A.revised.mean():.1f} and dropped {A.dropped.mean():.1f}. Analyst insights it kept/revised hold up "
                f"{100 * kept.holds_up.mean():.0f}% of the time"
                + (f"; the {len(drop)} it dropped would have held up {100 * drop.holds_up.mean():.0f}% of the time."
                   if len(drop) else "; it dropped none."))
        sj, pj = jaccard(list(S.column_set)), jaccard(list(P.column_set))
        say(f"- Consistency: column overlap between runs (Jaccard, 1 = same columns every run) is {pj:.2f} for split "
            f"vs {sj:.2f} for single; insights per run vary by sd {P.insights.std():.1f} vs {S.insights.std():.1f}.")
        _, use, n = usage_table(runs, ds, MAIN)
        both = sorted(c for c, v in use.items() if v[MAIN[0]] == n[MAIN[0]] and v[MAIN[1]] == n[MAIN[1]])
        only = {d: sorted(c for c, v in use.items() if v[d] >= n[d] / 2 and v[[x for x in MAIN if x != d][0]] == 0)
                for d in MAIN}
        say(f"- Columns every run of both designs used: {', '.join(both) or 'none'}.")
        for d in MAIN:
            if only[d]:
                say(f"- Columns only {d} used (in at least half its runs): {', '.join(only[d])}.")
        say(f"- Data issues reported: {P.issues.mean():.1f} (split, from its analysts) vs {S.issues.mean():.1f} (single).")
        say(f"- Cost: ${P.cost.mean():.3f} vs ${S.cost.mean():.3f} per run ({P.cost.mean() / S.cost.mean():.1f}x), "
            f"{P.turns.mean():.0f} vs {S.turns.mean():.0f} turns, {P.minutes.mean():.1f} vs {S.minutes.mean():.1f} minutes.")
        if (runs[runs.dataset == ds].failed_agents > 0).any():
            say(f"- Note: some runs had an agent with no successful result event; see failed_agents in runs.csv.")

    if len(reg):
        sig = reg[reg["p (permutation)"] < 0.05]
        say("\nRegression results with permutation p < 0.05 (split minus single):")
        for _, r in sig.iterrows():
            p = fmt_p(r["p (permutation)"])
            say(f"- {r.outcome} ({r.scope}): {r.difference:+g} (single {r.single:g}, split {r.split:g}), "
                f"p {p if p.startswith('<') else '= ' + p}")
        if sig.empty:
            say("- none")
        floor = reg.groupby("scope").permutations.first()
        floor = floor[(floor < 20000) & (2 / floor >= 0.01)]  # only where the floor actually limits p
        if len(floor):
            say("With so few runs, the permutation test has a floor: "
                + "; ".join(f"{s}: {n} relabelings, so p can't go below about {2 / n:.2f}" for s, n in floor.items())
                + ". A p above 0.05 there mostly means 'too few runs to tell', not 'no difference'.")

    say("\nCaveats:")
    for n in notes:
        say(f"- {n}")
    say("- Same model for every agent; the budget caps never bind, so compare the dollars actually spent.")
    say("- Each split analyst is asked for 5-8 insights, so the split system yields more insights partly by "
        "construction. Insights that hold up, real-effect columns found and effect sizes are fairer comparisons.")
    say("- For video games the split agents never see Rank or the *_Sales columns (they are the outcome); the "
        "single agent does. Trap insights are impossible for the split system by design.")
    say("- Data issue counts on clean data aren't checked against anything: more issues can mean more real "
        "problems or more false alarms. issues.csv lists them; the planted-set runs settle this.")
    say("- The two-agent demo rows saw half the data and are tested on their own half B: context, not part of "
        "the comparison.")


# ---------- figures (plain SVG: no plotting library needed) ----------

# Categorical slots 1-3 of the dataviz reference palette (validated for colorblind safety in
# light and dark mode). Text always uses the ink colors; series colors only mark data.
SVG_STYLE = """<style>
.bg{fill:#ffffff}.ink{fill:#191919}.ink2{fill:#666666}
.grid{stroke:#ececec;stroke-width:1}.zero{stroke:#8f8f8f;stroke-width:1.5}.mean{stroke:#191919;stroke-width:2.5}
.f1{fill:#257de0}.f2{fill:#f47230}.f3{fill:#00b894}.s1{stroke:#257de0}.s2{stroke:#f47230}.s3{stroke:#00b894}
.ring{stroke:#ffffff;stroke-width:2}.hit{fill:transparent}
svg text{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:12px}
.title{font-size:15px;font-weight:600}.small{font-size:11px}
@media (prefers-color-scheme: dark){.bg{fill:#191919}.ink{fill:#efefef}.ink2{fill:#9c9c9c}
.grid{stroke:#2b2b2b}.zero{stroke:#7a7a7a}.mean{stroke:#efefef}
.f1{fill:#338ced}.f2{fill:#e76624}.f3{fill:#00a888}.s1{stroke:#338ced}.s2{stroke:#e76624}.s3{stroke:#00a888}
.ring{stroke:#191919}}
</style>"""
DS_NAME = {"songs": "Songs", "vg": "Video games"}
FOREST = ["insights that hold up", "insights per run", "% that hold up", "real-effect columns found (of 7)",
          "distinct columns used", "mean gap on test set (pp)", "data issues reported",
          "cost per run ($)", "agent turns per run", "minutes per run"]
SCOPES = [("both datasets", 1, "Both datasets (adjusted for dataset)"), ("songs", 2, "Songs"), ("vg", 3, "Video games")]
PANELS = [("hold_up", "Insights that hold up, per run"), ("hold_up_pct", "% of insights that hold up"),
          ("issues", "Data issues reported, per run"), ("cost", "Cost per run ($)")]


def esc(text):
    return html.escape(str(text), quote=True)


def ticks(lo, hi, n=5):
    """Round tick values covering [lo, hi]."""
    if hi <= lo:
        hi = lo + 1
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    start, stop = math.floor(lo / step) * step, math.ceil(hi / step) * step
    return [round(start + i * step, 10) for i in range(int(round((stop - start) / step)) + 1)]


def svg_open(W, H, title, subtitle):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="{esc(title)}">', SVG_STYLE, f'<rect class="bg" width="{W}" height="{H}"/>',
            f'<text class="ink title" x="16" y="26">{esc(title)}</text>',
            f'<text class="ink2" x="16" y="46">{esc(subtitle)}</text>']


def svg_legend(items, y=70):
    out, x = [], 16
    for cls, label in items:
        out.append(f'<circle class="f{cls}" cx="{x + 5}" cy="{y - 4}" r="5"/>'
                   f'<text class="ink" x="{x + 15}" y="{y}">{esc(label)}</text>')
        x += 34 + 6.6 * len(label)
    return out


def forest_svg(rows, legend, axis_label, title, subtitle, p_head):
    """rows: [(label, [(color slot, estimate, ci_low, ci_high, tooltip)], p text)], one shared x axis."""
    vals = [v for _, marks, _ in rows for m in marks for v in m[1:4] if v is not None and np.isfinite(v)] + [0.0]
    tk = ticks(min(vals), max(vals))
    L, R, W = 270, 110, 880
    T = 98 if legend else 78
    band = 16 + 11 * max(len(m) for _, m, _ in rows)
    bottom = T + band * len(rows)
    H, pw = bottom + 56, W - L - R
    X = lambda v: L + (v - tk[0]) / (tk[-1] - tk[0]) * pw
    s = svg_open(W, H, title, subtitle) + (svg_legend(legend) if legend else [])
    for v in tk:
        s.append(f'<line class="{"zero" if abs(v) < 1e-12 else "grid"}" x1="{X(v):.1f}" x2="{X(v):.1f}" '
                 f'y1="{T - 6}" y2="{bottom}"/>'
                 f'<text class="ink2 small" x="{X(v):.1f}" y="{bottom + 16}" text-anchor="middle">{v:g}</text>')
    s.append(f'<text class="ink2" x="{L + pw / 2:.1f}" y="{bottom + 38}" text-anchor="middle">{esc(axis_label)}</text>')
    s.append(f'<text class="ink2 small" x="{W - R + 14}" y="{T - 10}">{esc(p_head)}</text>')
    for i, (label, marks, ptext) in enumerate(rows):
        yc = T + band * i + band / 2
        s.append(f'<text class="ink" x="{L - 14}" y="{yc + 4:.1f}" text-anchor="end">{esc(label)}</text>')
        for j, (cls, est, lo, hi, tip) in enumerate(marks):
            y = yc + (j - (len(marks) - 1) / 2) * 11
            g = [f'<g><title>{esc(tip)}</title><rect class="hit" x="{L}" y="{y - 5.5:.1f}" width="{pw}" height="11"/>']
            if lo is not None and np.isfinite(lo) and np.isfinite(hi):
                g.append(f'<line class="s{cls}" stroke-width="2" stroke-linecap="round" '
                         f'x1="{X(lo):.1f}" x2="{X(hi):.1f}" y1="{y:.1f}" y2="{y:.1f}"/>')
            g.append(f'<circle class="f{cls} ring" cx="{X(est):.1f}" cy="{y:.1f}" r="4.5"/></g>')
            s.append("".join(g))
        if ptext:
            s.append(f'<text class="ink2 small" x="{W - R + 14}" y="{yc + 4:.1f}">{esc(ptext)}</text>')
    return "\n".join(s + ["</svg>"])


def fig_forest(reg):
    """The run-level regression: split minus single as a % of the single agent's mean, with 95% CIs."""
    rows = []
    for o in FOREST:
        sub = reg[reg.outcome == o]
        marks, p = [], ""
        for scope, cls, name in SCOPES:
            r = sub[sub.scope == scope]
            if r.empty or not r.single.iloc[0] > 0:
                continue
            r = r.iloc[0]
            k = 100 / r.single
            ci = np.isfinite(r.ci_low)
            tip = (f"{name}: {o}\nsingle {r.single:g} -> split {r.split:g} ({r.difference * k:+.0f}%)\n"
                   + (f"95% CI {r.ci_low * k:+.0f}% to {r.ci_high * k:+.0f}%\n" if ci else "no spread: no CI\n")
                   + f"permutation p {fmt_p(r['p (permutation)'])} ({r.runs} runs)")
            marks.append((cls, r.difference * k, r.ci_low * k if ci else None, r.ci_high * k if ci else None, tip))
            if not p:
                p = fmt_p(r["p (permutation)"]) + ("" if scope == "both datasets" else f" ({scope})")
        if marks:
            rows.append((o, marks, p))
    if not rows:
        return None
    return forest_svg(rows, [(c, n) for _, c, n in SCOPES if (reg.scope == _).any()],
                      "% difference from the single agent's mean (0 = no difference)",
                      "Split system vs. single agent: run-level regression",
                      "Dot = split minus single, as % of the single agent's mean; line = 95% CI. Hover for numbers.",
                      "permutation p")


def fig_insight(ireg):
    """The insight-level regression: what predicts an insight holding up."""
    if ireg.empty or "estimate" not in ireg:
        return None
    d = ireg[(ireg.model == "holds_up (both datasets)") & (ireg.term != "intercept") & ireg.estimate.notna()]
    if d.empty:
        return None
    rows = []
    for _, r in d.iterrows():
        tip = (f"{r.term}: {r.estimate:+.3f}\n95% CI {r.ci_low:+.3f} to {r.ci_high:+.3f}\n"
               f"p {fmt_p(r.p)} ({int(r.insights)} insights, {int(r['runs (clusters)'])} runs)")
        rows.append((r.term, [(1, r.estimate, r.ci_low, r.ci_high, tip)], fmt_p(r.p)))
    return forest_svg(rows, None, "Change in the probability that an insight holds up (0 = no effect)",
                      "What predicts an insight holding up on the test set",
                      f"Linear probability model on {int(d.insights.iloc[0])} insights (single + split final); "
                      "SEs clustered by run.", "p")


def fig_runs(runs):
    """Every run as a dot, with the mean the regression compares."""
    d = runs[runs.design.isin(MAIN)]
    if d.empty:
        return None
    datasets = sorted(set(d.dataset))
    pw, ph, gap, top = 420, 236, 24, 92
    W, H = 2 * pw + gap + 32, top + 2 * ph + gap + 8
    s = svg_open(W, H, "Every run: single agent vs. split system",
                 "Each dot is one run; the bar is the mean, the quantity the regression compares. Hover for details.")
    s += svg_legend([(1, "Single agent"), (2, "Split system (after review)")])
    for p, (col, label) in enumerate(PANELS):
        ox, oy = 16 + (p % 2) * (pw + gap), top + (p // 2) * (ph + gap)
        L, R, T, B = ox + 46, ox + pw - 8, oy + 26, oy + ph - 42
        s.append(f'<text class="ink" x="{ox}" y="{oy + 12}" font-weight="600">{esc(label)}</text>')
        vals = d[col].dropna().astype(float)
        if vals.empty:
            continue
        lo = 0.0 if col != "hold_up_pct" else min(vals.min(), 100.0)
        tk = ticks(lo, max(vals.max(), lo + 1e-9), 4)
        Y = lambda v: B - (v - tk[0]) / (tk[-1] - tk[0]) * (B - T)
        for v in tk:
            s.append(f'<line class="grid" x1="{L}" x2="{R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/>'
                     f'<text class="ink2 small" x="{L - 6}" y="{Y(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
        slot = (R - L) / (2 * len(datasets))
        for j, ds in enumerate(datasets):
            for k, des in enumerate(MAIN):
                cx = L + (2 * j + k + 0.5) * slot
                g = d[(d.dataset == ds) & (d.design == des)][["run", col]].dropna()
                n = len(g)
                for i, (run, val) in enumerate(zip(g.run, g[col].astype(float))):
                    x = cx + (i - (n - 1) / 2) * min(9, slot * 0.7 / max(n, 1))
                    shown = f"{val:.0f}%" if col == "hold_up_pct" else f"{val:g}"
                    s.append(f'<g><title>{esc(f"{DS_NAME.get(ds, ds)} / {des} / run {run}: {shown}")}</title>'
                             f'<circle class="f{k + 1} ring" cx="{x:.1f}" cy="{Y(val):.1f}" r="4.5"/></g>')
                if n:
                    m = g[col].astype(float).mean()
                    s.append(f'<g><title>{esc(f"{DS_NAME.get(ds, ds)} / {des}: mean {m:.3g} over {n} runs")}</title>'
                             f'<line class="mean" stroke-linecap="round" x1="{cx - 18:.1f}" x2="{cx + 18:.1f}" '
                             f'y1="{Y(m):.1f}" y2="{Y(m):.1f}"/></g>')
                s.append(f'<text class="ink2 small" x="{cx:.1f}" y="{B + 15}" text-anchor="middle">'
                         f'{"single" if k == 0 else "split"}</text>')
            s.append(f'<text class="ink" x="{L + (2 * j + 1) * slot:.1f}" y="{B + 32}" text-anchor="middle">'
                     f'{esc(DS_NAME.get(ds, ds))}</text>')
    return "\n".join(s + ["</svg>"])


# ---------- legible tables: HTML report and Markdown ----------

PAGE_CSS = """
:root{color-scheme:light;--bg:#f6f6f4;--surface:#ffffff;--ink:#191919;--ink2:#666666;--line:#e4e4e4;--head:#f1f1ef;--hl:#eef5fd}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){color-scheme:dark;--bg:#111111;--surface:#191919;
--ink:#efefef;--ink2:#9c9c9c;--line:#2e2e2e;--head:#222222;--hl:#1b2a3d}}
:root[data-theme="dark"]{color-scheme:dark;--bg:#111111;--surface:#191919;--ink:#efefef;--ink2:#9c9c9c;--line:#2e2e2e;
--head:#222222;--hl:#1b2a3d}
body{margin:0;padding:24px 16px;background:var(--bg);color:var(--ink);
font:14px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:1000px;margin:0 auto}
h1{font-size:24px;margin:0 0 4px}h2{font-size:18px;margin:0 0 8px}h3{font-size:15px;margin:16px 0 4px}
.meta,.note{color:var(--ink2);font-size:13px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:16px 0}
.scroll{overflow-x:auto}
table{border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums;white-space:nowrap}
th,td{padding:6px 10px;border-bottom:1px solid var(--line);text-align:right}
th{background:var(--head);font-weight:600}
td:nth-child(-n+2),th:nth-child(-n+2){text-align:left}
tr.main td{background:var(--hl)}
svg{max-width:100%;height:auto;display:block}
ul{padding-left:20px;margin:4px 0}li{margin:3px 0}
details summary{cursor:pointer;font-weight:600}
"""


def pretty(df):
    """Strings ready to show: '+/-' as '±', missing values as '-'."""
    df = df.astype(object).where(df.notna(), "-")
    df.columns = [str(c).replace("_", " ") for c in df.columns]
    return df.map(lambda v: v.replace("+/-", "±") if isinstance(v, str) else v)


def html_table(df, highlight=True):
    """An HTML table; rows of the two compared designs are shaded."""
    df = pretty(df)
    head = "".join(f"<th>{esc(c)}</th>" for c in df.columns)
    body = []
    for row in df.itertuples(index=False):
        main_row = highlight and any(str(v) in MAIN for v in row[:3])
        body.append(f'<tr{" class=main" if main_row else ""}>' + "".join(f"<td>{esc(v)}</td>" for v in row) + "</tr>")
    return f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


def md_table(df):
    df = pretty(df)
    lines = ["| " + " | ".join(df.columns) + " |",
             "|" + "|".join(":--" if i < 2 else "--:" for i in range(len(df.columns))) + "|"]
    lines += ["| " + " | ".join(str(v).replace("|", "\\|") for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join(lines)


def narrative_html(lines):
    out, in_list = [], False
    for line in lines:
        t = line.strip()
        if not t or t.startswith("==="):
            continue
        if t.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{esc(t[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        out.append(f"<h3>{esc(t[:-1])}</h3>" if t.endswith(":") else f'<p class="note">{esc(t)}</p>')
    return "\n".join(out + (["</ul>"] if in_list else []))


def write_markdown(path, res, proc, reg_view):
    parts = ["# Run summary", "",
             f"Generated {datetime.now():%Y-%m-%d %H:%M} by analyze_runs.py. Mean ± sd over runs.", "",
             "## Results per design", "", md_table(res), "",
             "## How they got there, and how consistent the runs are", "", md_table(proc), "",
             "*column overlap*: mean Jaccard similarity of the columns used, over pairs of runs (1 = identical). "
             "*insights CV*: sd / mean of insights per run. *shrink*: gap on seen data minus gap on test set.", ""]
    if reg_view is not None:
        parts += ["## Run-level regressions: split (final) minus single", "", md_table(reg_view), ""]
    path.write_text("\n".join(parts), encoding="utf-8")


def write_html(path, runs, res, proc, reg_view, ireg_view, figs, summary_lines):
    n = runs[runs.design.isin(MAIN)].groupby(["dataset", "design"]).size()
    counts = ", ".join(f"{DS_NAME.get(ds, ds)} {des}: {k}" for (ds, des), k in n.items())
    card = lambda title, body, note="": (f'<section class="card"><h2>{esc(title)}</h2>{body}'
                                         + (f'<p class="note">{esc(note)}</p>' if note else "") + "</section>")
    sections = [card("Summary", narrative_html(summary_lines))]
    if figs.get("regression_forest.svg"):
        sections.append(card("Run-level regression", figs["regression_forest.svg"],
                             "Model per metric: y = b0 + b1·split + b2·vg (both datasets) or a difference in means "
                             "(one dataset), with HC3 robust 95% CIs. The % scale divides by the single agent's mean, "
                             "so metrics in different units share one axis. Rows with 100% for both designs show no CI."))
    if figs.get("runs_dots.svg"):
        sections.append(card("The runs behind it", figs["runs_dots.svg"]))
    sections.append(card("Results per design (mean ± sd over runs)", html_table(res),
                         "Shaded rows are the comparison: single agent vs. split system after review. "
                         "The two-agent demo saw half the data and is tested on its own half B."))
    sections.append(card("How they got there, and how consistent the runs are", html_table(proc),
                         "column overlap = mean Jaccard similarity of the columns used, over pairs of runs "
                         "(1 = identical). insights CV = sd / mean of insights per run. "
                         "shrink = gap on seen data minus gap on test set."))
    if reg_view is not None:
        sections.append(card("Run-level regressions: split (final) minus single", html_table(reg_view, False),
                             "p (permutation) is the better guide with this few runs; see the floor in the summary."))
    if figs.get("insight_regression.svg"):
        sections.append(card("Insight-level regression", figs["insight_regression.svg"]
                             + (html_table(ireg_view, False) if ireg_view is not None else "")))
    view = runs.drop(columns=["column_set", "test set"]).copy()
    for c in view.columns:
        if view[c].dtype.kind == "f":
            view[c] = view[c].round(3 if c == "cost" else 1)
    sections.append(f'<section class="card"><details><summary>Every run ({len(runs)} rows)</summary>'
                    f'{html_table(view)}</details></section>')
    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>Run Analysis</title>'
            f'<style>{PAGE_CSS}</style></head><body><main>'
            f'<h1>Single agent vs. split system</h1>'
            f'<p class="meta">Generated {datetime.now():%Y-%m-%d %H:%M} by analyze_runs.py. Runs: {esc(counts)}.</p>'
            + "\n".join(sections) + "</main></body></html>")
    path.write_text(page, encoding="utf-8")


# ---------- main ----------

def main():
    ap = argparse.ArgumentParser(description="Tables, summary and regressions over every clean-data run")
    ap.add_argument("--out", default=str(HERE / "analysis"), help="folder for the CSVs and report.txt")
    ap.add_argument("--skip-unreadable", action="store_true",
                    help="leave out runs whose final answer has no readable JSON block (default: count as 0 insights)")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 40)
    pd.set_option("display.max_colwidth", 70)

    runs, ins, issues = collect()
    if runs.empty:
        raise SystemExit("No runs found in runs_single/ or runs_split/.")

    # Runs whose final answer has no readable JSON block (e.g. an agent left unescaped quotes in it).
    bad = runs[runs.final_json_ok.eq(False)]
    bad_keys = set(zip(bad.dataset, bad.run))
    notes = []
    if bad_keys:
        names = ", ".join(f"{d}/{r}" for d, r in sorted(bad_keys))
        if args.skip_unreadable:
            keep = lambda df: [k not in bad_keys for k in zip(df.dataset, df.run)]
            runs = runs[keep(runs)].reset_index(drop=True)
            ins = ins[keep(ins)].reset_index(drop=True)
            issues = issues[keep(issues)].reset_index(drop=True) if len(issues) else issues
            notes.append(f"Left out (--skip-unreadable): {names}, whose final answer had no readable JSON block.")
        else:
            notes.append(f"{names}: the final answer's JSON block couldn't be read, so the run counts as 0 final "
                         "insights (as evaluate_single.py scores it). Rerun with --skip-unreadable to leave such "
                         "runs out.")
        say(f"Note: {notes[-1]}\n")

    say("=== Runs (one row per run and design)")
    cols = ["dataset", "design", "run", "insights", "hold_up", "hold_up_pct", "real", "real_columns",
            "focus_pct", "trap", "columns_used", "test_effect_pp", "shrink_pp", "kept", "revised", "dropped",
            "issues", "cost", "turns", "minutes"]
    view = runs[[c for c in cols if c in runs]].copy()
    for c in ("hold_up_pct", "focus_pct", "test_effect_pp", "shrink_pp", "minutes"):
        if c in view:
            view[c] = view[c].round(1)
    view["cost"] = view.cost.round(3)
    show(view.astype(object).where(view.notna(), "-"))

    res, proc = summarize(runs)
    say("\n=== Results per design (mean +/- sd over runs)")
    show(res)
    say("\n=== How they got there, and how consistent the runs are")
    show(proc)
    say("column overlap = mean Jaccard similarity of the columns used, over pairs of runs (1 = identical).\n"
        "insights CV = sd / mean of insights per run. shrink = gap on seen data minus gap on test set.")

    for ds in sorted(set(runs.dataset)):
        designs = [d for d in ["single", "split: analysts", "split: final"] if ((runs.dataset == ds) & (runs.design == d)).any()]
        say(f"\n=== {ds}: columns used in insights (runs using each column)")
        show(usage_table(runs, ds, designs)[0])
        for d in MAIN:
            if ((runs.dataset == ds) & (runs.design == d)).any():
                table, one_off, total = recurring(ins, ds, d)
                say(f"\n{ds} / {d}: most repeated findings (same columns in the group), "
                    f"{one_off} of {total} distinct findings appear in only one run")
                show(table)
        if len(issues):
            say(f"\n=== {ds}: columns named in data issues (runs reporting each)")
            per = {d: issue_columns(issues, ds, d) for d in MAIN}
            n = {d: int(((runs.dataset == ds) & (runs.design == d)).sum()) for d in MAIN}
            cols_ = sorted({c for d in MAIN for s in per[d].values() for c in s})
            table = pd.DataFrame([{"column": c, **{d: f"{sum(c in s for s in per[d].values())}/{n[d]}" for d in MAIN}}
                                  for c in cols_])
            show(table)

    reg = run_regressions(runs)
    reg_view = None
    say("\n=== Run-level regressions: split (final) minus single")
    if len(reg):
        reg_view = reg.copy()
        reg_view["95% CI"] = [f"[{lo:g}, {hi:g}]" if np.isfinite(lo) else "-"
                              for lo, hi in zip(reg_view.ci_low, reg_view.ci_high)]
        for c in ("single", "split", "difference"):
            reg_view[c] = reg_view[c].map(lambda v: f"{v:g}")
        for c in ("p (t, HC3)", "p (permutation)"):
            reg_view[c] = reg_view[c].map(fmt_p)
        reg_view = reg_view[["outcome", "scope", "runs", "single", "split", "difference", "95% CI",
                             "p (t, HC3)", "p (permutation)"]]
        show(reg_view)
        say("'both datasets': y = b0 + b1*split + b2*vg, difference = b1. Per dataset: difference in means.")
    else:
        say("(needs runs of both designs)")

    ireg = insight_regressions(ins)
    ireg_view = None
    say("\n=== Insight-level regressions (linear probability, SEs clustered by run): single and split final")
    if len(ireg):
        ireg_view = ireg.copy()
        if "p" in ireg_view:
            ireg_view["p"] = ireg_view.p.map(fmt_p)
        for c in ("insights", "runs (clusters)"):
            if c in ireg_view:
                ireg_view[c] = ireg_view[c].map(lambda v: "" if pd.isna(v) else int(v))
        ireg_view = ireg_view.astype(object).where(ireg_view.notna(), "")
        show(ireg_view)
        say("An estimate is the change in the probability (0-1) that an insight holds up (or is real) per unit\n"
            "of the term, holding the others fixed.")

    start = len(_lines)
    narrative(runs, ins, issues, reg, notes)
    summary_lines = _lines[start:]

    runs.assign(column_set=runs.column_set.map(lambda s: ", ".join(sorted(s)))).to_csv(out / "runs.csv", index=False)
    ins.to_csv(out / "insights.csv", index=False)
    res.merge(proc, on=["dataset", "design", "runs"]).to_csv(out / "summary.csv", index=False)
    issues.to_csv(out / "issues.csv", index=False)
    reg.to_csv(out / "regression_runs.csv", index=False)
    ireg.to_csv(out / "regression_insights.csv", index=False)
    (out / "report.txt").write_text("\n".join(_lines) + "\n", encoding="utf-8")

    figs = {"regression_forest.svg": fig_forest(reg) if len(reg) else None,
            "runs_dots.svg": fig_runs(runs),
            "insight_regression.svg": fig_insight(ireg)}
    for name, svg in figs.items():
        if svg:
            (out / name).write_text(svg, encoding="utf-8")
    write_markdown(out / "summary.md", res, proc, reg_view)
    write_html(out / "report.html", runs, res, proc, reg_view, ireg_view, figs, summary_lines)
    print(f"\nSaved to {out}:\n"
          f"  report.html   the readable report: summary, diagrams and tables (open in a browser)\n"
          f"  summary.md    the summary tables as Markdown (VS Code: Ctrl+Shift+V to preview)\n"
          f"  {', '.join(n for n, s in figs.items() if s)}   the diagrams on their own\n"
          f"  runs.csv, insights.csv, summary.csv, issues.csv, regression_runs.csv, regression_insights.csv, report.txt")


if __name__ == "__main__":
    main()
