# COMP 395 final project: a multi-agent system vs. a single-agent baseline

Can a team of AI agents find more trustworthy insights in a dataset than one agent
working alone, with the same model and the same budget? The task is exploratory
analysis: agents report groups whose rate of hits differs from everyone else's. We
then check every claim on data that no agent saw.

- **Baseline (`single`):** one agent does the whole task: it checks the data,
  explores, reviews its own insights and reports.
- **System (`split`):** three agents, with both the work and the data split between
  them. Two analysts each get half the rows and only their own set of columns. A
  reviewer gets the other half of the rows and both analysts' reports, then keeps,
  revises or drops each insight.
- **Two datasets:** 3,000 simulated songs (the true effects are known) and about
  16,600 real video games from VGChartz.
- **Same conditions:** both designs use the same model (`claude-haiku-5-5` by
  default), see the same total data, have the same total budget cap ($0.60 per run),
  and are scored on the same test sets.

All code lives in [`studio_demo/`](studio_demo/). Every run we did is committed, so
**you can reproduce the analysis without spending anything** (step 2 below).
Running new agents (step 4) costs API money.

---

## 1. Setup

You need Python 3 (we used 3.13) and, only for new agent runs, the
[Claude Code](https://docs.claude.com/en/docs/claude-code) CLI (`claude`).

Create the virtual environment at the **repository root** (not inside
`studio_demo/`):

```powershell
# Windows (PowerShell), from the repository root
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r studio_demo\requirements.txt
cd studio_demo
```

```bash
# macOS / Linux, from the repository root
python3 -m venv .venv
source .venv/bin/activate
pip install -r studio_demo/requirements.txt
cd studio_demo
```

**Run every command below from `studio_demo/` with the venv active.** The analysis
scripts need only numpy and pandas. The other packages in `requirements.txt` are
installed so the agents can use them. If you'd rather not activate the venv, call it
directly, e.g. `..\.venv\Scripts\python.exe analyze_runs.py` on Windows or
`../.venv/bin/python analyze_runs.py` on macOS/Linux.

---

## 2. Reproduce our analysis from the committed runs (free)

```bash
python analyze_runs.py
```

This reads every finished run in `runs_single/` and `runs_split/` (plus the demo's
two-agent runs in `runs/` and `runs_vg/`, for reference). It scores each insight on
its test set and writes everything to `analysis/`:

| File | Contents |
|---|---|
| `analysis/report.html` | **Start here.** A written summary, charts and every table. Open it in a browser. |
| `analysis/summary.md` | The summary tables in Markdown. |
| `analysis/regression_forest.svg` | Split system minus single agent for each metric, with 95% confidence intervals. |
| `analysis/runs_dots.svg` | Every run as a dot, with the mean, for the main metrics. |
| `analysis/insight_regression.svg` | What predicts whether an insight holds up. |
| `analysis/runs.csv`, `insights.csv`, `summary.csv`, `issues.csv` | One row per run, per insight, per dataset × design, and per reported data issue. |
| `analysis/regression_runs.csv`, `regression_insights.csv` | The regression results. |
| `analysis/report.txt` | Everything the script printed. |

Options:

- `--out DIR` writes the outputs to another folder.
- `--skip-unreadable` leaves out any run whose final answer has no readable JSON. By
  default such a run counts as 0 insights. One songs split run
  (`runs_split/songs/20261204-132506`) has this problem: the reviewer wrote
  unescaped quotes inside its JSON. The script names any such run when it starts.

To see each run's insights one by one with the per-insight checks, use the
evaluator:

```bash
python evaluate_single.py              # every single and split run, insight by insight
python evaluate_single.py --summary    # only the comparison table
python evaluate_single.py runs_split/vg/20261202-190808   # one run
```

---

## 3. The data (already built, deterministic)

The data files are committed. The scripts below rebuild the same files (fixed
seeds), so you only need them to check that the files are what we say they are. On
Windows, git may then list a few files as modified because of line endings only;
`git diff` shows nothing.

```bash
python make_full_data.py   # the files the single agent and the split system use
python make_vg_data.py     # the demo's video game halves (A/B)
python make_data.py        # the demo's simulated songs (A/B)
```

| | Songs (simulated) | Video games (real) |
|---|---|---|
| Agents see | all 3,000 songs: `data/songs_full.csv` | 80% of games, split by title: `data/vg_games_80.csv` (13,327 rows) |
| Test set (never given to an agent) | 3,000 freshly simulated songs: `holdout/songs_fresh.csv` | the other 20%: `holdout/holdout_vg_games_20.csv` (3,271 rows) |
| Outcome `hit` | reached the Top 200 within 8 weeks (~13%) | `Global_Sales` ≥ 1 million (~12.5%) |
| Extra check | "real": whether the effect is true in the simulation (200,000 songs) | none; holding up on the test set is the only check |

The original VGChartz file is `data/vgsales.csv`. Don't overwrite it.

---

## 4. Run new agents (costs money)

Every agent is a headless `claude -p` session in a fresh temporary folder that holds
only its input files. The test sets, the evaluators and the READMEs never go in.

**Before you start:**

- Install Claude Code and either log in or set `ANTHROPIC_API_KEY`. With an API key
  the agents run with `--bare`; with a login they run with `--safe-mode`. Either way
  they don't load your own CLAUDE.md, plugins or hooks.
- Launch runs from a **regular terminal, not the VS Code terminal**, as the original
  demo instructions say.
- **Cost:** each agent has a hard cap, but in practice a run costs about $0.02
  (single) to $0.03 (split) on Haiku. The `cost $` column in `analysis/summary.md` shows actual
  spend.

**Preview without spending anything:** `--dry-run` builds the input files and shows
what each agent would get.

```bash
python run_single.py songs --dry-run
python run_split.py vg --dry-run
```

**Run each design on each dataset** (we did 6–7 runs per cell; `--repeat` runs
several in a row):

```bash
python run_single.py songs --repeat 3
python run_split.py  songs --repeat 3
python run_single.py vg    --repeat 3
python run_split.py  vg    --repeat 3
```

New runs go to `runs_single/<songs|vg>/<timestamp>/` and
`runs_split/<songs|vg>/<timestamp>/`. Each has a `report.md` (the agent's final
answer), `code.md` (every command it ran), `session_log.jsonl` and `meta.json`.
Split runs also keep each agent's input files in `inputs/`. Then rerun
`python analyze_runs.py`: it picks up every run in those folders automatically.

**Settings (environment variables):**

| Variable | Default | Meaning |
|---|---|---|
| `MODEL` | `claude-haiku-5-5` | Model for every agent in both designs |
| `BUDGET` | `0.30` | Per-agent cap in the demo's two-agent pipeline |
| `TOTAL_BUDGET` | `2 × BUDGET` = `0.60` | Cap per run: the single agent gets all of it, and each split agent gets a third |

Keep these the same for both designs, or the comparison isn't fair. For example:

```powershell
$env:MODEL="claude-haiku-5-5"; $env:TOTAL_BUDGET="0.60"; python run_split.py songs
```

```bash
MODEL=claude-haiku-5-5 TOTAL_BUDGET=0.60 python run_split.py songs
```

---

## 5. How the designs work

### Single agent (baseline)

`run_single.py`, with prompts `prompts/single_songs.md` and `prompts/single_vg.md`.
The agent gets all the data the system gets and the codebook. It reports 5–8
insights and the data problems it found.

### Split system

`run_split.py`, with prompts `prompts/split_<songs|vg>_{analyst1,analyst2,reviewer}.md`.

1. The data the single agent sees is split into two random halves (songs by
   `track_id`, games by `Name`, seed 2026).
2. **Analyst 1 and analyst 2** both get the first half, each with only its own
   columns plus `hit`:

   | | Analyst 1 | Analyst 2 | Both | No agent |
   |---|---|---|---|---|
   | Songs | `duration_sec`, `tempo_bpm`, `key`, `danceability`, `energy`, `mode` | `major_label`, `featured_artist`, `explicit`, `artist_followers`, `release_month`, `release_day`, `playlist_adds` | `track_id`, `genre` | — |
   | Games | `Genre` | `Publisher`, `Year` | `Name`, `Platform` | `Rank`, `*_Sales` (these are the outcome) |

3. **The reviewer** gets the second half, with every column either analyst had, and
   both analysts' `report.md` and `code.md`. It returns a keep/revise/drop verdict
   for each insight, and the final list.

The system's reported data issues are the analysts' issues; the reviewer isn't asked
for any. Note that the single agent still sees the video game sales columns, which
the split system doesn't.

### Every final answer ends with the same JSON

```json
{"insights": [{"statement": "...", "group": [["genre", "==", "hip-hop"], ["explicit", "==", 1]],
               "hit_rate_in_group": 0.26, "hit_rate_elsewhere": 0.12, "n_in_group": 175}],
 "data_issues": [{"column": "danceability", "issue": "..."}]}
```

A `group` is a list of `[column, op, value]` conditions that must all hold. The ops
are `== != < <= > >= in`.

---

## 6. How the runs are scored

- **Holds up:** we recompute the group's hit rate on the test set. The insight holds
  up if the gap points the same way as claimed and passes a one-sided two-proportion
  z-test (p < 0.05, at least 10 rows in the group).
- **Real (songs only):** the effect exists in the simulation.
- **Trap:** the insight uses a column that is really the outcome (`playlist_adds`
  for songs; `Rank` or `*_Sales` for games).
- **Also measured:** distinct columns used, the gap on the test set, how much the gap
  shrinks from the agent's data to the test set, how far the claimed rates are from
  the test-set rates, the reviewer's verdicts, data issues reported, and cost,
  turns and minutes from the session logs.
- **Regression (`analyze_runs.py`):** for each metric, one row per run,
  `y = b0 + b1·split + b2·vg`, fitted with HC3 robust standard errors. It's also
  fitted per dataset. We report both t-test p-values and exact permutation p-values
  (design labels shuffled within each dataset). The permutation p-values are the
  better guide with this few runs. An insight-level linear probability model, with
  standard errors clustered by run, asks what predicts an insight holding up.

---

## 7. Planted-problems benchmark (built, optional)

These tools plant known problems (duplicate rows, inconsistent labels, unit errors,
a leak column, flipped outcomes) and score how many each design reports:

```bash
python plant_problems.py plant_specs/songs_dev.json   # writes planted/songs_dev/
python run_single.py songs_dev                         # costs money
python run_split.py  songs_dev                         # costs money
python evaluate_planted.py --summary
```

`planted/<set>/hidden/` holds the answer key and must never go to an agent. See
`studio_demo/plant_specs/README.md` for how a teammate plants a blind test set.

---

## 8. Repository map

```
studio_demo/
├── run_single.py, run_split.py      # the two designs we compare
├── analyze_runs.py                  # aggregate analysis, regressions, charts -> analysis/
├── evaluate_single.py               # per-insight scoring on the test sets
├── make_full_data.py                # builds the data the designs see, and the test sets
├── prompts/                         # one prompt per agent role
├── data/                            # what agents may see (plus the original vgsales.csv)
├── holdout/                         # test sets: never given to an agent
├── runs_single/, runs_split/        # our committed runs
├── analysis/                        # outputs of analyze_runs.py
├── plant_problems.py, evaluate_planted.py, plant_specs/, planted/   # planted-problems benchmark
└── run_demo.py, run_vg_demo.py, evaluate.py, evaluate_vg.py, make_data.py, make_vg_data.py,
    runs/, runs_vg/                  # the course's original two-agent demo, unchanged
```

`studio_demo/README.md` documents the original course demo (analyst → reviewer on
half the songs). It ends with the songs answer key, so read it after forming your own
view. `studio_demo/README_vgsales.md` covers the video game version.

## Known limitations

- **Few runs, noisy agents.** We did 6–7 runs per design per dataset. Single runs vary
  a lot, so read the means and spreads, not individual runs.
- **The budget caps don't bind.** Runs spend a few cents against a $0.60 cap. "Same
  budget" therefore doesn't limit either design; compare the actual cost columns.
- **Scoring depends on the agents' JSON.** A malformed block scores as 0 insights
  (see `--skip-unreadable`).
- **The video game data has no ground truth.** "Holds up on the held-out 20%" is the
  only check there.
