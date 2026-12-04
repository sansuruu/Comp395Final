I ran the analysis on all 3,000 rows and 16 columns. The strongest pre-release signals are a major label, a large artist following, high danceability, short duration, hip-hop, and a featured guest, with indie and jazz the weakest. Files are in this directory: `analysis.py` (reproduces everything), `insights.json`, and `run_log.txt`.

**Data problems**
- **`danceability`:** 127 rows hold the sentinel -1.0, outside the documented 0–1 range. I kept those rows, so they count as "elsewhere" in the danceability comparison. That makes the lift slightly conservative, since those rows have a higher hit rate than the other low-danceability songs.
- **`playlist_adds`:** It is counted through December 31, 2025, well after the 8-week hit window, and every hit has at least 2,533 adds. It reflects the outcome, so I excluded it from all predictors and insights.
- **`release_day`:** Friday holds 1,172 of 3,000 songs versus about 290 for each other day. Friday is a standard release day, so this may be real, but it could also be a default fill. Hit rates are flat across days, so no insight depends on it.

**Checks I ran**
- Key, mode, release month, release day, energy, and explicit showed no robust effect once other features were controlled, so I dropped them.
- Pop and latin lost significance after controls (p ≈ 0.08–0.09), so I kept only hip-hop.
- The major-label gap holds within each follower tercile, so it is not just a follower effect.
- Multivariable logistic model: major label, followers, danceability, duration, featured artist, and hip-hop all stay significant.

Choices I made: I set the follower threshold at the 80th percentile (113,411) and used 0.75 and 175 seconds as round cut-offs. These are descriptive hit rates, not causal effects. Hit rate here is the share of songs reaching the Top 200 within 8 weeks.

```json
{"insights": [
  {"statement": "Major-label songs hit at about 2.2x the rate of non-major releases, and the gap holds within each artist-follower tercile.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.2079, "hit_rate_elsewhere": 0.0936, "n_in_group": 1087},
  {"statement": "Songs by artists with more than about 113k followers hit at about 2.6x the rate of songs by smaller artists.",
   "group": [["artist_followers", ">", 113411.2]],
   "hit_rate_in_group": 0.265, "hit_rate_elsewhere": 0.1025, "n_in_group": 600},
  {"statement": "Songs with danceability of at least 0.75 hit at about 1.8x the rate of other songs (sentinel -1 rows fall in the other group).",
   "group": [["danceability", ">=", 0.75]],
   "hit_rate_in_group": 0.2023, "hit_rate_elsewhere": 0.1143, "n_in_group": 707},
  {"statement": "Songs 175 seconds or shorter hit more often than longer songs, with the effect strongest in pop and hip-hop.",
   "group": [["duration_sec", "<=", 175]],
   "hit_rate_in_group": 0.1867, "hit_rate_elsewhere": 0.1216, "n_in_group": 616},
  {"statement": "Hip-hop songs hit at about 1.8x the rate of songs in other genres, and the effect stays significant after controlling for followers, label and other features (adjusted odds ratio about 2.0).",
   "group": [["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.2054, "hit_rate_elsewhere": 0.1162, "n_in_group": 633},
  {"statement": "Songs with a featured guest artist hit more often, an effect that stays significant after controls.",
   "group": [["featured_artist", "==", 1]],
   "hit_rate_in_group": 0.1658, "hit_rate_elsewhere": 0.1246, "n_in_group": 760},
  {"statement": "Indie and jazz songs are the least likely to hit, at roughly one-third the rate of other genres.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.0556, "hit_rate_elsewhere": 0.1504, "n_in_group": 486}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows have the sentinel value -1.0, outside the documented 0-1 range; the rows are kept, and they fall outside the danceability >= 0.75 group, so they count as 'elsewhere'."},
  {"column": "playlist_adds", "issue": "Counted through 2025-12-31, well after the 8-week hit window, and hits have far more adds (minimum 2,533), so it reflects the outcome; excluded from all predictors and insights."},
  {"column": "release_day", "issue": "Friday holds 1,172 of 3,000 songs versus about 290 for each other day; plausibly the standard Friday release date, but it may also be a default fill. Hit rate is flat across days, so no insight depends on it."}
 ]}
```