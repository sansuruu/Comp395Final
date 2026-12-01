The strongest pre-release signals are label status, artist size, danceability, song length, and genre. Playlist additions must be excluded because they are measured after the chart window closes.

**Data checks**
- **`danceability`:** 127 rows are exactly -1.0, outside the 0–1 range. I treated them as missing in `songs_clean.csv`. Their hit rate (14%) is close to average, so excluding them changes little.
- **`playlist_adds`:** It is counted through December 31, 2025, long after the 8-week chart window, so it is an outcome measure. It almost separates hits from non-hits: no song with 1,190 or fewer adds is a hit. I excluded it from every insight. Using it would be leakage.
- **`tempo_bpm`:** 33 songs are below 60 BPM, which is implausible for most of these genres and likely reflects half-tempo tracking errors. I kept them but used tempo in no insight.
- Other columns: no duplicates, no blanks, and the codes match the codebook. Release months are January–June, as the codebook says. Friday accounts for 39% of releases. That fits normal release practice and shows no sign of a coding error, so I did not treat it as a problem.

**Checks on the insights**
- The major-label and follower effects still hold when you compare within follower quartiles and within major and independent releases. A multivariable logit keeps major label, followers, danceability, duration, hip-hop, and indie/jazz as significant.
- Energy, explicit, featured artist, key, mode, and release timing showed no reliable effect worth reporting, so they are left out. Featured artist was significant in the model but small.
- These are associations, not causes. I tested several groups, though each reported gap is large with a sample of at least 486.

**Files saved here**
- `results.json`: the final insights and data issues.
- `songs_clean.csv`: the data with the sentinel values set to missing.
- `analysis/`: the scripts used.

```json
{"insights": [
  {"statement": "Songs released on a major label hit at about twice the rate of independent releases.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.208, "hit_rate_elsewhere": 0.094, "n_in_group": 1087},
  {"statement": "Songs by artists with 88,000 or more followers (roughly the top quarter) hit at about 2.5 times the rate of smaller artists.",
   "group": [["artist_followers", ">=", 88000]],
   "hit_rate_in_group": 0.245, "hit_rate_elsewhere": 0.098, "n_in_group": 751},
  {"statement": "Major-label songs by artists with 88,000+ followers hit at about 2.6 times the rate of all other songs, making this the strongest screen here.",
   "group": [["major_label", "==", 1], ["artist_followers", ">=", 88000]],
   "hit_rate_in_group": 0.287, "hit_rate_elsewhere": 0.110, "n_in_group": 429},
  {"statement": "Songs with danceability above 0.75 hit at nearly twice the rate of less danceable songs.",
   "group": [["danceability", ">", 0.75]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.114, "n_in_group": 699},
  {"statement": "Songs 175 seconds or shorter hit more often than longer songs.",
   "group": [["duration_sec", "<=", 175]],
   "hit_rate_in_group": 0.187, "hit_rate_elsewhere": 0.122, "n_in_group": 616},
  {"statement": "Hip-hop songs hit at nearly twice the baseline rate.",
   "group": [["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.116, "n_in_group": 633},
  {"statement": "Indie and jazz songs rarely hit, at about a third of the rate of other songs.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.056, "hit_rate_elsewhere": 0.150, "n_in_group": 486}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows hold -1.0, outside the 0-1 range and most likely a missing-value code; I set them to missing in songs_clean.csv and kept them out of the danceability group, though they remain in the comparison rate (which shifts it by about 0.002)."},
  {"column": "playlist_adds", "issue": "Counted through December 31, 2025, long after the 8-week chart window, so it is an outcome-side measure that almost separates hits (no song with 1,190 or fewer adds is a hit); I excluded it from every insight and it must not be used as a predictor."},
  {"column": "tempo_bpm", "issue": "33 songs are below 60 BPM (minimum 34.9), which is implausible for most of these genres and likely reflects half-tempo tracking errors; I kept the values but used tempo in no insight, since its effect is weak."}
 ]}
```