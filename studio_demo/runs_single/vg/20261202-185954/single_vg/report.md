Five insights survived the review. Two candidates were dropped: PS4/XOne and PC.

**Findings**

1. **Shooters on PS2, PS3, X360, and XB hit most often.** They hit at 24.9% against 11.9% for everything else, about 2x the year-matched rate. The effect holds within each of those four platforms, but Shooters do not outperform on PS, DS, GBA, GC, or PC, so the group is limited to those four consoles.
2. **Adventure and Strategy almost never hit.** They hit at 3.6% against 13.6% elsewhere, and they trail other genres on 12 of 13 platforms (PC is a tie).
3. **Handheld releases underperform.** DS, GB, GBA, 3DS, PSP, and PSV hit at 7.1% against 14.9% elsewhere. They trail home consoles in all 12 genres.
4. **Platformers are a reliable genre.** They hit at 22.0% against 11.9% elsewhere. The lift is smaller after the year adjustment (1.5x), and it holds on 9 of 13 platforms with enough rows to compare.
5. **Nintendo-published games are the strongest benchmark.** They hit at 45.7% against 11.0% for other publishers, and they beat other publishers on the same platform on all 10 platforms with at least 20 rows. Publisher is not something the team can choose, so treat this one as a benchmark rather than a greenlight rule.

**Dropped:** PS4/XOne looked strong (20% hit rate), but the rate falls from 30% in 2014 to 8.5% in 2016. That looks like recent releases not having had time to reach 1M, so I dropped it. PC looked weak overall, but the gap comes from its genre mix: it is worse in Action, Shooter, and Racing and better in Strategy, Sports, and Simulation.

**Method:** "Year-matched" means each row is compared with the overall hit rate for its release year. Every figure above is reproduced by `analysis.py` in this folder. The hit flag matches the codebook definition on all rows (0 mismatches). Each row is a game-platform release, so a game sold on several platforms counts once per platform.

```json
{"insights": [
  {"statement": "Shooter games released on PS2, PS3, X360 or XB hit at about 25% versus about 12% for all other games, roughly twice the rate of their release years.",
   "group": [["Genre", "==", "Shooter"], ["Platform", "in", ["PS2", "PS3", "X360", "XB"]]],
   "hit_rate_in_group": 0.249, "hit_rate_elsewhere": 0.119, "n_in_group": 535},
  {"statement": "Adventure and Strategy games hit only 3.6% of the time versus 13.6% for other games, about a third of their release-year rate, and trail other genres on 12 of 13 platforms.",
   "group": [["Genre", "in", ["Adventure", "Strategy"]]],
   "hit_rate_in_group": 0.036, "hit_rate_elsewhere": 0.136, "n_in_group": 1568},
  {"statement": "Handheld releases on DS, GB, GBA, 3DS, PSP or PSV hit at 7.1% versus 14.9% for other releases, and they trail home-console releases within every one of the 12 genres.",
   "group": [["Platform", "in", ["DS", "GB", "GBA", "3DS", "PSP", "PSV"]]],
   "hit_rate_in_group": 0.071, "hit_rate_elsewhere": 0.149, "n_in_group": 4181},
  {"statement": "Platformer games (Genre = Platform) hit at 22% versus 12% for other games, beating other genres on the same platform on 9 of 13 platforms with enough rows to compare.",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.22, "hit_rate_elsewhere": 0.119, "n_in_group": 687},
  {"statement": "Nintendo-published releases hit at 45.7% versus 11.0% for other publishers, and beat other publishers on the same platform on all 10 platforms with at least 20 rows each.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.457, "hit_rate_elsewhere": 0.110, "n_in_group": 556}
 ],
 "data_issues": [
  {"column": "Global_Sales", "issue": "The codebook says every game sold over 100,000 copies, but 4,659 rows sell under 0.1M (minimum 0.01M); I kept all rows, and the hit flag still matches the codebook definition, so the rates describe this file as delivered."},
  {"column": "Rank", "issue": "Ranks 1, 2, 5 and 6 are missing and the maximum is 16,599, so the file is a subset of the full ranked list with no stated selection rule; Rank also follows sales, so I did not use it as a predictor."},
  {"column": "Year", "issue": "226 rows have no year and recent years are right-censored (2016 hits at 4%, likely because games still sell), so I use a year-matched baseline and did not draw conclusions from the 2015-2016 PS4/XOne pattern."},
  {"column": "Publisher", "issue": "41 rows have no publisher; I kept them and they are excluded from the Nintendo group."},
  {"column": "Name", "issue": "Five Name+Platform pairs repeat; for example Madden NFL 13 on PS3 appears twice in 2012 (2.56M and 0.01M) and Wii de Asobu: Metroid Prime appears twice with identical sales; I kept all rows, and the effect on the results is at most one row per pair."},
  {"column": null, "issue": "Each row is a game-platform release rather than a unique game, so a multi-platform hit is counted once per platform; I analysed rows as delivered and used the codebook hit definition."}
]}
```