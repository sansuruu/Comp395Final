Five findings held up. Major label, artist followers, and genre-by-label explain most of the variation. Release timing and featured guests did not give a clear signal once I checked them.

**Insights**

1. **Major-label releases hit far more often.** 22.8% of major-label songs hit, against 8.4% of the rest (517 songs).
2. **Songs by the top fifth of artists by followers hit most.** Artists with more than 112,778 followers hit at 26.7%, against 10.1% for all other songs (300 songs). Among major-label songs alone, the top quartile hits at 35.7% against 11.5% for the bottom quartile.
3. **Major-label hip-hop is the strongest genre-and-label combination.** It hits at 33.6%, against 11.8% for all other songs (107 songs).
4. **Explicit major-label hip-hop hits more than clean.** Explicit songs in that group hit at 41.3% (63 songs), against 22.7% for clean major-label hip-hop (44 songs). Explicit lyrics matter little outside hip-hop; for independent releases the explicit rates are 9.2% vs 8.2%.
5. **Independent indie and jazz songs rarely hit.** Non-major indie and jazz songs hit at 2.8% (141 songs), against 14.5% for all others.

**Checked and not reported**
- Featured guests lift hit rates overall (18.2% vs 11.7%), but most of that comes from major-label mix. Among independents the lift is real (14.1% vs 6.5%, p < 0.001), but a global comparison hides it, so I left it out.
- Release month and day show no reliable effect (p = 0.37 and 0.76). January's 16.2% is not distinguishable from noise.

These are associations, not causes. Label, followers, and genre are tangled together, and the data cannot separate them cleanly.

**Data issues**
- `playlist_adds` (not one of my columns) counts plays through December 2025, after the hit window, so it would leak the outcome. I excluded it from the analysis.
- `artist_followers` is heavily right-skewed (median about 30k, maximum 3.4M). I used a percentile threshold rather than a raw linear scale.

The file has no missing values or duplicate track IDs, and every song released January–June has its full eight-week window. The analysis script is saved as `hit_analysis.py` in the working directory.

```json
{"insights": [
  {"statement": "Major-label songs hit the Top 200 at about 2.7 times the rate of independent songs (22.8% vs 8.4%).",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.084, "n_in_group": 517},
  {"statement": "Songs by artists with more than 112,778 followers (the top fifth) hit at 26.7%, versus 10.1% for all other songs.",
   "group": [["artist_followers", ">", 112777.8]],
   "hit_rate_in_group": 0.267, "hit_rate_elsewhere": 0.101, "n_in_group": 300},
  {"statement": "Major-label hip-hop songs hit at 33.6%, versus 11.8% for all other songs.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.336, "hit_rate_elsewhere": 0.118, "n_in_group": 107},
  {"statement": "Explicit major-label hip-hop songs hit at 41.3%, versus 22.7% for clean major-label hip-hop songs (44 songs) and 12.2% for all other songs.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.413, "hit_rate_elsewhere": 0.122, "n_in_group": 63},
  {"statement": "Independent (non-major) indie and jazz songs hit at only 2.8%, versus 14.5% for all other songs.",
   "group": [["major_label", "==", 0], ["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.028, "hit_rate_elsewhere": 0.145, "n_in_group": 141}
 ],
 "data_issues": [
  {"column": "playlist_adds", "issue": "Counts plays through December 2025, after the hit window, so it leaks the outcome; I excluded it from the analysis (it is outside my columns but is in the file)."},
  {"column": "artist_followers", "issue": "Heavily right-skewed (median about 30k, maximum 3.4M), so I used percentile cut-offs rather than raw values or a linear scale."}
]}
```