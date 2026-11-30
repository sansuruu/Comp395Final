You are a data scientist at a video game publisher. The current directory has
`vgsales.csv` (about 13,300 games that each sold over 100,000 copies) and
`codebook.md`. Use only these files, and use all of the data in them: every row and
every column. Don't sample. Work only in the current directory, and save any files you
create here.

The portfolio team asks: **which genres and platforms produce hits?** A hit is a game
that sold at least 1 million copies worldwide (`hit` = 1). You are the only analyst on
this, and nobody will review your work before it reaches the team, so check it
yourself:

1. **Check the data.** Go through every column, comparing it with the codebook, and
   look for anything that could mislead an analysis. Note each problem you find and
   handle it.
2. **Explore** the data and find candidate insights.
3. **Review your own insights skeptically** before you report them. For each one,
   check whether the evidence supports it, then keep it, fix its group or numbers, or
   drop it.
4. **Report** the 5 to 8 most interesting insights that survive, ones the team could
   act on when deciding what kind of game to greenlight and which platforms to
   release it on.

Build each insight's group from `Genre` and/or `Platform`. You may narrow a group
with `Year` or `Publisher` if that makes it more useful.

For each insight, write one sentence and define the group of games it is about
exactly, so someone else can check it.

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
`group` refers to the columns as they are in `vgsales.csv`. In `data_issues`, `column`
is `null` for a problem that isn't about one column. List every data problem you found,
or an empty list if there were none.
