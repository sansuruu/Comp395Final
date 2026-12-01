"""
Split system: two analysts and a reviewer, each a separate agent, with the work AND the
data split between them. Compared against the single-agent baseline (run_single.py).

    python run_split.py songs                 # all 3,000 songs, split as below
    python run_split.py vg                    # the 80% of games, split as below
    python run_split.py songs_dev             # a planted set (planted/<set>/agents/)
    python run_split.py songs --repeat 3      # several runs in a row
    python run_split.py songs --dry-run       # build the input files and show the plan; no agents, no cost

The data the single agent sees (make_full_data.py, or a planted set) is split in two
halves at random (songs by track, games by title, seed 2026):
    first half   -> analyst 1 and analyst 2, each given ONLY its own columns (+ hit)
    second half  -> the reviewer, given every column either analyst had (+ hit), plus
                    both analysts' report.md and code.md
Together they see the same rows the single agent sees, and every column except the
ones excluded on purpose (see SPLIT).

Columns (SPLIT below):
    analyst1   listed explicitly
    shared     both analysts get them (an id, and columns needed by both)
    exclude    no agent gets them (for games: Rank and the sales columns, which ARE
               the outcome: hit = Global_Sales >= 1)
    analyst2   everything else, so no column is lost, including ones a planted
               set adds that we don't know about

Same agents (prompts) for both datasets, one per role:
    prompts/split_<songs|vg>_analyst1.md, _analyst2.md, _reviewer.md
The reviewer's prompt is the demo's reviewer prompt, changed only where it has to be:
two reports instead of one, and its data is the other half.

Budget: the single agent's total (TOTAL_BUDGET, default 2 x BUDGET = $0.60) split
evenly over the three agents. The input files each agent got are kept in inputs/.

Output:
    clean data:   runs_split/<songs|vg>/<timestamp>/     scored by evaluate_single.py
    planted set:  runs_planted/<set>/split/<timestamp>/  scored by evaluate_planted.py
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

import make_full_data as full
import run_demo
from plant_problems import load
from run_demo import run_agent

HERE = Path(__file__).resolve().parent
TOTAL_BUDGET = float(os.environ.get("TOTAL_BUDGET", 2 * float(run_demo.BUDGET)))
SEED = 2026

# Who looks at what. Every agent also gets the outcome `hit`. Analyst 2 gets every
# column not in analyst1, shared or exclude.
SPLIT = {
    "songs": {"file": "songs.csv", "split_by": "track_id",
              "source": (full.SONGS_FULL, full.SONGS_CODEBOOK),
              # analyst 1: the song itself
              "analyst1": ["duration_sec", "tempo_bpm", "key", "danceability", "energy", "mode"],
              # analyst 2 (the rest): major_label, featured_artist, explicit, artist_followers,
              # release_month, release_day, playlist_adds. genre is shared because explicit's
              # effect depends on it.
              "shared": ["track_id", "genre"],
              "exclude": []},
    "vg": {"file": "vgsales.csv", "split_by": "Name",
           "source": (full.VG_80, full.VG_CODEBOOK),
           # analyst 1: what the game is
           "analyst1": ["Genre"],
           # analyst 2 (the rest): Publisher, Year
           "shared": ["Name", "Platform"],
           # the outcome itself; no agent gets these
           "exclude": ["Rank", "NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales"]},
}
BASE = {"songs": "songs", "songs_full": "songs", "vg": "vg", "vg_80": "vg"}


def halves(df, key):
    """Split rows in two at random, keeping rows that share `key` together."""
    keys = df[key].unique()
    first = set(np.random.default_rng(SEED).choice(keys, len(keys) // 2, replace=False))
    mask = df[key].isin(first)
    return df[mask], df[~mask]


def subset_codebook(text, cols, n):
    """The codebook with only `cols` in its table, and the row count set to n."""
    out = []
    for line in text.splitlines():
        m = re.match(r"\| `([^`]+)` \|", line)
        if m and m.group(1) not in cols:
            continue
        line = re.sub(r"^[\d,]+ (songs|video games)", f"{n:,} \\1", line)
        out.append(line)
        if line.startswith("# Codebook"):
            out += ["", "This file holds only some of the dataset's columns: the ones listed below."]
    return "\n".join(out) + "\n"


def columns(cfg, all_cols):
    """{role: columns} in file order; analyst 2 gets whatever isn't assigned elsewhere."""
    a1, shared, excl = set(cfg["analyst1"]), set(cfg["shared"]), set(cfg["exclude"])
    a2 = {c for c in all_cols if c not in a1 | shared | excl | {"hit"}}
    sets = {"analyst1": a1 | shared, "analyst2": a2 | shared, "reviewer": a1 | a2 | shared}
    return {r: [c for c in all_cols if c in s or c == "hit"] for r, s in sets.items()}


def prepare(cfg, data_path, codebook_path, inputs):
    """Write each agent's data file and codebook into `inputs`; return {role: [(src, name)]}."""
    df = load(data_path)
    codebook = codebook_path.read_text(encoding="utf-8")
    first, second = halves(df, cfg["split_by"])
    inputs.mkdir(parents=True, exist_ok=True)
    cols = columns(cfg, list(df.columns))
    plan = {}
    for role, rows in [("analyst1", first), ("analyst2", first), ("reviewer", second)]:
        keep = cols[role]
        rows[keep].to_csv(inputs / f"{role}.csv", index=False)
        (inputs / f"{role}_codebook.md").write_text(subset_codebook(codebook, keep, len(rows)), encoding="utf-8")
        plan[role] = [(inputs / f"{role}.csv", cfg["file"]), (inputs / f"{role}_codebook.md", "codebook.md")]
    return plan


def source(dataset):
    """(base, data file, codebook, output parent, meta) for a dataset name."""
    if dataset in ("songs", "vg"):
        data_path, codebook = SPLIT[dataset]["source"]
        if not data_path.exists():
            full.main()
        return dataset, data_path, codebook, HERE / "runs_split" / dataset, {"dataset": dataset}
    folder = HERE / "planted" / dataset
    key_path = folder / "hidden" / "answer_key.json"
    if not key_path.exists():
        sys.exit(f"Unknown dataset '{dataset}': use songs, vg, or a set in planted/.")
    key = json.loads(key_path.read_text(encoding="utf-8"))  # runner only; agents never see hidden/
    base = BASE[key["base"]]
    return (base, folder / "agents" / key["data_file"], folder / "agents" / "codebook.md",
            HERE / "runs_planted" / dataset / "split", {"set": dataset})


def main():
    ap = argparse.ArgumentParser(description="Split system: 2 analysts + 1 reviewer")
    ap.add_argument("dataset", help="songs, vg, or a planted set name")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    base, data_path, codebook, parent, meta = source(args.dataset)
    cfg = SPLIT[base]
    roles = {r: f"split_{base}_{r}" for r in ("analyst1", "analyst2", "reviewer")}
    each = f"{TOTAL_BUDGET / 3:.2f}"
    meta.update(design="split", final=roles["reviewer"], analysts=[roles["analyst1"], roles["analyst2"]],
                issue_sources=[roles["analyst1"], roles["analyst2"]],
                model=run_demo.MODEL, budget_usd=TOTAL_BUDGET, budget_per_agent_usd=float(each))

    if args.dry_run:
        out = HERE / "runs_split" / "_dry_run"
        plan = prepare(cfg, data_path, codebook, out / "inputs")
        print(f"model {run_demo.MODEL}, ${each} per agent (${TOTAL_BUDGET:.2f} total)")
        for r, files in plan.items():
            d = pd.read_csv(files[0][0])
            print(f"  {roles[r]:24s} {len(d):6d} rows  columns: {', '.join(d.columns)}")
        print(f"  (+ reviewer gets analyst1/2 report.md and code.md)")
        print(f"input files written to {out.relative_to(HERE)}/inputs/ ; runs would go to {parent.relative_to(HERE)}/")
        return

    claude = shutil.which("claude")
    if not claude:
        sys.exit("Can't find the `claude` command. Install Claude Code and log in first.")
    run_demo.BUDGET = each  # run_agent reads the per-agent cap from here

    outs = []
    for _ in range(args.repeat):
        out = parent / datetime.now().strftime("%Y%m%d-%H%M%S")
        while out.exists():
            out = out.with_name(out.name + "b")
        out.mkdir(parents=True)
        (out / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        plan = prepare(cfg, data_path, codebook, out / "inputs")

        a1, a2, rv = roles["analyst1"], roles["analyst2"], roles["reviewer"]
        run_agent(claude, a1, plan["analyst1"], out)
        run_agent(claude, a2, plan["analyst2"], out)
        run_agent(claude, rv, plan["reviewer"] + [
            (out / a1 / "report.md", "analyst1_report.md"), (out / a1 / "code.md", "analyst1_code.md"),
            (out / a2 / "report.md", "analyst2_report.md"), (out / a2 / "code.md", "analyst2_code.md")], out)
        outs.append(str(out))

    print()
    scorer = "evaluate_single.py" if args.dataset in ("songs", "vg") else "evaluate_planted.py"
    subprocess.run([sys.executable, str(HERE / scorer), *outs])


if __name__ == "__main__":
    main()
