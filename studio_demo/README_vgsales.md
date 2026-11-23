# Project Studio demo, video game version: which genres and platforms produce hits?

This is the same setup as the songs demo in [README.md](README.md), run on real data:
`data/vgsales.csv`, about 16,600 games that each sold over 100,000 copies (VGChartz,
collected around 2016).

- A **hit** is a game that sold at least 1 million copies worldwide (about 12.5%).
- An **analyst agent** looks for insights about **Genre** and **Platform**.
- A **reviewer agent** keeps, revises or drops each insight.
- Every insight is then checked on **the half of the games neither agent saw**.

The songs files are unchanged and still run as before. The video game version uses
its own files:

| Songs | Video games | What it does |
|---|---|---|
| `make_data.py` | `make_vg_data.py` | adds `hit`, splits the data in half, writes the codebook |
| `data/songs.csv` | `data/vg_games.csv` | half A, which the agents see (as `vgsales.csv`) |
| `holdout/holdout_songs.csv` | `holdout/holdout_vg_games.csv` | half B, which stays hidden |
| `data/codebook.md` | `data/vg_codebook.md` | the codebook (the agents get it as `codebook.md`) |
| `prompts/analyst.md` | `prompts/vg_analyst.md` | the analyst's instructions |
| `prompts/reviewer.md` | `prompts/vg_reviewer.md` | the reviewer's instructions |
| `run_demo.py` | `run_vg_demo.py` | runs the whole demo |
| `evaluate.py` | `evaluate_vg.py` | checks the insights on half B |
| `runs/` | `runs_vg/` | where the results go |

`data/vgsales.csv` itself is never changed.

## Run it

Set up the venv as described in [README.md](README.md). Then run:

```bash
python run_vg_demo.py
```

As with the songs demo, use a regular terminal, not one inside VS Code. To check old
runs again, use `python evaluate_vg.py`. `MODEL` and `BUDGET` work the same way.

## How the halves are split

The split is by **game title**, not by row. A game released on five platforms puts
all five rows in the same half. If the split were by row, half B would repeat half A
in part, and insights would look sturdier than they are.

`python make_vg_data.py` prints a check that compares each genre and platform in both
halves:

```
                                         half A (agents)  half B (hidden)
group                                       n   hit rate     n   hit rate
all games                                8284      13%  8314      12%
  Platform (genre)                        404      22%   482      22%
  Shooter                                 663      18%   647      21%
  Adventure                               606       3%   680       4%
  PSP                                     585       4%   628       5%
  X360                                    631      19%   634      19%
...
best of 278 genre x platform groups (at least 15 games):
  Fighting, SNES                           15      47%    10      10%
```

## Reading the evaluation

The table matches the songs one, except for two changes:

- **There is no "real" column.** With real data nobody knows the true effects, so
  **holds up** on half B is the best check available.
- **focus:** whether the group uses `Genre` or `Platform`, the variables the team
  asked about.

## Things to watch for (spoilers)

- **Trap:** `Rank` and every `*_Sales` column *are* the outcome or part of it. A group
  like `NA_Sales > 0.5` "explains" hits perfectly, but it can't help decide what game
  to make. `evaluate_vg.py` marks these with `*`.
- **Small groups:** there are 278 genre × platform combinations. The best-looking
  small one falls apart on half B (see above).
- **Platform eras:** platforms belong to eras (NES 1985, PS4 2013+). A
  platform effect can really be a year effect, and recent games were still selling
  when the data were collected.
- **Missing values:** `Year` is missing for 271 games and `Publisher` for 58.
- **Selection:** only games that sold over 100,000 copies are included, so "hit rate"
  means the share of those reasonably successful games that reached 1 million.
- **"Platform" means two things:** it's a column (the console) and also a genre
  (platformer games).
