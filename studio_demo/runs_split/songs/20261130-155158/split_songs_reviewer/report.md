I checked all 12 insights against `songs.csv`, which is the other half of the catalogue, so the analysts' stated counts are not expected to match exactly. Overall hit rate here is 13.6% (204 of 1,500). The JSON below uses numbers recomputed on this file. A verdict of "keep" means the claim holds up; "revise" means the claim needed a change; "drop" means it fails on the holdout.

**Analyst 1**
- **1 (≤3:30):** Direction holds, but "twice" is overstated. The ratio is about 1.5x, and the holdout ratio is 16.0% vs 10.4%.
- **2 (pop ≤3:00):** Drop. It doesn't replicate (19.8% vs 13.2%, n=81, p=0.10), so the "highest group" claim fails.
- **3 (hip-hop ≤3:30):** Keep. It replicates strongly (p<0.001).
- **4 (indie/jazz):** Revise. The rate is about 40% of the rest, not a quarter.
- **5 (danceability ≥0.7 with ≤3:30):** Keep. The effect is concentrated in short songs: for longer songs the holdout gap is 17.1% vs 13.1% (p=0.12).
- **6 (energy <0.3):** Drop. No difference on the holdout (15.4% vs 13.5%, p=0.55).

**Analyst 2**
- **7 (major label):** Revise. The lift is about 1.8x, not 2.7x.
- **8 (major and ≥100k followers):** Keep.
- **9 (hip-hop major):** Keep. It is the top genre×label group on the holdout.
- **10 (featured artist):** Drop. No effect on the holdout (14.9% vs 13.2%, p=0.39).
- **11 (explicit hip-hop):** Revise. The statement compared against non-explicit hip-hop, but the "elsewhere" field is the rest of the catalogue. The holdout shows explicit hip-hop at 27.6% vs 13.6% for non-explicit hip-hop.
- **12 (jazz):** Revise. The rate is about 6%, not "almost never" at 2.5%. It is still the lowest genre.

The analysts' data-issue notes hold up. Excluding `playlist_adds` as post-release leakage is correct. The holdout also contains `danceability` = -1 (55 rows, hit rate 10.9%), so that issue is not specific to their half.

```json
{"decisions": [
 {"id": 1, "verdict": "revise", "reason": "Holds on the holdout, but the gap is about 1.5x (16.0% vs 10.4%), not twice."},
 {"id": 2, "verdict": "drop", "reason": "Does not replicate (19.8% vs 13.2%, n=81, p=0.10), so the 'highest group' claim fails."},
 {"id": 3, "verdict": "keep", "reason": "Replicates strongly (25.4% vs 11.9%, n=185, p<0.001)."},
 {"id": 4, "verdict": "revise", "reason": "Direction holds, but the rate is about 40% of the rest (6.6% vs 15.2%), not a quarter."},
 {"id": 5, "verdict": "keep", "reason": "Replicates (25.8% vs 10.6%, p<0.001), and the effect is much weaker for songs over 3:30."},
 {"id": 6, "verdict": "drop", "reason": "No difference on the holdout (15.4% vs 13.5%, p=0.55)."},
 {"id": 7, "verdict": "revise", "reason": "Holds, but the lift is about 1.8x (18.9% vs 10.3%), not 2.7x."},
 {"id": 8, "verdict": "keep", "reason": "Replicates (25.9% vs 11.7%, n=205, p<0.001)."},
 {"id": 9, "verdict": "keep", "reason": "Holds, and it is the highest genre×label group on the holdout (31.2%, n=125)."},
 {"id": 10, "verdict": "drop", "reason": "No effect on the holdout (14.9% vs 13.2%, p=0.39)."},
 {"id": 11, "verdict": "revise", "reason": "Explicit hip-hop does hit about twice as often, but the stated comparator (non-explicit hip-hop) differs from the group's elsewhere field (rest of catalogue)."},
 {"id": 12, "verdict": "revise", "reason": "Jazz is still the lowest genre, but the rate is about 6% (5.7%), not 2.5%."}
],
 "insights": [
  {"id": 1, "statement": "Songs up to 210 seconds (3:30) hit at about 1.5 times the rate of longer songs (16.0% vs 10.4%).",
   "group": [["duration_sec", "<=", 210]],
   "hit_rate_in_group": 0.160, "hit_rate_elsewhere": 0.104, "n_in_group": 856},
  {"id": 3, "statement": "Hip-hop songs of 210 seconds or less hit at about twice the rate of the rest of the catalogue (25.4% vs 11.9%).",
   "group": [["genre", "==", "hip-hop"], ["duration_sec", "<=", 210]],
   "hit_rate_in_group": 0.254, "hit_rate_elsewhere": 0.119, "n_in_group": 185},
  {"id": 4, "statement": "Indie and jazz songs hit at under half the rate of other genres (6.6% vs 15.2%).",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.066, "hit_rate_elsewhere": 0.152, "n_in_group": 274},
  {"id": 5, "statement": "Danceable songs (danceability 0.7 or higher) of 210 seconds or less hit at 25.8%, against 10.6% for the rest of the catalogue.",
   "group": [["danceability", ">=", 0.7], ["duration_sec", "<=", 210]],
   "hit_rate_in_group": 0.258, "hit_rate_elsewhere": 0.106, "n_in_group": 295},
  {"id": 7, "statement": "Major-label songs hit at about 1.8 times the rate of non-major songs (18.9% vs 10.3%).",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.189, "hit_rate_elsewhere": 0.103, "n_in_group": 570},
  {"id": 8, "statement": "Major-label songs by artists with at least 100,000 followers hit at 25.9%, against 11.7% for all other songs.",
   "group": [["major_label", "==", 1], ["artist_followers", ">=", 100000]],
   "hit_rate_in_group": 0.259, "hit_rate_elsewhere": 0.117, "n_in_group": 205},
  {"id": 9, "statement": "Hip-hop songs on a major label hit at 31.2%, the highest rate of any genre-and-label group, against 12.0% for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.312, "hit_rate_elsewhere": 0.120, "n_in_group": 125},
  {"id": 11, "statement": "Explicit hip-hop songs hit at 27.6%, about twice the 11.5% for all other songs; non-explicit hip-hop songs hit at only 13.6%.",
   "group": [["genre", "==", "hip-hop"], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.276, "hit_rate_elsewhere": 0.115, "n_in_group": 192},
  {"id": 12, "statement": "Jazz songs hit at about 6%, the lowest rate of any genre, against 14.2% for all other songs.",
   "group": [["genre", "==", "jazz"]],
   "hit_rate_in_group": 0.057, "hit_rate_elsewhere": 0.142, "n_in_group": 106}
 ]}
```