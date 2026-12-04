# Codebook: vgsales.csv

This file holds only some of the dataset's columns: the ones listed below.

6,642 video games that each sold over 100,000 copies, from VGChartz (collected around
2016). One row per game per platform: a game released on three platforms has three
rows. Sales are in millions of copies.

| Column | Description |
|---|---|
| `Name` | Game title |
| `Platform` | Console or system the game was released on (e.g. PS2, DS, Wii, X360, PC) |
| `Year` | Year of release (missing for some games) |
| `Genre` | Primary genre (note: `Platform` is also one of the genres, meaning platformer games) |
| `Publisher` | Publisher (missing for some games) |
| `hit` | 1 if `Global_Sales` is at least 1 (1 million copies), else 0 |
