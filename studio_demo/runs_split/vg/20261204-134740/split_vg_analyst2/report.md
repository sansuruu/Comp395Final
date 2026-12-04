Five insights, plus a few data problems. Nothing was written to disk; the analysis ran in memory.

**Insights**

1. Games published by Nintendo hit 43.8% of the time, versus 11.2% for all other games.
2. Electronic Arts games hit 27.3% of the time, versus 11.2% for all other games.
3. Games from Tecmo Koei, Namco Bandai Games or Konami Digital Entertainment hit only 4.4% of the time, versus 13.7% for everything else.
4. Games on PSP or PSV hit only 3.8% of the time, versus 13.5% for everything else.
5. Games on PS4 or X360 hit 21.2% of the time, versus 11.6% for everything else.
6. Games released before 2000 hit 19.4% of the time, versus 11.6% for everything else. This is a selection effect within this file: every title sold at least 100,000 copies, so the comparison reflects the sample, not the whole market.

**Data issues**

- **Publisher:** 22 rows are blank and 91 say "Unknown". I treated both as missing. Their hit rate is 0.9%, so they are excluded from every publisher group.
- **Year:** 109 rows are missing. I kept them and left them out of the year-based groups. Their hit rate is 7.3%.
- **Name and Platform:** "Sonic the Hedgehog" on PS3 appears twice. One row has Year and Publisher blank and is marked as a non-hit. I kept both rows and did not decide which one is correct.
- **Year:** three rows are dated 2017, but the codebook says the data was collected around 2016. I kept them; they have no effect on the findings.
- **Platform:** about ten platforms have fewer than 40 games each (for example 3DO, GG, NG, WS, SCD, GEN). Their rates range from 0% to 50% on tiny samples, so I left them out of the insights.
- **hit (null column):** the column is derived from `Global_Sales`, which is not in this file, so I could not check it. Every game in the file sold at least 100,000 copies, so these rates describe that subset and are not base rates for all releases.

```json
{"insights": [
  {"statement": "Games published by Nintendo hit 43.8% of the time, versus 11.2% for all other games in the file.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.438, "hit_rate_elsewhere": 0.112, "n_in_group": 267},
  {"statement": "Games published by Electronic Arts hit 27.3% of the time, versus 11.2% for all other games in the file.",
   "group": [["Publisher", "==", "Electronic Arts"]],
   "hit_rate_in_group": 0.273, "hit_rate_elsewhere": 0.112, "n_in_group": 565},
  {"statement": "Games published by Tecmo Koei, Namco Bandai Games or Konami Digital Entertainment hit only 4.4% of the time, versus 13.7% for all other games.",
   "group": [["Publisher", "in", ["Tecmo Koei", "Namco Bandai Games", "Konami Digital Entertainment"]]],
   "hit_rate_in_group": 0.044, "hit_rate_elsewhere": 0.137, "n_in_group": 820},
  {"statement": "Games released on PSP or PSV hit only 3.8% of the time, versus 13.5% for all other games.",
   "group": [["Platform", "in", ["PSP", "PSV"]]],
   "hit_rate_in_group": 0.038, "hit_rate_elsewhere": 0.135, "n_in_group": 689},
  {"statement": "Games released on PS4 or X360 hit 21.2% of the time, versus 11.6% for all other games.",
   "group": [["Platform", "in", ["PS4", "X360"]]],
   "hit_rate_in_group": 0.212, "hit_rate_elsewhere": 0.116, "n_in_group": 659},
  {"statement": "Games with a release year before 2000 hit 19.4% of the time, versus 11.6% for all other games; this reflects that every title in the file already sold 100,000+ copies, so it is not a base rate.",
   "group": [["Year", "<", 2000]],
   "hit_rate_in_group": 0.194, "hit_rate_elsewhere": 0.116, "n_in_group": 787}
 ],
 "data_issues": [
  {"column": "Publisher", "issue": "22 rows are blank and 91 are the placeholder 'Unknown'; both were treated as missing and are excluded from publisher groups (their hit rate is 0.9%)."},
  {"column": "Year", "issue": "109 rows have no year; they were kept but excluded from year-based groups (their hit rate is 7.3%)."},
  {"column": "Name", "issue": "'Sonic the Hedgehog' on PS3 appears twice, one with Year and Publisher blank; both rows were kept and the duplicate was not resolved."},
  {"column": "Year", "issue": "Three rows are dated 2017 although the codebook says collection was around 2016; they were kept and have no effect on the findings."},
  {"column": "Platform", "issue": "About ten platforms have fewer than 40 games (e.g. 3DO, GG, NG, WS, SCD, GEN) and their rates are unstable, so they were excluded from the insights."},
  {"column": null, "issue": "The hit column is derived from Global_Sales, which is not in this file, so it could not be verified; every game sold at least 100,000 copies, so the rates describe that subset, not all releases."}
]}
```