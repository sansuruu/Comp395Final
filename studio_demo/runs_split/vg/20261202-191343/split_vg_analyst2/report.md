Hit rates across the 6,684 games (after removing one duplicate) are 12.5% overall. Publisher and platform-era both separate hits from misses clearly. The strongest signal is publisher: Nintendo titles hit far more often, and that holds within the DS, so it isn't just platform mix. Handhelds and some Japanese publishers are the clearest "avoid" signals.

I saved the same JSON to `insights.json` in this folder.

```json
{"insights": [
  {"statement": "Nintendo-published games hit at 43.8%, nearly four times the 11.2% rate for all other publishers.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.438, "hit_rate_elsewhere": 0.112, "n_in_group": 267},
  {"statement": "Electronic Arts games hit at 27.3%, more than double the 11.2% rate for all other publishers.",
   "group": [["Publisher", "==", "Electronic Arts"]],
   "hit_rate_in_group": 0.273, "hit_rate_elsewhere": 0.112, "n_in_group": 565},
  {"statement": "Games released in 2014 or later on PS4 or Xbox One hit at 20.3%, almost three times the 6.9% rate for 2014+ releases on other platforms.",
   "group": [["Platform", "in", ["PS4", "XOne"]], ["Year", ">=", 2014]],
   "hit_rate_in_group": 0.203, "hit_rate_elsewhere": 0.122, "n_in_group": 241},
  {"statement": "Games released in 2010 or later on the handheld DS, PSP or PS Vita hit at only 3.3%, against 13.5% for everything else.",
   "group": [["Platform", "in", ["DS", "PSP", "PSV"]], ["Year", ">=", 2010]],
   "hit_rate_in_group": 0.033, "hit_rate_elsewhere": 0.135, "n_in_group": 603},
  {"statement": "Games from Namco Bandai, Konami and Tecmo Koei hit at only 4.4%, against 13.7% for all other publishers.",
   "group": [["Publisher", "in", ["Namco Bandai Games", "Konami Digital Entertainment", "Tecmo Koei"]]],
   "hit_rate_in_group": 0.044, "hit_rate_elsewhere": 0.137, "n_in_group": 820},
  {"statement": "Within the DS, Nintendo-published games hit at 32.1% versus 4.6% for other publishers' DS games, so the Nintendo advantage is not just platform mix.",
   "group": [["Publisher", "==", "Nintendo"], ["Platform", "==", "DS"]],
   "hit_rate_in_group": 0.321, "hit_rate_elsewhere": 0.124, "n_in_group": 56}
 ],
 "data_issues": [
  {"column": "Name", "issue": "Sonic the Hedgehog on PS3 appears twice; I dropped the copy with missing Year and Publisher (hit=0) and kept the complete row (hit=1), leaving 6,684 rows."},
  {"column": "Year", "issue": "108 rows (after dedup) have no Year, and their hit rate is 7.4% versus 12.6% for dated rows, so missingness is not random; I kept them as missing and left them out of Year-based groups."},
  {"column": "Publisher", "issue": "22 rows are blank and 91 are coded 'Unknown' with a 1.1% hit rate; I treated both as missing and kept them out of publisher groups."},
  {"column": "hit", "issue": "The hit flag is derived from Global_Sales, which is not in this file, so I could not verify it against sales figures."},
  {"column": null, "issue": "Every game sold at least 100,000 copies, so the hit rates measure the share of 100k+ sellers that reached 1M, not the share of all releases; the rates are not comparable to the full market."},
  {"column": "Name", "issue": "The file has one row per game per platform, so rows are not independent (a multi-platform game counts several times), and n_in_group counts game-platform rows."}
]}
```