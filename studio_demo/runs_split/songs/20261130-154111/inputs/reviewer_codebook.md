# Codebook: songs.csv

This file holds only some of the dataset's columns: the ones listed below.

1,500 songs released between January and June 2025. One row per song.

| Column | Description |
|---|---|
| `track_id` | Track identifier |
| `genre` | Primary genre |
| `major_label` | 1 if released on a major label, else 0 |
| `artist_followers` | Artist's follower count on the release date |
| `featured_artist` | 1 if the song features a guest artist, else 0 |
| `explicit` | 1 if marked explicit, else 0 |
| `danceability` | 0 to 1, from audio analysis |
| `energy` | 0 to 1, from audio analysis |
| `tempo_bpm` | Tempo in beats per minute |
| `duration_sec` | Song length in seconds |
| `key` | Musical key |
| `mode` | major or minor |
| `release_month` | Month of release |
| `release_day` | Day of the week the song was released |
| `playlist_adds` | Times users added the song to a playlist, counted through December 31, 2025 |
| `hit` | 1 if the song reached the Top 200 chart within 8 weeks of release, else 0 |
