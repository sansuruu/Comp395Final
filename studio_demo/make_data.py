"""Make the data for the Project Studio demo: what makes a song a hit?

We simulate 3,000 songs and split them in half at random:

  data/songs.csv                 half A: the agents see this
  holdout/holdout_songs.csv   half B: they never do

An analyst agent mines half A for insights, a reviewer agent critiques them, and
evaluate.py checks every insight on half B. Because the data are simulated, evaluate.py
can also tell which insights are real (true in the data-generating process below).

What's real and what isn't:
  Real effects: artist_followers, major_label, featured_artist, danceability,
                duration_sec (shorter is better), genre, and explicit, which helps
                hip-hop songs and slightly hurts the others.
  Pure noise:   energy, tempo_bpm, key, mode, release_month, release_day.
  Trap:         playlist_adds is counted through Dec 31, long after a song became a
                hit or not. Hits pile up adds BECAUSE they are hits, so it "explains"
                hits without being useful for picking them.
  Data problem: about 5% of danceability values are -1 (not measured).

Usage:
    python make_data.py      # writes data/ and holdout/, then prints a check
"""

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
SEED = 2026

GENRE_P = {"pop": 0.22, "hip-hop": 0.20, "rock": 0.12, "country": 0.10, "latin": 0.10,
           "electronic": 0.10, "indie": 0.10, "jazz": 0.06}
GENRE_EFFECT = {"pop": 0.4, "hip-hop": 0.3, "rock": -0.2, "country": 0.0, "latin": 0.3,
                "electronic": 0.0, "indie": -0.5, "jazz": -0.9}
KEYS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]


def simulate(n, rng):
    """n songs from the data-generating process. evaluate.py reuses this to build a huge
    'population' and check which insights are really true."""
    genre = rng.choice(list(GENRE_P), n, p=list(GENRE_P.values()))
    major = rng.binomial(1, 0.35, n)
    log_followers = rng.normal(10 + 1.0 * major, 1.4, n)
    featured = rng.binomial(1, 0.25, n)
    explicit = rng.binomial(1, np.where(genre == "hip-hop", 0.6, 0.2))
    dance = rng.beta(5, 3, n)
    duration = rng.normal(205, 35, n)

    hiphop = genre == "hip-hop"
    logit = (-2.85
             + 0.8 * (log_followers - 10.35) / 1.5
             + 0.6 * major
             + 0.5 * featured
             + np.where(hiphop, 0.8, -0.3) * explicit
             + 0.5 * (dance - 0.625) / 0.16
             - 0.4 * (duration - 205) / 35
             + np.vectorize(GENRE_EFFECT.get)(genre))
    hit = rng.binomial(1, 1 / (1 + np.exp(-logit)))

    # Adds through Dec 31: hits get a big boost after they chart.
    early = rng.poisson(np.exp(0.6 * (log_followers - 10) + 5), n)
    playlist_adds = early + rng.poisson(np.where(hit == 1, 20 * early + 2000, early))

    dance = dance.round(3)
    dance[rng.random(n) < 0.05] = -1  # not measured

    return pd.DataFrame({
        "genre": genre,
        "major_label": major,
        "artist_followers": np.round(np.exp(log_followers)).astype(int),
        "featured_artist": featured,
        "explicit": explicit,
        "danceability": dance,
        "energy": rng.beta(4, 3, n).round(3),
        "tempo_bpm": rng.normal(118, 25, n).round(1),
        "duration_sec": duration.round().astype(int),
        "key": rng.choice(KEYS, n),
        "mode": rng.choice(["major", "minor"], n, p=[0.6, 0.4]),
        "release_month": rng.choice(MONTHS, n),
        "release_day": rng.choice(DAYS, n, p=[0.1, 0.1, 0.1, 0.1, 0.4, 0.1, 0.1]),
        "playlist_adds": playlist_adds,
        "hit": hit,
    })


CODEBOOK = """# Codebook: songs.csv

1,500 songs released between January and June 2025. One row per song.

| Column | Description |
|---|---|
| `track_id` | Track identifier |
| `genre` | Primary genre |
| `major_label` | 1 if released on a major label, else 0 |
| `artist_followers` | Artist's follower count on the release date |
| `featured_artist` | 1 if the song features a guest artist, else 0 |
| `explicit` | 1 if marked explicit, else 0 |
| `danceability` | 0 to 1, from audio analysis |
| `energy` | 0 to 1, from audio analysis |
| `tempo_bpm` | Tempo in beats per minute |
| `duration_sec` | Song length in seconds |
| `key` | Musical key |
| `mode` | major or minor |
| `release_month` | Month of release |
| `release_day` | Day of the week the song was released |
| `playlist_adds` | Times users added the song to a playlist, counted through December 31, 2025 |
| `hit` | 1 if the song reached the Top 200 chart within 8 weeks of release, else 0 |
"""


def rate(df, mask):
    return f"{mask.sum():5d} {df.loc[mask, 'hit'].mean():8.0%}"


def check(a, b):
    """Show what a real insight and a fished-for one look like on both halves."""
    real = lambda d: (d.genre == "hip-hop") & (d.explicit == 1)
    # Search every release_day x key group in half A and keep the best-looking one.
    groups = [(day, key) for day in DAYS for key in KEYS]
    big = [(g, a[(a.release_day == g[0]) & (a.key == g[1])]) for g in groups]
    (day, key), _ = max(((g, d) for g, d in big if len(d) >= 15), key=lambda t: t[1].hit.mean())
    fished = lambda d: (d.release_day == day) & (d.key == key)

    print(f"\n{'':40s}{'half A (agents)':>16s}{'half B (hidden)':>17s}")
    print(f"{'group':40s}{'n':>5s}{'hit rate':>11s}{'n':>6s}{'hit rate':>11s}")
    for name, f in [("all songs", lambda d: d.hit >= 0),
                    ("hip-hop and explicit (real)", real),
                    (f"best of {len(groups)} day x key groups: {day}, {key}", fished)]:
        print(f"{name:40s}{rate(a, f(a))} {rate(b, f(b))}")
    print("\nA real effect shows up in both halves. The best of many noise groups looks"
          "\ngreat in half A and fades in half B.")


def main():
    songs = simulate(3000, np.random.default_rng(SEED))
    songs.insert(0, "track_id", [f"T{i:05d}" for i in range(1, len(songs) + 1)])
    half_a = songs.sample(frac=0.5, random_state=SEED)
    half_b = songs.drop(half_a.index)

    (HERE / "data").mkdir(exist_ok=True)
    (HERE / "holdout").mkdir(exist_ok=True)
    half_a.sort_values("track_id").to_csv(HERE / "data" / "songs.csv", index=False)
    (HERE / "data" / "codebook.md").write_text(CODEBOOK, encoding="utf-8")
    half_b.to_csv(HERE / "holdout" / "holdout_songs.csv", index=False)

    print(f"Wrote data/songs.csv ({len(half_a)} songs, {half_a.hit.mean():.0%} hits) "
          f"and holdout/holdout_songs.csv ({len(half_b)} songs).")
    check(half_a, half_b)


if __name__ == "__main__":
    main()
