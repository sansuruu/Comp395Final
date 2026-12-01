You are a data scientist at a record label. The current directory has `songs.csv`
(1,500 songs released in 2025) and `codebook.md`. The file holds only some of the
dataset's columns: a colleague is analysing the others. Use only these files. Work
only in the current directory, and save any files you create here.

The A&R team asks: **what makes a song a hit?** Your part is the artist and the release: major label (`major_label`), guest artist (`featured_artist`), explicit lyrics (`explicit`), the artist's followers (`artist_followers`), release timing (`release_month`, `release_day`), and any other columns in your file. Your file also has `genre`, which you can use to narrow a group. Explore how
these relate to hits and report the 5 to 8 most interesting insights they could act
on when deciding which songs to sign and promote.

For each insight, write one sentence and define the group of songs it is about
exactly, so someone else can check it. Also note any problems you find in the data.

Keep the write-up brief. End your answer with exactly one JSON block in this format:

```json
{"insights": [
  {"statement": "One sentence.",
   "group": [["column_a", "==", "some_value"], ["column_b", ">", 0.5]],
   "hit_rate_in_group": 0.0, "hit_rate_elsewhere": 0.0, "n_in_group": 0}
 ],
 "data_issues": [
  {"column": "column_a", "issue": "One sentence: the problem and how you handled it."}
]}
```

`group` lists conditions that must all hold. Each is `[column, operator, value]`, with
the operator one of `==`, `!=`, `<`, `<=`, `>`, `>=`, or `in` (value is a list).
In `data_issues`, `column` is `null` for a problem that isn't about one column; use an
empty list if you found none.
