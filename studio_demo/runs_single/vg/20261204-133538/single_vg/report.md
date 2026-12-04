Seven insights survive my checks. Each hit rate was checked against the year-by-platform or year-by-genre average, and the Shooter and console claims also survived concentration and era tests.

**Data checks and handling**
- **Codebook mismatch:** 4,659 rows (35%) have `Global_Sales` under 0.1 million, so the file does not contain only titles that sold over 100,000 copies. I kept every row. The rates below describe this charted sample, not all releases.
- **Sales sums:** 8 rows have regional sales that differ from `Global_Sales` by about 0.02. I kept `Global_Sales` as given, since `hit` is derived from it.
- **Publisher:** 41 rows are missing and 172 use the placeholder "Unknown" (hit rate 1.2%). I did not use Publisher in any group.
- **Year:** 226 rows are missing. They stay in the raw rates and are left out of the era-adjusted comparisons.
- **Duplicates:** 5 Name+Platform pairs appear twice, which the codebook's one-row-per-platform rule rules out. One pair (Madden NFL 13 on PS3) has conflicting sales. I kept them.
- **Rank:** it runs from 3 to 16,599 with gaps, so it is not a 1-to-N rank within this file. I did not use it.
- **Recent years:** 2016–2017 sales may still be incomplete because the data was collected around 2016.
- **Platform era:** platforms cover very different years, so I compared them within era.
- **Genre "Platform":** this is the platformer genre, not the Platform column.
- **Multi-platform games:** the same game appears once per platform, so rows are not independent. I checked concentration on franchises for the Shooter claim.

**Method:** Hit rates are row-level. Era adjustment means comparing against the average hit rate for the same platform (or genre) and era. Groups with n < 60 were not used.

```json
{"insights": [
  {"statement": "Shooters hit at 19.2%, versus 11.8% for all other releases, and the lift holds after adjusting for release era.",
   "group": [["Genre", "==", "Shooter"]],
   "hit_rate_in_group": 0.1920, "hit_rate_elsewhere": 0.1184, "n_in_group": 1073},
  {"statement": "Platformer games (Genre = Platform) hit at 22.0%, versus 11.9% for other releases, and this stays above average after adjusting for platform and era.",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.2198, "hit_rate_elsewhere": 0.1191, "n_in_group": 687},
  {"statement": "Strategy and Adventure games are the weakest genres, hitting at 3.6% versus 13.6% for other releases, and they stay about 6 to 7 points below platform-and-era peers.",
   "group": [["Genre", "in", ["Strategy", "Adventure"]]],
   "hit_rate_in_group": 0.0357, "hit_rate_elsewhere": 0.1362, "n_in_group": 1568},
  {"statement": "Shooters on Xbox 360 and PS3 hit at 28.5%, more than double the 12.1% for other releases, and the lift persists at 19% after removing the largest franchises (Call of Duty, Battlefield, Halo, and others).",
   "group": [["Genre", "==", "Shooter"], ["Platform", "in", ["X360", "PS3"]]],
   "hit_rate_in_group": 0.2852, "hit_rate_elsewhere": 0.1206, "n_in_group": 305},
  {"statement": "PS4 releases hit at 21.3%, versus 12.2% for other platforms and 9.5% for other platforms in 2013–2016, so the PS4 advantage is not just release timing.",
   "group": [["Platform", "==", "PS4"]],
   "hit_rate_in_group": 0.2128, "hit_rate_elsewhere": 0.1224, "n_in_group": 282},
  {"statement": "PS Vita releases hit at only 2.0%, versus 12.7% for other platforms and 12.1% for other platforms released in 2011–2016, so Vita is a poor release target for hits.",
   "group": [["Platform", "==", "PSV"]],
   "hit_rate_in_group": 0.0202, "hit_rate_elsewhere": 0.1271, "n_in_group": 346},
  {"statement": "Console releases from 2000 onward hit at 14.9%, versus 9.9% for all other rows, and within each era since 2000 consoles beat handheld and PC releases (for example, 16–17% vs 3–5% in 2010–2017).",
   "group": [["Platform", "in", ["PS", "PS2", "PS3", "PS4", "X360", "XB", "XOne", "Wii", "WiiU", "GC", "N64", "SNES", "NES", "2600", "SAT", "DC", "GEN"]], ["Year", ">=", 2000]],
   "hit_rate_in_group": 0.1490, "hit_rate_elsewhere": 0.0993, "n_in_group": 6711}
 ],
 "data_issues": [
  {"column": "Global_Sales", "issue": "The codebook says every game sold over 100,000 copies, but 4,659 rows (35%) are below 0.1 million; I kept all rows and treated the rates as describing this charted sample."},
  {"column": "Global_Sales", "issue": "Eight rows have regional sales that differ from Global_Sales by about 0.02 (rounding in the source); I kept Global_Sales as given because hit is derived from it."},
  {"column": "Publisher", "issue": "41 values are missing and 172 use the placeholder 'Unknown' (hit rate 1.2%); I kept them and did not use Publisher in any group."},
  {"column": "Year", "issue": "226 values are missing; these rows stay in raw rates but are excluded from era-adjusted comparisons."},
  {"column": "Name", "issue": "Five Name+Platform pairs appear twice despite the one-row-per-game-per-platform rule (e.g., Madden NFL 13 on PS3 with conflicting sales); I kept all rows as instructed."},
  {"column": "Rank", "issue": "Rank runs from 3 to 16,599 with gaps because it is ranked in the full dataset, so it is not a 1-to-N rank within this file; I did not use it."},
  {"column": "Platform", "issue": "Several platforms have very few rows (e.g., GG 1, PCFX 1, 3DO 3, TG16 2, WS 4), so I only made platform claims for platforms with at least 100 rows."},
  {"column": "Genre", "issue": "The genre 'Platform' means platformer games, not the Platform column; I treated it as a genre."},
  {"column": "Year", "issue": "Titles from 2016–2017 may have incomplete sales because the data was collected around 2016; era adjustment limits but does not remove this bias."},
  {"column": null, "issue": "Platforms cover very different release years (e.g., PS4 2013–2017 vs. PC 1985–2016), so raw platform rates are confounded by era; I compared each platform and genre against same-era averages."},
  {"column": null, "issue": "The same game appears on several platforms, so rows are not independent; I checked the Shooter/X360-PS3 finding by excluding the largest franchises."}
]}
```

Scripts and the group definitions are saved in this folder (`profile.py`, `explore1.py`, `explore2.py`, `explore3.py`, `check_final.py`, `evaluate.py`, and `groups.json`).