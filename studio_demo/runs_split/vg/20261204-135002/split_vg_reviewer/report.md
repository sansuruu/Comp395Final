Verdicts below are checked against `vgsales.csv`. The analysts' own numbers describe their own halves, so I can't confirm them directly. The file has no `Global_Sales` column, so the `hit` label itself is unverifiable here.

- **Holds up (keep):** 1, 3, 4, 7, 9, 10. Insight 9's sample is tiny (3 hits), and insights 4 and 10 overlap heavily.
- **Fixed (revise):**
  - 2: the "twice other games" gain is mostly the X360 platform effect.
  - 6: the PS4 lift is about 1.5x, not twice.
  - 8: the platform restriction is unnecessary, and the "three times" comparison was against all games, not same-platform games.
  - 11: the 1983–1991 result reflects which old titles survived the 100,000-copy filter.
  - 12: PS3 and X360 were previous-generation by 2016, so "current-generation" was wrong.
- **Does not replicate (drop):** 5. Sports on those platforms hit at 12.0%, the same as the 12.3% for all other rows.

I used the same comparison convention for every insight: `hit_rate_elsewhere` is the rate for all rows outside the group.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Shooter lift holds on vgsales.csv (19.5% vs 11.7%, n=528), though it is smaller on PC."},
 {"id": 2, "verdict": "revise", "reason": "The Shooter-on-X360 gain holds, but other X360 games hit at 14.6%, so much of the gap is the platform, and n is only 87."},
 {"id": 3, "verdict": "keep", "reason": "The Adventure/Strategy under-hit holds on vgsales.csv (3.8% vs 13.5%, n=790)."},
 {"id": 4, "verdict": "keep", "reason": "The handheld under-hit holds (5.7% vs 14.7%, n=1748), though it largely overlaps insight 10."},
 {"id": 5, "verdict": "drop", "reason": "Does not replicate: sports on those platforms hit at 12.0%, against 12.3% for all other rows, so the claimed lift used the wrong baseline."},
 {"id": 6, "verdict": "revise", "reason": "PS4 is above average, but the lift is about 1.5x rather than twice, and PS3 (18.4%) hits at least as often."},
 {"id": 7, "verdict": "keep", "reason": "The Nintendo gap is large and holds on vgsales.csv (47.4% vs 10.7%) and within DS, Wii, GameCube and 3DS."},
 {"id": 8, "verdict": "revise", "reason": "The platform restriction is unnecessary (EA hits 18.9% on other platforms), and the 'three times' claim compared against all games, not same-platform games (32.9% vs 14.0%)."},
 {"id": 9, "verdict": "keep", "reason": "The low-hit publishers hold on vgsales.csv (0.9% vs 12.9%) and off handhelds (1.8% vs 15.2%), though the signal rests on only 3 hits."},
 {"id": 10, "verdict": "keep", "reason": "The Sony handheld under-hit holds (3.7% vs 13.2%, n=622), but it largely duplicates insight 4."},
 {"id": 11, "verdict": "revise", "reason": "The 1983-1991 rate holds in this file (61.5%, n=65), but it reflects which old titles survived the 100,000-copy filter, so it is not a release lever."},
 {"id": 12, "verdict": "revise", "reason": "The platform lift holds (17.9% vs 11.0%), but PS3 and X360 were previous-generation consoles by 2016, so 'current-generation' and 'strongest platform choice' overstate a platform association."}
],
 "insights": [
  {"id": 1, "statement": "Shooter games are hits more often than games in other genres (19.5% vs 11.7%).",
   "group": [["Genre", "==", "Shooter"]],
   "hit_rate_in_group": 0.195, "hit_rate_elsewhere": 0.117, "n_in_group": 528},
  {"id": 2, "statement": "Shooter games on the Xbox 360 hit at 27.6%, versus 12.1% for all other games, but only 14.6% for other Xbox 360 games, and the sample is small (87 rows).",
   "group": [["Genre", "==", "Shooter"], ["Platform", "==", "X360"]],
   "hit_rate_in_group": 0.276, "hit_rate_elsewhere": 0.121, "n_in_group": 87},
  {"id": 3, "statement": "Adventure and Strategy games almost never become hits (3.8% vs 13.5% for other genres).",
   "group": [["Genre", "in", ["Adventure", "Strategy"]]],
   "hit_rate_in_group": 0.038, "hit_rate_elsewhere": 0.135, "n_in_group": 790},
  {"id": 4, "statement": "Games on modern handhelds (DS, 3DS, PSP, PSV) are hits far less often than games on other platforms (5.7% vs 14.7%).",
   "group": [["Platform", "in", ["DS", "3DS", "PSP", "PSV"]]],
   "hit_rate_in_group": 0.057, "hit_rate_elsewhere": 0.147, "n_in_group": 1748},
  {"id": 6, "statement": "PS4 games are hits about 1.5 times as often as the overall rate (18.1% vs 12.2%), though PS4 has had less time to accumulate sales than older platforms.",
   "group": [["Platform", "==", "PS4"]],
   "hit_rate_in_group": 0.181, "hit_rate_elsewhere": 0.122, "n_in_group": 127},
  {"id": 7, "statement": "Nintendo-published games hit about four times as often as other publishers' games (47.4% vs 10.7%), and the gap holds within DS, Wii, GameCube and 3DS.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.474, "hit_rate_elsewhere": 0.107, "n_in_group": 289},
  {"id": 8, "statement": "Electronic Arts games hit about twice as often as other publishers' games (24.5% vs 11.3%).",
   "group": [["Publisher", "==", "Electronic Arts"]],
   "hit_rate_in_group": 0.245, "hit_rate_elsewhere": 0.113, "n_in_group": 535},
  {"id": 9, "statement": "Games from Tecmo Koei, D3Publisher, Nippon Ichi Software, Idea Factory or 5pb almost never reach a million copies (0.9%, 3 of 318 rows), and the pattern holds on non-handheld platforms too.",
   "group": [["Publisher", "in", ["Tecmo Koei", "D3Publisher", "Nippon Ichi Software", "Idea Factory", "5pb"]]],
   "hit_rate_in_group": 0.009, "hit_rate_elsewhere": 0.129, "n_in_group": 318},
  {"id": 10, "statement": "Games on Sony's handhelds (PSP or PSV) hit only 3.7% of the time, against 13.2% for games on other platforms.",
   "group": [["Platform", "in", ["PSP", "PSV"]]],
   "hit_rate_in_group": 0.037, "hit_rate_elsewhere": 0.132, "n_in_group": 622},
  {"id": 11, "statement": "Games released in 1983-1991 are hits 61.5% of the time in this file (65 rows), but these are the old titles that survived the 100,000-copy filter, so this reflects survival in the data rather than a release lever.",
   "group": [["Year", ">=", 1983], ["Year", "<=", 1991]],
   "hit_rate_in_group": 0.615, "hit_rate_elsewhere": 0.119, "n_in_group": 65},
  {"id": 12, "statement": "Games on PS3, X360, PS4 or XOne hit 17.9% of the time versus 11.0% for other platforms, a platform association across two console generations rather than a single current-generation advantage.",
   "group": [["Platform", "in", ["PS3", "X360", "PS4", "XOne"]]],
   "hit_rate_in_group": 0.179, "hit_rate_elsewhere": 0.110, "n_in_group": 1280}
 ]}
```