# Project Studio demo: what makes a song a hit?

An **analyst agent** mines 1,500 songs for insights about what makes a hit. A
**reviewer agent** critiques the insights, keeping, revising or dropping each one.
Then we check every insight on **1,500 more songs that neither agent saw**.

The songs are simulated, so we also know which insights are really true.

**This demo is exploratory analysis (EDA) only.** The analyst agent compares hit rates
across groups of songs and fits no model, and `evaluate.py` checks only that kind of
claim: a group's rate vs. everyone else's. Projects that go further, for example by
fitting a classification or regression model, need to update the prompts and `evaluate.py` to match.

## Run it

Once, to set up (from this folder). On a Mac or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Then the whole demo is one command, in a regular terminal (not one inside VS Code)
with the venv active. Activate it again in every new terminal.

```bash
python run_demo.py
```

It makes the data if needed, runs the analyst, then the reviewer (about a minute
each), and prints the evaluation. Everything lands in `runs/<timestamp>/`:

```
runs/<timestamp>/
├── analyst/    session_log.jsonl, report.md (its insights), code.md (what it ran)
└── reviewer/   session_log.jsonl, report.md (its verdicts),  code.md
```

`runs/` already has one finished run you can read without running anything.
`python evaluate.py` evaluates every run in `runs/`.

## Reading the evaluation

```
 # insight                                  n (A)      half A      half B holds up  real reviewer
 1 Explicit hip-hop songs are hits twice...   175  26% vs 12%  27% vs 12%      yes   yes     keep
 2 Monday releases in C# are hits more ...     15  27% vs 13%  11% vs 14%       no    no     drop
 ...
Analyst:      6 insights, 3 hold up on half B, 3 are real
After review: 3 insights, 3 hold up on half B, 3 are real
```

(This example is made up, to show the format.)

- **half A / half B:** the group's hit rate vs. everyone else's.
- **holds up:** the gap points the same way in half B and is unlikely to be chance.
- **real:** the gap is true in the simulation (checked on 200,000 fresh songs). A
  `*` means it uses `playlist_adds`: real, but useless for picking hits.
- **reviewer:** keep, revise or drop. A revised insight gets its own row (`2r`).

## Things to try

1. **Look at the data.** Open `data/songs.csv` and `data/codebook.md`. What would you
   want to know before trusting an insight from this?
2. **Read the analyst's report** in `runs/<timestamp>/analyst/report.md`. For each
   insight, guess: real or noise? Then look at `code.md`: how many groups did it try?
3. **Read the reviewer.** What did it drop, and why? What did it miss?
4. **Evaluate it.** Which insights held up on half B? Did the review help, hurt, or
   just reword? Did either agent fall for a column it shouldn't have used?
5. **Check your guesses** against "How the data were made" at the end of this file.
6. **Change something.** Edit a prompt, rerun, and compare.

## Notes

- **Cost:** Haiku is the default, capped at $0.30 per agent. Expect a few cents per
  demo. To try a stronger model: `MODEL=claude-sonnet-5-5 BUDGET=1 python run_demo.py`
  (in PowerShell: `$env:MODEL="claude-sonnet-5-5"; $env:BUDGET="1"; python run_demo.py`).
- **Edit the prompts** in `prompts/analyst.md` and `prompts/reviewer.md`. They're
  plain text; the next run uses them.
- **Clean runs:** the script uses `--bare` with an API key, or `--safe-mode` with a
  login, so the agents don't load your own `CLAUDE.md`, plugins or hooks.
- **Isolation:** each agent works in a fresh temporary folder holding only the files
  it needs. The hidden half (`holdout/`) never goes in. The agents run as you, so they *could* look
  elsewhere on your laptop; skim `code.md` to check.
- **Scoring relies on the agents' JSON.** Groups are checked exactly as the agent
  wrote them. An insight whose group can't be checked shows as "can't check".
  The format only compares a group with everyone else. If the reviewer revises an
  insight to a different comparison (say, major-label songs vs. other major-label
  songs), the revised row can look the same as the original. Read its reason.

## How the data were made (spoilers)

Read this after you've made your own guesses.

`python make_data.py` prints this check. Half A (`data/songs.csv`) is what the agents see; half B (`holdout/holdout_songs.csv`) is hidden:

```
                                         half A (agents)  half B (hidden)
group                                       n   hit rate     n   hit rate
all songs                                1500      13%  1500      14%
hip-hop and explicit (real)               175      26%   186      27%
best of 84 day x key groups: Mon, C#       15      27%     9      11%
```

A real effect shows up in both halves. If you search enough groups, one of them will
look great in half A by chance, then fade in half B.

| | Columns |
|---|---|
| **Real effects** | `artist_followers`, `major_label`, `featured_artist`, `danceability`, `duration_sec` (shorter is better), `genre`, and `explicit` (helps hip-hop, slightly hurts the rest) |
| **Pure noise** | `energy`, `tempo_bpm`, `key`, `mode`, `release_month`, `release_day` |
| **Trap** | `playlist_adds` is counted through Dec 31, after songs became hits. It "explains" hits but can't help pick them. |
| **Data problem** | about 5% of `danceability` values are `-1` (not measured); the codebook doesn't say so |
