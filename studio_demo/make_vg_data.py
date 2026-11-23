"""Make the data for the video game version of the demo: which genres and platforms
produce hits?

Unlike make_data.py (simulated songs), this uses real data: data/vgsales.csv, every
game that sold over 100,000 copies (VGChartz, scraped around 2016). We add a `hit`
column and split the games in half at random:

  data/vg_games.csv                 half A: the agents see this
  holdout/holdout_vg_games.csv      half B: they never do
  data/vg_codebook.md               the codebook the agents get

A hit is a game that sold at least 1 million copies worldwide (Global_Sales >= 1.0),
about 12.5% of games.

The split is by game title, not by row: the same game released on several platforms
(e.g. "Grand Theft Auto V" on PS3, X360, PS4, XOne, PC) lands entirely in one half.
Otherwise half B would partly repeat half A and make insights look sturdier than
they are.

Because the data are real, nobody knows which insights are "really" true. evaluate_vg.py
can only check whether an insight holds up on half B.

Things to know about these columns:
  Focus:        Genre and Platform.
  Context:      Year and Publisher (both have some missing values).
  Trap:         Rank, NA_Sales, EU_Sales, JP_Sales, Other_Sales and Global_Sales ARE
                the outcome (or pieces of it). A group defined by them "explains"
                hits but can't help pick which game to make.
  Data problems: Year is missing for 271 games and Publisher for 58. Only games
                that sold over 100,000 copies are included, and games from 2016 on
                were still selling when the data were collected (2017 and 2020 have
                4 games between them).

Usage:
    python make_vg_data.py      # writes data/vg_*, holdout/holdout_vg_games.csv, then prints a check
"""

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
SEED = 2026
HIT_THRESHOLD = 1.0  # millions of copies, worldwide
RAW = HERE / "data" / "vgsales.csv"
HALF_A = HERE / "data" / "vg_games.csv"
HALF_B = HERE / "holdout" / "holdout_vg_games.csv"
CODEBOOK_PATH = HERE / "data" / "vg_codebook.md"


def load():
    games = pd.read_csv(RAW)
    games["Year"] = games["Year"].astype("Int64")  # whole years, blank when missing
    games["hit"] = (games["Global_Sales"] >= HIT_THRESHOLD).astype(int)
    return games


def split(games):
    """Half the titles go to A, the rest to B, keeping each title's rows together."""
    titles = games["Name"].unique()
    rng = np.random.default_rng(SEED)
    in_a = set(rng.choice(titles, len(titles) // 2, replace=False))
    mask = games["Name"].isin(in_a)
    return games[mask], games[~mask]


def codebook(n):
    return f"""# Codebook: vgsales.csv

{n:,} video games that each sold over 100,000 copies, from VGChartz (collected around
2016). One row per game per platform: a game released on three platforms has three
rows. Sales are in millions of copies.

| Column | Description |
|---|---|
| `Rank` | Rank by worldwide sales in the full dataset (1 = best seller) |
| `Name` | Game title |
| `Platform` | Console or system the game was released on (e.g. PS2, DS, Wii, X360, PC) |
| `Year` | Year of release (missing for some games) |
| `Genre` | Primary genre (note: `Platform` is also one of the genres, meaning platformer games) |
| `Publisher` | Publisher (missing for some games) |
| `NA_Sales` | Sales in North America, millions |
| `EU_Sales` | Sales in Europe, millions |
| `JP_Sales` | Sales in Japan, millions |
| `Other_Sales` | Sales in the rest of the world, millions |
| `Global_Sales` | Worldwide sales, millions (the sum of the four regions) |
| `hit` | 1 if `Global_Sales` is at least {HIT_THRESHOLD:g} (1 million copies), else 0 |
"""


def rate(df, mask):
    return f"{mask.sum():5d} {df.loc[mask, 'hit'].mean():8.0%}"


def check(a, b):
    """Show genre and platform hit rates, and what a fished-for group looks like, on both halves."""
    print(f"\n{'':40s}{'half A (agents)':>16s}{'half B (hidden)':>17s}")
    print(f"{'group':40s}{'n':>5s}{'hit rate':>11s}{'n':>6s}{'hit rate':>11s}")
    print(f"{'all games':40s}{rate(a, a.hit >= 0)} {rate(b, b.hit >= 0)}")

    for col in ["Genre", "Platform"]:
        print(f"\n{col} (at least 100 games in half A)")
        counts = a[col].value_counts()
        for v in counts[counts >= 100].index:
            print(f"  {v:38s}{rate(a, a[col] == v)} {rate(b, b[col] == v)}")

    # Search every Genre x Platform group in half A and keep the best-looking one.
    groups = a.groupby(["Genre", "Platform"])["hit"].agg(["size", "mean"])
    small = groups[groups["size"] >= 15]
    genre, platform = small["mean"].idxmax()
    fished = lambda d: (d.Genre == genre) & (d.Platform == platform)
    print(f"\nbest of {len(groups)} genre x platform groups (at least 15 games):")
    print(f"  {genre + ', ' + platform:38s}{rate(a, fished(a))} {rate(b, fished(b))}")
    print("\nA real pattern shows up in both halves. The best of many small groups can look"
          "\ngreat in half A and fade in half B.")


def main():
    games = load()
    half_a, half_b = split(games)
    HALF_B.parent.mkdir(exist_ok=True)
    half_a.sort_values("Rank").to_csv(HALF_A, index=False)
    half_b.sort_values("Rank").to_csv(HALF_B, index=False)
    CODEBOOK_PATH.write_text(codebook(len(half_a)), encoding="utf-8")

    print(f"Wrote {HALF_A.relative_to(HERE)} ({len(half_a)} games, {half_a.hit.mean():.1%} hits), "
          f"{HALF_B.relative_to(HERE)} ({len(half_b)} games, {half_b.hit.mean():.1%} hits) "
          f"and {CODEBOOK_PATH.relative_to(HERE)}.")
    check(half_a, half_b)


if __name__ == "__main__":
    main()
