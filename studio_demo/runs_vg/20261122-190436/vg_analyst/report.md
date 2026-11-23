Six insights, from the 8,284 rows (12.7% are hits overall). I used the complement of each group as "elsewhere," and the group sizes count platform rows, not unique games.

1. **Adventure games rarely hit:** 2.8% of them reach 1M copies, versus 13.5% of other games. This holds in every release era since 2002 (2.3% vs 12.2%).
2. **Strategy games rarely hit:** 5.0% reach 1M, versus 13.0% of other games. Also holds from 2002 on (3.1% vs 11.7%).
3. **Shooters since 2008 are a strong bet:** 23.1% hit, versus 12.3% for other games. Shooters climbed from 10% hits in 1996–2001 to 26% in 2012 onward.
4. **Platformers hit well:** 22.0% of Genre = Platform games reach 1M, versus 12.2% of other games. Holds from 2002 on (18.4% vs 11.1%).
5. **Racing on PS2 or PS3 is a strong pairing:** 25.6% hit, versus 12.4% for other games. Holds from 2002 on (25.0% vs 11.1%).
6. **Avoid PS Vita:** 2.2% of PSV rows reach 1M, versus 13.0% elsewhere. PS Vita is weak in every genre, and PSP is also low (4.3%).

Data issues I found:
- The codebook says every game sold over 100,000 copies, but the minimum `Global_Sales` is 0.01 million (10,000 copies).
- Five Name+Platform pairs are duplicated (for example, two "Need for Speed: Most Wanted" PC rows from different years). I kept them.
- Five rows have regional sales that don't sum to `Global_Sales` within 0.01. These are rounding-level differences and don't change any result.
- Because the dataset only contains games that sold at least 100,000 copies, these rates describe the selected set, not all releases.

Files are in the working directory: `insights.py` (computes the groups and rates) and `insights.json` (the same output as the block below).

```json
{"insights": [
  {"statement": "Adventure games are almost never hits: 2.8% of them reach 1M copies versus 13.5% of all other games.", "group": [["Genre", "==", "Adventure"]], "hit_rate_in_group": 0.028, "hit_rate_elsewhere": 0.135, "n_in_group": 606},
  {"statement": "Strategy games rarely hit: 5.0% reach 1M copies versus 13.0% of other games.", "group": [["Genre", "==", "Strategy"]], "hit_rate_in_group": 0.05, "hit_rate_elsewhere": 0.13, "n_in_group": 343},
  {"statement": "Shooters released since 2008 hit at 23.1%, versus 12.3% for all other games.", "group": [["Genre", "==", "Shooter"], ["Year", ">=", 2008]], "hit_rate_in_group": 0.231, "hit_rate_elsewhere": 0.123, "n_in_group": 281},
  {"statement": "Platformer games (Genre = Platform) hit at 22.0%, versus 12.2% for all other games.", "group": [["Genre", "==", "Platform"]], "hit_rate_in_group": 0.22, "hit_rate_elsewhere": 0.122, "n_in_group": 404},
  {"statement": "Racing games on PS2 or PS3 hit at 25.6%, about double the 12.4% for other games.", "group": [["Genre", "==", "Racing"], ["Platform", "in", ["PS2", "PS3"]]], "hit_rate_in_group": 0.256, "hit_rate_elsewhere": 0.124, "n_in_group": 168},
  {"statement": "PS Vita games almost never hit: 2.2% reach 1M copies versus 13.0% elsewhere.", "group": [["Platform", "==", "PSV"]], "hit_rate_in_group": 0.022, "hit_rate_elsewhere": 0.13, "n_in_group": 223}
]}
```