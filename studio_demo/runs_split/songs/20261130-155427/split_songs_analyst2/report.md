I analysed the artist and release columns against `hit` across all 1,500 songs. Overall, 13.4% of songs (201) hit. Major-label status, follower count, genre (hip-hop), and explicit lyrics on major releases all show strong gaps. Release timing shows no reliable effect, so I left it out of the insights. Group differences were tested with Fisher's exact test, and every insight below has p < 0.002. These are associations, not causal effects.

1. **Major-label releases hit at about 2.7× the rate of independent releases** (22.8% vs 8.4%, n=517).
2. **Major-label releases by artists with 112,778+ followers (top 20%) hit at 33.5%**, versus 10.9% for all other songs (n=167).
3. **Major-label hip-hop songs hit at 33.6%**, versus 11.8% for all other songs (n=107). This is the highest-hit-rate group in the data.
4. **Independent releases by artists with 8,429 or fewer followers (bottom 20%) almost never hit: 2.7%**, versus 15.6% for all other songs (n=258).
5. **Songs marked explicit and released on a major label hit at 28.9%**, versus 11.7% for all other songs (n=149). Explicit lyrics show no lift on independent releases (9.2% vs 8.2%), so this is a major-label effect.
6. **Songs with a featured guest artist hit at 18.2%**, versus 11.7% without (n=384). The lift appears within both major (25.9% vs 21.7%) and independent releases (14.1% vs 6.5%).

Release timing: Thursday releases hit at 17.2% (n=145) and January at 16.2%, but neither differs significantly from the rest (p≈0.16–0.17), so I don't recommend acting on them.

Data issues:
- `playlist_adds` is not in my analysis. Per the codebook, it counts plays through December 2025, which is after the 8-week hit window, so it would leak the outcome.
- `artist_followers` is heavily right-skewed (median about 30k, mean about 90k, max 3.4M), so I used threshold groups rather than a linear term.
- `release_day` holds weekday names (Fri, Sat, …), not day of the month as the column name suggests. I treated it as categorical. Friday accounts for 39% of releases.
- Some genres are small (jazz n=81, indie n=131), so genre-level rates are noisy. I used genre only in insight 3.
- No missing values or duplicate track IDs. The data matches the codebook's stated scope.

I ran the analysis inline and saved no files.

```json
{"insights": [
  {"statement": "Major-label releases hit at 22.8% versus 8.4% for independent releases.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.084, "n_in_group": 517},
  {"statement": "Major-label releases by artists with at least 112,778 followers (top 20%) hit at 33.5%, versus 10.9% for all other songs.",
   "group": [["major_label", "==", 1], ["artist_followers", ">=", 112778]],
   "hit_rate_in_group": 0.335, "hit_rate_elsewhere": 0.109, "n_in_group": 167},
  {"statement": "Major-label hip-hop songs hit at 33.6%, versus 11.8% for all other songs.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.336, "hit_rate_elsewhere": 0.118, "n_in_group": 107},
  {"statement": "Independent releases by artists with 8,429 or fewer followers (bottom 20%) hit at only 2.7%, versus 15.6% for all other songs.",
   "group": [["major_label", "==", 0], ["artist_followers", "<=", 8429]],
   "hit_rate_in_group": 0.027, "hit_rate_elsewhere": 0.156, "n_in_group": 258},
  {"statement": "Major-label songs marked explicit hit at 28.9%, versus 11.7% for all other songs; explicit has no lift on independent releases.",
   "group": [["major_label", "==", 1], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.289, "hit_rate_elsewhere": 0.117, "n_in_group": 149},
  {"statement": "Songs with a featured guest artist hit at 18.2%, versus 11.7% without, and the lift holds within both major and independent releases.",
   "group": [["featured_artist", "==", 1]],
   "hit_rate_in_group": 0.182, "hit_rate_elsewhere": 0.117, "n_in_group": 384}
 ],
 "data_issues": [
  {"column": "playlist_adds", "issue": "Counted through December 31, 2025, after the 8-week hit window, so it would leak the outcome; excluded from the analysis."},
  {"column": "artist_followers", "issue": "Heavily right-skewed (median about 30k, mean about 90k, max 3.4M); handled by using threshold groups instead of a linear term."},
  {"column": "release_day", "issue": "Contains weekday names, not day of month as the name suggests; treated as categorical, and Friday holds 39% of releases."},
  {"column": "genre", "issue": "Some genres are small (jazz n=81, indie n=131), so genre-level rates are noisy; genre is used only in insight 3."},
  {"column": null, "issue": "No missing values or duplicate track IDs were found; the data matches the codebook's scope."}
]}
```