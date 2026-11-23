Six insights, all using only information known at signing. The hit rate is 13.4% overall (201 of 1,500).

**Data issues**
- `danceability` is `-1.0` for 65 songs, which is outside the 0–1 range in the codebook. I treated these as missing. Those songs hit at 21.5%, so they are not a random subset. The danceability group below excludes them automatically.
- `playlist_adds` counts adds through December 31, 2025, after the hit window closes. Hits average about 10,700 adds versus about 490 for non-hits, so it reflects success rather than predicting it. I left it out of the insights.

**Insights**

1. Artists with at least 100,000 followers hit 24.8% of the time, versus 10.0% for everyone else. This group holds 42% of all hits.
2. Independent artists (`major_label` = 0) with under 10,000 followers hit only 3.0% of the time (8 hits in 265 songs), versus 15.6% for everyone else.
3. Songs of 150 seconds or less hit 31.0% of the time, versus 12.3% for longer songs.
4. Jazz, electronic and indie songs hit 6.1% of the time, versus 16.0% for the rest of the catalog.
5. Songs with danceability above 0.6 hit 16.3% of the time, versus 9.9% for the rest. The rest includes the 65 invalid rows.
6. January releases hit 19.7% of the time, versus 12.2% for other months. This comes from one year of data and 249 songs, so treat it as a weak signal.

These are associations, not causes. Follower count and label status are likely tangled together, so the two insights may partly overlap.

I saved the check script and its output as `insight_check.py` and `insight_check_output.txt` in the working directory.

```json
{"insights": [
  {"statement": "Songs by artists with at least 100,000 followers hit at 24.8%, versus 10.0% for all other songs, and make up 42% of all hits.",
   "group": [["artist_followers", ">=", 100000]],
   "hit_rate_in_group": 0.248, "hit_rate_elsewhere": 0.100, "n_in_group": 343},
  {"statement": "Independent songs (not on a major label) by artists with under 10,000 followers hit only 3.0% of the time, versus 15.6% for all other songs.",
   "group": [["major_label", "==", 0], ["artist_followers", "<", 10000]],
   "hit_rate_in_group": 0.030, "hit_rate_elsewhere": 0.156, "n_in_group": 265},
  {"statement": "Songs 150 seconds or shorter hit at 31.0%, versus 12.3% for longer songs.",
   "group": [["duration_sec", "<=", 150]],
   "hit_rate_in_group": 0.310, "hit_rate_elsewhere": 0.123, "n_in_group": 87},
  {"statement": "Jazz, electronic and indie songs hit at only 6.1%, versus 16.0% for the rest of the catalog.",
   "group": [["genre", "in", ["jazz", "electronic", "indie"]]],
   "hit_rate_in_group": 0.061, "hit_rate_elsewhere": 0.160, "n_in_group": 394},
  {"statement": "Songs with danceability above 0.6 hit at 16.3%, versus 9.9% for the rest, which includes the 65 songs with invalid danceability values.",
   "group": [["danceability", ">", 0.6]],
   "hit_rate_in_group": 0.163, "hit_rate_elsewhere": 0.099, "n_in_group": 824},
  {"statement": "January releases hit at 19.7%, versus 12.2% for other months, though this rests on a single year and 249 songs.",
   "group": [["release_month", "==", "Jan"]],
   "hit_rate_in_group": 0.197, "hit_rate_elsewhere": 0.122, "n_in_group": 249}
]}
```