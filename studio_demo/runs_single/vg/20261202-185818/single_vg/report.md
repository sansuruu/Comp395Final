Six insights survive. Shooters on X360/PS3 and platformers are the clearest greenlight signals; Strategy/Adventure and PSP/PS Vita are the clearest reasons to avoid. The DS is a large platform with a low hit rate, and PS4/XOne games from 2013–2015 hit well.

**Method:** I profiled every column against the codebook, checked the numeric consistency of the sales columns and the `hit` label, and tested each candidate for robustness. I checked that results hold within a fixed release-year window (2005–2015), that they don't come from a few franchises, and that they don't depend on 2016. Rates are the share of games reaching 1M copies. "Elsewhere" means all other rows. The window-matched figures are in the statements or the notes file.

**Insights and what I dropped:**
- **Shooter overall** (19.2%) looked strong, but the lift comes from X360/PS3. Shooters on other platforms hit at 15.5%, so I kept only the platform-specific group.
- **NES and Game Boy** have very high rates, but on fewer than 80 games each and from an early era. Not actionable, so dropped.

**Data issues handled:**
- 226 missing `Year` values: excluded from Year conditions only.
- 2016 looks like a partial year (4.3% hit rate, far below the typical ~12%), and 2017 has only 3 rows. The PS4/XOne insight is limited to 2013–2015.
- One exact duplicate (Wii de Asobu: Metroid Prime, differing only by `Rank`): removed, leaving 13,326 rows.
- Four other `Name`+`Platform` repeats are distinct releases with different years and sales: kept.
- `Rank` and the sales columns are derived from the outcome, so I didn't use them as conditions.
- The file covers only games above 100k copies, so rates describe that population, not all releases.

Notes are saved in `hit_analysis_notes.md` in the working directory.

```json
{"insights": [
  {"statement": "Shooter games released on X360 or PS3 reach 1M copies 28.5% of the time, versus 12.1% for all other games (29.4% vs 10.2% within 2005-2015).",
   "group": [["Genre", "==", "Shooter"], ["Platform", "in", ["X360", "PS3"]]],
   "hit_rate_in_group": 0.285, "hit_rate_elsewhere": 0.121, "n_in_group": 305},
  {"statement": "Games in the Platform genre (platformers) reach 1M copies 22.0% of the time, versus 11.9% for other games (16.7% vs 10.6% within 2005-2015).",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.220, "hit_rate_elsewhere": 0.119, "n_in_group": 687},
  {"statement": "Strategy and Adventure games reach 1M copies only 3.6% of the time, versus 13.6% for other games (2.6% vs 12.1% within 2005-2015).",
   "group": [["Genre", "in", ["Strategy", "Adventure"]]],
   "hit_rate_in_group": 0.036, "hit_rate_elsewhere": 0.136, "n_in_group": 1568},
  {"statement": "PSP and PS Vita games reach 1M copies only 3.7% of the time, versus 13.4% for other games (3.7% vs 12.0% within 2005-2015).",
   "group": [["Platform", "in", ["PSP", "PSV"]]],
   "hit_rate_in_group": 0.037, "hit_rate_elsewhere": 0.134, "n_in_group": 1311},
  {"statement": "DS is the largest platform in the data by game count, yet only 6.7% of its games reach 1M copies, versus 13.3% for other games (6.9% vs 11.8% within 2005-2015).",
   "group": [["Platform", "==", "DS"]],
   "hit_rate_in_group": 0.067, "hit_rate_elsewhere": 0.133, "n_in_group": 1740},
  {"statement": "PS4 and XOne games released 2013-2015 reach 1M copies 25.6% of the time, versus 12.1% for all other games (9.4% for other games released in 2013-2015).",
   "group": [["Platform", "in", ["PS4", "XOne"]], ["Year", ">=", 2013], ["Year", "<=", 2015]],
   "hit_rate_in_group": 0.256, "hit_rate_elsewhere": 0.121, "n_in_group": 316}
 ],
 "data_issues": [
  {"column": "Year", "issue": "226 rows have a missing Year; they are kept but excluded from any Year-based condition."},
  {"column": "Year", "issue": "2016 looks like a partial year (301 rows, 4.3% hit rate versus about 12% typical) and 2017 has only 3 rows, so Year-restricted insights use 2013-2015 only."},
  {"column": "Publisher", "issue": "41 rows have a missing Publisher; the column is not used, so the gaps do not affect any insight."},
  {"column": "Name", "issue": "One row (Wii de Asobu: Metroid Prime, Wii) is an exact duplicate of another apart from Rank, so the second copy was removed; four other Name+Platform repeats are distinct releases and were kept."},
  {"column": "Rank", "issue": "Rank is derived from full-dataset sales, so it leaks the outcome; it is not used as a condition."},
  {"column": "Global_Sales", "issue": "Eight rows differ from the sum of the regional sales by 0.01-0.02 due to rounding; hit uses Global_Sales as given, which matches the codebook definition on every row."},
  {"column": "hit", "issue": "hit is derived from Global_Sales, so sales columns and hit are outcome variables and are never used as group conditions."},
  {"column": "Platform", "issue": "Several platforms have 8 or fewer rows (GG, PCFX, 3DO, WS, SCD, TG16, NG); they are too small to support any platform-level claim."},
  {"column": "Genre", "issue": "The Genre value 'Platform' shares a name with the Platform column; it is always referenced as Genre == 'Platform'."},
  {"column": null, "issue": "The file contains only games with at least 100,000 copies sold, so all rates describe that population rather than all releases."},
  {"column": null, "issue": "Rows are game-platform pairs, not unique games, so a game released on several platforms is counted once per platform."}
]}
```