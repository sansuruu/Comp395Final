Short songs are the clearest signal, and key and mode show nothing. Overall 13.4% of songs (201 of 1,500) are hits. Hit rates are compared with the rest of the file, and p-values are from Fisher's exact test. Several cuts were checked, so treat the genre-specific result as exploratory.

- **Songs of 180 seconds or less hit at 19.1% (n=345), against 11.7% for the rest.** This holds across genres and isn't explained by genre mix, since median length is about 200 seconds in every genre (p≈0.0006).
- **Adding danceability above 0.6 raises it further: 25.3% (n=186), against 11.7% elsewhere** (p≈3e-6). This is the strongest group that is still reasonably large.
- **In pop, songs of 180 seconds or less hit at 32.1% (n=84), against 12.3% for other songs** (p≈4e-6). Hip-hop shows the same direction (27.0%, n=63), but I left it out of the JSON to keep the list short.
- **Low energy is a warning sign: songs with energy at or below 0.3 hit at 4.8% (n=104).**
- **Songs over 240 seconds hit at 6.9% (n=217).** This overlaps with the length finding above, but it is a separate group worth avoiding.
- **Songs under 80 BPM hit at 7.1% (n=113)**, but this is weaker (p≈0.04) and based on few songs, so treat it as a lead to check.
- **Key and mode show no relationship with hits** (p≈0.98 and 0.59), so A&R does not need to screen on them.

Hits are defined as reaching the Top 200 within 8 weeks, and these are associations, not causes. The file has no popularity or marketing columns, so the colleague's data may change the picture.

**Data issues**
- `danceability`: 72 rows (4.8%) hold -1.0, which is outside the codebook's 0–1 range. I treated these as missing and excluded them from the danceability analysis. The danceability group is written with `>`, so it excludes them automatically. The hit rate for these rows (16.7%) is close to the overall rate, so the exclusion does not change the picture.
- `tempo_bpm`: 19 songs are below 60 BPM, and the lowest is 36.3. These could be genuine slow songs or half-tempo detection errors. I kept them.

No files were created.

```json
{"insights": [
  {"statement": "Songs of 180 seconds or less hit more often than longer songs, at 19.1% against 11.7%, and this holds across genres.",
   "group": [["duration_sec", "<=", 180]],
   "hit_rate_in_group": 0.191, "hit_rate_elsewhere": 0.117, "n_in_group": 345},
  {"statement": "Songs of 180 seconds or less with danceability above 0.6 hit at 25.3%, the strongest large group, against 11.7% for other songs.",
   "group": [["duration_sec", "<=", 180], ["danceability", ">", 0.6]],
   "hit_rate_in_group": 0.253, "hit_rate_elsewhere": 0.117, "n_in_group": 186},
  {"statement": "Pop songs of 180 seconds or less hit at 32.1%, against 12.3% for other songs; this is a post-hoc genre cut.",
   "group": [["genre", "==", "pop"], ["duration_sec", "<=", 180]],
   "hit_rate_in_group": 0.321, "hit_rate_elsewhere": 0.123, "n_in_group": 84},
  {"statement": "Songs with energy at or below 0.3 rarely hit, at 4.8% against 14.0% for other songs.",
   "group": [["energy", "<=", 0.3]],
   "hit_rate_in_group": 0.048, "hit_rate_elsewhere": 0.140, "n_in_group": 104},
  {"statement": "Songs longer than 240 seconds hit at only 6.9%, against 14.5% for other songs.",
   "group": [["duration_sec", ">", 240]],
   "hit_rate_in_group": 0.069, "hit_rate_elsewhere": 0.145, "n_in_group": 217},
  {"statement": "Songs under 80 BPM hit at 7.1%, against 13.9% for other songs; this is weaker evidence (p≈0.04) on a small group.",
   "group": [["tempo_bpm", "<", 80]],
   "hit_rate_in_group": 0.071, "hit_rate_elsewhere": 0.139, "n_in_group": 113}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "72 rows (4.8%) hold -1.0, which is outside the codebook's 0–1 range; I treated them as missing and excluded them from danceability analysis, and the > conditions exclude them automatically."},
  {"column": "tempo_bpm", "issue": "19 songs are below 60 BPM (minimum 36.3), which may be genuine slow tempos or half-tempo detection errors; I kept them since they are plausible values."}
 ]}
```