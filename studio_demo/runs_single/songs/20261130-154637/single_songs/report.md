I checked every column against the codebook. The data is clean except for two problems, and I kept five insights that held up under controls. The analysis ran in memory, so I created no files in this directory.

**Data issues**
- **`danceability`:** 127 rows are -1, outside the codebook's 0–1 range. They look like missing-value codes, so I set them to missing and excluded them from danceability conditions. Their hit rate (14%) is close to the overall rate, so they aren't a clear subgroup.
- **`playlist_adds`:** The codebook counts this through Dec 31, 2025, which is after the 8-week chart window that defines `hit`. It is an outcome, not something known at signing. Every hit has 2,533 or more adds and most non-hits have fewer than 7,000, so it nearly separates the classes. I excluded it from all insights.
- **`release_day`:** Friday accounts for 1,172 of 3,000 songs, against about 300 for each other day. That's plausibly a Friday-release convention, not an error. Friday hit rate (12.7%) doesn't differ from the rest, so I left it as is and drew no conclusions from it.

No missing values, duplicate IDs, or invalid categories turned up. Months and genres match the codebook.

**Insights**
- **Major-label releases** hit at 20.8% vs 9.4%. The gap persists within every follower band.
- **Artists with over 200,000 followers** hit at 32.8% vs 11.2%. This holds within major and independent releases. It's the largest effect, but it reflects existing audience size, so it's a sign of who already has reach more than a property of the song.
- **Danceability ≥ 0.75** hits at 20.2% vs 11.4%. It holds within both label groups and within follower bands.
- **Songs ≤ 175 seconds** hit at 18.7% vs 12.2%. It is strongest for major-label songs (28.0% vs 19.0%). It is not uniform by genre: pop, hip-hop, country, and electronic show it, while rock, indie, and jazz don't.
- **Hip-hop** hits at 20.5% vs 11.6%. It holds for independent releases too (13.7% vs about 5%).

**Dropped:** Explicit (16.9% vs 12.3% overall) and featured artist (16.6% vs 12.5%). Both lifts mostly disappear within label groups. Explicit adds about 9 points among major releases but only 1.7 among independents. Featured is reversed among major-label releases.

These are associations, not causal effects, and label, follower count, and promotion spend are entangled in the data.

```json
{"insights": [
  {"statement": "Songs released on a major label hit at roughly twice the rate of independent releases, and the gap holds within every artist-follower band.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.208, "hit_rate_elsewhere": 0.094, "n_in_group": 1087},
  {"statement": "Songs by artists with more than 200,000 followers hit at about three times the rate of songs by smaller artists, and the effect holds for both major and independent releases.",
   "group": [["artist_followers", ">", 200000]],
   "hit_rate_in_group": 0.328, "hit_rate_elsewhere": 0.112, "n_in_group": 320},
  {"statement": "Songs with danceability of at least 0.75 hit at about 20%, versus about 11% for less danceable songs, and the effect holds within both label groups and within follower bands.",
   "group": [["danceability", ">=", 0.75]],
   "hit_rate_in_group": 0.202, "hit_rate_elsewhere": 0.114, "n_in_group": 707},
  {"statement": "Songs 175 seconds or shorter hit at 18.7% versus 12.2% for longer songs, with the effect strongest among major-label releases and present in pop, hip-hop, country, and electronic but not in rock, indie, or jazz.",
   "group": [["duration_sec", "<=", 175]],
   "hit_rate_in_group": 0.187, "hit_rate_elsewhere": 0.122, "n_in_group": 616},
  {"statement": "Hip-hop songs hit at 20.5% versus 11.6% for other genres, and the lift persists among independent releases.",
   "group": [["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.116, "n_in_group": 633}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows have the value -1, outside the codebook's 0-1 range and likely a missing-value code; I treated them as missing and excluded them from danceability conditions."},
  {"column": "playlist_adds", "issue": "It is counted through Dec 31, 2025, after the 8-week chart window that defines hit, so it is a post-outcome leak; I excluded it from all insights."},
  {"column": "release_day", "issue": "Friday holds 1,172 of 3,000 songs versus about 300 for each other day, which is a plausible release convention rather than an error; I kept it, and its hit rate does not differ from other days."}
 ]}
```