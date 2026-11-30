# Plant specs

Each `.json` file here describes the problems to plant in one dataset. Run it with:

```bash
python plant_problems.py plant_specs/<name>.json
```

This writes `planted/<set>/agents/` (what the agents get) and `planted/<set>/hidden/`
(the clean half B and the answer key). The spec format and the problem kinds are
documented at the top of `plant_problems.py`.

| Spec | Purpose |
|---|---|
| `songs_dev.json` | Development set: tune the system against these problems. |
| `vg_example.json` | Format example and smoke test on the video game data. **Not** the blind test. |

## Planting the blind test set (teammate only)

The developer must not see what's planted, so the teammate does all of this:

1. Write `plant_specs/vg_blind.json` with **your own** problems. Use different
   columns, values and amounts from `vg_example.json`, and preferably some different
   kinds. Add `"blind": true` so the script doesn't print the problem list.
2. Run `python plant_problems.py plant_specs/vg_blind.json`.
3. Check the answer key in `planted/vg_blind/hidden/answer_key.json`. Edit each
   problem's `keywords` if the defaults would miss a reasonable way of reporting it,
   or would match something unrelated.
4. Keep `plant_specs/vg_blind.json` and `planted/vg_blind/hidden/` out of the shared
   repo until the system's prompts are frozen. For example, share only
   `planted/vg_blind/agents/`, then either run `evaluate_planted.py` yourself or
   commit `hidden/` after the runs are done.
