Five of the six insights below hold up on a significance test (Fisher's exact, p < 0.001) and the major-label and follower effects persist within each other's tiers. The jazz group is small (n=81). Release timing shows no reliable effect: January/June releases hit 15.6% vs 12.3% elsewhere (p = 0.09), so I left it out.

Group definitions are in the JSON. "Elsewhere" means every song outside the group. Major label and follower count are correlated (Spearman 0.30), so the major-label figure partly reflects bigger artists. It still holds within each follower tier: 17.7% vs 6.9% for small-following artists, and 33.5% vs 18.0% for large ones.

I saved the check script as `verify_insights.py`; it recomputes each group's numbers from its conditions.

**Insights**

1. Songs on a major label hit at 22.8% versus 8.4% for all other songs.
2. Songs by artists in the top follower quintile (≥113,401 followers) hit at 26.7% versus 10.1% elsewhere.
3. Major-label hip-hop songs hit at 33.6% versus 11.8% elsewhere (n=107).
4. Major-label explicit songs hit at 28.9% versus 11.7% elsewhere (n=149). Within major-label songs, explicit versus clean is 28.9% vs 21.7%, a smaller gap.
5. Independent songs by artists with ≤20,680 followers (the bottom 40%) hit at 4.7% versus 17.4% elsewhere, so this is the weakest segment to sign.
6. Jazz songs hit at 2.5% versus 14.0% elsewhere (n=81, so treat with caution).

**Data issues**

- `playlist_adds` is counted through 31 Dec 2025, after release, so it is an outcome rather than a predictor. I excluded it from the analysis.
- `artist_followers` is heavily right-skewed (median ~30k, max ~3.4M), so I used thresholds and quintiles rather than a linear measure.
- `release_month` covers only January–June, so the data does not show the whole year.
- No missing values or duplicate track IDs were found.

```json
{"insights": [
  {"statement": "Songs released on a major label hit the Top 200 at roughly 2.7 times the rate of all other songs.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.084, "n_in_group": 517},
  {"statement": "Songs by artists in the top follower quintile (at least 113,401 followers on release date) hit at about 2.6 times the rate of songs by all other artists.",
   "group": [["artist_followers", ">=", 113401]],
   "hit_rate_in_group": 0.267, "hit_rate_elsewhere": 0.101, "n_in_group": 300},
  {"statement": "Hip-hop songs released on a major label hit at nearly three times the rate of all other songs.",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.336, "hit_rate_elsewhere": 0.118, "n_in_group": 107},
  {"statement": "Explicit songs released on a major label hit at about 2.5 times the rate of all other songs.",
   "group": [["explicit", "==", 1], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.289, "hit_rate_elsewhere": 0.117, "n_in_group": 149},
  {"statement": "Songs released independently by artists in the bottom 40% by follower count (at most 20,680 followers) hit at about a quarter of the rate of all other songs.",
   "group": [["major_label", "==", 0], ["artist_followers", "<=", 20680]],
   "hit_rate_in_group": 0.047, "hit_rate_elsewhere": 0.174, "n_in_group": 471},
  {"statement": "Jazz songs hit at about one-fifth of the rate of all other songs (small sample, n=81).",
   "group": [["genre", "==", "jazz"]],
   "hit_rate_in_group": 0.025, "hit_rate_elsewhere": 0.140, "n_in_group": 81}
 ],
 "data_issues": [
  {"column": "playlist_adds", "issue": "Counted through 31 Dec 2025, after release, so it is an outcome rather than a predictor; excluded from the analysis."},
  {"column": "artist_followers", "issue": "Heavily right-skewed (median about 30k, max about 3.4M), so I used thresholds and quintiles rather than a linear measure."},
  {"column": "release_month", "issue": "Only January to June appear, so the data covers half of 2025 and the findings may not hold for later releases."}
 ]}
```