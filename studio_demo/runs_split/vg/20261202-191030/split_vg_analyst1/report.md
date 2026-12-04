Six insights, using a hit rate of 12.5% across the 6,685 rows. Each compares a group against every other row. Scripts are in `analysis_scripts/`.

1. **Shooters hit more often than the rest of the catalogue.** Shooter-genre games hit 18.9% of the time (103 of 545), against 12.0% for everything else.
2. **Platformers (Genre = "Platform") hit more often.** They hit 20.5% of the time (72 of 352), against 12.1% elsewhere.
3. **Strategy and Adventure games rarely hit.** Those two genres hit 3.3% of the time (26 of 778), against 13.7% elsewhere, the weakest genre pairing in the data.
4. **Shooters on the Xbox 360 are the strongest genre-platform combination.** They hit 30.6% of the time (26 of 85; 95% CI about 22–41%), against 12.3% for other rows. The sample is small, so treat the exact figure loosely.
5. **Handheld DS, PSP and PSV releases rarely hit.** They hit 5.2% of the time (79 of 1,506), against 14.7% for other platforms. DS alone is 817 rows, so this is not a small-sample effect.
6. **The Xbox 360 is a consistently strong release platform.** Its games hit 20.4% of the time (103 of 504), against 11.9% for other platforms.

**Data issues**

- **`Name` / `Platform`:** "Sonic the Hedgehog" on PS3 appears twice, once with `hit` = 1 and once with `hit` = 0. Without `Global_Sales` I can't tell which is right, so I kept both rows. It affects at most one row in any group.
- **`hit`:** The codebook defines it as `Global_Sales` ≥ 1, but `Global_Sales` isn't in the file, so I couldn't check the flag. I used it as given.
- **`Platform` (rare values):** Platforms with three or fewer rows (3DO, NG, GG, WS, SCD) have no hits and too few rows to say anything. They are kept in the data and excluded from the insights. NES and GB look strong (about 70% and 62%) but have only 37 rows each, so I didn't use them.
- **`Genre`:** The value "Platform" is a genre, not the `Platform` column. The codebook already notes this, so I wrote every condition as `Genre == "Platform"` to keep the two apart.
- **Null (whole dataset):** Every game sold at least 100,000 copies, so each rate is the share of 100k+ sellers that reached 1 million, not the share of all releases. Rows are game-platform pairs, so one game can appear several times.

```json
{"insights": [
  {"statement": "Shooter-genre games hit 19% of the time, against 12% for all other games.",
   "group": [["Genre", "==", "Shooter"]],
   "hit_rate_in_group": 0.189, "hit_rate_elsewhere": 0.120, "n_in_group": 545},
  {"statement": "Platformer-genre games (Genre equal to 'Platform') hit 20% of the time, against 12% for all other games.",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.121, "n_in_group": 352},
  {"statement": "Strategy and Adventure games hit only 3% of the time, against 14% for all other games, making them the weakest genres to greenlight.",
   "group": [["Genre", "in", ["Strategy", "Adventure"]]],
   "hit_rate_in_group": 0.033, "hit_rate_elsewhere": 0.137, "n_in_group": 778},
  {"statement": "Shooter-genre games released on the Xbox 360 hit 31% of the time, against 12% for all other games; the sample is small (95% CI about 22–41%).",
   "group": [["Genre", "==", "Shooter"], ["Platform", "==", "X360"]],
   "hit_rate_in_group": 0.306, "hit_rate_elsewhere": 0.123, "n_in_group": 85},
  {"statement": "Games released on the DS, PSP or PSV hit only 5% of the time, against 15% for games on other platforms, so these handhelds are poor release targets for hits.",
   "group": [["Platform", "in", ["DS", "PSP", "PSV"]]],
   "hit_rate_in_group": 0.052, "hit_rate_elsewhere": 0.147, "n_in_group": 1506},
  {"statement": "Games released on the Xbox 360 hit 20% of the time, against 12% for games on other platforms.",
   "group": [["Platform", "==", "X360"]],
   "hit_rate_in_group": 0.204, "hit_rate_elsewhere": 0.119, "n_in_group": 504}
 ],
 "data_issues": [
  {"column": "Name", "issue": "'Sonic the Hedgehog' on PS3 (Platform) appears twice with conflicting hit values (1 and 0); I kept both rows because Global_Sales is absent to resolve it, and it affects at most one row."},
  {"column": "hit", "issue": "The codebook defines hit from Global_Sales, which is not in the file, so the flag could not be verified and was used as given."},
  {"column": "Platform", "issue": "Platforms with three or fewer rows (3DO, NG, GG, WS, SCD) have no hits and too few rows to analyse; they are kept but excluded from the insights, and small platforms such as NES and GB were not used for the same reason."},
  {"column": "Genre", "issue": "The genre value 'Platform' shares its name with the Platform column, so every condition on it is written as Genre == 'Platform' to avoid confusion."},
  {"column": null, "issue": "Every row sold at least 100,000 copies, so rates are the share of 100k+ sellers that reached 1 million, not the share of all releases; rows are game-platform pairs, so one game can count several times."}
]}
```