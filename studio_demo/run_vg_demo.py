"""
The video game demo in one command (Mac, Windows or Linux):

    python run_vg_demo.py

1. An analyst agent mines data/vg_games.csv (half A of data/vgsales.csv) for
   insights about which genres and platforms produce hits.
2. A reviewer agent critiques them: keep, revise or drop.
3. evaluate_vg.py checks every insight on the hidden half (holdout/).

Same machinery as run_demo.py (the songs demo), with its own prompts
(prompts/vg_analyst.md, prompts/vg_reviewer.md) and its own output folder.
Results land in runs_vg/<timestamp>/:

    vg_analyst/   session_log.jsonl, report.md (its answer), code.md (what it ran)
    vg_reviewer/  the same

Settings (environment variables), as in run_demo.py:
    MODEL   default claude-haiku-5-5 (cheap)
    BUDGET  default 0.30, the hard dollar cap per agent
"""

import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from run_demo import run_agent

HERE = Path(__file__).resolve().parent


def main():
    claude = shutil.which("claude")
    if not claude:
        sys.exit("Can't find the `claude` command. Install Claude Code and log in first.")
    if not (HERE / "data" / "vg_games.csv").exists():
        subprocess.run([sys.executable, str(HERE / "make_vg_data.py")], check=True)

    out = HERE / "runs_vg" / datetime.now().strftime("%Y%m%d-%H%M%S")
    # The agents see the files under the plain names their prompts use.
    data = [(HERE / "data" / "vg_games.csv", "vgsales.csv"),
            (HERE / "data" / "vg_codebook.md", "codebook.md")]

    run_agent(claude, "vg_analyst", data, out)
    run_agent(claude, "vg_reviewer", data + [(out / "vg_analyst" / "report.md", "analyst_report.md"),
                                             (out / "vg_analyst" / "code.md", "analyst_code.md")], out)
    print()
    subprocess.run([sys.executable, str(HERE / "evaluate_vg.py"), str(out)])


if __name__ == "__main__":
    main()
