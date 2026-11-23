Five things stand out for signing and promotion decisions. The strongest is artist scale combined with major-label backing. All numbers come from `hit_insights.py` (saved here as `insights.json`), and every group is a set of conditions anyone can re-run on `songs.csv`.

- **Major-label songs by artists with over 116,648 followers** hit about 30% of the time, versus 11% for everything else.
- **Independent songs by artists with 22,522 or fewer followers** hit about 5%, versus 17% elsewhere. This is the clearest group to pass on.
- **Major-label hip-hop** hits about 31%, roughly 2.5 times the rate for other songs.
- **Explicit major-label songs** hit about 26%, versus 12% elsewhere.
- **Jazz** hits 2 of 88 songs (about 2%), the weakest genre by a wide margin.
- **Songs of 150 seconds or shorter** hit about 31%, versus 12% for longer songs. This group is small (n=87) and overlaps with hip-hop and pop, so treat it as a lead rather than a rule.
- **January releases** hit about 20%, versus 12% for other months. The effect is modest, and with seven groups tested some of these could be chance.

Data caveats:
- **`playlist_adds` is excluded.** It counts plays through December 2025, after the 8-week hit window, and it separates the outcome almost perfectly: every song with more than about 1,180 adds is a hit, and no song below that is. It can't inform a signing decision.
- **`danceability` has 65 rows set to -1**, which is outside the 0–1 range and looks like a missing-value code. None of the insights use it.
- These are associations in one year of data, not causal effects.

```json
{"insights": [
  {"statement": "Major-label songs by artists with over 116,648 followers hit about 30% of the time, versus about 11% for everything else.",
   "group": [["major_label", "==", 1], ["artist_followers", ">", 116648]],
   "hit_rate_in_group": 0.303, "hit_rate_elsewhere": 0.111, "n_in_group": 178},
  {"statement": "Independent songs by artists with 22,522 or fewer followers hit only about 5%, versus about 17% for everything else; this is the group to pass on.",
   "group": [["major_label", "==", 0], ["artist_followers", "<=", 22522]],
   "hit_rate_in_group": 0.047, "hit_rate_elsewhere": 0.174, "n_in_group": 470},
  {"statement": "Major-label hip-hop songs hit about 31% of the time, roughly 2.5 times the rate for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.306, "hit_rate_elsewhere": 0.120, "n_in_group": 111},
  {"statement": "Explicit major-label songs hit about 26% of the time, versus about 12% for everything else.",
   "group": [["explicit", "==", 1], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.260, "hit_rate_elsewhere": 0.120, "n_in_group": 146},
  {"statement": "Jazz songs hit only about 2% of the time (2 of 88), the weakest genre by a wide margin.",
   "group": [["genre", "==", "jazz"]],
   "hit_rate_in_group": 0.023, "hit_rate_elsewhere": 0.141, "n_in_group": 88},
  {"statement": "Songs 150 seconds or shorter hit about 31% of the time, versus about 12% for longer songs (small group, n=87; partly overlaps hip-hop and pop).",
   "group": [["duration_sec", "<=", 150]],
   "hit_rate_in_group": 0.310, "hit_rate_elsewhere": 0.123, "n_in_group": 87}
]}
```