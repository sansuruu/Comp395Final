### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_04yrlm0p" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_04yrlm0p" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -3 songs.csv && wc -l songs.csv
```

### Ran

```bash
mkdir -p "C:/Users/andre/AppData/Local/Temp/review_scripts" && cat > "C:/Users/andre/AppData/Local/Temp/review_scripts/check.py" <<'EOF'
import sys, pandas as pd, numpy as np
from scipy import stats
df = pd.read_csv(sys.argv[1])
print("shape", df.shape, "dup ids", df.track_id.duplicated().sum(), "hit rate", round(df.hit.mean(),3), df.hit.sum())
print("dance==-1:", (df.danceability<0).sum(), "hit rate there", round(df.hit[df.danceability<0].mean(),3))
print("tempo<60:", (df.tempo_bpm<60).sum(), "tempo<50:", (df.tempo_bpm<50).sum())
print("followers q75:", df.artist_followers.quantile(.75), "median", df.artist_followers.median())
print("release_day values:", sorted(df.release_day.unique()))
print("genres:", df.genre.value_counts().to_dict())
def rep(name, m, base=None):
    base = df if base is None else base
    m = m.reindex(df.index).fillna(False).astype(bool)
    a = df.hit[m]; b = df.hit[~m]
    ct = pd.crosstab(m, df.hit)
    p = stats.fisher_exact(ct.values)[1] if ct.shape==(2,2) else np.nan
    print(f"{name:52s} in={a.mean():.3f} n={len(a):4d} out={b.mean():.3f} n_out={len(b):4d} p={p:.4f}")
D = df.danceability>=0
rep("A1-1 dur<=210 (all rows)", df.duration_sec<=210)
rep("A1-1 dur<=210 (dance>=0)", (df.duration_sec<=210)&D)
rep("A1-2 dur>270", df.duration_sec>270)
rep("A1-3 dur<=210 & dance>=.75", (df.duration_sec<=210)&(df.danceability>=.75))
rep("A1-4 energy<0.3", df.energy<0.3)
rep("A1-5 hiphop & dur<=210", (df.genre=='hip-hop')&(df.duration_sec<=210))
rep("A1-6 indie", df.genre=='indie')
rep("A2-1 major", df.major_label==1)
rep("A2-2 followers>=q75", df.artist_followers>=df.artist_followers.quantile(.75))
rep("A2-3 hiphop & major", (df.genre=='hip-hop')&(df.major_label==1))
rep("A2-4 hiphop & explicit", (df.genre=='hip-hop')&(df.explicit==1))
rep("A2-5 pop/latin & featured", df.genre.isin(['pop','latin'])&(df.featured_artist==1))
rep("A2-6 indie/jazz", df.genre.isin(['indie','jazz']))
rep("extra featured overall", df.featured_artist==1)
print("--- sub-checks")
print("dur>270 n:", (df.duration_sec>270).sum(), " dur<=210 among dance>=0:", round(df.hit[(df.duration_sec<=210)&D].mean(),3), ((df.duration_sec<=210)&D).sum())
print("dur<=210 & dance>=.75 excl -1 rows: rest hit", round(df.hit[D & ~((df.duration_sec<=210)&(df.danceability>=.75))].mean(),3))
print("energy<0.3 by count:", (df.energy<0.3).sum())
print("A2-5 pop/latin no feat:", round(df.hit[df.genre.isin(['pop','latin'])&(df.featured_artist==0)].mean(),3))
print("hiphop nonexplicit:", round(df.hit[(df.genre=='hip-hop')&(df.explicit==0)].mean(),3))
print("hiphop major others:", round(df.hit[(df.genre=='hip-hop')&(df.major_label==1)].mean(),3))
print("hiphop non-major:", round(df.hit[(df.genre=='hip-hop')&(df.major_label==0)].mean(),3))
print("major top-quartile vs rest:")
q = df.artist_followers>=df.artist_followers.quantile(.75)
print(pd.crosstab(df.major_label, q, values=df.hit, aggfunc='mean').round(3))
print(pd.crosstab(df.major_label, q))
print("genre x dur<=210 base:", df.groupby('genre').hit.agg(['mean','size']).round(3).to_string())
print("release_day chi p:", round(stats.chi2_contingency(pd.crosstab(df.release_day, df.hit))[1],3))
print("month chi p:", round(stats.chi2_contingency(pd.crosstab(df.release_month, df.hit))[1],3))
print("dur quartiles:", df.duration_sec.quantile([.25,.5,.75]).to_dict())
print("energy<0.3 by genre:", df[df.energy<0.3].genre.value_counts().head(5).to_dict())
EOF
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_04yrlm0p" && python -I "C:/Users/andre/AppData/Local/Temp/review_scripts/check.py" songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_04yrlm0p" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
def r(n,m):
    print(f'{n:40s} in={df.hit[m].mean():.3f} n={m.sum()} out={df.hit[~m].mean():.3f}')
r('followers>=82976 (analyst cutoff)', df.artist_followers>=82976)
r('followers>=89423 (this file q75)', df.artist_followers>=89423)
r('dance>=0.75 alone', df.danceability>=0.75)
r('dance>=0.75 & dur>210', (df.danceability>=0.75)&(df.duration_sec>210))
r('dur<=210 & dance<0.75', (df.duration_sec<=210)&(df.danceability<0.75)&(df.danceability>=0))
r('hiphop dur>210', (df.genre=='hip-hop')&(df.duration_sec>210))
r('hiphop explicit (nonexplicit hiphop)', (df.genre=='hip-hop')&(df.explicit==0))
" 2>&1
```

### Ran

```bash
rm -rf "C:/Users/andre/AppData/Local/Temp/review_scripts" && ls "C:/Users/andre/AppData/Local/Temp/" | grep -c review_scripts; ls "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_04yrlm0p"
```
