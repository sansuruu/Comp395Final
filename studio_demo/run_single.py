"""
Single-agent baseline: one agent does the whole task (check the data, explore, review
its own insights, report), instead of an analyst followed by a reviewer.

    python run_single.py songs                 # all 3,000 songs
    python run_single.py vg                    # 80% of the games
    python run_single.py songs_dev             # a planted set (planted/<set>/agents/)
    python run_single.py songs --repeat 3      # several runs in a row
    python run_single.py songs --dry-run       # show what would run; no agent, no cost

The agent sees (nearly) every data point and is told to use every row and column:
    songs  all 3,000 songs (data/songs_full.csv); tested on 3,000 fresh simulated songs
    vg     80% of the games, split by title (data/vg_games_80.csv); tested on the other 20%
make_full_data.py makes these files (run automatically if they're missing). The test
sets never go in.

Fair comparison: same MODEL, and the same TOTAL budget the two-agent baseline spends
(2 agents x BUDGET, so $0.60 by default). Override with TOTAL_BUDGET.

Output:
    clean data:   runs_single/<songs|vg>/<timestamp>/single_<base>/   scored by evaluate_single.py
    planted set:  runs_planted/<set>/single/<timestamp>/single_<base>/ scored by evaluate_planted.py
each with session_log.jsonl, report.md, code.md, and meta.json in the run folder.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import make_full_data as full
import run_demo
from run_demo import run_agent

HERE = Path(__file__).resolve().parent
TOTAL_BUDGET = os.environ.get("TOTAL_BUDGET", f"{2 * float(run_demo.BUDGET):.2f}")

# What the agent gets, under the plain names its prompt uses.
CLEAN = {
    "songs": [(full.SONGS_FULL, "songs.csv"), (full.SONGS_CODEBOOK, "codebook.md")],
    "vg": [(full.VG_80, "vgsales.csv"), (full.VG_CODEBOOK, "codebook.md")],
}
# Prompt for each base dataset (planted sets name their base in the answer key).
PROMPT = {"songs": "single_songs", "songs_full": "single_songs", "vg": "single_vg", "vg_80": "single_vg"}


def plan(dataset):
    """(base, files for the agent, output parent folder, meta) for a dataset name."""
    if dataset in CLEAN:
        if not all(src.exists() for src, _ in CLEAN[dataset]):
            full.main()
        return dataset, CLEAN[dataset], HERE / "runs_single" / dataset, {"dataset": dataset}
    folder = HERE / "planted" / dataset
    key_path = folder / "hidden" / "answer_key.json"
    if not key_path.exists():
        sys.exit(f"Unknown dataset '{dataset}': use songs, vg, or a set in planted/ "
                 f"(make one with plant_problems.py).")
    # The runner reads the key only for the base name; the agent never sees hidden/.
    base = json.loads(key_path.read_text(encoding="utf-8"))["base"]
    files = [(p, p.name) for p in sorted((folder / "agents").iterdir())]
    return base, files, HERE / "runs_planted" / dataset / "single", {"set": dataset}


def main():
    ap = argparse.ArgumentParser(description="Single-agent baseline")
    ap.add_argument("dataset", help="songs, vg, or a planted set name")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    base, files, parent, meta = plan(args.dataset)
    role = PROMPT[base]
    meta.update(design="single", final=role, model=run_demo.MODEL, budget_usd=float(TOTAL_BUDGET))

    if args.dry_run:
        print(f"role/prompt: prompts/{role}.md   model: {run_demo.MODEL}   budget: ${TOTAL_BUDGET}")
        for src, name in files:
            print(f"  {Path(src).relative_to(HERE)}  ->  {name}")
        print(f"output: {parent.relative_to(HERE)}/<timestamp>/{role}/")
        print(f"meta.json: {json.dumps(meta)}")
        return

    claude = shutil.which("claude")
    if not claude:
        sys.exit("Can't find the `claude` command. Install Claude Code and log in first.")
    run_demo.BUDGET = TOTAL_BUDGET  # run_agent reads the cap from here

    outs = []
    for _ in range(args.repeat):
        out = parent / datetime.now().strftime("%Y%m%d-%H%M%S")
        while out.exists():  # two quick runs in the same second
            out = out.with_name(out.name + "b")
        out.mkdir(parents=True)
        (out / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        run_agent(claude, role, files, out)
        outs.append(str(out))

    print()
    scorer = "evaluate_single.py" if args.dataset in CLEAN else "evaluate_planted.py"
    subprocess.run([sys.executable, str(HERE / scorer), *outs])


if __name__ == "__main__":
    main()
