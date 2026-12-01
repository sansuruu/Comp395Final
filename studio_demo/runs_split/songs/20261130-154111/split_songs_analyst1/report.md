Five of the six insights are robust to the duration threshold and hold up in the Fisher tests. Tempo, key and mode show no real relationship with hits, so I left them out of the JSON. The 6th insight (jazz) is a genre-level finding rather than a song-level one. All of this is association in one season of data, not causation.

**Findings**

- **Length is the strongest signal.** Songs ≤212 s hit at 16.7% versus 8.4% for longer songs (n=905). The gap holds at other cutoffs from 180 to 230 s.
- **Short pop and short hip-hop are the best-performing segments.** Pop songs ≤212 s hit at 22.4% (n=196), and hip-hop songs ≤212 s at 23.8% (n=181), both against about 12% for the rest of the catalogue.
- **High danceability helps.** Songs with danceability >0.77 hit at 19.0% versus 12.1% (n=284). Danceability is the only audio feature with a clear positive relationship.
- **Long electronic tracks rarely hit.** Electronic songs over 212 s hit at 3.0% (n=66) versus 13.9% for everything else. The sample is small.
- **Jazz rarely hits.** Jazz songs hit at 2.5% (n=81) versus 14.0% elsewhere.
- **Tempo, key and mode don't separate hits.** Major and minor are 13.8% and 12.7%. Tempo has a weak positive trend across quintiles (12% to 15%). Key shows no reliable pattern once sample sizes are considered.

**Data issues**

- **`danceability`:** 72 rows (4.8%) hold −1.0, which is outside the 0–1 range and looks like a missing-value code. I set them to missing, so the danceability analysis uses 1,428 songs. Their hit rate is 16.7%, so they are included in "elsewhere" for the danceability insight.
- **Hit label window:** The codebook defines a hit as reaching the Top 200 within 8 weeks of release. Songs released in late June 2025 may not have had 8 full weeks observed when the data was pulled. I can't verify this from the files, so the most recent releases may be undercounted as hits.
- **Date range:** The codebook says the songs were released January to June 2025, while the brief says "released in 2025". I used the file as given.

I also saved the script that reproduces the insight numbers as `hit_analysis.py` in this folder.

```json
{"insights": [
  {"statement": "Songs of 212 seconds or shorter hit at about twice the rate of longer songs (16.7% vs 8.4%).",
   "group": [["duration_sec", "<=", 212]],
   "hit_rate_in_group": 0.167, "hit_rate_elsewhere": 0.084, "n_in_group": 905},
  {"statement": "Pop songs of 212 seconds or shorter hit at 22.4%, roughly double the 12.0% for all other songs.",
   "group": [["genre", "==", "pop"], ["duration_sec", "<=", 212]],
   "hit_rate_in_group": 0.224, "hit_rate_elsewhere": 0.120, "n_in_group": 196},
  {"statement": "Hip-hop songs of 212 seconds or shorter hit at 23.8%, roughly double the 12.0% for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["duration_sec", "<=", 212]],
   "hit_rate_in_group": 0.238, "hit_rate_elsewhere": 0.120, "n_in_group": 181},
  {"statement": "Songs with danceability above 0.77 hit at 19.0%, compared with 12.1% for other songs.",
   "group": [["danceability", ">", 0.77]],
   "hit_rate_in_group": 0.190, "hit_rate_elsewhere": 0.121, "n_in_group": 284},
  {"statement": "Electronic songs longer than 212 seconds hit at only 3.0%, compared with 13.9% for all other songs.",
   "group": [["genre", "==", "electronic"], ["duration_sec", ">", 212]],
   "hit_rate_in_group": 0.030, "hit_rate_elsewhere": 0.139, "n_in_group": 66},
  {"statement": "Jazz songs hit at only 2.5%, compared with 14.0% for all other songs.",
   "group": [["genre", "==", "jazz"]],
   "hit_rate_in_group": 0.025, "hit_rate_elsewhere": 0.140, "n_in_group": 81}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "72 rows (4.8%) hold -1.0, outside the 0-1 range and likely a missing-value code; I set them to missing and excluded them from the danceability analysis, although they remain in the 'elsewhere' comparison group."},
  {"column": null, "issue": "The hit label counts Top 200 entry within 8 weeks, so songs released in late June 2025 may not have had a full 8-week window when the data was pulled; the most recent releases may be undercounted as hits, and I could not verify this from the files."},
  {"column": null, "issue": "The codebook says the songs were released January to June 2025, while the brief says 2025; I used the file as given."}
]}
```