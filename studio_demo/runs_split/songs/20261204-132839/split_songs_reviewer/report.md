Most of the directional findings hold up on the held-out half, but the magnitudes are overstated and four insights don't replicate. I checked each insight against `songs.csv` (1,500 songs, 204 hits, 13.6%). Every "elsewhere" rate is the complement of the group across all songs, matching the analysts' convention.

**Verdicts**

- **1 (short songs):** Revise. Direction holds, but the lift is about 1.5x (16.0% vs 10.4%), not 2x. The danceability filter wasn't needed for duration, so I dropped it from the group.
- **2 (songs over 270s had 0 hits):** Drop. This half has 46 such songs with 5 hits (10.9% vs 13.7%, p=0.83). The "zero hits" pattern doesn't replicate.
- **3 (danceable and short):** Revise. It replicates and is stronger here (25.6% vs 11.7%). Danceability alone also holds (22.5% vs 10.8%).
- **4 (low energy rarely hits):** Drop. Low-energy songs hit at 15.4% vs 13.5% (n=104, p=0.55), so there is no effect.
- **5 (short hip-hop, "twice other hip-hop"):** Revise. Short hip-hop hits at 25.4% vs 11.9% for all other songs, which replicates. But the "twice other hip-hop" framing is wrong: longer hip-hop hits at 17.0%, so the ratio is about 1.5x. I changed the comparison to all other songs.
- **6 (indie is weak):** Revise. Direction holds (7.1% vs 14.4%, p=0.008), but it is about half the rate, not "well under half."
- **7 (major label):** Revise. Replicates at 18.9% vs 10.3%, about 1.8x rather than 2.7x. It also holds within follower strata (14.5% vs 8.2% below the cutoff, 25.9% vs 21.2% above), so it isn't just followers.
- **8 (top-quartile followers):** Revise. I kept the analysts' fixed cutoff of 82,976 for A&R use. It gives 23.3% vs 10.0% (n=408). That is no longer exactly a quartile on this file, so I dropped the "quartile" wording.
- **9 (major-label hip-hop):** Revise. Replicates at 31.2% vs 12.0% (n=125).
- **10 (explicit hip-hop):** Revise. Replicates at 27.6% vs 11.5% (n=192). Against non-explicit hip-hop the gap is 27.6% vs 13.6%, which is still large.
- **11 (pop/latin with guest artist):** Drop. This half shows 17.9% vs 13.2% (n=123, p=0.17). Featured artists overall don't matter either (p=0.39), so the "significant overall" claim in analyst 2's report doesn't hold here.
- **12 (indie and jazz):** Revise. Replicates strongly at 6.6% vs 15.2% (n=274, p<0.001).

**Data issues.** The analysts' data-issue notes were accurate in substance but describe their own half. Here there are 55 rows with danceability −1 (not 72), and 14 songs under 60 BPM (not 19). Analyst 1's null results on tempo, mode, and key are not in the insight list, so I did not revisit them.

I deleted my scratch script, which I had written outside the working directory. No files in the working directory were changed.

```json
{"decisions": [
 {"id": 1, "verdict": "revise", "reason": "Direction holds, but the lift is about 1.5x (16.0% vs 10.4%), not 2x, and the danceability filter is unnecessary for a duration rule."},
 {"id": 2, "verdict": "drop", "reason": "Songs over 270s hit at 10.9% (5 of 46) here, against 13.7% elsewhere, so the zero-hit pattern does not replicate."},
 {"id": 3, "verdict": "revise", "reason": "Replicates and is stronger here (25.6% vs 11.7%, n=207), so only the numbers needed updating."},
 {"id": 4, "verdict": "drop", "reason": "Low-energy songs hit at 15.4% vs 13.5% (n=104, p=0.55), so the claimed effect is absent."},
 {"id": 5, "verdict": "revise", "reason": "Short hip-hop replicates (25.4% vs 11.9% for all other songs), but the 'twice other hip-hop' framing is wrong because longer hip-hop hits at 17.0%."},
 {"id": 6, "verdict": "revise", "reason": "Indie is weak here (7.1% vs 14.4%, p=0.008), but it is about half the base rate, not well under half."},
 {"id": 7, "verdict": "revise", "reason": "Major-label effect replicates at about 1.8x (18.9% vs 10.3%) and holds within follower strata, so the 2.7x figure is overstated."},
 {"id": 8, "verdict": "revise", "reason": "Follower effect replicates with the fixed 82,976 cutoff (23.3% vs 10.0%, n=408), but it is no longer exactly a quartile on this file."},
 {"id": 9, "verdict": "revise", "reason": "Major-label hip-hop replicates at 31.2% vs 12.0% (n=125), a little below the analysts' figures."},
 {"id": 10, "verdict": "revise", "reason": "Explicit hip-hop replicates at 27.6% vs 11.5% (n=192), with a large gap against non-explicit hip-hop as well."},
 {"id": 11, "verdict": "drop", "reason": "Pop/latin with guest artists hits at 17.9% vs 13.2% (n=123, p=0.17), and featured artists overall show no effect (p=0.39)."},
 {"id": 12, "verdict": "revise", "reason": "Indie and jazz replicate strongly at 6.6% vs 15.2% (n=274, p<0.001), so only the numbers needed updating."}
],
"insights": [
 {"id": 1, "statement": "Songs of 210 seconds or less hit at about 1.5 times the rate of longer songs (16.0% vs 10.4%).",
  "group": [["duration_sec", "<=", 210]],
  "hit_rate_in_group": 0.160, "hit_rate_elsewhere": 0.104, "n_in_group": 856},
 {"id": 3, "statement": "Danceable songs (danceability >= 0.75) of 210 seconds or less hit at 25.6%, versus 11.7% for all other songs.",
  "group": [["danceability", ">=", 0.75], ["duration_sec", "<=", 210]],
  "hit_rate_in_group": 0.256, "hit_rate_elsewhere": 0.117, "n_in_group": 207},
 {"id": 5, "statement": "Hip-hop songs of 210 seconds or less hit at 25.4%, versus 11.9% for all other songs.",
  "group": [["genre", "==", "hip-hop"], ["duration_sec", "<=", 210]],
  "hit_rate_in_group": 0.254, "hit_rate_elsewhere": 0.119, "n_in_group": 185},
 {"id": 6, "statement": "Indie songs hit at about half the base rate (7.1% vs 14.4%), making them a weak signal for signing.",
  "group": [["genre", "==", "indie"]],
  "hit_rate_in_group": 0.071, "hit_rate_elsewhere": 0.144, "n_in_group": 168},
 {"id": 7, "statement": "Major-label releases hit about 1.8 times as often as independent releases (18.9% vs 10.3%).",
  "group": [["major_label", "==", 1]],
  "hit_rate_in_group": 0.189, "hit_rate_elsewhere": 0.103, "n_in_group": 570},
 {"id": 8, "statement": "Songs by artists with 82,976 or more followers hit at 23.3%, versus 10.0% for everyone else.",
  "group": [["artist_followers", ">=", 82976]],
  "hit_rate_in_group": 0.233, "hit_rate_elsewhere": 0.100, "n_in_group": 408},
 {"id": 9, "statement": "Major-label hip-hop songs hit at 31.2%, versus 12.0% for all other songs.",
  "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
  "hit_rate_in_group": 0.312, "hit_rate_elsewhere": 0.120, "n_in_group": 125},
 {"id": 10, "statement": "Explicit hip-hop songs hit at 27.6%, versus 11.5% for all other songs.",
  "group": [["genre", "==", "hip-hop"], ["explicit", "==", 1]],
  "hit_rate_in_group": 0.276, "hit_rate_elsewhere": 0.115, "n_in_group": 192},
 {"id": 12, "statement": "Indie and jazz songs hit at only 6.6%, versus 15.2% for all other songs, making them the weakest group to sign.",
  "group": [["genre", "in", ["indie", "jazz"]]],
  "hit_rate_in_group": 0.066, "hit_rate_elsewhere": 0.152, "n_in_group": 274}
]}
```