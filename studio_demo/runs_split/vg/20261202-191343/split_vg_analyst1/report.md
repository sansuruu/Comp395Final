The strongest signals are genre-by-platform: shooters on PS2, PS3 and X360 hit at about 30%, while strategy and adventure games hit at about 3%. Platform alone matters less. The hit rate across all games is 12.5% (838 of 6,685 rows).

- **Shooters on PS2/PS3/X360** are the clearest greenlight signal. Shooters on other platforms hit at the base rate (12.0%), so the lift is specific to those consoles.
- **Action on PS2/PS3/X360** is a weaker but still solid lift, at 20%.
- **Strategy and Adventure** are the clearest avoid signal. They hit at 1.2% on PS2/PS3/X360 (2 of 166), so the weakness holds across platforms.
- **DS, PSP and PSV** are a poor release target: 5% hit rate, against 15% elsewhere.
- **PC** lags at 8%, against 13% elsewhere.
- **PS4** hits at 24%, about twice the rest. Treat it as directional, since the data is a 2016 snapshot.

Scripts and outputs are saved in this directory: `explore.py`, `analyze.py`, `groups.py`, `final_json.py` and `insight_stats.json`.

```json
{"insights": [
  {"statement": "Shooter games released on PS2, PS3 or X360 hit 30% of the time, versus 12% for all other games.",
   "group": [["Genre", "==", "Shooter"], ["Platform", "in", ["PS2", "PS3", "X360"]]],
   "hit_rate_in_group": 0.299, "hit_rate_elsewhere": 0.12, "n_in_group": 211},
  {"statement": "Action games released on PS2, PS3 or X360 hit 20% of the time, versus 12% for all other games.",
   "group": [["Genre", "==", "Action"], ["Platform", "in", ["PS2", "PS3", "X360"]]],
   "hit_rate_in_group": 0.204, "hit_rate_elsewhere": 0.121, "n_in_group": 383},
  {"statement": "Strategy and Adventure games hit only 3% of the time, versus 14% for all other games.",
   "group": [["Genre", "in", ["Strategy", "Adventure"]]],
   "hit_rate_in_group": 0.033, "hit_rate_elsewhere": 0.137, "n_in_group": 778},
  {"statement": "Games released on DS, PSP or PSV hit 5% of the time, versus 15% for all other platforms.",
   "group": [["Platform", "in", ["DS", "PSP", "PSV"]]],
   "hit_rate_in_group": 0.052, "hit_rate_elsewhere": 0.147, "n_in_group": 1506},
  {"statement": "Games released on PC hit 8% of the time, versus 13% for all other platforms.",
   "group": [["Platform", "==", "PC"]],
   "hit_rate_in_group": 0.078, "hit_rate_elsewhere": 0.128, "n_in_group": 410},
  {"statement": "Games released on PS4 hit 24% of the time, about twice the rate of other platforms (12%).",
   "group": [["Platform", "==", "PS4"]],
   "hit_rate_in_group": 0.239, "hit_rate_elsewhere": 0.123, "n_in_group": 155}
 ],
 "data_issues": [
  {"column": "Name", "issue": "Sonic the Hedgehog on PS3 appears twice with conflicting hit labels (1 and 0); I kept both rows since I can't tell which is right, and it affects one row out of 6,685."},
  {"column": null, "issue": "Each row is a game-platform pair, not a unique game: 6,685 rows cover 4,597 titles, and 1,122 titles appear on more than one platform, so those games count once per platform."},
  {"column": null, "issue": "The file only includes games that sold over 100,000 copies, so hit rates describe games that already cleared that bar, not all releases; the rates can't be read as the odds of a new release becoming a hit."},
  {"column": "hit", "issue": "The hit label is defined from Global_Sales, which is not in this file, so I could not verify the labels and took them as given."},
  {"column": "Platform", "issue": "The data is a 2016 snapshot, so recent platforms such as PS4 and XOne have had little time to accumulate sales, and the platform results describe that period rather than today's market."},
  {"column": "Platform", "issue": "Several platforms have very few rows (for example NG, WS, GG, SCD, 3DO); I excluded any platform-genre cell with fewer than 40 rows from the analysis, and these small platforms are not used in the insights."},
  {"column": "Genre", "issue": "The genre 'Platform' shares its name with the Platform column; I treated it as a genre label, not a platform."}
]}
```