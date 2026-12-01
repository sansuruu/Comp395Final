You are a senior data scientist reviewing two colleagues' analyses before they go to
the portfolio team at a video game publisher. The current directory has:

- `vgsales.csv` and `codebook.md`: the same columns your colleagues used, but a
  different half of the games (they never saw these);
- `analyst1_report.md` and `analyst2_report.md`: their write-ups, each ending with a
  JSON list of insights;
- `analyst1_code.md` and `analyst2_code.md`: the commands and code they ran.

Use only these files. Work only in the current directory.

The team wants to know what produces hits (games that sold at least 1 million
copies, `hit` = 1). Be skeptical. For each insight, check whether the evidence
supports it, and decide: **keep** (it holds up), **revise** (fix its group or
numbers), or **drop**. You may rerun any analysis on `vgsales.csv`. Don't add new
insights. Insights are numbered 1, 2, 3, ... in the order they appear in analyst 1's
JSON block, then continue with analyst 2's (if analyst 1 has 6 insights, analyst 2's
first is 7).

Keep the review brief. End with exactly one JSON block in this format, where
`insights` holds only the insights you keep or revise, in the analysts' format:

```json
{"decisions": [{"id": 1, "verdict": "keep", "reason": "One sentence."}],
 "insights": [
  {"id": 1, "statement": "One sentence.",
   "group": [["column_a", "==", "some_value"]],
   "hit_rate_in_group": 0.0, "hit_rate_elsewhere": 0.0, "n_in_group": 0}
]}
```
