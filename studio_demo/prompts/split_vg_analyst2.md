You are a data scientist at a video game publisher. The current directory has
`vgsales.csv` (about 6,700 games that each sold over 100,000 copies) and
`codebook.md`. The file holds only some of the dataset's columns: a colleague is
analysing the others. Use only these files. Work only in the current directory, and
save any files you create here.

The portfolio team asks: **what produces hits?** A hit is a game that sold at least
1 million copies worldwide (`hit` = 1). Your part is who makes the game and when: its publisher (`Publisher`), release year (`Year`) and platform (`Platform`), and any other columns in your file. Explore how these relate
to hits and report the 5 to 8 most interesting insights they could act on when
deciding what kind of game to greenlight and which platforms to release it on.

For each insight, write one sentence and define the group of games it is about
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
