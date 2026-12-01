Most of the analysts' effects hold on `songs.csv` (the held-out half), but the sizes are smaller and several statements overreach. I checked each insight with Fisher's exact test and a within-stratum comparison where the claim depended on it. Insight 11 (featured artists) does not hold.

- **Revised (direction holds, numbers or wording change):** 1, 2, 3, 4, 5, 6, 7, 8, 9, 10. The biggest changes are insight 1, where the "strongest single signal" claim fails because the major-label effect is larger, and insight 6, where the ratio falls from about 2.7× to about 1.8×.
- **Dropped:** 11. The featured-artist lift is 14.9% vs 13.2% (p≈0.39), and within major or independent releases the gap is negligible.

Two notes on the data-issue claims. Analyst 2 says `release_day` holds weekday names rather than day of month, but the codebook defines it as day of week, so that is a misreading. Analyst 1's "72 values of -1.0" count can't be checked against this half, which has 55; the -1 sentinel itself is real. The "elsewhere" rates above exclude those sentinel rows.

I did not write any files; all checks were inline.

```json
{"decisions": [
 {"id": 1, "verdict": "revise", "reason": "Short songs still hit more often here (17.6% vs 12.4%, p≈0.02), but the effect is weaker than the major-label effect, so 'strongest single signal' is wrong."},
 {"id": 2, "verdict": "revise", "reason": "Long songs hit less often (9.1% vs 14.8%, p≈0.01); the direction holds but the numbers and n change."},
 {"id": 3, "verdict": "revise", "reason": "High danceability holds strongly (22.8% vs 11.3%, p<0.001), but the energy/mode comparison was never tested on this half and is removed."},
 {"id": 4, "verdict": "revise", "reason": "Pop/hip-hop songs of 200 seconds or shorter hit at 21.2% vs 11.8% (p<0.001), but calling it the 'highest-performing segment' overstates a subgroup picked from many cuts."},
 {"id": 5, "verdict": "revise", "reason": "Jazz and indie songs hit much less often (6.6% vs 15.2%, p<0.001); the direction holds and the numbers change."},
 {"id": 6, "verdict": "revise", "reason": "Major-label releases hit at 18.9% vs 10.3% (p<0.001), a smaller gap than reported (about 1.8× rather than 2.7×)."},
 {"id": 7, "verdict": "revise", "reason": "Top-20% follower major releases hit at 26.9% vs 11.7% (p<0.001), and still beat other major releases at 15.1% (p≈0.001), so the effect is not just the major-label effect."},
 {"id": 8, "verdict": "revise", "reason": "Major-label hip-hop hits at 31.2% vs 12.0% (p<0.001), but independent hip-hop shows no difference (p≈0.28), so the effect is specific to major releases."},
 {"id": 9, "verdict": "revise", "reason": "Independent releases by artists with 8,429 or fewer followers almost never hit (4.1% vs 15.4%, p<0.001), a strong effect with changed numbers."},
 {"id": 10, "verdict": "revise", "reason": "Explicit major releases hit at 25.7% vs 12.3% overall, but the explicit lift within major releases is smaller (25.7% vs 16.6%, p≈0.02), and the 'no lift on independent releases' claim is removed because that difference is not significant either way."},
 {"id": 11, "verdict": "drop", "reason": "Featured artists hit at 14.9% vs 13.2% (p≈0.39), with no lift within major (19.1% vs 18.9%) or independent releases (p≈0.26)."}
],
"insights": [
  {"id": 1, "statement": "Songs of 176 seconds or shorter hit at 17.6% versus 12.4% for all other songs, a real but modest effect.",
   "group": [["duration_sec", "<=", 176]],
   "hit_rate_in_group": 0.176, "hit_rate_elsewhere": 0.124, "n_in_group": 341},
  {"id": 2, "statement": "Songs longer than 233 seconds hit at only 9.1% versus 14.8% for all other songs.",
   "group": [["duration_sec", ">", 233]],
   "hit_rate_in_group": 0.091, "hit_rate_elsewhere": 0.148, "n_in_group": 307},
  {"id": 3, "statement": "Songs with danceability of at least 0.77 hit at 22.8% versus 11.3% for other songs with valid danceability.",
   "group": [["danceability", ">=", 0.77]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.113, "n_in_group": 298},
  {"id": 4, "statement": "Pop and hip-hop songs of 200 seconds or shorter hit at 21.2% versus 11.8% for all other songs.",
   "group": [["genre", "in", ["pop", "hip-hop"]], ["duration_sec", "<=", 200]],
   "hit_rate_in_group": 0.212, "hit_rate_elsewhere": 0.118, "n_in_group": 292},
  {"id": 5, "statement": "Jazz and indie songs hit at only 6.6% versus 15.2% for all other songs.",
   "group": [["genre", "in", ["jazz", "indie"]]],
   "hit_rate_in_group": 0.066, "hit_rate_elsewhere": 0.152, "n_in_group": 274},
  {"id": 6, "statement": "Major-label releases hit at 18.9% versus 10.3% for independent releases.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.189, "hit_rate_elsewhere": 0.103, "n_in_group": 570},
  {"id": 7, "statement": "Major-label releases by artists with at least 112,778 followers (top 20%) hit at 26.9%, versus 11.7% for all other songs and 15.1% for other major-label releases.",
   "group": [["major_label", "==", 1], ["artist_followers", ">=", 112778]],
   "hit_rate_in_group": 0.269, "hit_rate_elsewhere": 0.117, "n_in_group": 186},
  {"id": 8, "statement": "Major-label hip-hop songs hit at 31.2% versus 12.0% for all other songs; independent hip-hop shows no clear lift.",
   "group": [["major_label", "==", 1], ["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.312, "hit_rate_elsewhere": 0.120, "n_in_group": 125},
  {"id": 9, "statement": "Independent releases by artists with 8,429 or fewer followers (bottom 20%) hit at only 4.1%, versus 15.4% for all other songs.",
   "group": [["major_label", "==", 0], ["artist_followers", "<=", 8429]],
   "hit_rate_in_group": 0.041, "hit_rate_elsewhere": 0.154, "n_in_group": 242},
  {"id": 10, "statement": "Major-label songs marked explicit hit at 25.7% versus 12.3% for all other songs; within major releases the explicit lift is smaller, at 25.7% versus 16.6%.",
   "group": [["major_label", "==", 1], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.257, "hit_rate_elsewhere": 0.123, "n_in_group": 148}
]}
```