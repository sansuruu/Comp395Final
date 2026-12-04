Five insights from the song-level features. Short songs and danceable songs hit more often. Indie and jazz hit least. Energy, tempo, mode and key show no reliable link to hits.

1. **Songs of 3:30 or less hit about twice as often.** 17.1% of songs at or under 210 s hit, against 8.3% of the rest (n=873, p<0.001).
2. **Short pop and hip-hop songs are the strongest group.** Pop and hip-hop songs at or under 200 s hit 24.3%, against 10.8% of all other songs (n=292, p<0.001).
3. **Highly danceable songs hit more often.** Songs with danceability ≥ 0.77 hit 18.7%, against 11.9% of songs with valid danceability (n=289, p=0.003).
4. **Danceable and short is the best combination I found.** Songs with danceability ≥ 0.77 and length ≤ 200 s hit 22.0%, against 12.3% of the other valid-danceability songs (n=141, p=0.002).
5. **Indie and jazz are the weakest genres.** Indie and jazz songs hit 4.2%, against 14.9% of other songs (n=212, p<0.001). Jazz alone has n=81.

Energy, tempo, mode and key show no reliable relationship. The best key (A, 16.5% vs 13.1%, n=127) is not significant (p=0.28).

**Data issues**
- **`danceability`:** 72 rows (4.8%) hold −1, which is outside the 0–1 range. I treated these as missing and excluded them from danceability groups. Their hit rate is 16.7%, so the exclusion is not hiding an obvious pattern. The "elsewhere" rate for insights 3–4 is based on the 1,428 valid rows.
- **`tempo_bpm`:** 19 songs are under 60 BPM and 9 are over 180. Several of the slow ones are pop, electronic or hip-hop at about 45–50 BPM, which is implausible. These may be half-time or double-time tracking errors. I kept them and did not use tempo in any insight.
- **`hit` (no release dates):** The file has no release dates, so I cannot confirm that every song's 8-week chart window is complete.
- **Association, not causation:** These are observed patterns. Duration and genre are correlated, so the duration effect may partly reflect genre mix. Within pop and hip-hop, though, the short-song gap holds.

The reproducible analysis is in `hit_analysis.py` in this folder; run it with `python -I hit_analysis.py`. I first wrote my scratch scripts to the temp directory and have deleted them, so only this script remains.

```json
{"insights": [
  {"statement": "Songs of 210 seconds or less hit at about twice the rate of longer songs (17.1% vs 8.3%).",
   "group": [["duration_sec", "<=", 210]],
   "hit_rate_in_group": 0.171, "hit_rate_elsewhere": 0.083, "n_in_group": 873},
  {"statement": "Pop and hip-hop songs of 200 seconds or less hit 24.3%, against 10.8% of all other songs.",
   "group": [["duration_sec", "<=", 200], ["genre", "in", ["pop", "hip-hop"]]],
   "hit_rate_in_group": 0.243, "hit_rate_elsewhere": 0.108, "n_in_group": 292},
  {"statement": "Songs with danceability of at least 0.77 hit 18.7%, against 11.9% of other songs with valid danceability.",
   "group": [["danceability", ">=", 0.77]],
   "hit_rate_in_group": 0.187, "hit_rate_elsewhere": 0.119, "n_in_group": 289},
  {"statement": "Songs with danceability of at least 0.77 and length of 200 seconds or less hit 22.0%, against 12.3% of other valid-danceability songs.",
   "group": [["danceability", ">=", 0.77], ["duration_sec", "<=", 200]],
   "hit_rate_in_group": 0.220, "hit_rate_elsewhere": 0.123, "n_in_group": 141},
  {"statement": "Indie and jazz songs hit only 4.2%, against 14.9% of songs in other genres.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.042, "hit_rate_elsewhere": 0.149, "n_in_group": 212}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "72 rows hold -1, outside the 0-1 range; I treated them as missing and excluded them from danceability groups, so the comparison base for those groups is the 1,428 valid rows."},
  {"column": "tempo_bpm", "issue": "19 songs are under 60 BPM and 9 are over 180, several of them implausible for their genre (e.g. pop at 47-48 BPM), suggesting half/double-time errors; I kept them and did not use tempo in any insight."},
  {"column": null, "issue": "The file has no release dates, so the 8-week window behind the hit label cannot be checked; findings are observational, and duration and genre are correlated, so the duration effect may partly reflect genre mix."}
 ]}
```