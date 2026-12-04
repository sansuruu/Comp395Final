Across the 1,500 songs, the strongest song-level signals are length, danceability, and genre. Tempo, key, and mode show little relation to hits. Base hit rate is 13.4%. The rates below are associations in one year's data, and I picked the groups after scanning many cuts, so treat them as leads to test, not proven effects.

**Insights**

1. Songs of 180 seconds or less hit at 19.1%, versus 11.7% for the rest.
2. Songs over 240 seconds hit at only 6.9%, versus 14.5% for the rest, so long tracks are the clearest drag.
3. Pop songs of 180 seconds or less hit at 32.1% (n=84), the highest rate of any group this size.
4. Hip-hop songs in major mode hit at 21.2% (n=189), versus 12.3% for everything else.
5. Songs with danceability of 0.7 or more hit at 17.2% (n=513), versus 11.4% for the rest.
6. Jazz hits at 2.5% (n=81), so it is the weakest genre by a wide margin.
7. Songs with energy of 0.3 or less hit at 4.8% (n=104), versus 14.0% for the rest.

Tempo has no clear pattern: hit rates sit between 11% and 15% across all tempo bands, and major and minor mode differ by less than one point.

**Data problems**

- `danceability` has 72 rows equal to -1.0, outside its 0–1 range and likely a missing-value code. I kept those rows in the file. They are excluded from the danceability group by the threshold, and they stay in the "elsewhere" rates.
- No other missing values, duplicate IDs, or duplicate rows. Tempo (36–199 BPM) and duration (78–322 s) look plausible and were left as they are.

```json
{"insights": [
  {"statement": "Songs of 180 seconds or less hit at 19.1%, compared with 11.7% for all other songs.",
   "group": [["duration_sec", "<=", 180]],
   "hit_rate_in_group": 0.191, "hit_rate_elsewhere": 0.117, "n_in_group": 345},
  {"statement": "Songs longer than 240 seconds hit at only 6.9%, compared with 14.5% for all other songs.",
   "group": [["duration_sec", ">", 240]],
   "hit_rate_in_group": 0.069, "hit_rate_elsewhere": 0.145, "n_in_group": 217},
  {"statement": "Pop songs of 180 seconds or less hit at 32.1%, compared with 12.3% for all other songs.",
   "group": [["genre", "==", "pop"], ["duration_sec", "<=", 180]],
   "hit_rate_in_group": 0.321, "hit_rate_elsewhere": 0.123, "n_in_group": 84},
  {"statement": "Hip-hop songs in major mode hit at 21.2%, compared with 12.3% for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["mode", "==", "major"]],
   "hit_rate_in_group": 0.212, "hit_rate_elsewhere": 0.123, "n_in_group": 189},
  {"statement": "Songs with danceability of 0.7 or more hit at 17.2%, compared with 11.4% for all other songs.",
   "group": [["danceability", ">=", 0.7]],
   "hit_rate_in_group": 0.172, "hit_rate_elsewhere": 0.114, "n_in_group": 513},
  {"statement": "Jazz songs hit at only 2.5%, compared with 14.0% for all other songs.",
   "group": [["genre", "==", "jazz"]],
   "hit_rate_in_group": 0.025, "hit_rate_elsewhere": 0.14, "n_in_group": 81},
  {"statement": "Songs with energy of 0.3 or less hit at 4.8%, compared with 14.0% for all other songs.",
   "group": [["energy", "<=", 0.3]],
   "hit_rate_in_group": 0.048, "hit_rate_elsewhere": 0.14, "n_in_group": 104}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "72 rows have the value -1.0, outside the documented 0 to 1 range and likely a missing-value code; I kept the rows, they fall outside the danceability threshold groups, and they remain in the comparison populations."}
]}
```