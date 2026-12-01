Seven insights survived the checks. The one I dropped is explicit (16.9% vs 12.3% raw, but p=0.11 after controlling for the other columns). Release month, day, key, mode, and energy showed no effect (all p > 0.4).

**Data issues handled**
- **`danceability`:** 127 rows are exactly -1.0, outside the 0–1 range, so I treated them as missing. They are excluded from the danceability model and cannot fall in the danceability group. Including them in the comparison group moves the rate only from 11.5% to 11.7%.
- **`playlist_adds`:** It is counted after release, and it separates hits from non-hits almost perfectly (no hit has fewer than 2,533). It also gets more time to accumulate for January releases than for June ones. I excluded it from all insights, since it can't inform a signing decision made at release.
- **`tempo_bpm`:** Three songs are below 40 BPM (34.9–37.4), which is implausibly slow for their genres and may be half-tempo errors. I kept them because no insight uses tempo and it has no effect in the model.

All other columns match the codebook: no blanks, no duplicate rows, and the release months are Jan–Jun as stated. Every insight below is about a non-overlapping or nested group that was checked against the other columns with a logistic regression (controlling for genre, release timing, mode, energy, tempo, duration, followers, danceability, featured, and explicit). Major label, followers, danceability, duration, featured artist, hip-hop, and indie/jazz all remained significant.

**Insights**
1. Major-label songs hit at 20.8% vs 9.4%, and the gap holds within every follower-count quartile.
2. Major-label hip-hop songs hit at 32.3% vs 11.9% for everything else.
3. Songs by artists with at least 100,000 followers hit at 25.3% vs 10.1%.
4. Indie and jazz songs hit at only 5.6% vs 15.0% for everything else.
5. Songs with danceability of at least 0.771 hit at 21.1% vs 11.7%, and the effect holds within most genres.
6. Songs longer than 233 seconds hit at 8.7% vs 14.7%.
7. Songs with a featured artist hit at 16.6% vs 12.5%. This is the weakest of the seven, with a small effect.

The analysis script is in `analysis_scripts/final.py`. The exploration and model scripts are in the same folder.

```json
{"insights": [
  {"statement": "Major-label songs hit at about twice the rate of independent-label songs (20.8% vs 9.4%), and the gap holds within each artist-follower quartile.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.2079, "hit_rate_elsewhere": 0.0936, "n_in_group": 1087},
  {"statement": "Major-label hip-hop songs are the strongest group, hitting at 32.3% vs 11.9% for all other songs.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.3233, "hit_rate_elsewhere": 0.1192, "n_in_group": 232},
  {"statement": "Songs by artists with at least 100,000 followers hit at 25.3% vs 10.1% for artists below that, and the effect persists after controlling for label and genre.",
   "group": [["artist_followers", ">=", 100000]],
   "hit_rate_in_group": 0.2530, "hit_rate_elsewhere": 0.1012, "n_in_group": 668},
  {"statement": "Indie and jazz songs rarely hit, at 5.6% vs 15.0% for all other genres.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.0556, "hit_rate_elsewhere": 0.1504, "n_in_group": 486},
  {"statement": "Songs with danceability of at least 0.771 (the top fifth of valid values) hit at 21.1% vs 11.7% for all other songs.",
   "group": [["danceability", ">=", 0.771]],
   "hit_rate_in_group": 0.2114, "hit_rate_elsewhere": 0.1168, "n_in_group": 577},
  {"statement": "Songs longer than 233 seconds hit at 8.7% vs 14.7% for shorter songs.",
   "group": [["duration_sec", ">", 233]],
   "hit_rate_in_group": 0.0867, "hit_rate_elsewhere": 0.1471, "n_in_group": 600},
  {"statement": "Songs with a featured guest artist hit at 16.6% vs 12.5% for solo songs; this is a small effect.",
   "group": [["featured_artist", "==", 1]],
   "hit_rate_in_group": 0.1658, "hit_rate_elsewhere": 0.1246, "n_in_group": 760}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows have the impossible value -1.0 (outside the 0–1 range), which I treated as missing and excluded from the danceability model; the danceability group cannot include them."},
  {"column": "playlist_adds", "issue": "The count is taken after release, runs through Dec 31 2025 (so January songs had about 12 months of exposure and June songs about 7), and separates hits from non-hits almost perfectly, so I excluded it from all insights because it can't inform a signing decision."},
  {"column": "tempo_bpm", "issue": "Three songs have tempos of 34.9–37.4 BPM, which is implausibly slow and may be half-tempo errors; I kept them because no insight uses tempo and they have negligible effect."}
 ]}
```