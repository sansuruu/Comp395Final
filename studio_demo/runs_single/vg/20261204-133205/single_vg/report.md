## Which genres and platforms produce hits

Across 13,327 rows, 12.4% are hits (1,657). Two things drive the picture: the genre (Platform, Shooter, and Adventure/Strategy differ sharply) and the platform generation (7th/8th-gen consoles versus handhelds). Expected rates are matched on release year, and on genre too for platform groups, because older platforms and genres carry different hit rates in this file.

1. **Platformer games (`Genre` = Platform) hit at 22.0%, about 1.6× the 14.1% expected for same-year games.** The group is 687 rows, with 11.9% for the rest.
2. **Shooters hit at 19.2%, about 1.5× the 12.8% expected for same-year games.** The group is 1,073 rows, with 11.8% for the rest. The rate holds in 2013+ releases (25.5%, n=145).
3. **Adventure and Strategy games almost never hit: 3.6%, versus 11.9% expected for same-year games.** The group is 1,568 rows, with 13.6% for the rest. This is the clearest "avoid" signal.
4. **Games on PS3, X360, PS4, or XOne hit at 18.9%, about 1.5× the 12.4% expected for the same genre and year.** The group is 2,579 rows, with 10.9% for the rest.
5. **Games on DS, PSP, PSV, 3DS, or GBA hit at only 6.2%, about 0.6× the 10.0% expected for the same genre and year.** The group is 4,105 rows, with 15.2% for the rest. This is the mirror image of insight 4.

Candidates I dropped: a PS3/X360 shooter cell (28.5%) and a PC shooter cell (5.8%) looked striking, but they overlap insights 2 and 4 and are small or unstable. Puzzle games (8.1%) came out at about 0.6× expected once the era baseline was matched, so they are weaker than the raw rate suggested.

## Data problems I found

- **Codebook claim:** it says every game sold over 100k, but 4,659 rows are below 0.1M (minimum 0.01M). I kept all rows, so the hit rate is conditional on the rows in this file.
- **Year:** 226 values are missing. They are kept, and none of the final groups use Year.
- **Year:** 3 rows are dated 2017, after the ~2016 collection date. They are kept.
- **Publisher:** 41 values are missing. They are kept, and Publisher is not used.
- **Name:** 5 Name+Platform pairs repeat. Most are different release years, but the Madden NFL 13 PS3 and Wii de Asobu rows look like duplicates. All rows are kept because no final group depends on them.
- **Name:** 19 entries are non-game items (Game Boy Advance Video, weekly JP sales). None are hits, and they are kept.
- **Global_Sales:** 8 rows have a regional sum that differs from Global_Sales by up to 0.02. `hit` uses Global_Sales, so it is unaffected.
- **JP_Sales:** 8,417 zeros, and NA_Sales has 3,619. Many are likely "not reported" rather than zero sales. No group uses regional sales.
- **Rank:** runs from 3 to 16,599 across 13,327 rows, so it is not a position index. It is not used.
- **Platform:** 3DO, GG, PCFX, TG16, WS, SCD, and NG have fewer than 10 rows each, too few to judge. None appear in an insight.

Files: `analysis.py` (group definitions and evaluation) and `candidates.json` (outputs) are saved in this directory.

```json
{"insights": [
  {"statement": "Games whose Genre is Platform hit at 22.0%, about 1.6 times the 14.1% expected for games released in the same years, versus 11.9% for all other games.",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.22, "hit_rate_elsewhere": 0.119, "n_in_group": 687},
  {"statement": "Games whose Genre is Shooter hit at 19.2%, about 1.5 times the 12.8% expected for games released in the same years, versus 11.8% for all other games.",
   "group": [["Genre", "==", "Shooter"]],
   "hit_rate_in_group": 0.192, "hit_rate_elsewhere": 0.118, "n_in_group": 1073},
  {"statement": "Games whose Genre is Adventure or Strategy hit at only 3.6%, versus 11.9% expected for games released in the same years, and 13.6% for all other games.",
   "group": [["Genre", "in", ["Adventure", "Strategy"]]],
   "hit_rate_in_group": 0.036, "hit_rate_elsewhere": 0.136, "n_in_group": 1568},
  {"statement": "Games released on PS3, X360, PS4, or XOne hit at 18.9%, about 1.5 times the 12.4% expected for the same genre and release years, versus 10.9% for games on other platforms.",
   "group": [["Platform", "in", ["PS3", "X360", "PS4", "XOne"]]],
   "hit_rate_in_group": 0.189, "hit_rate_elsewhere": 0.109, "n_in_group": 2579},
  {"statement": "Games released on DS, PSP, PSV, 3DS, or GBA hit at only 6.2%, about 0.6 times the 10.0% expected for the same genre and release years, versus 15.2% for games on other platforms.",
   "group": [["Platform", "in", ["DS", "PSP", "PSV", "3DS", "GBA"]]],
   "hit_rate_in_group": 0.062, "hit_rate_elsewhere": 0.152, "n_in_group": 4105}
 ],
 "data_issues": [
  {"column": null, "issue": "The codebook says every game sold over 100,000 copies, but 4,659 rows are below 0.1 million (minimum 0.01); I kept all rows and read hit rates as conditional on the rows in this file."},
  {"column": "Year", "issue": "226 values are missing; the rows are kept, and no final group uses Year, so they only fall into a separate era bucket in the baseline."},
  {"column": "Year", "issue": "Three rows are dated 2017, after the ~2016 collection date; they are kept."},
  {"column": "Publisher", "issue": "41 values are missing; the rows are kept and Publisher is not used."},
  {"column": "Name", "issue": "Five Name+Platform pairs repeat, mostly as different release years, but Madden NFL 13 (PS3) and Wii de Asobu: Metroid Prime look like duplicates; all rows are kept because no final group depends on them."},
  {"column": "Name", "issue": "19 entries are non-game items (Game Boy Advance Video, weekly JP sales); none are hits, and they are kept."},
  {"column": "Global_Sales", "issue": "Eight rows have regional sales that sum to a value up to 0.02 away from Global_Sales; hit uses Global_Sales, so it is unaffected."},
  {"column": "JP_Sales", "issue": "8,417 rows have JP_Sales of zero (NA_Sales has 3,619), likely meaning not reported rather than zero; no group uses regional sales."},
  {"column": "Rank", "issue": "Rank runs from 3 to 16,599 across 13,327 rows, so it is not a position index; it is not used."},
  {"column": "Platform", "issue": "3DO, GG, PCFX, TG16, WS, SCD, and NG each have fewer than 10 rows, too few to judge; none appear in an insight."}
]}
```