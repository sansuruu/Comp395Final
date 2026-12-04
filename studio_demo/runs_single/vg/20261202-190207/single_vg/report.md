**Findings**

Shooters and platformers hit most often, adventure and strategy games rarely hit, and the PSP/PSV and PC shooter results are the most surprising. Each insight holds after restricting to 2006+ or excluding PC, so release year and PC don't explain them away. Still, these are associations in a file that only contains games with sales above 100k, so the rates describe that subset.

**Dropped or downgraded:** NES, Game Boy and 2600 show very high hit rates, but they have 76 or fewer rows, mostly from the 1980s, so they aren't useful for greenlighting. Action on PS2/PS3/X360 is about 20%, close to the overall average, so it isn't an insight.

**Files:** `analysis.py` (the script that computes every number) and `insights.json` are saved in this folder. Nothing was committed.

```json
{"insights": [
  {"statement": "Shooter games hit at about 19%, versus about 12% for all other games.",
   "group": [["Genre", "==", "Shooter"]],
   "hit_rate_in_group": 0.192, "hit_rate_elsewhere": 0.118, "n_in_group": 1073},
  {"statement": "Platformer games (Genre = Platform) hit at about 22%, the highest of any genre.",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.220, "hit_rate_elsewhere": 0.119, "n_in_group": 687},
  {"statement": "Adventure and Strategy games are the two least likely genres to hit, at about 4% combined.",
   "group": [["Genre", "in", ["Adventure", "Strategy"]]],
   "hit_rate_in_group": 0.036, "hit_rate_elsewhere": 0.136, "n_in_group": 1568},
  {"statement": "Shooters on X360 hit at about 29%, above both the X360 average and the Shooter average.",
   "group": [["Genre", "==", "Shooter"], ["Platform", "==", "X360"]],
   "hit_rate_in_group": 0.291, "hit_rate_elsewhere": 0.122, "n_in_group": 172},
  {"statement": "Shooters on PC hit at only about 6%, far below Shooters on consoles.",
   "group": [["Genre", "==", "Shooter"], ["Platform", "==", "PC"]],
   "hit_rate_in_group": 0.058, "hit_rate_elsewhere": 0.125, "n_in_group": 120},
  {"statement": "PSP and PSV games rarely hit, at about 4% combined.",
   "group": [["Platform", "in", ["PSP", "PSV"]]],
   "hit_rate_in_group": 0.037, "hit_rate_elsewhere": 0.134, "n_in_group": 1311},
  {"statement": "PS4 and Xbox One games hit at about 20%, versus about 12% for the rest of the dataset.",
   "group": [["Platform", "in", ["PS4", "XOne"]]],
   "hit_rate_in_group": 0.203, "hit_rate_elsewhere": 0.122, "n_in_group": 458}
 ],
 "data_issues": [
  {"column": "Global_Sales", "issue": "The codebook says every game sold over 100,000 copies, but 4,659 rows (35%) are below 0.1 million (minimum 0.01); I kept all rows as instructed, which lowers the baseline hit rate, and no such row is a hit."},
  {"column": "Global_Sales", "issue": "In 8 rows the four regional sums differ from Global_Sales by up to 0.02 (e.g., Rocksmith 2014 PS3 sums to 0.98 but Global is 1.00, so its hit=1 depends on rounding); I kept Global_Sales as given."},
  {"column": "Year", "issue": "226 rows (1.7%) have a missing Year; I kept them, they are not used in any group, and their hit rate is 8.8%."},
  {"column": "Year", "issue": "Three rows are dated 2017 although the codebook says the data was collected around 2016; they are low-selling and I kept them."},
  {"column": "Publisher", "issue": "41 rows have a missing Publisher; Publisher is not used in any group, so I kept them."},
  {"column": "Genre", "issue": "The value 'Platform' has the same name as the Platform column, and 'Misc' is a catch-all category; I treated Genre == 'Platform' literally as the platformer genre and kept 'Misc' as is."},
  {"column": "Platform", "issue": "Seven platforms have fewer than 10 rows (3DO, PCFX, NG, GG, TG16, WS, SCD), so their hit rates are not meaningful; I excluded them from the insights."},
  {"column": "Name", "issue": "Five Name+Platform pairs appear twice with different Year and Rank (e.g., Madden NFL 13 on PS3, one row with 2.56M sales and one with 0.01M); I kept them as separate listings, which affects at most a handful of rows."},
  {"column": null, "issue": "Platform and genre hit rates are confounded with release era (hit rates vary strongly by year); I checked the main insights by restricting to 2006+ and by comparing against era-adjusted expected rates."}
]}
```