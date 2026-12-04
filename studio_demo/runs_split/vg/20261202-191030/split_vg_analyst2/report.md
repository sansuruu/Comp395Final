The strongest signals are publisher and platform: Nintendo and Electronic Arts (on PS2/PS3/X360) have hit rates roughly four times the baseline, while handhelds and a few publishers sit well below it. Year effects are real in the data but mostly reflect how the sample was collected, so I didn't use them as an insight.

**Baseline:** 838 of 6,685 rows are hits (12.5%). Because the file only contains games that sold over 100k copies, this is a rate among those games, not across the whole market.

**Insights**

1. Nintendo-published games hit 43.8% of the time, against 11.2% for everything else. Group: Publisher is Nintendo (267 rows).
2. Electronic Arts titles on PS2, PS3 or X360 hit 44.2% of the time, against 11.5% elsewhere. Group: Publisher is Electronic Arts and Platform is PS2, PS3 or X360 (206 rows).
3. Handheld releases hit only 7.2% of the time, against 14.9% for other platforms. Group: Platform is DS, PSP, PSV, 3DS, GB or GBA (2,081 rows).
4. Namco Bandai Games and Tecmo Koei titles hit 3.1% of the time, against 13.3% for everyone else. Group: Publisher is Namco Bandai Games or Tecmo Koei (518 rows).
5. Ubisoft titles released from 2008 onward hit 19.3% of the time, against 12.3% elsewhere (Ubisoft before 2008 was 9.4%). Group: Publisher is Ubisoft and Year is at least 2008 (197 rows).
6. PS Vita releases from 2013 onward almost never hit: 1.3%, against 12.8% elsewhere. Group: Platform is PSV and Year is at least 2013 (153 rows).

I left out the 2005–2009 dip (9.6% vs 14.0%) and the high hit rates on NES and Game Boy. The dip may reflect how VGChartz collected data rather than real market change, and the NES and Game Boy groups are too small to trust (37 rows each).

The analysis script is saved as `analysis.py` in this directory.

**Data issues**

- **Year:** 109 rows have no year. They have a 7.3% hit rate. I left them out of year-based groups, and they count as "elsewhere" in the comparisons.
- **Publisher:** 22 rows are blank, so I didn't group them. 91 rows say "Unknown", which I kept as their own value (1.1% hit rate).
- **Name/Platform:** "Sonic the Hedgehog" on PS3 appears twice with conflicting data: one row has Year 2006, Publisher Sega, hit 1, and the other has blank Year and Publisher, hit 0. I kept both; it is one row of 6,685.
- **Platform:** five platforms have fewer than five rows (NG, WS, SCD, 3DO, GG), so I didn't use them.
- **Whole file (column null):** Only games above 100k copies are included, so hit rates are conditional on that and aren't market-wide. Coverage is also thin for 2015 onward (397 rows, with the data collected around 2016), so year trends in recent years are unreliable. I also couldn't check `hit` against `Global_Sales`, because that column isn't in this file.

```json
{"insights": [
  {"statement": "Nintendo-published games hit 43.8% of the time, against 11.2% for all other games.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.438, "hit_rate_elsewhere": 0.112, "n_in_group": 267},
  {"statement": "Electronic Arts games released on PS2, PS3 or X360 hit 44.2% of the time, against 11.5% for all other games.",
   "group": [["Publisher", "==", "Electronic Arts"], ["Platform", "in", ["PS2", "PS3", "X360"]]],
   "hit_rate_in_group": 0.442, "hit_rate_elsewhere": 0.115, "n_in_group": 206},
  {"statement": "Games released on handheld platforms (DS, PSP, PSV, 3DS, GB, GBA) hit 7.2% of the time, against 14.9% for games on other platforms.",
   "group": [["Platform", "in", ["DS", "PSP", "PSV", "3DS", "GB", "GBA"]]],
   "hit_rate_in_group": 0.072, "hit_rate_elsewhere": 0.149, "n_in_group": 2081},
  {"statement": "Games from Namco Bandai Games or Tecmo Koei hit 3.1% of the time, against 13.3% for all other games.",
   "group": [["Publisher", "in", ["Namco Bandai Games", "Tecmo Koei"]]],
   "hit_rate_in_group": 0.031, "hit_rate_elsewhere": 0.133, "n_in_group": 518},
  {"statement": "Ubisoft games released in 2008 or later hit 19.3% of the time, against 12.3% for all other games.",
   "group": [["Publisher", "==", "Ubisoft"], ["Year", ">=", 2008]],
   "hit_rate_in_group": 0.193, "hit_rate_elsewhere": 0.123, "n_in_group": 197},
  {"statement": "PS Vita games released in 2013 or later hit 1.3% of the time, against 12.8% for all other games.",
   "group": [["Platform", "==", "PSV"], ["Year", ">=", 2013]],
   "hit_rate_in_group": 0.013, "hit_rate_elsewhere": 0.128, "n_in_group": 153}
 ],
 "data_issues": [
  {"column": "Year", "issue": "109 rows have no year and a 7.3% hit rate; they are excluded from year-based groups and counted as 'elsewhere' in those comparisons."},
  {"column": "Publisher", "issue": "22 rows are blank and were left ungrouped; 91 rows say 'Unknown' and were kept as their own value (1.1% hit rate)."},
  {"column": "Name", "issue": "'Sonic the Hedgehog' on PS3 appears twice with conflicting Year, Publisher and hit values; both rows were kept, affecting one row of 6,685."},
  {"column": "Platform", "issue": "Five platforms (NG, WS, SCD, 3DO, GG) have fewer than five rows each and were not used in any insight."},
  {"column": null, "issue": "The file only includes games with over 100k copies, so hit rates are conditional on that and not market-wide; 2015+ coverage is thin, so recent-year trends are unreliable, and hit could not be checked against Global_Sales because that column is absent."}
 ]}
```