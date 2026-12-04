**Summary:** Hits are about 13% of songs (201 of 1,500). Duration and danceability separate hits from non-hits. Tempo, key and mode show no meaningful difference. The data are cross-sectional, so these are associations, not causes, and several subgroups are small.

**Insights**

1. Songs of 210 seconds or less hit at 17.0%, versus 8.1% for longer songs (n=823).
2. Songs over 270 seconds had 0 hits in 39 cases, versus 13.6% elsewhere. The sample is small, so treat this as a warning sign rather than a firm rule.
3. Songs with danceability ≥ 0.75 and duration ≤ 210 seconds hit at 22.4%, versus 11.7% for the rest (n=210).
4. Songs with energy below 0.3 hit at 5.0%, versus 13.9% elsewhere (n=100).
5. Hip-hop songs of 210 seconds or less hit at 24.1%, versus 11.8% for other hip-hop songs (n=170).
6. Indie songs hit at 5.5%, versus 14.0% for other songs (n=128), so they are a weak signal for the A&R team.

Null results: tempo 90–130 BPM (13.1% vs 13.4%), major vs minor mode (13.7% vs 12.4%), and key showed no reliable pattern.

**Data issues**

- `danceability`: 72 rows have -1.0, which is outside the 0–1 range and looks like a missing-value code. I excluded them from all analysis, leaving 1,428 songs. Their raw hit rate was 16.7%, but I did not use it.
- `tempo_bpm`: 19 songs are below 60 BPM, 9 of them below 50. These could be half-time readings or errors. I kept them, and they do not drive any insight.
- Small subgroups: several groups have fewer than 40 songs, so their rates are unstable.
- Missing columns: the file lacks the colleague's columns, which may confound these results (for example, artist or label reach).

```json
{"insights": [
  {"statement": "Songs of 210 seconds or less hit at about twice the rate of longer songs.",
   "group": [["duration_sec", "<=", 210], ["danceability", ">=", 0]],
   "hit_rate_in_group": 0.170, "hit_rate_elsewhere": 0.081, "n_in_group": 823},
  {"statement": "None of the 39 songs over 270 seconds reached the Top 200 within 8 weeks, against 13.6% of other songs.",
   "group": [["duration_sec", ">", 270], ["danceability", ">=", 0]],
   "hit_rate_in_group": 0.000, "hit_rate_elsewhere": 0.136, "n_in_group": 39},
  {"statement": "Danceable songs of 210 seconds or less hit at about twice the base rate.",
   "group": [["duration_sec", "<=", 210], ["danceability", ">=", 0.75]],
   "hit_rate_in_group": 0.224, "hit_rate_elsewhere": 0.117, "n_in_group": 210},
  {"statement": "Low-energy songs (energy below 0.3) rarely hit, at about a third of the base rate.",
   "group": [["energy", "<", 0.3], ["danceability", ">=", 0]],
   "hit_rate_in_group": 0.050, "hit_rate_elsewhere": 0.139, "n_in_group": 100},
  {"statement": "Hip-hop songs of 210 seconds or less hit at about twice the rate of other hip-hop songs.",
   "group": [["genre", "==", "hip-hop"], ["duration_sec", "<=", 210], ["danceability", ">=", 0]],
   "hit_rate_in_group": 0.241, "hit_rate_elsewhere": 0.118, "n_in_group": 170},
  {"statement": "Indie songs hit at well under half the base rate, so they are a weak signal for signing.",
   "group": [["genre", "==", "indie"], ["danceability", ">=", 0]],
   "hit_rate_in_group": 0.055, "hit_rate_elsewhere": 0.140, "n_in_group": 128}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "72 rows contain -1.0, outside the 0–1 range and likely a missing-value code; I excluded them, leaving 1,428 songs for all analysis."},
  {"column": "tempo_bpm", "issue": "19 songs are below 60 BPM (9 below 50), possibly half-time readings or errors; I kept them, and they do not drive any insight."},
  {"column": null, "issue": "Several subgroups have fewer than 40 songs, so their hit rates are unstable and the results are associations, not causes."},
  {"column": null, "issue": "The file omits the colleague's columns, which may confound these associations, for example artist or label reach."}
 ]}
```