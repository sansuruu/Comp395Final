The strongest drivers of hits here are being on a major label, having a large follower base, and genre combined with explicit or major-label status. Major label and followers are correlated, but each stays strong within the other's groups. Results are observational, not causal.

**Insights** (all groups are significant at p < 0.001 by Fisher's exact test, except as noted; the script is saved as `hit_analysis.py`):

1. Major-label releases hit at 22.8% versus 8.4% for independent releases.
2. Songs by artists in the top follower quintile (≥113,401 followers) hit at 26.7% versus 10.1% for everything else. Within major-label songs, the top quintile hits at 33.5% versus 17.7%, so followers matter beyond the label.
3. Hip-hop major-label songs hit at 33.6% versus 11.8% for everything else, the strongest genre-specific pattern.
4. Hip-hop explicit songs hit at 24.9% versus 11.9% elsewhere.
5. Major-label explicit songs hit at 28.9% versus 11.7% elsewhere.
6. Indie and jazz songs hit at only 4.2% versus 14.9% elsewhere, so they are the weakest group to sign for chart hits.

I checked but did not report these. Thursday releases hit at 17.2% versus 12.0% on Friday, but that is not significant (p ≈ 0.16). January releases (16.2%) are not significant either (p ≈ 0.17). Featured artists lift hits only on major-label songs (25.9% vs. 12.2% elsewhere, n=135); among independent songs the featured effect is not significant (14.1% vs. 13.3%, p ≈ 0.76). Explicit lyrics hurt rock (2.6%, n=38), so explicit is not a general signal.

```json
{"insights": [
  {"statement": "Major-label releases hit the Top 200 far more often than independent releases (22.8% vs 8.4%).",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.084, "n_in_group": 517},
  {"statement": "Songs by artists in the top follower quintile (at least 113,401 followers) hit at about 2.6 times the rate of other songs (26.7% vs 10.1%).",
   "group": [["artist_followers", ">=", 113401]],
   "hit_rate_in_group": 0.267, "hit_rate_elsewhere": 0.101, "n_in_group": 300},
  {"statement": "Hip-hop major-label songs have the highest hit rate of any genre and label combination in the data (33.6% vs 11.8% for everything else).",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.336, "hit_rate_elsewhere": 0.118, "n_in_group": 107},
  {"statement": "Hip-hop songs marked explicit hit at about twice the rate of other songs (24.9% vs 11.9%).",
   "group": [["genre", "==", "hip-hop"], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.249, "hit_rate_elsewhere": 0.119, "n_in_group": 169},
  {"statement": "Major-label songs marked explicit hit at 28.9%, against 11.7% for all other songs.",
   "group": [["major_label", "==", 1], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.289, "hit_rate_elsewhere": 0.117, "n_in_group": 149},
  {"statement": "Indie and jazz songs rarely hit the chart (4.2%, against 14.9% for all other genres).",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.042, "hit_rate_elsewhere": 0.149, "n_in_group": 212}
 ],
 "data_issues": [
  {"column": "playlist_adds", "issue": "Counted through December 31, 2025, well past the 8-week hit window, so it is a post-outcome measure; I excluded it from every analysis."},
  {"column": "artist_followers", "issue": "Strongly right-skewed (median about 30k, maximum 3.4M), so I used quintile thresholds rather than a linear effect; no missing or negative values."},
  {"column": "release_day", "issue": "This is a day of the week, not a date, and 39% of songs are Friday releases, so the non-Friday groups are small and the day effects are not significant."},
  {"column": "genre", "issue": "Some genre-by-label cells are small (jazz has 81 songs, 28 of them major-label), so those rates have wide uncertainty and should be treated as directional."},
  {"column": null, "issue": "major_label and artist_followers are correlated (major-label artists tend to have more followers), so the observed label effect partly reflects audience size; each effect still holds within the other's groups. No duplicate track_ids or missing values were found."}
]}
```