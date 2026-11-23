"""
The whole demo in one command (Mac, Windows or Linux):

    python run_demo.py

1. An analyst agent mines data/songs.csv for insights.
2. A reviewer agent critiques them: keep, revise or drop.
3. evaluate.py checks every insight on the hidden half (holdout/).

Each agent runs in a fresh, empty temporary folder that holds only the files it
needs. The hidden half never goes in. Results land in runs/<timestamp>/:

    analyst/   session_log.jsonl, report.md (its answer), code.md (what it ran)
    reviewer/  the same

Settings (environment variables):
    MODEL   default claude-haiku-5-5 (cheap)
    BUDGET  default 0.30, the hard dollar cap per agent
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = os.environ.get("MODEL", "claude-haiku-5-5")
BUDGET = os.environ.get("BUDGET", "0.30")
TOOLS = "Read,Bash,Write,Edit,Glob,Grep"


def run_agent(claude, role, files, out):
    """Run one agent headless in a fresh folder holding only `files`."""
    folder = out / role
    folder.mkdir(parents=True)
    # Keep the agent from loading your own CLAUDE.md, memory, hooks and plugins.
    # --bare needs an API key; with a Claude login (e.g. a Team seat) use --safe-mode.
    clean = "--bare" if os.environ.get("ANTHROPIC_API_KEY") else "--safe-mode"
    cmd = [claude, "-p", clean, "--model", MODEL, "--max-budget-usd", BUDGET,
           "--no-session-persistence", "--allowedTools", TOOLS,
           "--output-format", "stream-json", "--verbose"]
    prompt = (HERE / "prompts" / f"{role}.md").read_text(encoding="utf-8")

    print(f"[{role}] model={MODEL} cap=${BUDGET}", flush=True)
    work = Path(tempfile.mkdtemp(prefix=f"{role}_"))
    try:
        for src, name in files:
            shutil.copy(src, work / name)
        with open(folder / "session_log.jsonl", "wb") as f:
            # The prompt goes in on stdin, which avoids quoting problems on Windows.
            done = subprocess.run(cmd, cwd=work, input=prompt.encode("utf-8"), stdout=f)
        if done.returncode:
            print(f"  the {role} exited with an error; see {folder / 'session_log.jsonl'}")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    summarize(folder)


def summarize(folder):
    """Turn the session log into report.md (final answer) and code.md (what it ran)."""
    lines = (folder / "session_log.jsonl").read_text(encoding="utf-8").splitlines()
    events = []
    for line in lines:
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            pass  # e.g. an error message instead of JSON
    result = next((e for e in reversed(events) if e.get("type") == "result"), {})
    (folder / "report.md").write_text(result.get("result") or "(no final answer)\n", encoding="utf-8")

    steps = []
    for e in events:
        if e.get("type") != "assistant":
            continue
        for c in e["message"].get("content", []):
            if c.get("type") != "tool_use":
                continue
            inp = c.get("input", {})
            if c["name"] == "Bash":
                steps.append(f"### Ran\n\n```bash\n{inp.get('command', '')}\n```\n")
            elif c["name"] == "Write":
                name = Path(inp.get("file_path", "file")).name
                steps.append(f"### Wrote `{name}`\n\n```\n{inp.get('content', '')}\n```\n")
    (folder / "code.md").write_text("\n".join(steps) or "(no commands)\n", encoding="utf-8")

    print(f"  {len(steps)} steps, {result.get('num_turns', '?')} turns, "
          f"{(result.get('duration_ms') or 0) / 1000:.0f} s, ${result.get('total_cost_usd') or 0:.3f}",
          flush=True)


def main():
    claude = shutil.which("claude")
    if not claude:
        sys.exit("Can't find the `claude` command. Install Claude Code and log in first.")
    if not (HERE / "data" / "songs.csv").exists():
        subprocess.run([sys.executable, str(HERE / "make_data.py")], check=True)

    out = HERE / "runs" / datetime.now().strftime("%Y%m%d-%H%M%S")
    data = [(HERE / "data" / "songs.csv", "songs.csv"), (HERE / "data" / "codebook.md", "codebook.md")]

    run_agent(claude, "analyst", data, out)
    run_agent(claude, "reviewer", data + [(out / "analyst" / "report.md", "analyst_report.md"),
                                          (out / "analyst" / "code.md", "analyst_code.md")], out)
    print()
    subprocess.run([sys.executable, str(HERE / "evaluate.py"), str(out)])


if __name__ == "__main__":
    main()
