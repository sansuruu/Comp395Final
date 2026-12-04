I found six patterns in the 6,685 rows, and the publisher effects hold within platform, so they aren't just platform mix. The base hit rate is 12.5% (838 of 6,685). The analysis scripts are saved in this folder as `analysis.py`, `analysis2.py` and `final_check.py`.

- **Nintendo** is the strongest signal: 44% of its 267 titles are hits, against 11% for everyone else. The gap holds on the same platform too (DS 32% vs 5%, GameCube 42% vs 3%).
- **Electronic Arts on PS2, PS3 or X360** reaches 44% (206 rows) against 12% elsewhere. On PS3 alone it is 43% vs 16%.
- **Five named publishers almost never hit**: Tecmo Koei, D3Publisher, Nippon Ichi, Idea Factory and 5pb. Together they reach 0.6% across 353 rows. "Unknown" also has a 1% hit rate, but I left it out of this group because it is a placeholder.
- **Sony handhelds (PSP and PSV)** hit 4% of the time across 689 rows, against 13% for other platforms.
- **1983–1991 releases** hit 51% of the time, but this is only 69 rows, and the surviving old titles may be the best sellers, so treat it as a weak signal.

I left out the 2016 and 2017 release years. Those rows are low (7%) because they had little time to sell, not because the games were worse. See the data issues below.

```json
{"insights": [
  {"statement": "Nintendo-published games are hits about four times as often as games from other publishers, and the gap holds within individual platforms such as DS and GameCube.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.438, "hit_rate_elsewhere": 0.112, "n_in_group": 267},
  {"statement": "Electronic Arts games released on PS2, PS3 or X360 are hits at roughly three times the rate of other games on those platforms (EA on PS3 alone: 43% vs 16%).",
   "group": [["Publisher", "==", "Electronic Arts"], ["Platform", "in", ["PS2", "PS3", "X360"]]],
   "hit_rate_in_group": 0.442, "hit_rate_elsewhere": 0.115, "n_in_group": 206},
  {"statement": "Games from Tecmo Koei, D3Publisher, Nippon Ichi Software, Idea Factory or 5pb almost never reach a million copies (0.6% hit rate), so these publishers are a poor bet for new greenlights.",
   "group": [["Publisher", "in", ["Tecmo Koei", "D3Publisher", "Nippon Ichi Software", "Idea Factory", "5pb"]]],
   "hit_rate_in_group": 0.006, "hit_rate_elsewhere": 0.132, "n_in_group": 353},
  {"statement": "Games released on Sony's handhelds (PSP or PSV) hit only about 4% of the time, against 13% for games on other platforms, so handhelds are a weak release target.",
   "group": [["Platform", "in", ["PSP", "PSV"]]],
   "hit_rate_in_group": 0.038, "hit_rate_elsewhere": 0.135, "n_in_group": 689},
  {"statement": "Games released from 1983 to 1991 hit about 51% of the time, far above later years, though this is a small group that may be inflated by surviving classic titles.",
   "group": [["Year", ">=", 1983], ["Year", "<=", 1991]],
   "hit_rate_in_group": 0.507, "hit_rate_elsewhere": 0.121, "n_in_group": 69},
  {"statement": "Games released on PS3, X360, PS4 or XOne hit about 20% of the time, against 11% for games on other platforms, so current-generation consoles are the strongest platform choice.",
   "group": [["Platform", "in", ["PS3", "X360", "PS4", "XOne"]]],
   "hit_rate_in_group": 0.199, "hit_rate_elsewhere": 0.108, "n_in_group": 1299}
 ],
 "data_issues": [
  {"column": "Year", "issue": "109 rows have no year; I kept them for all non-year analyses and excluded them from year-based groups rather than guessing a year."},
  {"column": "Year", "issue": "Releases from 2013 onward have had little time to accumulate sales, and 2016 release rates are very low (about 5%), so recent years are not comparable with older ones; I did not use them as insights. Three rows are dated 2017, after the stated 2016 collection date, and I kept them unchanged."},
  {"column": "Publisher", "issue": "22 rows have a blank publisher and 91 are labelled 'Unknown' (a 1% hit rate); I excluded both from publisher groups but kept them in the 'elsewhere' comparison rates."},
  {"column": "Name", "issue": "Sonic the Hedgehog on PS3 appears twice, one with the year and publisher filled in (hit = 1) and one with both blank (hit = 0); I kept both rows since I could not verify which is correct, and the effect on the rates is at most one row."},
  {"column": "hit", "issue": "Global_Sales is not in this file, so the hit label cannot be re-derived or checked; I took it from the codebook as given."},
  {"column": null, "issue": "The file holds only games that sold over 100,000 copies, so the 12.5% base rate is among those games, not all releases, and rates describe that subset only. Rows are game-platform pairs, so a multi-platform game is counted once per platform and its rows are not independent."}
 ]}
```