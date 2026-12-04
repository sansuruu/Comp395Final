Five insights survive the checks. Platform-level comparisons are the strongest evidence. The hit rates describe the 13,325 rows in this file, not every game sold. Each hit rate is the share of game-platform rows with at least 1M copies. The script is saved as `analysis.py` in this folder.

**Data checks.** Several issues affect how the numbers should be read:
- The codebook says every game sold over 100k, but 4,659 rows sell under 100k (minimum 0.01M). I kept them, since they are all non-hits, and the statements describe the file as it is.
- Two duplicate entries were removed (Madden NFL 13 on PS3, and a Wii title listed twice with identical sales).
- Year is missing for 226 rows, and those rows have a lower hit rate (8.8%) than the file overall (12.4%). Recent years are also incomplete, so I didn't use Year in any insight.
- Platform rows are not independent games. One game can appear on many platforms.

**Insights.**
1. **Shooters on PS2, PS3, X360, PS4 and XOne** hit 29% of the time (484 games) versus 12% for everything else. Shooters beat the other genres on the same platform on all five. I found this pattern after looking at platform results, so treat it as a lead to confirm, not a settled result.
2. **Platformer games** (`Genre == Platform`) hit 22% (687 games) versus 12% elsewhere. They beat other genres on the same platform on 11 of 15 platforms with enough games.
3. **Adventure and Strategy games** hit 3.6% (1,568 games) versus 14% elsewhere. They are below other genres on the same platform on all 16 platforms with enough games. This is the clearest "don't greenlight" signal.
4. **Handheld releases** (DS, 3DS, PSP, PSV, GBA) hit 6.2% (4,105 rows) versus 15% on other systems. Adjusting for genre mix gives an expected 14%, so genre mix doesn't explain the gap. In 2008–2012 the gap holds: 5.2% vs 13.8%.
5. **Puzzle games** hit 8.1% (479 games) versus 13% elsewhere, and trail other genres on the same platform on all 8 platforms with enough games.

I left out the Fighting, Racing and Role-Playing differences, which are under 3 points after adjusting for platform, and I did not check PC, which sits at 7% overall.

```json
{"insights": [
  {"statement": "Shooter games released on PS2, PS3, X360, PS4 or XOne hit 29% of the time, versus 12% for all other games in the file, and beat other genres on the same platform on all five of those platforms.",
   "group": [["Genre", "==", "Shooter"], ["Platform", "in", ["PS2", "PS3", "X360", "PS4", "XOne"]]],
   "hit_rate_in_group": 0.2913, "hit_rate_elsewhere": 0.1181, "n_in_group": 484},
  {"statement": "Platformer games hit 22% of the time, versus 12% for all other games, and beat other genres on the same platform on 11 of the 15 platforms with enough games to compare.",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.2198, "hit_rate_elsewhere": 0.1192, "n_in_group": 687},
  {"statement": "Adventure and Strategy games hit only 3.6% of the time, versus 14% for other games, and trail other genres on the same platform on all 16 platforms with enough games to compare.",
   "group": [["Genre", "in", ["Adventure", "Strategy"]]],
   "hit_rate_in_group": 0.0357, "hit_rate_elsewhere": 0.1362, "n_in_group": 1568},
  {"statement": "Games released on handheld systems (DS, 3DS, PSP, PSV, GBA) hit 6% of the time, versus 15% for games on other systems, and this gap remains after adjusting for genre mix.",
   "group": [["Platform", "in", ["DS", "3DS", "PSP", "PSV", "GBA"]]],
   "hit_rate_in_group": 0.0621, "hit_rate_elsewhere": 0.1521, "n_in_group": 4105},
  {"statement": "Puzzle games hit 8% of the time, versus 13% for other games, and trail other genres on the same platform on all 8 platforms with enough games to compare.",
   "group": [["Genre", "==", "Puzzle"]],
   "hit_rate_in_group": 0.0814, "hit_rate_elsewhere": 0.1260, "n_in_group": 479}
 ],
 "data_issues": [
  {"column": "Global_Sales", "issue": "4,659 rows sell under 100,000 copies (minimum 0.01M), contradicting the codebook's claim that every game sold over 100k; I kept them because they are all non-hits, and the statements describe the file as it is."},
  {"column": "Name", "issue": "Madden NFL 13 (PS3, 2012) and Wii de Asobu: Metroid Prime (Wii) each appear twice, so I dropped the lower-sales copy of each, leaving 13,325 rows."},
  {"column": "Global_Sales", "issue": "Eight rows have regional sales that differ from Global_Sales by up to 0.02M, which looks like rounding in the source; I kept Global_Sales as given because hit is derived from it."},
  {"column": "Year", "issue": "Year is missing for 226 rows, and those rows hit at 8.8% versus 12.4% overall, so they are not missing at random; no insight uses Year."},
  {"column": "Year", "issue": "Titles from 2015–2016 had not finished selling when the data was collected around 2016, and three rows are dated 2017, so recent hit rates are biased low; I kept the rows and used no Year-based claims."},
  {"column": "Publisher", "issue": "Publisher is missing for 41 rows; I kept them and no insight uses Publisher."},
  {"column": "Rank", "issue": "Rank runs from 3 to 16,599 with ranks 1 and 2 absent, so it is a rank within the full dataset rather than a row index; I did not use it."},
  {"column": "Platform", "issue": "Eight platforms have fewer than 25 rows (GEN, NG, WS, 3DO, TG16, GG, PCFX, SCD), so their hit rates are unstable; none of the insight groups depend on them."},
  {"column": "Genre", "issue": "The genre value 'Platform' shares its name with the Platform column, so I always wrote it as Genre == 'Platform' to avoid confusion."},
  {"column": null, "issue": "Rows are game-platform releases, so one game can appear many times (Need for Speed: Most Wanted has 12 rows), and hit rates count releases rather than unique games."}
]}
```