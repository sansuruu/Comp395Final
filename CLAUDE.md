# CLAUDE.md

COMP 395 final project. Everything lives in `studio_demo/`.

## Project goal (the assigned track)

> Build a multi-agent system that outperforms a baseline. The baseline is a simpler
> design you compare against, such as the demo's analyst and reviewer adapted to your
> data, or a single agent doing the whole task. Give it the same model and budget as
> your system, and a sensible prompt. Main product: the system and a benchmark against
> the baseline on two datasets.

The general project brief (applies to every track):

> Build a mini system of at least two agents that automates part of a data science
> pipeline on a dataset you choose, and find out how far you can trust what it
> produces. For example, you could:
> - extend the demo to a full pipeline: agents that explore the data, then fit and
>   choose a classification or regression model, then report and critically examine
>   what it shows, with one agent auditing another's work;
> - make the agents' data analysis more reliable: plant problems in the data on
>   purpose, then design a multi-agent workflow that catches more of them than a
>   single agent does. Test it on problems you didn't design it around: ones a
>   teammate plants without telling the others, or a second dataset.
>
> Whatever you build, evaluate the agents' claims on data they never saw: a holdout
> half, as in the demo, or a test set for a model.

How we're applying it:

- **Baseline:** the existing two-agent pipeline (analyst → reviewer), adapted to each
  dataset. Don't change it, so the comparison stays fair.
- **System to build:** a new multi-agent design that produces better insights than the
  baseline, with the **same model and the same budget**.
- **Two datasets:** simulated songs (`songs.csv`) and real video game sales
  (`vgsales.csv`).
- **Deliverable:** the system, plus a benchmark comparing it with the baseline on both
  datasets.

## How the baseline works

The task is exploratory analysis only. Agents compare a group's hit rate with
everyone else's and fit no model.

1. **Make the data:** a `make_*` script adds a binary `hit` outcome and splits the
   data into **half A** (`data/`, which the agents see) and **half B** (`holdout/`,
   never given to an agent).
2. **Analyst agent:** gets half A and a codebook, then reports 5–8 insights. It ends
   with a JSON block: `{"insights": [{"statement", "group", "hit_rate_in_group",
   "hit_rate_elsewhere", "n_in_group"}]}`. A `group` is a list of `[column, op,
   value]` conditions, all of which must hold. The ops are `== != < <= > >= in`.
3. **Reviewer agent:** gets the same data plus the analyst's `report.md` and
   `code.md` (as `analyst_report.md` and `analyst_code.md`). It returns
   `{"decisions": [{"id", "verdict": keep|revise|drop, "reason"}], "insights": [...]}`.
4. **Evaluate:** each insight's group is re-checked on half B. "Holds up" means the
   gap points the same way and passes a one-sided two-proportion z-test (p < 0.05,
   n ≥ 10).

`run_demo.run_agent(claude, role, files, out)` runs one headless `claude -p` agent:

- It works in a fresh temp folder holding only `files`, a list of `(src, name_in_folder)`.
- It reads its prompt from `prompts/{role}.md` and writes output to `out/{role}/`.
- It uses `--bare` (with an API key) or `--safe-mode` (with a login), plus
  `--max-budget-usd`, the tools `Read,Bash,Write,Edit,Glob,Grep`, and
  `stream-json` output.
- `summarize()` turns the log into `report.md` (the final answer) and `code.md`
  (the Bash commands and Writes it made).
- Settings come from environment variables: `MODEL` (default `claude-haiku-5-5`) and
  `BUDGET` (default `0.30` dollars per agent).

New pipelines should reuse `run_agent`, `summarize`, and the helpers in
`evaluate.py` (`last_json`, `in_group`, `gap`, `holds_up`) instead of copying them.
`run_vg_demo.py` and `evaluate_vg.py` already do this.

## The two datasets

| | Songs (simulated) | Video games (real) |
|---|---|---|
| Source | `make_data.py` simulates 3,000 songs | `data/vgsales.csv` (VGChartz, ~16,600 games, each with >100k copies sold) |
| Half A / half B | `data/songs.csv` / `holdout/holdout_songs.csv` | `data/vg_games.csv` / `holdout/holdout_vg_games.csv` |
| Codebook | `data/codebook.md` | `data/vg_codebook.md` (agents get it as `codebook.md`) |
| `hit` | reached the Top 200 within 8 weeks (~13%) | `Global_Sales >= 1.0` million (~12.5%) |
| Split | random by row | random **by game title**, so a multi-platform game stays in one half |
| Prompts | `prompts/analyst.md`, `prompts/reviewer.md` | `prompts/vg_analyst.md`, `prompts/vg_reviewer.md` (focus on `Genre` and `Platform`) |
| Runner / evaluator | `run_demo.py` / `evaluate.py` | `run_vg_demo.py` / `evaluate_vg.py` |
| Runs folder | `runs/<timestamp>/{analyst,reviewer}/` | `runs_vg/<timestamp>/{vg_analyst,vg_reviewer}/` |
| Ground truth | yes: the "real" column checks 200k simulated songs | none: "holds up" on half B is the only check |
| Trap columns | `playlist_adds` (counted after a song became a hit) | `Rank`, `*_Sales` (these are the outcome itself) |
| Noise / pitfalls | energy, tempo, key, mode, month, day are pure noise; 5% of `danceability` = -1 and the codebook doesn't say so | 278 small genre × platform groups (best one fades on B); platform is tangled up with era; `Year` missing for 271 games, `Publisher` for 58; "Platform" is both a column and a genre |

`README.md` and the docstring of `make_data.py` give the songs answer key (spoilers).
`README_vgsales.md` covers the video game version.

**Never give an agent anything from `holdout/`, `evaluate*.py`, `make_*.py` or the
READMEs.** Those reveal the answers. Don't overwrite `data/vgsales.csv`.

## Commands

Run from `studio_demo/`. The venv is at the **repo root** (`../.venv`), not in
`studio_demo/`, even though README.md says otherwise. The system `python` has no pandas.

```bash
../.venv/Scripts/python.exe make_vg_data.py   # regenerate the video game halves (deterministic, SEED=2026)
../.venv/Scripts/python.exe evaluate.py       # score every songs run
../.venv/Scripts/python.exe evaluate_vg.py    # score every video game run
python run_demo.py / python run_vg_demo.py    # full pipeline; calls the `claude` CLI and costs money
```

- Platform is Windows. Use PowerShell or Git Bash, with forward slashes in Bash.
- The README says to launch the agents from a regular terminal, not the VS Code one.
- **Don't launch agent runs (`run_*demo.py` or a new runner) without asking the user
  first:** each one spends API budget. Building the code and testing the evaluation
  on mock `report.md` files is fine.

## Baseline results so far (Haiku, $0.30 per agent)

| Dataset | Run | Analyst | After review |
|---|---|---|---|
| songs | 20261109-231140 | 6 insights, 5 hold up, 5 real | 6, 5 hold up, 5 real |
| songs | 20261111-173752 | 6 insights, 4 hold up, 5 real | 5, 4 hold up, 5 real |
| songs | 20261122-180158 | 6 insights, 6 hold up, 6 real | 6, 6 hold up, 6 real |
| video games | 20261122-190436 | 6 insights, 6 hold up | 6, 6 hold up |

Two things follow for the benchmark:

- **The current metric is near its ceiling.** "Insights that hold up" is already 6 of
  6 in some baseline runs, so beating the baseline will need richer metrics. Options
  include:
  - precision, plus how many distinct real or holding-up insights a run finds
  - effect size on half B
  - how far the claimed rates are from the half B rates
  - whether the run used trap columns or the focus variables
  - how much an insight overlaps the other insights
  - consistency across repeated runs
  - songs only: how many of the 7 real-effect columns a run finds
- **Agent runs are noisy.** Compare over several runs per design and dataset, not one.

## Plan (agreed 2026-11-26)

We're taking the **planted-problems** option ("make the agents' data analysis more
reliable"), framed as the track's comparison: a multi-agent system vs. the
analyst → reviewer baseline, on songs and video games. The other option, a full
modeling pipeline scored on a test set, is the fallback.

**Why:** "insights that hold up" is near its ceiling for the baseline, while the
number of planted problems caught still has room to improve. But the baseline
already catches the easy ones. It flagged songs' `danceability = -1` in 2 of 3 runs,
handled `playlist_adds` in all 3, and noticed duplicate rows in the video game run.
Planted problems must be ones the baseline misses.

Steps:

1. **Fix the scoring rules before building anything.** Choose the measures now and
   don't change them after seeing results:
   - how many planted problems each run catches
   - the share of insights that hold up on the hidden half
   - how many insights rest on a trap column
   - cost per run

   To score detection automatically, both designs' final JSON gets a
   `"data_issues": [...]` list. That means new baseline prompts (e.g.
   `prompts/baseline_*.md`), so the original prompts stay untouched.
2. **Plant the problems in half A only and keep the hidden half clean.** An insight
   driven by a planted problem then fails on the hidden half, so the existing
   evaluator penalizes it automatically. Write a `plant_problems.py` that saves an
   answer key per dataset. Candidate problems:
   - duplicate rows
   - inconsistent labels (`"Hip-Hop"` vs `"hip-hop"`)
   - mixed units (some durations in milliseconds)
   - a disguised leak column (e.g. "weeks_on_chart")
   - a confounder that produces a misleading group comparison (Simpson's paradox)
   - outliers
3. **Design the system around specific weaknesses of the baseline**, not just more
   agents:
   - **Data auditor:** checks the data before any analysis. It writes a cleaned file
     and a log of the issues it found.
   - **Analyst:** works only on the cleaned data.
   - **Replicator:** splits half A into two parts and re-tests each insight on the
     part the analyst didn't use, much as the final evaluation does. This targets
     the problem of trying many groups and keeping the best-looking one.
   - **Final reviewer:** merges everything and writes the standard JSON.
4. **Keep the comparison fair.** Use the same model and the same **total** budget.
   The baseline gets 2 × $0.30, so four agents get about $0.15 each. Watch whether
   they run out of budget at that size, and record actual spend.
5. **Develop on songs, then freeze and test blind on video games.** A teammate plants
   problems in the video game data without telling the developer. Freeze the prompts
   before that run, and don't adjust anything afterwards.
6. **Repeat runs.** Do 3–5 runs or more per design per dataset, and report the
   average and spread, since single runs vary a lot.
7. **Write up:** a results table (design × dataset × metric), specific examples of
   what each design caught or missed, and where the system still can't be trusted.

## Conventions

- **Keep the baseline files as they are:** `run_demo.py`, `evaluate.py`,
  `make_data.py`, `prompts/analyst.md`, `prompts/reviewer.md`, the `vg_` versions,
  and the existing `runs*/` folders. Put new work in new files.
- **Name new things consistently:** prompts go in `prompts/<role>.md`, and each
  system's runs go in their own `runs_<system>/` folder so the evaluators don't mix
  them.
- **Match the JSON format.** Whatever the new system outputs last must use the
  analyst/reviewer JSON format, so the existing evaluators can score it unchanged.
- **Same model and budget.** The comparison must use the same `MODEL` and the same
  *total* `BUDGET` for the system and the baseline. For example, if the baseline spends
  2 × $0.30, split $0.60 across the system's agents.
