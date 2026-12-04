Five insights came out of the data. The hit rate across all 6,685 rows is 12.5%. I kept the duplicate Sonic row in the counts. The exploration scripts (`explore.py`, `candidates.py`) are saved in this directory.

1. **Shooters on X360, PS3 and PS2 hit at about 2.5 times the base rate.** 29.9% of these games are hits, against 12.0% elsewhere.
2. **Adventure and Strategy games rarely hit.** Only 3.3% are hits, against 13.7% elsewhere, across 778 games.
3. **Handheld releases (PSP, PSV, DS, 3DS) hit far less often than console releases.** Their hit rate is 5.9%, against 14.8% elsewhere.
4. **Releases on the current HD-era consoles (X360, PS3, PS4, XOne) hit about 1.8 times as often as other platforms.** The hit rate is 19.9%, against 10.8% elsewhere. PS4 alone is at 23.9%, but on only 155 rows.
5. **Platformer games (`Genre` = "Platform") hit at 20.5%, against 12.1% for other genres.**

The `group` conditions use the `Genre` and `Platform` columns. The "Platform" genre is matched only against `Genre`.

```json
{"insights": [
  {"statement": "Shooter games released on X360, PS3 or PS2 are hits 29.9% of the time, versus 12.0% for all other rows.",
   "group": [["Genre", "==", "Shooter"], ["Platform", "in", ["X360", "PS3", "PS2"]]],
   "hit_rate_in_group": 0.299, "hit_rate_elsewhere": 0.120, "n_in_group": 211},
  {"statement": "Adventure and Strategy games are hits only 3.3% of the time, versus 13.7% for all other genres.",
   "group": [["Genre", "in", ["Adventure", "Strategy"]]],
   "hit_rate_in_group": 0.033, "hit_rate_elsewhere": 0.137, "n_in_group": 778},
  {"statement": "Releases on handheld platforms (PSP, PSV, DS, 3DS) are hits 5.9% of the time, versus 14.8% for all other platforms.",
   "group": [["Platform", "in", ["PSP", "PSV", "DS", "3DS"]]],
   "hit_rate_in_group": 0.059, "hit_rate_elsewhere": 0.148, "n_in_group": 1714},
  {"statement": "Releases on X360, PS3, PS4 or XOne are hits 19.9% of the time, versus 10.8% for all other platforms.",
   "group": [["Platform", "in", ["X360", "PS3", "PS4", "XOne"]]],
   "hit_rate_in_group": 0.199, "hit_rate_elsewhere": 0.108, "n_in_group": 1299},
  {"statement": "Platformer games (Genre = Platform) are hits 20.5% of the time, versus 12.1% for all other genres.",
   "group": [["Genre", "==", "Platform"]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.121, "n_in_group": 352}
 ],
 "data_issues": [
  {"column": "Name", "issue": "Sonic the Hedgehog on PS3 (Platform genre) appears twice with conflicting hit labels (1 and 0); I kept both rows, so it counts once as a hit and once as a non-hit, and it has negligible effect on the results."},
  {"column": "Genre", "issue": "The genre 'Platform' shares its name with the Platform column, so I matched it only inside Genre conditions and never confused it with the platform field."},
  {"column": "hit", "issue": "Global_Sales is not in the file, so I could not check the hit flag against sales; I used the supplied flag as given."},
  {"column": "Platform", "issue": "Many platform-genre cells are small (193 of 270 combinations have fewer than 30 rows), and old consoles such as NES (n=37, 70% hits) and GB (n=37, 62%) show extreme rates on tiny samples, so I left them out of the insights."},
  {"column": "Platform", "issue": "Platforms differ in how long they have been on sale (the data was collected around 2016), so recent consoles such as PS4 and XOne have had less time to accumulate sales than older ones, which may understate their hit rates."},
  {"column": null, "issue": "The file contains only games that sold over 100,000 copies, so the 12.5% base rate describes that subset, not all releases, and the 'hit' flag is only meaningful within it."},
  {"column": null, "issue": "Each row is a game on one platform, so multi-platform titles appear several times (for example, FIFA 14 has 9 rows) and rows are not independent; the hit rates count rows, not unique games."}
]}
```