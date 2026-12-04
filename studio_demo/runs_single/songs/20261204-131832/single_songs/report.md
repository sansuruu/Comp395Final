I checked every column against the codebook, found three data problems, and tested each candidate insight against the other variables before keeping it. I saved no files; all work ran inline on the full 3,000 rows.

**Data checks**
- `danceability` has 127 values of -1.0, outside its 0–1 range. I treated them as missing and left them out of anything involving danceability.
- `playlist_adds` is counted through December 31, 2025, so it is an outcome of the hit, not something known at signing. Its window also varies by release month, from about 12 months for January releases to about 7 for June. I excluded it from all insights.
- `tempo_bpm` has 33 values under 60 and 18 over 180. These may be half- or double-time errors. I kept them, since no insight depends on tempo.

**Insights**
- Major-label songs hit at 20.8% vs 9.4% elsewhere. The gap holds within every artist-follower quartile, so it isn't just bigger artists being signed to majors.
- Songs by artists with more than 88,023 followers (the top quartile) hit at 24.5% vs 9.8%. The gap holds within both major and independent releases.
- Hip-hop songs hit at 20.5% vs 11.6%, and the gap holds within both label groups.
- Songs with danceability above 0.748 (top quartile) hit at 20.3% vs 11.2%. The gradient holds within both label groups.
- Songs 181 seconds or shorter hit at 18.0% vs 12.0%. Within both label groups, hit rates fall as duration rises.
- Indie and jazz songs hit at 5.6% vs 15.0% elsewhere, the weakest genres in the data.

These are associations, not causes. Major-label status and follower count are correlated (r ≈ 0.30), so treat them as signals for which songs to look at, not as levers.

**Dropped:** energy (no pattern), tempo (no pattern), and explicit (its apparent lift is entirely a hip-hop effect; outside hip-hop, explicit songs hit less often). Featured artist showed only a small gap (16.6% vs 12.5%) that was mostly explained by label status, so I left it out.

```json
{"insights": [
  {"statement": "Songs released on a major label hit at about twice the rate of independent releases, and the gap holds within every artist-follower quartile.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.208, "hit_rate_elsewhere": 0.094, "n_in_group": 1087},
  {"statement": "Songs by artists with more than 88,023 followers (the top quartile) hit at more than twice the rate of songs by other artists, and the gap holds within both label groups.",
   "group": [["artist_followers", ">", 88023]],
   "hit_rate_in_group": 0.245, "hit_rate_elsewhere": 0.098, "n_in_group": 750},
  {"statement": "Hip-hop songs hit more often than songs in any other genre, and the gap holds within both label groups.",
   "group": [["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.116, "n_in_group": 633},
  {"statement": "Songs in the top danceability quartile (above 0.748) hit more often than other songs, and the rate rises with danceability within both label groups.",
   "group": [["danceability", ">", 0.748]],
   "hit_rate_in_group": 0.203, "hit_rate_elsewhere": 0.112, "n_in_group": 714},
  {"statement": "Songs of 181 seconds or less hit more often than longer songs, and the rate falls as duration rises within both label groups.",
   "group": [["duration_sec", "<=", 181]],
   "hit_rate_in_group": 0.180, "hit_rate_elsewhere": 0.120, "n_in_group": 761},
  {"statement": "Indie and jazz songs are the least likely to hit, at about one-third the rate of songs in other genres.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.056, "hit_rate_elsewhere": 0.150, "n_in_group": 486}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows have the value -1.0, outside the codebook's 0–1 range; I treated them as missing and excluded them from danceability comparisons."},
  {"column": "playlist_adds", "issue": "Counted through December 31, 2025, so it is a post-release outcome rather than a pre-signing predictor, and its window is about 12 months for January releases vs about 7 for June; I excluded it from all insights."},
  {"column": "tempo_bpm", "issue": "51 rows fall outside a plausible range (33 below 60 BPM, 18 above 180), likely octave or half-time errors; I kept them, and no insight depends on tempo."}
 ]}
```