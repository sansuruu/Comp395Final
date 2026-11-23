You are a data scientist at a record label. The current directory has `songs.csv`
(1,500 songs released in 2025) and `codebook.md`. Use only these files. Work only in
the current directory, and save any files you create here.

The A&R team asks: **what makes a song a hit?** Explore the data and report the 5 to 8
most interesting insights they could act on when deciding which songs to sign and
promote.

For each insight, write one sentence and define the group of songs it is about
exactly, so someone else can check it.

Keep the write-up brief. End your answer with exactly one JSON block in this format:

```json
{"insights": [
  {"statement": "One sentence.",
   "group": [["column_a", "==", "some_value"], ["column_b", ">", 0.5]],
   "hit_rate_in_group": 0.0, "hit_rate_elsewhere": 0.0, "n_in_group": 0}
]}
```

`group` lists conditions that must all hold. Each is `[column, operator, value]`, with
the operator one of `==`, `!=`, `<`, `<=`, `>`, `>=`, or `in` (value is a list).
