### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_9pzo6k5m" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
mkdir -p /tmp/sa_scripts && cat > /tmp/sa_scripts/profile.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("songs.csv", dtype=str, keep_default_na=False)
print(df.shape)
print("dup track_id:", df.track_id.duplicated().sum())
for c in df.columns:
    vals = df[c]
    print(c, "blank:", (vals.str.strip()=="").sum(), "unique:", vals.nunique())
for c in ["genre","key","mode","hit"]:
    print(df[c].value_counts(dropna=False).to_dict())
num = ["danceability","energy","tempo_bpm","duration_sec","hit"]
for c in num:
    x = pd.to_numeric(df[c], errors="coerce")
    bad = df[c][x.isna()].unique()[:20]
    print(c, "non-numeric:", bad, "NaN:", x.isna().sum(), x.describe().round(3).to_dict())
EOF
python -I /tmp/sa_scripts/profile.py
```

### Ran

```bash
cat > /tmp/sa_scripts/checks.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("songs.csv")
print("dance<0:", (df.danceability<0).sum(), "dance>1:", (df.danceability>1).sum(), "dance==-1:", (df.danceability==-1).sum())
print(df[df.danceability<0].head(10).to_string())
print("energy out of [0,1]:", ((df.energy<0)|(df.energy>1)).sum())
print("tempo<=0:", (df.tempo_bpm<=0).sum(), "tempo<50:", (df.tempo_bpm<50).sum(), "tempo>200:", (df.tempo_bpm>200).sum())
print(df[df.tempo_bpm<60].to_string())
print("duration<60:", (df.duration_sec<60).sum(), "duration>300:", (df.duration_sec>300).sum())
print(df.duration_sec.value_counts().head(5))
print("dup content rows (excluding id):", df.drop(columns="track_id").duplicated().sum())
print(df.groupby("genre").hit.agg(["mean","size"]).round(3))
print(df.groupby(["mode"]).hit.agg(["mean","size"]).round(3))
print(df.groupby(["genre","mode"]).hit.agg(["mean","size"]).round(3))
print(df.isna().sum().sum())
EOF
python -I /tmp/sa_scripts/checks.py
```

### Ran

```bash
cat > /tmp/sa_scripts/explore.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("songs.csv")
print("hit rate among dance==-1:", df[df.danceability<0].hit.mean().round(3), "n", (df.danceability<0).sum())
d = df[df.danceability>=0].copy()
print("base hit (dance valid):", d.hit.mean().round(3), len(d))
def show(name, s):
    print(name, s.groupby(s).hit.agg(["mean","size"]).round(3).to_string())
d["dur_bin"] = pd.cut(d.duration_sec,[0,150,180,210,240,270,400])
d["tempo_bin"] = pd.cut(d.tempo_bpm,[0,90,110,130,150,250])
d["en_bin"] = pd.cut(d.energy,[0,.3,.5,.7,.9,1])
d["dan_bin"] = pd.cut(d.danceability,[0,.4,.6,.8,1])
for c in ["dur_bin","tempo_bin","en_bin","dan_bin"]:
    show(c, d[c])
print(d.groupby("dur_bin",observed=True).hit.agg(["mean","size"]))
print(df.groupby(pd.cut(df.duration_sec,[0,150,180,210,240,270,400]),observed=True).hit.agg(["mean","size"]).round(3))
# quantile splits
for c in ["duration_sec","tempo_bpm","energy","danceability"]:
    q = d[c].quantile([.1,.25,.5,.75,.9]).round(3).to_dict()
    print(c, q)
print("hit by mode & genre checked earlier")
print(d.groupby(["key"]).hit.agg(["mean","size"]).round(3).sort_values("mean"))
print("corr:", d[["duration_sec","tempo_bpm","energy","danceability","hit"]].corr()["hit"].round(3).to_dict())
EOF
python -I /tmp/sa_scripts/explore.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_9pzo6k5m" && sed -i 's/^def show(name, s):/def show(name, s):\n    return/' /tmp/sa_scripts/explore.py && sed -i 's/^    print(name, s.groupby.*$/    pass/' /tmp/sa_scripts/explore.py && python -I /tmp/sa_scripts/explore.py
```

### Ran

```bash
cat > /tmp/sa_scripts/groups.py <<'EOF'
import pandas as pd, numpy as np
from math import comb
df = pd.read_csv("songs.csv")
u = df[df.danceability>=0]
def ev(name, mask, universe=u):
    m = mask.loc[universe.index]
    a = universe.hit[m]; b = universe.hit[~m]
    n=len(a); k=a.sum()
    # one-sided fisher-ish via hypergeom approx: use simple z
    p1,p0=a.mean(),b.mean()
    pooled=universe.hit.mean()
    se=np.sqrt(pooled*(1-pooled)*(1/max(n,1)+1/len(b)))
    print(f"{name:55s} in={p1:.3f} n={n:4d} out={p0:.3f} lift={p1/p0:.2f} z={(p1-p0)/se:+.2f}")
ev("dur<=210", u.duration_sec<=210)
ev("dur<=180", u.duration_sec<=180)
ev("dur>270", u.duration_sec>270)
ev("dur<=150", u.duration_sec<=150)
ev("dur>210", u.duration_sec>210)
ev("dance>=0.75", u.danceability>=0.75)
ev("dance>=0.8", u.danceability>=0.8)
ev("dance<0.4", u.danceability<0.4)
ev("energy>=0.7", u.energy>=0.7)
ev("energy<0.3", u.energy<0.3)
ev("tempo 90-130", u.tempo_bpm.between(90,130))
ev("tempo>=140", u.tempo_bpm>=140)
ev("tempo<90", u.tempo_bpm<90)
ev("mode==major", u['mode']=='major')
ev("key A#", u.key=='A#')
ev("key in F#,D#,A#", u.key.isin(['F#','D#','A#']))
ev("key G", u.key=='G')
ev("genre hip-hop", u.genre=='hip-hop')
ev("genre pop", u.genre=='pop')
ev("genre jazz", u.genre=='jazz')
ev("genre indie", u.genre=='indie')
print("--- within genre")
for g in ['pop','hip-hop','rock','country','electronic','latin','indie','jazz']:
    s=u[u.genre==g]
    for nm,m in [("dur<=210",s.duration_sec<=210),("dance>=0.75",s.danceability>=0.75),("energy>=0.7",s.energy>=0.7),("tempo 90-130",s.tempo_bpm.between(90,130))]:
        a=s.hit[m]; b=s.hit[~m]
        print(f"{g:10s} {nm:14s} in={a.mean():.3f} n={len(a):3d} out={b.mean():.3f} n_out={len(b)}")
print("--- combined")
ev("dur<=210 & dance>=0.75", (u.duration_sec<=210)&(u.danceability>=0.75))
ev("dur<=210 & energy>=0.7", (u.duration_sec<=210)&(u.energy>=0.7))
ev("dur<=210 & tempo 90-130", (u.duration_sec<=210)&u.tempo_bpm.between(90,130))
ev("genre hip-hop & dur<=210", (u.genre=='hip-hop')&(u.duration_sec<=210))
ev("genre pop & dur<=210", (u.genre=='pop')&(u.duration_sec<=210))
ev("genre hip-hop & dance>=0.75", (u.genre=='hip-hop')&(u.danceability>=0.75))
ev("genre pop & dance>=0.75", (u.genre=='pop')&(u.danceability>=0.75))
ev("genre latin & dance>=0.75", (u.genre=='latin')&(u.danceability>=0.75))
ev("genre indie & dur<=210", (u.genre=='indie')&(u.duration_sec<=210))
ev("genre jazz & dur<=210", (u.genre=='jazz')&(u.duration_sec<=210))
ev("genre rock & dur<=210", (u.genre=='rock')&(u.duration_sec<=210))
ev("genre rock & energy>=0.7", (u.genre=='rock')&(u.energy>=0.7))
ev("genre electronic & energy>=0.7", (u.genre=='electronic')&(u.energy>=0.7))
ev("genre electronic & dance>=0.75", (u.genre=='electronic')&(u.danceability>=0.75))
ev("genre country & dance>=0.75", (u.genre=='country')&(u.danceability>=0.75))
EOF
python -I /tmp/sa_scripts/groups.py
```
