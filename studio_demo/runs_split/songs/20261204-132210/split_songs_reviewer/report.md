Most of the analysts' numbers don't reproduce on `songs.csv`, which is expected since it's the half they never saw. The direction survives for most insights, but several effects are much smaller and two groups were wrong.

**How I judged them:** "keep" means the claim, group, and direction hold on this file, with numbers restated from `songs.csv`. "Revise" means the group or wording needed fixing. "Drop" means it doesn't hold up. Two-sided two-proportion tests on this file: the insights I kept are all at p ≤ 0.04.

- **Insight 3 (pop, short)** is not significant (19.8% vs 13.2%, p ≈ 0.10). Pop overall shows no lift, so this is just the short-song effect in one genre.
- **Insight 4 (hip-hop in major mode)**: minor-mode hip-hop still hits at 19.2%, so the mode condition adds nothing. I revised the group to hip-hop alone.
- **Insight 6 (jazz)** replicates, but indie is nearly as low (7.1%), so "weakest by a wide margin" is overstated.
- **Insight 7 (low energy)** does not replicate: 15.4% vs 13.5%, p ≈ 0.58.
- **Insight 8 (major label)** holds, but the lift is about 1.8×, not 2.7×.
- **Insight 11 (explicit)** is compared against clean major-label hip-hop (19.2%, n=52), with p ≈ 0.015.
- **Insight 5 (danceability)**: the 55 rows at −1 hit at 10.9%, so they do not drive the comparison.

The analysts' data-issue notes check out against the codebook (the `playlist_adds` leak and the skewed followers). The base hit rate on this file is 13.6%.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Short songs hit more here too (17.4% vs 12.3%, p≈0.01), though the lift is smaller than the analysts reported."},
 {"id": 2, "verdict": "keep", "reason": "Long songs hit less here too (9.3% vs 14.4%, p≈0.04), a weaker but consistent drag."},
 {"id": 3, "verdict": "drop", "reason": "Pop short songs are not significant here (19.8%, n=81, p≈0.10), and pop overall shows no lift, so this is just the short-song effect in one genre."},
 {"id": 4, "verdict": "revise", "reason": "Major mode adds nothing (minor-mode hip-hop still hits at 19.2%), so the real signal is hip-hop alone at 21.7%."},
 {"id": 5, "verdict": "keep", "reason": "Danceability ≥0.7 holds strongly here (22.2% vs 9.3%), and the −1 rows hit at 10.9%, so they do not drive the result."},
 {"id": 6, "verdict": "revise", "reason": "Jazz is low here (5.7% vs 14.2%, p≈0.01), but indie (7.1%) is nearly as low, so 'weakest by a wide margin' is overstated."},
 {"id": 7, "verdict": "drop", "reason": "Low energy does not predict hits on this file (15.4% vs 13.5%, p≈0.58), so the original 4.8% was not replicated."},
 {"id": 8, "verdict": "revise", "reason": "Major-label songs still hit more (18.9% vs 10.3%, p<0.001), but the ratio is about 1.8×, not 2.7×."},
 {"id": 9, "verdict": "keep", "reason": "Top-fifth artist followers hit at 26.6% vs 10.3%, and the lift holds within both major and independent releases."},
 {"id": 10, "verdict": "keep", "reason": "Major-label hip-hop replicates strongly (31.2% vs 12.0%, p<0.001), with a smaller but still large lift."},
 {"id": 11, "verdict": "keep", "reason": "Explicit major-label hip-hop beats clean (39.7% vs 19.2%, p≈0.015), so the direction holds, with a smaller gap."},
 {"id": 12, "verdict": "keep", "reason": "Non-major indie and jazz songs rarely hit here too (3.7% vs 14.8%, p<0.001), a strong replication."}
 ],
 "insights": [
  {"id": 1, "statement": "Songs of 180 seconds or less hit at 17.4%, versus 12.3% for all other songs.",
   "group": [["duration_sec", "<=", 180]],
   "hit_rate_in_group": 0.174, "hit_rate_elsewhere": 0.123, "n_in_group": 386},
  {"id": 2, "statement": "Songs longer than 240 seconds hit at 9.3%, versus 14.4% for all other songs.",
   "group": [["duration_sec", ">", 240]],
   "hit_rate_in_group": 0.093, "hit_rate_elsewhere": 0.144, "n_in_group": 225},
  {"id": 4, "statement": "Hip-hop songs hit at 21.7%, versus 11.3% for all other songs.",
   "group": [["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.217, "hit_rate_elsewhere": 0.113, "n_in_group": 332},
  {"id": 5, "statement": "Songs with danceability of 0.7 or more hit at 22.2%, versus 9.3% for all other songs.",
   "group": [["danceability", ">=", 0.7]],
   "hit_rate_in_group": 0.222, "hit_rate_elsewhere": 0.093, "n_in_group": 500},
  {"id": 6, "statement": "Jazz songs hit at 5.7%, versus 14.2% for all other songs, though indie (7.1%) is nearly as low.",
   "group": [["genre", "==", "jazz"]],
   "hit_rate_in_group": 0.057, "hit_rate_elsewhere": 0.142, "n_in_group": 106},
  {"id": 8, "statement": "Major-label songs hit at 18.9%, versus 10.3% for independent songs, about 1.8 times the rate.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.189, "hit_rate_elsewhere": 0.103, "n_in_group": 570},
  {"id": 9, "statement": "Songs by artists with more than 112,778 followers hit at 26.6%, versus 10.3% for all other songs.",
   "group": [["artist_followers", ">", 112777.8]],
   "hit_rate_in_group": 0.266, "hit_rate_elsewhere": 0.103, "n_in_group": 301},
  {"id": 10, "statement": "Major-label hip-hop songs hit at 31.2%, versus 12.0% for all other songs.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.312, "hit_rate_elsewhere": 0.120, "n_in_group": 125},
  {"id": 11, "statement": "Explicit major-label hip-hop songs hit at 39.7%, versus 19.2% for clean major-label hip-hop songs and 12.3% for all other songs.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.397, "hit_rate_elsewhere": 0.123, "n_in_group": 73},
  {"id": 12, "statement": "Independent indie and jazz songs hit at only 3.7%, versus 14.8% for all other songs.",
   "group": [["major_label", "==", 0], ["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.037, "hit_rate_elsewhere": 0.148, "n_in_group": 163}
 ]}
```