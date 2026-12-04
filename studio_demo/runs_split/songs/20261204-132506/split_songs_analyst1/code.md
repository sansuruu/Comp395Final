### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_wusb_6me" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_wusb_6me" && python -I -c "import pandas, sys; print(pandas.__version__, sys.version)" ; mkdir -p "$TEMP/songs_scripts" && echo ok
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_wusb_6me" && cat > "$TEMP/songs_scripts/explore.py" <<'EOF'
import pandas as pd, sys
df = pd.read_csv(sys.argv[1], dtype={'key': str})
print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print("dup track_id:", df.track_id.duplicated().sum(), "dup rows:", df.duplicated().sum())
print(df.describe(include='all').T.to_string())
print(df.genre.value_counts(dropna=False).to_string())
print(df.key.value_counts(dropna=False).to_string())
print(df['mode'].value_counts(dropna=False).to_string())
print(df.hit.value_counts(dropna=False).to_string())
for c in ['danceability','energy','tempo_bpm','duration_sec']:
    s = pd.to_numeric(df[c], errors='coerce')
    print(c, 'nonnumeric:', (s.isna() & df[c].notna()).sum(), 'min', s.min(), 'max', s.max())
    print(' ', s.quantile([.001,.01,.99,.999]).round(3).tolist())
EOF
python -I "$TEMP/songs_scripts/explore.py" songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_wusb_6me" && cat > "$TEMP/songs_scripts/analyze.py" <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('songs.csv', dtype={'key': str})
print("danceability==-1:", (df.danceability==-1).sum(), "hit rate", df[df.danceability==-1].hit.mean(), df[df.danceability==-1].genre.value_counts().to_dict())
print("danceability<0 or >1:", ((df.danceability<0)|(df.danceability>1)).sum())
print("energy out 0-1:", ((df.energy<0)|(df.energy>1)).sum())
print("tempo<60:", (df.tempo_bpm<60).sum(), "tempo>180:", (df.tempo_bpm>180).sum())
print(df[df.tempo_bpm<60][['genre','tempo_bpm','hit']].to_string())
print("duration<100:", (df.duration_sec<100).sum(), "duration>300:", (df.duration_sec>300).sum())
print("overall hit rate", df.hit.mean())
d = df[df.danceability>=0]
print("clean n", len(d), "hit", d.hit.mean())
print(df.groupby('genre').hit.agg(['mean','size']).round(3).to_string())
print(df.groupby('mode').hit.agg(['mean','size']).round(3).to_string())
print(df.groupby('key').hit.agg(['mean','size']).round(3).sort_values('mean').to_string())
for c in ['danceability','energy','tempo_bpm','duration_sec']:
    x = df[df[c]>-0.5] if c=='danceability' else df
    q = pd.qcut(x[c], 5, duplicates='drop')
    print(x.groupby(q, observed=True).hit.agg(['mean','size']).round(3).to_string())
    print(c, 'corr with hit', round(x[c].corr(x.hit),3))
EOF
python -I "$TEMP/songs_scripts/analyze.py"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_wusb_6me" && cat > "$TEMP/songs_scripts/cands.py" <<'EOF'
import pandas as pd, numpy as np
from scipy import stats
df = pd.read_csv('songs.csv', dtype={'key': str})
df['dance_ok'] = df.danceability >= 0
def show(name, mask, base=None):
    m = mask.astype(bool)
    b = ~m if base is None else base
    a, n = df.loc[m,'hit'], m.sum()
    rest = df.loc[~m & (base if base is not None else True),'hit']
    tbl = [[a.sum(), n-a.sum()], [rest.sum(), len(rest)-rest.sum()]]
    p = stats.fisher_exact(tbl)[1]
    print(f"{name}: n={n} hit_in={a.mean():.3f} hit_else={rest.mean():.3f} p={p:.4f}")
for t in [160,176,180,190,200,210,212,220,230,240]:
    show(f"dur<={t}", df.duration_sec<=t)
show("dur>240", df.duration_sec>240)
show("dur 150-200", df.duration_sec.between(150,200))
show("dance>=0.77", df.danceability>=0.77, base=df.dance_ok)
show("dance>=0.75", df.danceability>=0.75, base=df.dance_ok)
show("dance<0.49", df.danceability<0.49, base=df.dance_ok)
show("dance>=0.77 & dur<=200", (df.danceability>=0.77)&(df.duration_sec<=200), base=df.dance_ok)
show("dur<=200 & genre hip-hop", (df.duration_sec<=200)&(df.genre=='hip-hop'))
show("dur<=200 & genre pop", (df.duration_sec<=200)&(df.genre=='pop'))
show("dur<=200 in pop", (df.duration_sec<=200)&(df.genre=='pop'))
show("genre indie", df.genre=='indie')
show("genre jazz", df.genre=='jazz')
show("genre indie|jazz", df.genre.isin(['indie','jazz']))
show("dur<=200 in dance-ok", (df.duration_sec<=200)&df.dance_ok, base=df.dance_ok)
show("dur>200 in dance-ok", (df.duration_sec>200)&df.dance_ok, base=df.dance_ok)
show("key A", df.key=='A'); show("key A#", df.key=='A#')
show("tempo>=138.5", df.tempo_bpm>=138.5)
show("tempo<=96.6", df.tempo_bpm<=96.6)
print(stats.spearmanr(df.duration_sec, df.hit))
print(stats.pearsonr(df[df.dance_ok].danceability, df[df.dance_ok].hit))
print(df.groupby(pd.cut(df.duration_sec,[0,180,210,240,400])).hit.agg(['mean','size']).round(3))
print(df[df.dance_ok].groupby(['genre']).apply(lambda g: pd.Series({'n':len(g),'corr_dur':g.duration_sec.corr(g.hit),'hit_short':g[g.duration_sec<=200].hit.mean(),'hit_long':g[g.duration_sec>200].hit.mean()})).round(3).to_string())
EOF
python -I "$TEMP/songs_scripts/cands.py"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_wusb_6me" && cat > "$TEMP/songs_scripts/verify.py" <<'EOF'
import pandas as pd
df = pd.read_csv('songs.csv', dtype={'key': str})
v = df[df.danceability>=0]
def rate(d, mask):
    g = d[mask]; r = d[~mask]
    return len(g), round(g.hit.mean(),4), len(r), round(r.hit.mean(),4)
print("dur<=210 all:", rate(df, df.duration_sec<=210))
print("dur<=200 hiphop:", rate(df, (df.duration_sec<=200)&(df.genre=='hip-hop')))
print("dur<=200 pop:", rate(df, (df.duration_sec<=200)&(df.genre=='pop')))
print("dur<=200 & genre in pop,hip-hop:", rate(df, (df.duration_sec<=200)&df.genre.isin(['pop','hip-hop'])))
print("hiphop+pop overall:", rate(df, df.genre.isin(['pop','hip-hop'])))
print("dance>=0.77 valid:", rate(v, v.danceability>=0.77))
print("dance>=0.77 & dur<=200 valid:", rate(v, (v.danceability>=0.77)&(v.duration_sec<=200)))
print("indie|jazz:", rate(df, df.genre.isin(['indie','jazz'])))
print("indie:", rate(df, df.genre=='indie'), "jazz:", rate(df, df.genre=='jazz'))
print("dance -1 vs rest hit:", df[df.danceability<0].hit.mean(), df[df.danceability>=0].hit.mean())
print(pd.crosstab(df.genre, df.duration_sec<=200, values=df.hit, aggfunc='mean').round(3))
EOF
python -I "$TEMP/songs_scripts/verify.py"
```

### Wrote `hit_analysis.py`

```
"""Reproduce the song-attribute hit-rate insights from songs.csv.

Run from this folder:  python -I hit_analysis.py
"""
import pandas as pd
from scipy import stats

df = pd.read_csv("songs.csv", dtype={"key": str})
# danceability == -1 is a sentinel for missing; treat as NaN-like and exclude
# from danceability groups (base for those groups is the valid rows only).
valid = df[df.danceability >= 0]


def report(name, data, mask):
    """Hit rate inside mask vs. the rest of `data` (both within `data`)."""
    inside = data.loc[mask, "hit"]
    outside = data.loc[~mask, "hit"]
    table = [[inside.sum(), len(inside) - inside.sum()],
             [outside.sum(), len(outside) - outside.sum()]]
    p = stats.fisher_exact(table)[1]
    print(f"{name}: n={len(inside)} in={inside.mean():.3f} "
          f"elsewhere={outside.mean():.3f} p={p:.2g}")


report("I1 duration<=210", df, df.duration_sec <= 210)
report("I2 duration<=200 & genre in pop/hip-hop", df,
       (df.duration_sec <= 200) & df.genre.isin(["pop", "hip-hop"]))
report("I3 danceability>=0.77", valid, valid.danceability >= 0.77)
report("I4 danceability>=0.77 & duration<=200", valid,
       (valid.danceability >= 0.77) & (valid.duration_sec <= 200))
report("I5 genre in indie/jazz", df, df.genre.isin(["indie", "jazz"]))
report("I6 key==A", df, df.key == "A")
print("danceability==-1 rows:", (df.danceability < 0).sum(),
      "hit rate:", round(df.loc[df.danceability < 0, "hit"].mean(), 3))
print("tempo<60:", (df.tempo_bpm < 60).sum(), "tempo>180:", (df.tempo_bpm > 180).sum())

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_wusb_6me" && python -I hit_analysis.py && rm -rf "$TEMP/songs_scripts" && ls
```
