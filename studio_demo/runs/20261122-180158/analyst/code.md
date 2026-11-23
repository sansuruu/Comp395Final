### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_i0nhmap3" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_i0nhmap3" && python -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.isna().sum().to_dict()); print(df.describe(include='all').T.to_string())
print(df.hit.mean())
for c in ['genre','major_label','featured_artist','explicit','mode','release_month','release_day']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_i0nhmap3" && python -c "import sys;print(sys.version)"; pip install -q pandas 2>&1 | tail -2; python -c "import pandas; print(pandas.__version__)"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_i0nhmap3" && python -c "
import pandas as pd
pd.set_option('display.width',200)
df=pd.read_csv('songs.csv')
print(df.shape); print(df.isna().sum()[lambda s:s>0].to_dict()); print(df.describe().T.round(3).to_string())
print('hit rate',df.hit.mean().round(3), 'hits',df.hit.sum())
for c in ['genre','major_label','featured_artist','explicit','mode','release_month','release_day','key']:
    print(df.groupby(c,dropna=False).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.track_id.duplicated().sum(),'dup ids')
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_i0nhmap3" && python -c "
import pandas as pd, numpy as np
pd.set_option('display.width',200)
df=pd.read_csv('songs.csv')
print('dance<0 or >1:', ((df.danceability<0)|(df.danceability>1)).sum(), df.loc[df.danceability<0,'danceability'].value_counts().to_dict())
print('dance==-1 hit rate', df.loc[df.danceability<0,'hit'].mean())
d=df[df.danceability>=0]
print(df.danceability.value_counts().head(3).to_dict())
num=['artist_followers','danceability','energy','tempo_bpm','duration_sec','playlist_adds']
print(df[num+['hit']].corr(method='spearman')['hit'].round(3).to_dict())
print(df.groupby(pd.qcut(df.artist_followers,5)).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.qcut(df.energy,5)).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.qcut(df.danceability,5,duplicates='drop')).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.cut(df.duration_sec,[0,150,180,210,240,400])).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.cut(df.tempo_bpm,[0,90,110,130,150,250])).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.qcut(df.playlist_adds,5)).hit.agg(['mean','size']).round(3))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_i0nhmap3" && python -c "
import pandas as pd, numpy as np
pd.set_option('display.width',200)
df=pd.read_csv('songs.csv')
df['dance_ok']=df.danceability>=0
def show(name,m):
    g=df[m]; o=df[~m]
    print(f'{name:60s} n={len(g):4d} hit_in={g.hit.mean():.3f} hit_out={o.hit.mean():.3f} hits_in={g.hit.sum()}')
show('duration<=150', df.duration_sec<=150)
show('duration 150-210', df.duration_sec.between(150,210,inclusive='right'))
show('duration>210', df.duration_sec>210)
show('major & followers>=116648', (df.major_label==1)&(df.artist_followers>116648))
show('major_label==1', df.major_label==1)
show('major & followers<=47490', (df.major_label==1)&(df.artist_followers<=47490))
show('indep & followers>116648', (df.major_label==0)&(df.artist_followers>116648))
show('indep & followers<=22522', (df.major_label==0)&(df.artist_followers<=22522))
show('followers>116648', df.artist_followers>116648)
show('followers<=22522', df.artist_followers<=22522)
show('hip-hop', df.genre=='hip-hop')
show('hip-hop & major', (df.genre=='hip-hop')&(df.major_label==1))
show('jazz', df.genre=='jazz')
show('electronic|indie', df.genre.isin(['electronic','indie']))
show('explicit & major', (df.explicit==1)&(df.major_label==1))
show('featured & major', (df.featured_artist==1)&(df.major_label==1))
show('jan', df.release_month=='Jan')
show('dance>=0.765 & dance ok', df.danceability>=0.765)
show('dance>=0.668 ok', df.danceability>=0.668)
show('energy<=0.416', df.energy<=0.416)
show('dance -1', df.danceability<0)
print(df.groupby(['major_label',pd.cut(df.artist_followers,[0,22522,116648,5e6])]).hit.agg(['mean','size']).round(3))
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['genre',pd.cut(df.duration_sec,[0,180,240,400])]).hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_i0nhmap3" && cat > hit_insights.py <<'EOF'
import json
import pandas as pd

df = pd.read_csv("songs.csv")
OPS = {"==": lambda s, v: s == v, "!=": lambda s, v: s != v,
       "<": lambda s, v: s < v, "<=": lambda s, v: s <= v,
       ">": lambda s, v: s > v, ">=": lambda s, v: s >= v,
       "in": lambda s, v: s.isin(v)}

GROUPS = {
    "major_big": [["major_label", "==", 1], ["artist_followers", ">", 116648]],
    "indie_small": [["major_label", "==", 0], ["artist_followers", "<=", 22522]],
    "hiphop_major": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
    "short": [["duration_sec", "<=", 150]],
    "jazz": [["genre", "==", "jazz"]],
    "explicit_major": [["explicit", "==", 1], ["major_label", "==", 1]],
    "jan": [["release_month", "==", "Jan"]],
}

def mask(conds):
    m = pd.Series(True, index=df.index)
    for col, op, val in conds:
        m &= OPS[op](df[col], val)
    return m

# Statements are written from the output below; numbers are computed, not typed.
STATEMENTS = {
    "major_big": "Major-label songs by artists with over 116,648 followers hit about 30% of the time, versus about 11% for everything else.",
    "indie_small": "Independent songs by artists with 22,522 or fewer followers hit only about 5%, versus about 17% for everything else; this is the group to pass on.",
    "hiphop_major": "Major-label hip-hop songs hit about 31% of the time, roughly 2.5 times the rate for all other songs.",
    "short": "Songs 150 seconds or shorter hit about 31% of the time, versus about 12% for longer songs (small group, n=87; partly overlaps hip-hop and pop).",
    "jazz": "Jazz songs hit only about 2% of the time (2 of 88), the weakest genre by a wide margin.",
    "explicit_major": "Explicit major-label songs hit about 26% of the time, versus about 12% for everything else.",
    "jan": "Songs released in January hit about 20% of the time, versus about 12% for songs released in other months.",
}

out = []
for key, conds in GROUPS.items():
    m = mask(conds)
    out.append({
        "statement": STATEMENTS[key],
        "group": conds,
        "hit_rate_in_group": round(float(df.loc[m, "hit"].mean()), 3),
        "hit_rate_elsewhere": round(float(df.loc[~m, "hit"].mean()), 3),
        "n_in_group": int(m.sum()),
    })
    print(key, out[-1]["hit_rate_in_group"], out[-1]["hit_rate_elsewhere"], out[-1]["n_in_group"])

with open("insights.json", "w") as f:
    json.dump({"insights": out}, f, indent=2)
print(json.dumps({"insights": out}))
EOF
python hit_insights.py
```
