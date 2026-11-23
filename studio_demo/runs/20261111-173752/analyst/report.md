The strongest signals are label status, artist audience size, and a few genre and length patterns. Hit rate is 13.4% overall (201 of 1,500).

I dropped `playlist_adds` from the insights. It is counted through December 31, 2025, which is after the 8-week hit window, so it is an outcome measure, not something A&R can know at signing. Every hit has more than 1,181 playlist adds, and 201 of the 300 songs above that line are hits, so it is effectively the target. Two other candidates were not significant and are left out: featured artists on independent releases (14.9% vs 13.1%, p=0.5) and explicit songs on their own.

1. **Major-label releases** hit at 20.7% versus 9.4% for independents (n=531, p<0.001).
2. **Artists with at least 116,649 followers** (top 20% of the catalog) hit at 26.3% versus 10.2% (n=300, p<0.001).
3. **Major-label hip-hop** hits at 30.6% versus 12.0% for everything else (n=111, p<0.001). This is the best-performing segment I found.
4. **Jazz and electronic songs** hit at 4.9% versus 15.1% elsewhere (n=247, p<0.001). This is the clearest group to deprioritize.
5. **Songs of 150 seconds or less** hit at 31.0% versus 12.3% (n=87, p<0.001). The group is small, so treat the rate as noisy.
6. **January releases** hit at 19.7% versus 12.2% (n=249, p=0.002). This is the weakest result: I tested about 11 groups, so it could be chance.

Hit rate elsewhere is the complement of each group. P-values are from chi-square tests on each group against the rest. I did not save any files; all numbers come from inline pandas runs on `songs.csv`.

```json
{"insights": [
  {"statement": "Major-label releases hit at roughly twice the rate of independent releases.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.207, "hit_rate_elsewhere": 0.094, "n_in_group": 531},
  {"statement": "Songs by artists with at least 116,649 followers (the top 20% of artists in the data) hit at about 2.6 times the rate of other songs.",
   "group": [["artist_followers", ">=", 116648.6]],
   "hit_rate_in_group": 0.263, "hit_rate_elsewhere": 0.102, "n_in_group": 300},
  {"statement": "Major-label hip-hop songs are the strongest segment, hitting at 30.6%, about 2.5 times the rate of all other songs.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.306, "hit_rate_elsewhere": 0.120, "n_in_group": 111},
  {"statement": "Jazz and electronic songs hit at about one-third the overall rate, making them the clearest group to deprioritize.",
   "group": [["genre", "in", ["jazz", "electronic"]]],
   "hit_rate_in_group": 0.049, "hit_rate_elsewhere": 0.151, "n_in_group": 247},
  {"statement": "Songs of 150 seconds or less hit at 31.0%, about 2.5 times the rate of longer songs (small group, so the rate is noisy).",
   "group": [["duration_sec", "<=", 150]],
   "hit_rate_in_group": 0.310, "hit_rate_elsewhere": 0.123, "n_in_group": 87},
  {"statement": "Songs released in January hit at 19.7%, above the 12.2% for songs released in other months (weakest result; may be chance).",
   "group": [["release_month", "==", "Jan"]],
   "hit_rate_in_group": 0.197, "hit_rate_elsewhere": 0.122, "n_in_group": 249}
]}
```