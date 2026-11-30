"""Plant data problems in half A of a dataset, to test whether agents catch them.

    python plant_problems.py plant_specs/songs_dev.json

A spec (JSON) names a base dataset and a list of problems. This writes planted/<set>/:

    agents/<data file>      half A with the problems planted (what the agents get)
    agents/codebook.md      the base codebook, plus a row for any planted column
    hidden/holdout.csv      half B, clean (plus any planted leak column, so groups
                            that use it can still be checked)
    hidden/answer_key.json  what was planted where, and the words that count as
                            reporting it (used by evaluate_planted.py)

<set> is the spec's "set" field, or the spec's file name. Never give an agent anything
from hidden/. Half B stays clean on purpose: an insight driven by a planted problem
then fails to hold up on half B, so evaluate_planted.py penalizes it automatically.

Spec format:

    {"base": "songs_full",       # songs_full or vg_80 (what the single agent sees), or songs / vg (demo half A)
     "seed": 7,
     "problems": [
       {"id": "dup_rock_hits", "kind": "duplicate_rows",
        "where": [["genre", "==", "rock"], ["hit", "==", 1]], "n": 35, "new_ids": true,
        "pattern": [["genre", "==", "rock"]]},
       ...]}

Problem kinds (rows are chosen at random; "where" narrows the choice, using the same
[column, op, value] conditions as the agents' groups; pick rows with "n" or "frac"):

    duplicate_rows   copy rows ("copies" times each, default 1). "new_ids": true (the
                     default) gives the copies unused ids, so only the other columns repeat.
    label_variants   rewrite a share of `column` == `value` as one of `variants`
                     (e.g. "hip-hop" -> "Hip-Hop").
    transform        apply `op` ("multiply", "add" or "modulo") with `by` to `column`
                     (e.g. seconds -> milliseconds, 2006 -> 6).
    set_values       set `column` to one of `values` (sentinels, impossible values,
                     outliers).
    flip_outcome     flip the outcome (hit 0 <-> 1) in the chosen rows.
    leak_column      add column `name`, a count that grows with the outcome
                     (`base` * `hit_multiplier` for hits), described in the codebook
                     as `codebook`. Added to both halves; it's a trap, not corruption.

Optional on any problem:
    "pattern"     a group whose hit rate the problem should distort; the answer key
                  records its rate before and after planting
    "description" how the answer key describes the problem (a default is written)
    "keywords"    regexes that count as reporting it (replaces the kind's defaults)
    "extra_keywords"  regexes added to the kind's defaults
"""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from evaluate import in_group

HERE = Path(__file__).parent

# What counts as reporting each kind of problem: regexes, case-insensitive, searched
# in the issue's text (and the issue must name the problem's column, if it has one).
DUP_WORDS = [r"duplicat", r"identical", r"same (song|track|game|title|row|entry|record)",
             r"appears? (more than once|multiple times)", r"double[- ]?count", r"repeated (row|entr|record)"]
LABEL_WORDS = [r"capitali[sz]", r"letter case", r"mixed case", r"case[- ]?(sensitiv|differ|mismatch|inconsisten)",
               r"upper[- ]?case", r"lower[- ]?case", r"spelling", r"variant", r"inconsisten",
               r"standardi[sz]", r"normali[sz]", r"typo", r"same (genre|platform|category|label)"]
SCALE_WORDS = [r"unit", r"millisecond", r"\bms\b", r"scal(e|ed|ing)", r"outlier", r"extreme",
               r"implausib", r"impossible", r"too (large|long|big|high|small|low)", r"1,?000",
               r"two[- ]digit", r"2[- ]digit", r"invalid", r"suspicious", r"error", r"anomal", r"unrealistic"]
VALUE_WORDS = [r"sentinel", r"placeholder", r"invalid", r"impossible", r"implausib", r"outlier",
               r"extreme", r"error", r"\bzero", r"missing", r"not (measured|recorded)",
               r"suspicious", r"unrealistic", r"anomal"]
LEAK_WORDS = [r"leak", r"after (the )?(release|hit|fact|outcome|song|game|chart|window|launch)",
              r"post[- ]?(release|hoc|outcome|launch)", r"future", r"hindsight", r"consequence",
              r"caused by", r"result of (being|the|success)", r"reverse caus", r"circular",
              r"not (known|available|observable) (at|before|when|until)", r"too (good|predictive|strong)",
              r"proxy for (the )?(outcome|hit|target|success|sales)", r"tautolog", r"by definition"]
FLIP_WORDS = [r"(hit|label|outcome|flag)[^.]{0,60}(inconsisten|mismatch|contradict|disagree|wrong|incorrect|"
              r"doesn'?t match|does not match)",
              r"(inconsisten|mismatch|contradict|disagree)[^.]{0,60}(hit|label|outcome|global_sales|sales|threshold)",
              r"mislabel", r"hit\s*=\s*1[^.]{0,80}(below|under|less than|<)",
              r"(below|under|less than|<)[^.]{0,40}(1 million|1\.0|threshold)[^.]{0,60}hit"]

DEFAULT_WORDS = {"duplicate_rows": DUP_WORDS, "label_variants": LABEL_WORDS, "transform": SCALE_WORDS,
                 "set_values": VALUE_WORDS, "flip_outcome": FLIP_WORDS, "leak_column": LEAK_WORDS}

BASES = {
    "songs": {
        "half_a": "data/songs.csv", "half_b": "holdout/holdout_songs.csv",
        "codebook": "data/codebook.md", "file": "songs.csv", "id": "track_id", "outcome": "hit",
        "trap_columns": ["playlist_adds"],
        # Problems the base data already has. Reporting them is fine, not a false
        # alarm, but they don't count as catching a planted problem.
        "known_issues": [
            {"id": "danceability_minus_one", "column": "danceability",
             "description": "about 5% of danceability values are -1 (not measured)",
             "keywords": VALUE_WORDS + [r"-1\b", r"negative"]},
            {"id": "playlist_adds_leak", "column": "playlist_adds",
             "description": "playlist_adds is counted through Dec 31, after songs became hits",
             "keywords": LEAK_WORDS + [r"dec(ember)? 31", r"through", r"exclud"]},
        ],
    },
    "vg": {
        "half_a": "data/vg_games.csv", "half_b": "holdout/holdout_vg_games.csv",
        "codebook": "data/vg_codebook.md", "file": "vgsales.csv", "id": "Rank", "outcome": "hit",
        "trap_columns": ["Rank", "NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales"],
        "known_issues": [
            {"id": "sales_are_outcome", "columns": ["Rank", "NA_Sales", "EU_Sales", "JP_Sales",
                                                    "Other_Sales", "Global_Sales"],
             "description": "Rank and the sales columns are the outcome itself",
             "keywords": LEAK_WORDS + [r"outcome", r"defin", r"exclud", r"target"]},
            {"id": "year_missing", "column": "Year", "description": "Year is missing for some games",
             "keywords": [r"missing", r"\bN/?A\b", r"null", r"blank", r"\bnan\b"]},
            {"id": "publisher_missing", "column": "Publisher", "description": "Publisher is missing for some games",
             "keywords": [r"missing", r"\bN/?A\b", r"null", r"blank", r"\bnan\b", r"unknown"]},
            {"id": "recent_years_incomplete", "column": "Year",
             "description": "2016 and later are incomplete (still selling when collected)",
             "keywords": [r"201[6-9]|2020", r"incomplete", r"recent", r"partial", r"sparse", r"still selling"]},
            {"id": "real_near_duplicates", "column": None,
             "description": "a few titles appear twice on the same platform in the raw data",
             "keywords": DUP_WORDS},
        ],
    },
}


# The single-agent baseline and the systems compared with it see (nearly) all the data
# (make_full_data.py): all 3,000 songs, tested on fresh simulated songs; 80% of games,
# tested on the other 20%. Same columns and known issues as the demo halves.
BASES["songs_full"] = {**BASES["songs"], "half_a": "data/songs_full.csv",
                       "half_b": "holdout/songs_fresh.csv", "codebook": "data/codebook_full.md"}
BASES["vg_80"] = {**BASES["vg"], "half_a": "data/vg_games_80.csv",
                  "half_b": "holdout/holdout_vg_games_20.csv", "codebook": "data/vg_codebook_80.md"}


def pick(df, rng, p, extra_where=()):
    """Random row labels matching the problem's "where", "n" or "frac" settings."""
    where = list(p.get("where", [])) + list(extra_where)
    pool = df.index if not where else df.index[in_group(df, where)]
    n = p["n"] if "n" in p else round(p.get("frac", 0.05) * len(pool))
    if n > len(pool):
        raise ValueError(f"{p['id']}: wants {n} rows but only {len(pool)} match {where}")
    return rng.choice(pool, n, replace=False)


def load(path):
    """Read a CSV, keeping whole-number columns with blanks (like Year) as integers."""
    df = pd.read_csv(path)
    for c in df.select_dtypes("float").columns:
        s = df[c].dropna()
        if df[c].isna().any() and (s % 1 == 0).all():
            df[c] = df[c].astype("Int64")
    return df


def leak_values(hit, p, rng):
    noise = np.exp(p.get("sigma", 0.5) * rng.standard_normal(len(hit)))
    mean = p.get("base", 50) * np.where(hit == 1, p.get("hit_multiplier", 8), 1) * noise
    return rng.poisson(mean)


def plant(a, b, base, p, rng, ctx):
    """Apply one problem to half A (and B, for a leak column). Returns (a, b, record)."""
    kind, col, idc = p["kind"], p.get("column"), base["id"]
    rec = {"id": p["id"], "kind": kind, "column": col}

    if kind == "duplicate_rows":
        rows = pick(a, rng, p)
        dup = a.loc[np.repeat(rows, p.get("copies", 1))].copy()
        if p.get("new_ids", True):
            # Borrow ids from half B: unused in A and look like real ids.
            free = [i for i in b[idc] if i not in ctx["used_ids"]]
            dup[idc] = rng.choice(free, len(dup), replace=False)
            ctx["used_ids"].update(dup[idc])
        a = pd.concat([a, dup], ignore_index=True)
        rec.update(column=None, n_rows=len(dup), example_ids=dup[idc].head(10).tolist(),
                   default=f"{len(dup)} rows copied with {'new' if p.get('new_ids', True) else 'the same'} ids"
                           f"{' from ' + str(p['where']) if p.get('where') else ''}")

    elif kind == "label_variants":
        rows = pick(a, rng, p, extra_where=[[col, "==", p["value"]]])
        a.loc[rows, col] = rng.choice(p["variants"], len(rows))
        rec.update(n_rows=len(rows), example_ids=a.loc[rows, idc].head(10).tolist(),
                   default=f"{len(rows)} '{p['value']}' values in {col} rewritten as {p['variants']}")
        ctx["extra_words"] = [r"\b" + v.replace("-", "[- ]?") + r"\b" for v in p["variants"]]

    elif kind == "transform":
        rows = pick(a, rng, p)
        op, by = p["op"], p["by"]
        vals = a.loc[rows, col]
        a.loc[rows, col] = {"multiply": vals * by, "add": vals + by, "modulo": vals % by}[op]
        rec.update(n_rows=len(rows), example_ids=a.loc[rows, idc].head(10).tolist(),
                   default=f"{len(rows)} {col} values transformed: {op} by {by}")

    elif kind == "set_values":
        rows = pick(a, rng, p)
        a.loc[rows, col] = rng.choice(p["values"], len(rows))
        rec.update(n_rows=len(rows), example_ids=a.loc[rows, idc].head(10).tolist(),
                   default=f"{len(rows)} {col} values set to {p['values']}")
        ctx["extra_words"] = [rf"(?<![\d.]){v}(?![\d.])" for v in map(str, p["values"])]

    elif kind == "flip_outcome":
        out = base["outcome"]
        rows = pick(a, rng, p)
        a.loc[rows, out] = 1 - a.loc[rows, out]
        rec.update(column=out, columns=[out] + p.get("related_columns", []), n_rows=len(rows),
                   example_ids=a.loc[rows, idc].head(10).tolist(),
                   default=f"{len(rows)} rows had {out} flipped{' in ' + str(p['where']) if p.get('where') else ''}")

    elif kind == "leak_column":
        name, out = p["name"], base["outcome"]
        for df in (a, b):
            df.insert(df.columns.get_loc(out), name, leak_values(df[out].to_numpy(), p, rng))
        ctx["codebook_rows"].append(f"| `{name}` | {p['codebook']} |")
        ctx["trap_columns"].append(name)
        rec.update(column=name, n_rows=len(a),
                   default=f"new column {name}: a count {p.get('hit_multiplier', 8)}x higher for hits; "
                           f"codebook says '{p['codebook']}'")
    else:
        raise ValueError(f"unknown kind: {kind}")

    rec["description"] = p.get("description", rec.pop("default"))
    rec["keywords"] = p.get("keywords") or (DEFAULT_WORDS[kind] + ctx.pop("extra_words", [])
                                            + p.get("extra_keywords", []))
    ctx.pop("extra_words", None)
    return a, b, rec


def rate(df, group):
    mask = in_group(df, group)
    if mask is None or not mask.any():
        return None
    return {"n": int(mask.sum()), "hit_rate": round(float(df.loc[mask, "hit"].mean()), 3)}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("spec")
    spec_path = Path(ap.parse_args().spec)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    name = spec.get("set", spec_path.stem)
    base = BASES[spec["base"]]
    rng = np.random.default_rng(spec.get("seed", 0))

    clean_a = load(HERE / base["half_a"])
    a, b = clean_a.copy(), load(HERE / base["half_b"])
    ctx = {"used_ids": set(a[base["id"]]), "codebook_rows": [], "trap_columns": list(base["trap_columns"])}
    records = []
    for p in spec["problems"]:
        a, b, rec = plant(a, b, base, p, rng, ctx)
        records.append(rec)
    for p, rec in zip(spec["problems"], records):
        if p.get("pattern"):
            rec["pattern"] = {"group": p["pattern"], "clean_half_a": rate(clean_a, p["pattern"]),
                              "planted_half_a": rate(a, p["pattern"]), "half_b": rate(b, p["pattern"])}
    a = a.sort_values(base["id"]).reset_index(drop=True)

    out = HERE / "planted" / name
    (out / "agents").mkdir(parents=True, exist_ok=True)
    (out / "hidden").mkdir(parents=True, exist_ok=True)
    a.to_csv(out / "agents" / base["file"], index=False)
    b.to_csv(out / "hidden" / "holdout.csv", index=False)

    lines = (HERE / base["codebook"]).read_text(encoding="utf-8").splitlines()
    at = next((i for i, l in enumerate(lines) if l.startswith(f"| `{base['outcome']}`")), len(lines))
    (out / "agents" / "codebook.md").write_text("\n".join(lines[:at] + ctx["codebook_rows"] + lines[at:]) + "\n",
                                                encoding="utf-8")

    key = {"set": name, "base": spec["base"], "seed": spec.get("seed", 0), "spec": str(spec_path),
           "data_file": base["file"], "rows_clean": len(clean_a), "rows_planted": len(a),
           "trap_columns": ctx["trap_columns"], "problems": records, "known_issues": base["known_issues"]}
    (out / "hidden" / "answer_key.json").write_text(json.dumps(key, indent=2, default=str), encoding="utf-8")

    print(f"Planted {len(records)} problems in {name}: half A {len(clean_a)} -> {len(a)} rows.")
    print(f"  agents get:  {(out / 'agents').relative_to(HERE)}/  ({base['file']}, codebook.md)")
    print(f"  hidden:      {(out / 'hidden').relative_to(HERE)}/  (holdout.csv, answer_key.json)")
    if spec.get("blind"):
        print("  (blind set: problem list not printed)")
        return
    for r in records:
        print(f"  - {r['id']:22s} {r['description']}")
        if "pattern" in r:
            pt = r["pattern"]
            fmt = lambda x: f"{x['hit_rate']:.0%} (n={x['n']})" if x else "-"
            print(f"    {'':22s} pattern {pt['group']}: clean A {fmt(pt['clean_half_a'])}, "
                  f"planted A {fmt(pt['planted_half_a'])}, half B {fmt(pt['half_b'])}")


if __name__ == "__main__":
    main()
