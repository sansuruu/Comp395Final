**What makes a song a hit (2025 release set, n = 1,500, hit rate 13.4%)**

Artist scale and label status matter most. Release timing shows no signal, so I'd leave it out of signing decisions. Genre matters mainly as a modifier: hip-hop and pop respond most to scale, while indie and jazz rarely hit.

Each group below is defined with the exact conditions in the JSON. Group C overlaps with A and B, and D and E are subsets of B and A respectively. Logistic regression (with genre, month and weekday controls) keeps major label, featured artist and log followers significant. Explicit lyrics drop out once controls are added (p ≈ 0.17), and month and weekday are not significant (p ≈ 0.37 and 0.76).

Notes:
- Followers cutoffs come from the quartiles of this file: top quartile is above 82,976; bottom half is at or below 30,348.
- Hit rates for a group are compared with all songs outside it.

```json
{"insights": [
  {"statement": "Major-label releases hit at about 2.7 times the rate of independent releases (22.8% vs 8.4%).",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.084, "n_in_group": 517},
  {"statement": "Songs by artists in the top follower quartile (more than 82,976 followers) hit at 24.5%, against 9.7% for everyone else.",
   "group": [["artist_followers", ">", 82976]],
   "hit_rate_in_group": 0.245, "hit_rate_elsewhere": 0.097, "n_in_group": 375},
  {"statement": "Major-label songs by top-quartile follower artists hit at 31.4%, the strongest scale-plus-label combination, against 10.5% for all other songs.",
   "group": [["major_label", "==", 1], ["artist_followers", ">", 82976]],
   "hit_rate_in_group": 0.314, "hit_rate_elsewhere": 0.105, "n_in_group": 207},
  {"statement": "Songs with a featured guest artist by top-quartile follower artists hit at 37.4%, the highest rate of any group this size, against 11.7% for all other songs.",
   "group": [["featured_artist", "==", 1], ["artist_followers", ">", 82976]],
   "hit_rate_in_group": 0.374, "hit_rate_elsewhere": 0.117, "n_in_group": 99},
  {"statement": "Major-label hip-hop songs hit at 33.6%, against 11.8% for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.336, "hit_rate_elsewhere": 0.118, "n_in_group": 107},
  {"statement": "Independent releases by artists at or below the median follower count (30,348) almost never hit, at 5.4%, against 18.5% for all other songs.",
   "group": [["major_label", "==", 0], ["artist_followers", "<=", 30348]],
   "hit_rate_in_group": 0.054, "hit_rate_elsewhere": 0.185, "n_in_group": 579}
 ],
 "data_issues": [
  {"column": "playlist_adds", "issue": "Counted through December 31, 2025, after the 8-week hit window, so it is a post-release outcome and leaks the target; I excluded it from all analysis."},
  {"column": "release_day", "issue": "Holds the weekday (Mon–Sun), not a day of the month as the name suggests; I analysed it as weekday. Friday is 39% of releases (584 of 1,500), which may reflect industry norms or a recording artifact."},
  {"column": "release_month", "issue": "Covers only January to June, consistent with the codebook but narrower than 'released in 2025'; the second half of the year is missing, so timing conclusions cover H1 only. Also, songs released late in the window may not have had a full 8 weeks before the data was pulled, which could understate their hit rates."},
  {"column": "artist_followers", "issue": "Strongly right-skewed (median 30,349, maximum about 3.4 million), so I analysed it by quartile and log scale rather than raw values."},
  {"column": null, "issue": "The data is otherwise clean: no missing values, no duplicate track_id, and all categorical values are consistent. The codebook says songs were released January to June, while the brief says 2025, so I treated H1 as the coverage."}
]}
```