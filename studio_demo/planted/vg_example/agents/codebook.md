# Codebook: vgsales.csv

13,327 video games that each sold over 100,000 copies, from VGChartz (collected around
2016). One row per game per platform: a game released on three platforms has three
rows. Sales are in millions of copies.

| Column | Description |
|---|---|
| `Rank` | Rank by worldwide sales in the full dataset (1 = best seller) |
| `Name` | Game title |
| `Platform` | Console or system the game was released on (e.g. PS2, DS, Wii, X360, PC) |
| `Year` | Year of release (missing for some games) |
| `Genre` | Primary genre (note: `Platform` is also one of the genres, meaning platformer games) |
| `Publisher` | Publisher (missing for some games) |
| `NA_Sales` | Sales in North America, millions |
| `EU_Sales` | Sales in Europe, millions |
| `JP_Sales` | Sales in Japan, millions |
| `Other_Sales` | Sales in the rest of the world, millions |
| `Global_Sales` | Worldwide sales, millions (the sum of the four regions) |
| `user_reviews` | Number of user reviews on the game's store page |
| `hit` | 1 if `Global_Sales` is at least 1 (1 million copies), else 0 |
