### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_f7rikkv3" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_f7rikkv3" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
mkdir -p "$TEMP/review_scripts" && cat > "$TEMP/review_scripts/check.py" <<'EOF'
import sys, pandas as pd, operator as o
from scipy.stats import fisher_exact, chi2_contingency
df = pd.read_csv(sys.argv[1])
print("shape", df.shape, "overall hit", round(df.hit.mean(),4), df.hit.sum())
print("dup track_id", df.track_id.duplicated().sum(), "nulls", int(df.isna().sum().sum()))
print("danceability -1:", (df.danceability==-1).sum(), "<0:", (df.danceability<0).sum(), ">1:", (df.danceability>1).sum())
print("dance==-1 hit", round(df.hit[df.danceability==-1].mean(),3))
print("followers quantiles", df.artist_followers.quantile([.5,.8,.99]).to_dict(), "max", df.artist_followers.max())
OPS={'==':o.eq,'!=':o.ne,'<':o.lt,'<=':o.le,'>':o.gt,'>=':o.ge}
def g(conds):
    m = pd.Series(True, index=df.index)
    for c,op,v in conds:
        m &= df[c].isin(v) if op=='in' else OPS[op](df[c], v)
    return m
G = {
 1:[['duration_sec','<=',210]],
 2:[['genre','==','pop'],['duration_sec','<=',180]],
 3:[['genre','==','hip-hop'],['duration_sec','<=',210]],
 4:[['genre','in',['indie','jazz']]],
 5:[['danceability','>=',0.7],['duration_sec','<=',210]],
 6:[['energy','<',0.3]],
 7:[['major_label','==',1]],
 8:[['major_label','==',1],['artist_followers','>=',100000]],
 9:[['genre','==','hip-hop'],['major_label','==',1]],
 10:[['featured_artist','==',1]],
 11:[['genre','==','hip-hop'],['explicit','==',1]],
 12:[['genre','==','jazz']],
}
for k,c in G.items():
    m = g(c); a=df.hit[m]; b=df.hit[~m]
    _,p = fisher_exact([[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]])
    print(f"{k:2d} n={m.sum():4d} in={a.mean():.3f} elsewhere={b.mean():.3f} p={p:.2g}")
# extra prose claims
print("genre hit rates:"); print(df.groupby('genre').hit.agg(['mean','size']).round(3).sort_values('mean').to_string())
for c in ['tempo_bpm','mode','key']:
    t = pd.crosstab(pd.qcut(df[c],4,duplicates='drop') if c=='tempo_bpm' else df[c], df.hit)
    print(c, "chi2 p", round(chi2_contingency(t)[1],3))
for c in ['release_month','release_day','explicit','featured_artist','major_label']:
    t = pd.crosstab(df[c], df.hit); print(c, "chi2 p", round(chi2_contingency(t)[1],4))
print("explicit hit", df.groupby('explicit').hit.mean().round(3).to_dict())
print("pop hit rate", round(df.hit[df.genre=='pop'].mean(),3), "hip-hop", round(df.hit[df.genre=='hip-hop'].mean(),3))
print("hip-hop major hits by explicit", df[(df.genre=='hip-hop')&(df.major_label==1)].groupby('explicit').hit.agg(['mean','size']).round(3).to_dict())
EOF
python -I "$TEMP/review_scripts/check.py" "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_f7rikkv3/songs.csv"
```

### Ran

```bash
cat > "$TEMP/review_scripts/check2.py" <<'EOF'
import sys, pandas as pd
from scipy.stats import fisher_exact
df = pd.read_csv(sys.argv[1])
def show(name, m):
    a=df.hit[m]; b=df.hit[~m]
    _,p=fisher_exact([[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]])
    print(f"{name:32s} n={m.sum():4d} in={a.mean():.3f} elsewhere={b.mean():.3f} p={p:.2g}")
show("dance>=0.7 alone", df.danceability>=0.7)
show("dance>=0.7 & dur>210", (df.danceability>=0.7)&(df.duration_sec>210))
show("dance>=0.7 & dur<=210", (df.danceability>=0.7)&(df.duration_sec<=210))
show("hip-hop non-explicit", (df.genre=='hip-hop')&(df.explicit==0))
show("hip-hop explicit", (df.genre=='hip-hop')&(df.explicit==1))
print("genre x major (hit rate, n):")
t=df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3)
print(t.sort_values('mean',ascending=False).head(6).to_string())
print("genre rates, dur<=210 vs >210:")
print(df.groupby(['genre', df.duration_sec<=210]).hit.mean().unstack().round(3).to_string())
EOF
python -I "$TEMP/review_scripts/check2.py" "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_f7rikkv3/songs.csv"
```
