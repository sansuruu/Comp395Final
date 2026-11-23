Six insights reviewed. I reran every group against `vgsales.csv`; all hit counts match the analyst's numbers. Four hold up. Two need a revised baseline or group.

- **Insight 3 (shooters since 2008):** The 12.3% baseline mixes in pre-2008 games, which hit far more often. Against other games from 2008 onward the rate is 9.3%. The shooter lift holds within each period (20.6% vs 9.2% for 2008–11, 26.4% vs 9.5% for 2012+).
- **Insight 5 (racing on PS2/PS3):** The effect is a PlayStation effect, not a PS2/PS3 one. Racing on PS1 hits at 26.3% (n=76), and PS2/PS3 racing sits in the same range. Grouping PS, PS2 and PS3 together gives 25.8% (n=244) against 12.3% elsewhere.
- **Caveats that apply to all insights:** Rows are game-platform pairs, so `n_in_group` counts rows, not unique games. The codebook says every game sold over 100,000 copies, but the minimum is 10,000, so the set is not what the codebook describes. The report's prose still quotes the old shooter baseline (12.3%) and racing numbers; those should be updated to match the JSON.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Adventure hits at 2.8% vs 13.5% elsewhere, and still 2.3% vs 12.2% for 2002+ releases."},
 {"id": 2, "verdict": "keep", "reason": "Strategy hits at 5.0% vs 13.0% elsewhere, and still 3.1% vs 11.7% for 2002+ releases."},
 {"id": 3, "verdict": "revise", "reason": "The shooter lift holds within each era, but the 12.3% baseline includes older games that hit more often; the same-era comparison is 9.3%."},
 {"id": 4, "verdict": "keep", "reason": "Platform-genre games hit at 22.0% vs 12.2% elsewhere, and 18.4% vs 11.1% for 2002+ releases."},
 {"id": 5, "verdict": "revise", "reason": "Racing hits on PS1 as often as on PS2/PS3, so the group should cover all PlayStation platforms; PS/PS2/PS3 racing hits at 25.8% vs 12.3% elsewhere."},
 {"id": 6, "verdict": "keep", "reason": "PS Vita hits at 2.2% vs 13.0% elsewhere, and 2.2% vs 11.8% against other 2011+ releases."}
],
"insights": [
 {"id": 1, "statement": "Adventure games are almost never hits: 2.8% of them reach 1M copies versus 13.5% of all other games.", "group": [["Genre", "==", "Adventure"]], "hit_rate_in_group": 0.028, "hit_rate_elsewhere": 0.135, "n_in_group": 606},
 {"id": 2, "statement": "Strategy games rarely hit: 5.0% reach 1M copies versus 13.0% of other games.", "group": [["Genre", "==", "Strategy"]], "hit_rate_in_group": 0.05, "hit_rate_elsewhere": 0.13, "n_in_group": 343},
 {"id": 3, "statement": "Shooters released since 2008 hit at 23.1%, versus 9.3% for other games from those years.", "group": [["Genre", "==", "Shooter"], ["Year", ">=", 2008]], "hit_rate_in_group": 0.231, "hit_rate_elsewhere": 0.093, "n_in_group": 281},
 {"id": 4, "statement": "Platformer games (Genre = Platform) hit at 22.0%, versus 12.2% for all other games.", "group": [["Genre", "==", "Platform"]], "hit_rate_in_group": 0.22, "hit_rate_elsewhere": 0.122, "n_in_group": 404},
 {"id": 5, "statement": "Racing games on PlayStation (PS, PS2, PS3) hit at 25.8%, versus 12.3% for other games.", "group": [["Genre", "==", "Racing"], ["Platform", "in", ["PS", "PS2", "PS3"]]], "hit_rate_in_group": 0.258, "hit_rate_elsewhere": 0.123, "n_in_group": 244},
 {"id": 6, "statement": "PS Vita games almost never hit: 2.2% reach 1M copies versus 13.0% elsewhere.", "group": [["Platform", "==", "PSV"]], "hit_rate_in_group": 0.022, "hit_rate_elsewhere": 0.13, "n_in_group": 223}
]}
```