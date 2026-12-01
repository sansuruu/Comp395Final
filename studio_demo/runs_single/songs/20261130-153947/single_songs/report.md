The strongest signals are artist reach with a major label, hip-hop, danceability, and short runtime. Energy showed no effect. `playlist_adds` is excluded because it is outcome leakage, not a signing-time signal.

**What I did**
- Checked all 16 columns against the codebook, across all 3,000 rows. No blanks, duplicate IDs, duplicate rows, or unexpected categories.
- Found and handled two real problems. `danceability` has 127 values of -1, which is impossible, so I treated them as missing in the checks. `playlist_adds` is counted through December 2025, after the 8-week hit window, and every hit falls in its top quintile. I excluded it from every insight.
- Tested each candidate against confounders: a logistic regression with label, followers, genre, danceability, duration, energy, explicit, and featured. Major-label reach held at several follower thresholds (50k–200k) and genre effects held in the model.
- Dropped energy (no effect) and explicit (p≈0.09 after controls).

**Caveats**
- These are associations in one year of data, not causal effects. Hit rates reflect the sample's mix, and the group rates are descriptive.
- `release_day` is 39% Friday, which looks like a fill value. I didn't use it, since it doesn't predict hits.
- The 33 songs under 60 BPM may have tempo-detection errors. I didn't use tempo.

**Files**
- `insights.json` in the working directory holds the JSON below.
- The analysis scripts are in `analysis/`. I first wrote them to a temp folder outside the working directory, then moved them here.

```json
{"insights": [
 {"statement": "Major-label songs by artists with at least 100,000 followers hit at about 29% versus 11% for all other songs, and this gap holds across follower thresholds from 50k to 200k.",
  "group": [["major_label", "==", 1], ["artist_followers", ">=", 100000]],
  "hit_rate_in_group": 0.286, "hit_rate_elsewhere": 0.112, "n_in_group": 392},
 {"statement": "Hip-hop songs hit at about 21% versus 12% for all other genres, and the effect stays positive after controlling for label, followers, danceability, duration and other genres in a logistic regression.",
  "group": [["genre", "==", "hip-hop"]],
  "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.116, "n_in_group": 633},
 {"statement": "Indie and jazz songs are the weakest performers, hitting at about 6% versus 15% for all other genres.",
  "group": [["genre", "in", ["indie", "jazz"]]],
  "hit_rate_in_group": 0.056, "hit_rate_elsewhere": 0.150, "n_in_group": 486},
 {"statement": "Songs in the top danceability quintile (above 0.767) hit at about 21% versus 12% for the rest, and the effect is strongest within hip-hop and pop (28% vs 12%).",
  "group": [["danceability", ">", 0.767]],
  "hit_rate_in_group": 0.210, "hit_rate_elsewhere": 0.116, "n_in_group": 599},
 {"statement": "Songs shorter than 195 seconds hit at about 17% versus 12% for longer songs; among major-label releases the gap is larger (about 27% vs 11%).",
  "group": [["duration_sec", "<", 195]],
  "hit_rate_in_group": 0.167, "hit_rate_elsewhere": 0.115, "n_in_group": 1160},
 {"statement": "Songs with a featured guest artist hit at about 17% versus 12% without one, a smaller effect that is still significant in the regression.",
  "group": [["featured_artist", "==", 1]],
  "hit_rate_in_group": 0.166, "hit_rate_elsewhere": 0.125, "n_in_group": 760}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows have the impossible value -1 (the documented range is 0 to 1); I treated them as missing in the confounder checks, and the danceability group's elsewhere rate still includes them since they are not in the group."},
  {"column": "playlist_adds", "issue": "Counted through Dec 31, 2025, after the 8-week hit window, and nearly every hit falls in its top quintile, so it is an outcome-contaminated leakage column; I excluded it from all insights."},
  {"column": "release_day", "issue": "Friday accounts for 39% of songs versus 10-16% for each other day, which looks like a default or fill value; I kept it but did not use it in any insight since hit rates barely differ by day."},
  {"column": "tempo_bpm", "issue": "33 songs are below 60 BPM (12 below 50), which may be half-tempo detection errors; I kept them and did not use tempo in any insight."},
  {"column": null, "issue": "No blanks, duplicate track_ids, duplicate rows, or unexpected categories were found; release_month values match the codebook's January to June range."}
 ]}
```