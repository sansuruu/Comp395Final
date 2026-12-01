**Summary:** Label status, artist size, and genre predict hits much more strongly than featured artists or explicit lyrics. Release month and day show no reliable pattern (chi-square p = 0.37 and 0.76). The hit rate is 13.4% overall (201 of 1,500). These are associations in one file, not causal effects, and the groups overlap, so don't add their effects together.

**Data issues**
- `playlist_adds` is counted through Dec 31, 2025, so it happens after release and partly because of a hit. I left it out of the analysis.
- `artist_followers` is heavily right-skewed (median about 30k, max 3.4M). I used fixed thresholds (100k, 8.4k) instead of means.
- No missing values or duplicate `track_id`s. `release_month` is Jan–Jun, matching the codebook.

```json
{"insights": [
  {"statement": "Major-label songs hit at about 2.7 times the rate of non-major songs (22.8% vs 8.4%).",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.084, "n_in_group": 517},
  {"statement": "Major-label songs by artists with at least 100,000 followers hit at 31.6%, against 10.8% for all other songs.",
   "group": [["major_label", "==", 1], ["artist_followers", ">=", 100000]],
   "hit_rate_in_group": 0.316, "hit_rate_elsewhere": 0.108, "n_in_group": 187},
  {"statement": "Hip-hop songs on a major label hit at 33.6%, the highest rate of any genre-and-label group, against 11.8% for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.336, "hit_rate_elsewhere": 0.118, "n_in_group": 107},
  {"statement": "Songs with a featured guest artist hit at 18.2%, against 11.7% for songs without one.",
   "group": [["featured_artist", "==", 1]],
   "hit_rate_in_group": 0.182, "hit_rate_elsewhere": 0.117, "n_in_group": 384},
  {"statement": "Explicit hip-hop songs hit at 24.9%, about twice the 12.1% rate for non-explicit hip-hop songs.",
   "group": [["genre", "==", "hip-hop"], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.249, "hit_rate_elsewhere": 0.119, "n_in_group": 169},
  {"statement": "Jazz songs almost never hit (2.5%), the lowest rate of any genre, against 14.0% for all other songs.",
   "group": [["genre", "==", "jazz"]],
   "hit_rate_in_group": 0.025, "hit_rate_elsewhere": 0.140, "n_in_group": 81}
 ],
 "data_issues": [
  {"column": "playlist_adds", "issue": "It is counted through Dec 31, 2025, after release and partly as a result of a hit, so it would leak the outcome; I excluded it from the analysis."},
  {"column": "artist_followers", "issue": "The distribution is heavily right-skewed (median about 30k, max 3.4M), so I used fixed thresholds (100k, 8.4k) instead of averages; there were no missing or negative values."},
  {"column": null, "issue": "The file has only some of the dataset's columns, so the effects here may be confounded by columns the colleague holds, such as genre-by-label mix or marketing spend."}
 ]}
```