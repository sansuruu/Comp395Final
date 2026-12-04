I analyzed all 3,000 rows and 16 columns. The overall hit rate is 13.5%. Six insights survived my checks. Files are in the working directory: `analysis.py` (reproduces everything), `insights.json`, and `report.md`.

**Data problems handled**
- **`danceability`** has 127 rows at -1, outside the 0–1 range. It looks like a missing-value code. I didn't treat it as a real value, and the danceability group's condition excludes those rows.
- **`playlist_adds`** is counted through Dec 31, 2025, so it is a post-release outcome. It would leak the answer, so I excluded it from every insight.
- **`release_day`**: Friday accounts for 39% of releases. It may be a release-day policy rather than an error, so I kept it and used it in no insight.
- **`artist_followers`** and **`major_label`** are correlated. Each effect holds within the other's strata, so neither is credited for the other.
- Nulls, duplicate IDs, duplicate rows, out-of-range categories and impossible numerics (zero or negative followers, tempo, duration) were all absent.

**Insights**
1. Major-label releases hit at about 2.2× the rate of others (20.8% vs 9.4%). The gap appears in every follower tier.
2. Artists with more than 113,411 followers (the top fifth) hit at 26.5% vs 10.2%. The effect holds within both label groups.
3. Major-label hip-hop is the strongest group: 32.3% vs 11.9%. It is the top genre-label combination.
4. Danceability above 0.771 hits at 21.1% vs 11.7%. The effect holds within both label groups.
5. Songs of 180 seconds or less hit at 18.2% vs 12.0%. The effect holds within both label groups.
6. Indie and jazz hit at 5.6% vs 15.0%. The gap holds at every follower tier and within both label groups.

Explicit and featured-artist songs also looked higher overall, but the featured effect disappeared among major-label releases, so I dropped both.

**Limits:** These are associations among released songs. They don't show that signing or promoting a song on these traits will produce a hit. `hit` is defined as reaching the Top 200 within 8 weeks, and the data doesn't say how songs were chosen for release.

```json
{"insights": [
  {"statement": "Major-label releases hit about twice as often as independent releases, and the gap persists within every artist-follower tier.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.208, "hit_rate_elsewhere": 0.094, "n_in_group": 1087},
  {"statement": "Songs by artists with more than 113,411 followers (the top fifth) hit at about 2.6 times the rate of all other songs.",
   "group": [["artist_followers", ">", 113411]],
   "hit_rate_in_group": 0.265, "hit_rate_elsewhere": 0.102, "n_in_group": 600},
  {"statement": "Hip-hop songs released on a major label hit at the highest rate of any genre-label combination.",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.323, "hit_rate_elsewhere": 0.119, "n_in_group": 232},
  {"statement": "Songs with danceability above 0.771 (top fifth of valid values) hit more than 1.8 times as often as the rest.",
   "group": [["danceability", ">", 0.771]],
   "hit_rate_in_group": 0.211, "hit_rate_elsewhere": 0.117, "n_in_group": 569},
  {"statement": "Songs 180 seconds or shorter hit about 1.5 times as often as longer songs, in both major and independent releases.",
   "group": [["duration_sec", "<=", 180]],
   "hit_rate_in_group": 0.182, "hit_rate_elsewhere": 0.120, "n_in_group": 731},
  {"statement": "Indie and jazz songs hit at barely a third of the rate of all other genres, and the gap holds at every artist-follower tier.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.056, "hit_rate_elsewhere": 0.150, "n_in_group": 486}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows hold -1, outside the 0-1 range and likely a missing-value code; the danceability group's condition excludes them and they are not treated as real values."},
  {"column": "playlist_adds", "issue": "Counted through Dec 31 2025, so it is a post-release outcome that would leak the answer; I excluded it from all predictors and insights."},
  {"column": "hit", "issue": "Defined as reaching the Top 200 within 8 weeks while playlist_adds is measured over a much longer window, so both are outcomes rather than signing-time inputs."},
  {"column": "release_day", "issue": "Friday holds 39% of releases versus about 10% for each other day; it may reflect a release-day policy rather than an error, so I kept it as recorded and used it in no insight."},
  {"column": "artist_followers", "issue": "Strongly skewed and correlated with major_label; I checked each effect within the other's strata so neither is credited for the other."},
  {"column": null, "issue": "Checked for nulls, duplicate track_id values, duplicate rows, out-of-range categoricals and impossible numerics; none found beyond the danceability sentinel."}
]}
```