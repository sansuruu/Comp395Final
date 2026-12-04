The strongest signals are publisher and platform, with a weaker timing signal for 2013–2014. Hit rates are per row (one row per game per platform), and the file only contains games that sold over 100k, so these rates describe that population, not the whole market.

**Insights**

1. **Nintendo titles hit at about 4x the rate of other publishers.** Nintendo-published games hit 43.8% (n=267) vs 11.2% elsewhere, and the gap holds for 2005+ releases (41.7% vs 11.9%), so it isn't only old consoles.
2. **Electronic Arts titles hit at about 2.4x the rate of other publishers.** EA games hit 27.3% (n=565) vs 11.2% elsewhere.
3. **Five mid-tier publishers rarely produce hits.** Games from Namco Bandai, Tecmo Koei, Konami, 505 Games and D3Publisher hit 4.1% (n=983) vs 14.0% elsewhere.
4. **Games on the 2005–2016 home consoles hit more often than the rest.** Games on X360, PS3, PS4 or XOne hit 19.9% (n=1,298) vs 10.8% elsewhere.
5. **Handheld PSP and PS Vita games rarely hit.** Games on PSP or PSV hit 3.8% (n=689) vs 13.5% elsewhere.
6. **Games released in 2013–2014 hit more often than other years.** Releases from 2013–2014 hit 18.4% (n=549) vs 12.0% elsewhere. This may partly reflect recent games not yet having had time to reach 1M, so treat it as the weakest of the six.

**Data issues**

- **Sonic the Hedgehog (PS3):** appears twice. The second copy has blank Year and Publisher and hit=0, contradicting the complete row (hit=1). I dropped the incomplete copy, leaving 6,684 rows.
- **Publisher:** 22 rows are blank and 91 are coded "Unknown". I kept them as separate values, outside every publisher group. "Unknown" hits at only 1.1%, so it should not be merged with the blank rows or any real publisher.
- **Year:** 108 rows (after the duplicate removal) have no year. I left them unimputed and excluded them from the year insight.
- **Recent years are right-censored:** 2016 hits 4.7% and 2017 has only 3 rows, most likely because recent games haven't had time to reach 1M. Year trends after 2014 shouldn't be read as real declines.
- **Platform sample sizes:** several platforms have fewer than 40 rows (NES, GB, GEN, NG, WS, SCD, 3DO, GG), so their extreme rates (e.g. NES 70%) are unreliable. I didn't use them in any insight.
- **Selection:** the file only contains games that sold over 100k, so all rates are conditional on that and are not market-wide hit rates.

I didn't create any files; the analysis ran inline.

```json
{"insights": [
  {"statement": "Nintendo-published games hit at 43.8% versus 11.2% for all other games, and the gap persists for 2005+ releases (41.7% vs 11.9%).",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.438, "hit_rate_elsewhere": 0.112, "n_in_group": 267},
  {"statement": "Electronic Arts-published games hit at 27.3% versus 11.2% for all other games.",
   "group": [["Publisher", "==", "Electronic Arts"]],
   "hit_rate_in_group": 0.273, "hit_rate_elsewhere": 0.112, "n_in_group": 565},
  {"statement": "Games from Namco Bandai Games, Tecmo Koei, Konami Digital Entertainment, 505 Games or D3Publisher hit at only 4.1% versus 14.0% for all other games.",
   "group": [["Publisher", "in", ["Namco Bandai Games", "Tecmo Koei", "Konami Digital Entertainment", "505 Games", "D3Publisher"]]],
   "hit_rate_in_group": 0.041, "hit_rate_elsewhere": 0.140, "n_in_group": 983},
  {"statement": "Games released on X360, PS3, PS4 or XOne hit at 19.9% versus 10.8% for games on other platforms.",
   "group": [["Platform", "in", ["X360", "PS3", "PS4", "XOne"]]],
   "hit_rate_in_group": 0.199, "hit_rate_elsewhere": 0.108, "n_in_group": 1298},
  {"statement": "Games released on PSP or PSV hit at only 3.8% versus 13.5% for games on other platforms.",
   "group": [["Platform", "in", ["PSP", "PSV"]]],
   "hit_rate_in_group": 0.038, "hit_rate_elsewhere": 0.135, "n_in_group": 689},
  {"statement": "Games released in 2013 or 2014 hit at 18.4% versus 12.0% for games from other years; this is the weakest insight because recent releases may be under-counted.",
   "group": [["Year", ">=", 2013], ["Year", "<=", 2014]],
   "hit_rate_in_group": 0.184, "hit_rate_elsewhere": 0.120, "n_in_group": 549}
 ],
 "data_issues": [
  {"column": "Publisher", "issue": "22 rows are blank and 91 are coded 'Unknown'; I kept both as separate values, excluded them from publisher groups, and did not merge them (Unknown hits at 1.1%)."},
  {"column": "Year", "issue": "108 rows have no year after removing a duplicate; I left them missing and excluded them from the year insight."},
  {"column": "Platform", "issue": "Sonic the Hedgehog on PS3 appears twice; I dropped the copy with blank Year and Publisher and hit=0, keeping the complete row with hit=1."},
  {"column": "Year", "issue": "Games from 2015 onward are right-censored (2016 hits 4.7%, 2017 has 3 rows), so later-year trends are not reliable; I didn't use them except as a caveat."},
  {"column": "Platform", "issue": "Platforms with fewer than 40 rows (NES, GB, GEN, NG, WS, SCD, 3DO, GG) have unreliable hit rates; I excluded them from all insights."},
  {"column": null, "issue": "The file contains only games that sold over 100k, so hit rates are conditional on that population and are not market-wide rates; rows are per game per platform, so multi-platform games count more than once."}
]}
```