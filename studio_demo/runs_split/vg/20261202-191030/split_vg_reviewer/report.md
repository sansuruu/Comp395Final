## Review of the analysts' insights

I recomputed every insight on `vgsales.csv` (6,642 rows, hit rate 12.3%). The analysts' figures come from their own half of the games (6,685 rows, 12.5%), so the numbers in the JSON below are the ones from this file. I wrote nothing to the folder; the checks ran from stdin.

- **Confounded by Nintendo:** the platformer and handheld signals mostly come from Nintendo. Nintendo platformers hit 74.5%, and Nintendo handheld games hit 40%. Once Nintendo is excluded, the platformer lift shrinks a lot and the handheld gap widens.
- **Not replicated:** the Ubisoft claim has no lift on this file.
- **Unsupported split:** the PS Vita 2013 cut adds nothing; the whole platform is equally weak.
- **Overstated wording:** the X360 claim says "consistently", which was never tested. Analyst 1's report also calls shooters on X360 the "strongest genre-platform combination", but Racing on PS3 (31%) is higher.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Holds at 19.5% vs 11.7% (n=528), and the lift survives removing the X360 and EA rows."},
 {"id": 2, "verdict": "revise", "reason": "The headline lift is mostly Nintendo (74.5% of 47 Nintendo platformers hit); excluding Nintendo it is only 15.3% vs 12.2%, and Ubisoft platformers hit 2.6%."},
 {"id": 3, "verdict": "keep", "reason": "Holds at 3.8% vs 13.5% (n=790) and stays low on non-handheld platforms (5.3% vs 15.9%)."},
 {"id": 4, "verdict": "keep", "reason": "Holds at 27.6% vs 12.1% (n=87), though it is not the strongest genre-platform pair (Racing on PS3 is 31%)."},
 {"id": 5, "verdict": "drop", "reason": "Holds numerically (5.6% vs 14.4%), but its DS/PSP/PSV group is a subset of insight 9, which covers the same effect with a larger group."},
 {"id": 6, "verdict": "revise", "reason": "X360 holds at 16.7% vs 11.9%, but 'consistently' was never tested across years, so it is removed; PS3, PS and PS4 hit at similar rates."},
 {"id": 7, "verdict": "keep", "reason": "Holds at 47.4% vs 10.7% (n=289), and on DS/Wii/3DS Nintendo titles hit 36% vs 6% for other publishers."},
 {"id": 8, "verdict": "keep", "reason": "Holds at 32.9% vs 11.7% (n=213); the sample is small, with a 95% interval of roughly 27–39%."},
 {"id": 9, "verdict": "revise", "reason": "Non-Nintendo handheld releases hit 4.3% vs 15.7% elsewhere; including Nintendo's handheld titles (40% hit rate) hides the gap."},
 {"id": 10, "verdict": "keep", "reason": "Holds at 5.6% vs 12.9% (n=497), though the gap is widest on handhelds (0.5%), so it partly overlaps the handheld effect."},
 {"id": 11, "verdict": "drop", "reason": "No lift on this file: Ubisoft from 2008 hits 12.1% vs 12.3% elsewhere, and pre-2008 titles (12.7%) don't differ either."},
 {"id": 12, "verdict": "revise", "reason": "PS Vita releases hit 1.2% (2 of 161) vs 12.6% elsewhere; the 2013 cut adds nothing, since 2013+ has zero hits and the pre-2013 subset (2 of 31) is too small to compare."}
 ],
 "insights": [
  {"id": 1, "statement": "Shooter-genre games hit 19.5% of the time, against 11.7% for all other games.",
   "group": [["Genre", "==", "Shooter"]],
   "hit_rate_in_group": 0.195, "hit_rate_elsewhere": 0.117, "n_in_group": 528},
  {"id": 2, "statement": "Platformer-genre games not published by Nintendo hit 15.3% of the time, against 12.2% for all other games.",
   "group": [["Genre", "==", "Platform"], ["Publisher", "!=", "Nintendo"]],
   "hit_rate_in_group": 0.153, "hit_rate_elsewhere": 0.122, "n_in_group": 288},
  {"id": 3, "statement": "Strategy and Adventure games hit only 3.8% of the time, against 13.5% for all other games.",
   "group": [["Genre", "in", ["Strategy", "Adventure"]]],
   "hit_rate_in_group": 0.038, "hit_rate_elsewhere": 0.135, "n_in_group": 790},
  {"id": 4, "statement": "Shooter-genre games released on the Xbox 360 hit 27.6% of the time, against 12.1% for all other games; the sample is small (n=87).",
   "group": [["Genre", "==", "Shooter"], ["Platform", "==", "X360"]],
   "hit_rate_in_group": 0.276, "hit_rate_elsewhere": 0.121, "n_in_group": 87},
  {"id": 6, "statement": "Games released on the Xbox 360 hit 16.7% of the time, against 11.9% for games on other platforms.",
   "group": [["Platform", "==", "X360"]],
   "hit_rate_in_group": 0.167, "hit_rate_elsewhere": 0.119, "n_in_group": 532},
  {"id": 7, "statement": "Nintendo-published games hit 47.4% of the time, against 10.7% for all other games.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.474, "hit_rate_elsewhere": 0.107, "n_in_group": 289},
  {"id": 8, "statement": "Electronic Arts games released on PS2, PS3 or X360 hit 32.9% of the time, against 11.7% for all other games; the sample is small (n=213).",
   "group": [["Publisher", "==", "Electronic Arts"], ["Platform", "in", ["PS2", "PS3", "X360"]]],
   "hit_rate_in_group": 0.329, "hit_rate_elsewhere": 0.117, "n_in_group": 213},
  {"id": 9, "statement": "Games on DS, PSP, PSV, 3DS, GB or GBA that were not published by Nintendo hit 4.3% of the time, against 15.7% for all other games.",
   "group": [["Platform", "in", ["DS", "PSP", "PSV", "3DS", "GB", "GBA"]], ["Publisher", "!=", "Nintendo"]],
   "hit_rate_in_group": 0.043, "hit_rate_elsewhere": 0.157, "n_in_group": 1941},
  {"id": 10, "statement": "Games from Namco Bandai Games or Tecmo Koei hit 5.6% of the time, against 12.9% for all other games.",
   "group": [["Publisher", "in", ["Namco Bandai Games", "Tecmo Koei"]]],
   "hit_rate_in_group": 0.056, "hit_rate_elsewhere": 0.129, "n_in_group": 497},
  {"id": 12, "statement": "PS Vita games hit 1.2% of the time, against 12.6% for all other games.",
   "group": [["Platform", "==", "PSV"]],
   "hit_rate_in_group": 0.012, "hit_rate_elsewhere": 0.126, "n_in_group": 161}
 ]}
```