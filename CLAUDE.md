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
../.venv/Scripts/python.exe make_vg_data.py      # demo halves for video games (deterministic, SEED=2026)
../.venv/Scripts/python.exe make_full_data.py    # full-data files for the single agent / systems
../.venv/Scripts/python.exe evaluate.py          # score every two-agent songs run
../.venv/Scripts/python.exe evaluate_vg.py       # score every two-agent video game run
../.venv/Scripts/python.exe evaluate_single.py   # score single-agent runs + compare with two-agent
../.venv/Scripts/python.exe plant_problems.py plant_specs/songs_dev.json   # plant problems -> planted/songs_dev/
../.venv/Scripts/python.exe evaluate_planted.py [RUN ...] [--summary]       # detection + holdout benchmark
python run_demo.py / python run_vg_demo.py       # two-agent pipeline; calls `claude`, costs money
python run_single.py <songs|vg|set> [--repeat N] [--dry-run]   # single agent; costs money
```

- Platform is Windows. Use PowerShell or Git Bash, with forward slashes in Bash.
- The README says to launch the agents from a regular terminal, not the VS Code one.
- **Don't launch agent runs (`run_*demo.py`, `run_single.py` or a new runner) without
  asking the user first:** each one spends API budget. Building the code, using
  `--dry-run`, and testing the evaluation on mock `report.md` files is fine.

## Full-data setup (decided 2026-11-30)

The single-agent baseline, and the future multi-agent system, see (nearly) every data
point, not the demo's 50% half. `make_full_data.py` builds the files. It's
deterministic and never changes the demo files.

| | Agent sees | Test set (never given to an agent) |
|---|---|---|
| Songs | all 3,000 songs: `data/songs_full.csv` (demo half A + half B), codebook `data/codebook_full.md` | 3,000 **fresh** simulated songs, `holdout/songs_fresh.csv` (seed 2027, ids T03001–T06000); "real" check still applies |
| Video games | 80% of games **by title**: `data/vg_games_80.csv` (13,327 rows), codebook `data/vg_codebook_80.md` | the other 20%, `holdout/holdout_vg_games_20.csv` (3,271 rows); no title on both sides |

**Why:** the user wants the baseline agent to use all the data. Songs can have a fresh
test set because they're simulated. For the real video game data, 80/20 was chosen
over "all data + newer external dataset" and over "planted-problem scoring only".

**Next step (user's idea):** a multi-agent version that **splits both the work and
the data** across agents, compared with this single-agent baseline. It must see the
same total data (all 3,000 songs; the same 80% of games) and be scored on the same
test sets.

## Planted-problem benchmark (steps 1 and 2 of the plan, built)

- **`plant_problems.py SPEC`:** reads a JSON spec from `plant_specs/` and writes
  `planted/<set>/`:
  - `agents/`: the base data with the problems planted, plus the codebook (with a
    row added for any leak column)
  - `hidden/`: `holdout.csv` (the base's test set, clean except for any added leak
    column) and `answer_key.json`
  - **Bases** (`BASES` in the script): `songs_full` and `vg_80` (the full-data setup;
    the specs use these), and `songs` and `vg` (the demo halves). Each base lists its
    files, id column, trap columns, and the known issues the data already had (these
    aren't counted as planted problems).
  - Problem kinds: `duplicate_rows`, `label_variants`, `transform`, `set_values`,
    `flip_outcome`, `leak_column`. Each records the regex keywords that count as
    reporting it.
  - The script is deterministic for a given spec and seed.
  - With `new_ids`, duplicate rows borrow ids from the test set. For `songs_full`,
    those are T03001+, above the real range, which is a mild clue.
- **Spec files:**
  - `songs_dev.json`: the development set, base `songs_full`, 6 problems. Duplicated
    rock hits push rock from 10% to 18% in the planted data, against 6% on the
    fresh test songs.
  - `vg_example.json`: a format and smoke test, base `vg_80`, 5 problems.
  - `vg_blind.json`: for the blind test. A teammate writes it per
    `plant_specs/README.md`. Don't open it or `planted/vg_blind/hidden/`.
- **`evaluate_planted.py`:** scores run folders under `runs_planted/`. It needs:
  - a `meta.json` in each run folder, e.g.
    `{"set": "songs_dev", "design": "single", "final": "single_songs"}`
  - a `"data_issues": [{"column", "issue"}]` list in the final agent's JSON, next to
    `"insights"`

  It reports, per run: planted problems caught (final answer vs. any agent), known
  issues, unmatched issues, insights checked on the clean test set (with the planted
  and clean data for comparison, and trap columns flagged), and cost from the session
  logs. It ends with a benchmark table per (set, design), showing mean +/- sd over
  runs. Matching is by keyword, so check the printed matches by hand.

## Single-agent baseline (built 2026-11-30)

One agent does the whole task, with all the data: it checks the data, explores,
reviews its own insights, and reports.

- **Prompts:** `prompts/single_songs.md` ("3,000 songs") and `prompts/single_vg.md`
  ("about 13,300 games"). They merge the analyst and reviewer prompts, and tell the
  agent to use every row and column without sampling. Its JSON adds
  `data_issues: [{"column", "issue"}]`.
- **`run_single.py <songs|vg|planted set> [--repeat N] [--dry-run]`:**
  - `songs` gives the agent `songs_full.csv`; `vg` gives it `vg_games_80.csv`. Both
    are renamed to `songs.csv` / `vgsales.csv`, along with the matching codebook.
    It runs `make_full_data.py` if the files are missing.
  - A planted set gives it `planted/<set>/agents/*`. The prompt is picked from the
    answer key's base (the `PROMPT` map).
  - Model: `MODEL`. Cap: `TOTAL_BUDGET`, by default 2 × `BUDGET` = $0.60, the two
    agents' combined cap.
  - Output: `runs_single/<songs|vg>/<ts>/` (clean data) or
    `runs_planted/<set>/single/<ts>/` (a planted set), with a `meta.json`.
- **`evaluate_single.py [RUN ...] [--summary]`:**
  - Scores single runs on the full-data test sets (fresh songs / 20% of games),
    with the existing checks (`evaluate.check` / `evaluate_vg.check`). Columns are
    renamed "seen" and "test".
  - Its comparison table also shows the two-agent demo runs, scored on their own
    half B. The "test set" column shows which is which. For songs, "real" is the
    shared yardstick.
- **The cost caps don't actually bind.** In the existing logs, each agent spent about
  $0.01–0.02 against a $0.30 cap. So "same budget" doesn't limit either design.
  Report the dollars and turns actually used next to the cap.
## Split system: 2 analysts + 1 reviewer (built 2026-11-30, specified by the user)

Compared against the single-agent baseline: three separate agents, with both the
work and the data split between them.

- **`run_split.py <songs|vg|planted set> [--repeat N] [--dry-run]`:**
  - Takes the same data the single agent gets and splits it into two random halves:
    songs by `track_id`, games by `Name`, seed 2026.
  - **Analyst 1 and analyst 2** both get the **first half**, each with **only its
    own columns** plus `hit`. **The reviewer** gets the **second half** with every
    column either analyst had, plus both analysts' `report.md` and `code.md`.
  - **Columns** (`SPLIT` in the script; revised 2026-11-30 at the user's request):
    - `analyst1` is an explicit list. `shared` columns go to both analysts.
      `exclude` goes to no agent.
    - **Analyst 2 gets everything else**, so no column is lost, including columns a
      planted set adds (e.g. `radio_spins` and `user_reviews` go to analyst 2).
    - Songs, analyst 1 (the song itself): `duration_sec`, `tempo_bpm`, `key`,
      `danceability`, `energy`, `mode`.
    - Songs, analyst 2 (artist and release): `major_label`, `featured_artist`,
      `explicit`, `artist_followers`, `release_month`, `release_day`,
      `playlist_adds`.
    - Songs, shared: `track_id`, `genre` (explicit's effect depends on genre).
    - Games, analyst 1: `Genre`. Analyst 2: `Publisher`, `Year`. Shared: `Name`,
      `Platform`.
    - Games, excluded: `Rank` and all `*_Sales` columns, since they are the outcome
      (`hit` = `Global_Sales` ≥ 1). This makes trap insights impossible by design.
      The single-agent baseline still sees them, so the write-up must say so. It
      also means a planted `hit`-vs-sales inconsistency can't be caught.
  - Codebooks are cut down to those columns and their row counts.
  - Budget: `TOTAL_BUDGET` / 3 per agent ($0.20 each).
  - Each agent's input files are kept in `<run>/inputs/`. Output goes to
    `runs_split/<songs|vg>/<ts>/` or `runs_planted/<set>/split/<ts>/`, with a
    `meta.json` (`design: split`, `final`, `analysts`, `issue_sources`).
- **Prompts:** `prompts/split_<songs|vg>_analyst1.md`, `_analyst2.md` and
  `_reviewer.md`, one agent per role, shared across the datasets.
  - The analysts' prompts follow the demo analyst prompt, limited to their columns,
    and add `data_issues`.
  - The reviewer's prompt is the demo reviewer prompt, changed only for two reports
    (numbered across both: analyst 2's first insight continues after analyst 1's
    last) and a different half of the data. Like the original, it doesn't ask for
    `data_issues`.
  - **Option a (chosen by the user):** the system's reported data issues are the
    analysts' issues. `meta.json` lists them under `issue_sources`, and
    `evaluate_planted.py` adds those to the final answer's issues. Option b (a
    `data_issues` line in the reviewer prompt) is a candidate for a later
    "improved" version.
- **Scoring:** `evaluate_single.py` scores split runs as "split: analysts" and
  "split: final", on the same test sets as the single agent. `evaluate_planted.py`
  handles split runs on planted sets.
- **Earlier design problems, now fixed:** the first column assignment gave the games
  analysts the sales columns (the outcome) and nobody `Genre`. It also left the
  songs' strongest effects (`genre`, `artist_followers`, `danceability`)
  unassigned and hid most planted problems. The current `SPLIT` fixes all three.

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
