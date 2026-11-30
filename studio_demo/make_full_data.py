"""Make the data for the single-agent baseline and the systems compared against it.
These agents see (nearly) every data point, unlike the demo's analyst and reviewer,
which see half A only.

    python make_full_data.py

Songs: the agent gets all 3,000 simulated songs (half A + half B, i.e. every song
make_data.py made). Since nothing real is left over, the test set is 3,000 FRESH songs
from the same simulation with a different seed. evaluate.py's "real" check (200,000
simulated songs) still works too.

    data/songs_full.csv        all 3,000 songs           (the agent gets it as songs.csv)
    data/codebook_full.md      the codebook, for 3,000 songs
    holdout/songs_fresh.csv    3,000 new songs, never given to an agent

Video games: real data, so no fresh games can be made. An 80/20 split by title (a
multi-platform game stays on one side), so the agent sees 80% and claims are tested
on the 20% it never saw.

    data/vg_games_80.csv            80% of games   (the agent gets it as vgsales.csv)
    data/vg_codebook_80.md          the codebook, for that 80%
    holdout/holdout_vg_games_20.csv 20% of games, never given to an agent

Deterministic: the same seeds give the same files every time.
"""

from pathlib import Path

import numpy as np
import pandas as pd

import make_data
import make_vg_data

HERE = Path(__file__).parent
FRESH_SEED = 2027  # make_data.py used 2026
VG_SEED = 2026
VG_SEEN = 0.8

SONGS_FULL = HERE / "data" / "songs_full.csv"
SONGS_CODEBOOK = HERE / "data" / "codebook_full.md"
SONGS_FRESH = HERE / "holdout" / "songs_fresh.csv"
VG_80 = HERE / "data" / "vg_games_80.csv"
VG_CODEBOOK = HERE / "data" / "vg_codebook_80.md"
VG_20 = HERE / "holdout" / "holdout_vg_games_20.csv"


def songs():
    halves = [HERE / "data" / "songs.csv", HERE / "holdout" / "holdout_songs.csv"]
    if not all(p.exists() for p in halves):
        make_data.main()
    full = pd.concat([pd.read_csv(p) for p in halves]).sort_values("track_id")

    fresh = make_data.simulate(3000, np.random.default_rng(FRESH_SEED))
    # Ids continue after the 3,000 originals, so the two sets never share an id.
    fresh.insert(0, "track_id", [f"T{i:05d}" for i in range(3001, 6001)])

    full.to_csv(SONGS_FULL, index=False)
    fresh.to_csv(SONGS_FRESH, index=False)
    SONGS_CODEBOOK.write_text(make_data.CODEBOOK.replace("1,500 songs", f"{len(full):,} songs"),
                              encoding="utf-8")
    return full, fresh


def games():
    data = make_vg_data.load()
    titles = data["Name"].unique()
    rng = np.random.default_rng(VG_SEED)
    seen = set(rng.choice(titles, round(VG_SEEN * len(titles)), replace=False))
    mask = data["Name"].isin(seen)
    a, b = data[mask].sort_values("Rank"), data[~mask].sort_values("Rank")
    a.to_csv(VG_80, index=False)
    b.to_csv(VG_20, index=False)
    VG_CODEBOOK.write_text(make_vg_data.codebook(len(a)), encoding="utf-8")
    return a, b


def main():
    (HERE / "holdout").mkdir(exist_ok=True)
    full, fresh = songs()
    a, b = games()
    rows = [("songs: agent sees", SONGS_FULL, full), ("songs: test (fresh)", SONGS_FRESH, fresh),
            ("games: agent sees (80%)", VG_80, a), ("games: test (20%)", VG_20, b)]
    print(f"{'':26s}{'rows':>7s}{'hit rate':>10s}  file")
    for name, path, df in rows:
        print(f"{name:26s}{len(df):7d}{df.hit.mean():10.1%}  {path.relative_to(HERE)}")
    shared = set(a["Name"]) & set(b["Name"])
    print(f"\nGame titles on both sides of the 80/20 split: {len(shared)} (should be 0).")


if __name__ == "__main__":
    main()
