Six insights from the artist and release columns. Major label and follower count are the strongest signals, and genre changes how much they matter. Release timing shows no signal.

- **Major label and followers overlap.** 207 of the 517 major-label songs are also in the top follower quartile. Within that quartile, major-label songs still hit at 31.4% versus 16.1% for the rest, so the label effect isn't just a follower effect.
- **Release timing is noise.** Weekday (p=0.76) and month (p=0.37) differences are not significant, so I left them out of the insights.
- **Guest artists matter, but only in some genres.** Featured artists are significant overall (18.2% vs 11.7%, p=0.002). The effect is concentrated in pop and latin, so I used that group rather than the overall one.
- **Small groups.** Hip-hop major-label (n=107) and explicit hip-hop (n=169) rest on modest samples, so treat their rates as estimates.

Files saved in this directory: `analysis.py` (reproduces every number) and `insights.json`.

```json
{"insights": [
  {"statement": "Major-label releases hit about 2.7x as often as independent releases (22.8% vs 8.4%).",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.228, "hit_rate_elsewhere": 0.084, "n_in_group": 517},
  {"statement": "Songs by artists in the top quartile of followers (>= 82,976) hit at 24.5%, versus 9.7% for everyone else.",
   "group": [["artist_followers", ">=", 82976]],
   "hit_rate_in_group": 0.245, "hit_rate_elsewhere": 0.097, "n_in_group": 375},
  {"statement": "Major-label hip-hop songs are the strongest pocket, hitting 33.6% versus 11.8% for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
   "hit_rate_in_group": 0.336, "hit_rate_elsewhere": 0.118, "n_in_group": 107},
  {"statement": "Explicit hip-hop songs hit at 24.9%, versus 11.9% for all other songs.",
   "group": [["genre", "==", "hip-hop"], ["explicit", "==", 1]],
   "hit_rate_in_group": 0.249, "hit_rate_elsewhere": 0.119, "n_in_group": 169},
  {"statement": "Pop and latin songs with a guest artist hit at 27.7%, versus 12.2% for all other songs.",
   "group": [["genre", "in", ["pop", "latin"]], ["featured_artist", "==", 1]],
   "hit_rate_in_group": 0.277, "hit_rate_elsewhere": 0.122, "n_in_group": 119},
  {"statement": "Indie and jazz songs hit at only 4.2%, versus 14.9% for all other songs, so they are the weakest group to sign.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.042, "hit_rate_elsewhere": 0.149, "n_in_group": 212}
 ],
 "data_issues": [
  {"column": "playlist_adds", "issue": "Counted through Dec 31, 2025, so it is measured after the 8-week hit window and would leak the outcome; I excluded it from every rate."},
  {"column": "artist_followers", "issue": "Heavily right-skewed (median 30k, mean 90k, max 3.4M); I used quartile cutoffs instead of raw values."},
  {"column": "release_day", "issue": "Holds weekday abbreviations, not day of month; the name is misleading, so I read it as weekday as the codebook says. Timing showed no signal (day p=0.76, month p=0.37)."},
  {"column": null, "issue": "Several groups are small (e.g., hip-hop major-label n=107, explicit hip-hop n=169) and the hit rates are noisy, so treat the magnitudes as estimates."}
 ]}
```