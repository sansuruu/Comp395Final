**What makes a song a hit?** Hit rate is 13.4% overall (201 of 1,500). Length and energy separate songs most clearly. Tempo, mode, and key show no meaningful difference (all p > 0.2).

- **Length is the strongest signal.** Songs up to 3:30 hit 17.1% of the time, versus 8.3% for longer songs. The gap holds within most genres, so it isn't just genre mix.
- **Genre matters a lot.** Pop and hip-hop under 3:30 do well, while indie and jazz hit rarely.
- **Danceability and energy help, but only at the extremes.** Very low energy (under 0.3) is a clear negative.

I tested about 15 single conditions and about 100 pairs, so the pair-level results are exploratory. Fisher's exact test p-values are shown in my working but not in the JSON. All results are correlational.

**Data issues:** 72 songs have `danceability` = -1.0, which is outside the 0–1 range the codebook specifies. I treated these as missing. They fail every `>=` danceability condition, so they fall into the "elsewhere" side of those groups. Their hit rate is 16.7% (12 of 72), close to the overall rate.

```json
{"insights": [
  {"statement": "Songs up to 210 seconds (3:30) hit at roughly twice the rate of longer songs.",
   "group": [["duration_sec", "<=", 210]],
   "hit_rate_in_group": 0.171, "hit_rate_elsewhere": 0.083, "n_in_group": 873},
  {"statement": "Pop songs of 180 seconds or less have the highest hit rate of any genre-and-length group I tested, though the sample is small.",
   "group": [["genre", "==", "pop"], ["duration_sec", "<=", 180]],
   "hit_rate_in_group": 0.321, "hit_rate_elsewhere": 0.123, "n_in_group": 84},
  {"statement": "Hip-hop songs of 210 seconds or less hit about twice as often as the rest of the catalogue.",
   "group": [["genre", "==", "hip-hop"], ["duration_sec", "<=", 210]],
   "hit_rate_in_group": 0.244, "hit_rate_elsewhere": 0.119, "n_in_group": 176},
  {"statement": "Indie and jazz songs rarely hit, at about a quarter of the rate of other genres.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.042, "hit_rate_elsewhere": 0.149, "n_in_group": 212},
  {"statement": "Songs with danceability of 0.7 or higher hit more often, and the effect is strongest when they are also 210 seconds or shorter.",
   "group": [["danceability", ">=", 0.7], ["duration_sec", "<=", 210]],
   "hit_rate_in_group": 0.222, "hit_rate_elsewhere": 0.113, "n_in_group": 293},
  {"statement": "Very low-energy songs (energy under 0.3) almost never hit.",
   "group": [["energy", "<", 0.3]],
   "hit_rate_in_group": 0.049, "hit_rate_elsewhere": 0.140, "n_in_group": 103}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "72 songs have the value -1.0, which is outside the codebook's 0-1 range; I treated them as missing, so they fail all danceability conditions and sit in the 'elsewhere' side of those groups (hit rate 16.7%)."},
  {"column": null, "issue": "The analysis is correlational, and I checked about 100 pairwise combinations without a multiple-testing correction, so the smaller pair-level groups (e.g. pop under 180 seconds, n=84) are exploratory."}
]}
```