### Ran

```bash
ls -la && cat codebook.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l songs.csv && head -5 songs.csv
```

### Ran

```bash
mkdir -p /tmp/review_scripts_x1 && cat > /tmp/review_scripts_x1/verify.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
print("rows", len(df), "hit", df.hit.sum(), round(df.hit.mean(),3), "dup ids", df.track_id.duplicated().sum(), "nulls", int(df.isna().sum().sum()))
print("dance<0", (df.danceability<0).sum(), "dance>1", (df.danceability>1).sum(), "hit rate invalid", round(df.hit[df.danceability<0].mean(),3))
print("energy out of [0,1]", ((df.energy<0)|(df.energy>1)).sum())
print("genres", df.genre.value_counts().to_dict())
print("months", df.release_month.value_counts().to_dict())
print("release_day", df.release_day.value_counts().to_dict())
print("major_label", df.major_label.value_counts().to_dict())
print("dur min/max", df.duration_sec.min(), df.duration_sec.max())
print("followers min/max", df.artist_followers.min(), df.artist_followers.max())
def rep(name, m):
    a=df.hit[m]; b=df.hit[~m]
    print(f"{name}: n={m.sum()} in={a.mean():.3f} else={b.mean():.3f} hits_in={a.sum()} share={a.sum()/df.hit.sum():.3f}")
f=df.artist_followers
rep("fol>=100k", f>=100000)
rep("major0 & fol<10k", (df.major_label==0)&(f<10000))
rep("fol<10k (any)", f<10000)
rep("dur<=150", df.duration_sec<=150)
rep("genre jazz/electronic/indie", df.genre.isin(["jazz","electronic","indie"]))
v=df.danceability>=0
rep("dance>0.6 (valid rows only)", (df.danceability>0.6)&v)
rep("dance>0.6 (incl. invalid -1 rows: -1 not >0.6 so same)", df.danceability>0.6)
rep("dance>0.6 vs valid rest", (df.danceability>0.6))
print("valid-rest hit rate", round(df.hit[v & ~(df.danceability>0.6)].mean(),3), "n", (v & ~(df.danceability>0.6)).sum())
rep("Jan", df.release_month=="Jan")
print("Jan non-Jan", round(df.hit[df.release_month!="Jan"].mean(),3))
EOF
python3 -I /tmp/review_scripts_x1/verify.py /tmp/reviewer_87uy9qr0/songs.csv
```

### Ran

```bash
cat > /tmp/review_scripts_x1/check2.py <<'EOF'
import sys, pandas as pd, numpy as np
from math import sqrt
from scipy import stats
df = pd.read_csv(sys.argv[1])
print(df.groupby("genre").hit.agg(['mean','sum','size']).sort_values('mean').round(3).to_string())
print(df.groupby("release_month").hit.agg(['mean','sum','size']).round(3).to_string())
# genre group vs rest, Fisher test and by major label
g=df.genre.isin(["jazz","electronic","indie"])
t=[[df.hit[g].sum(), (g&(df.hit==0)).sum()],[df.hit[~g].sum(), ((~g)&(df.hit==0)).sum()]]
print("genre fisher p", stats.fisher_exact(t)[1])
print("genre x major", df[g].groupby("major_label").hit.agg(['mean','size']).round(3).to_string())
print("rest x major", df[~g].groupby("major_label").hit.agg(['mean','size']).round(3).to_string())
# Jan test
j=df.release_month=="Jan"
t2=[[df.hit[j].sum(), (j&(df.hit==0)).sum()],[df.hit[~j].sum(), ((~j)&(df.hit==0)).sum()]]
print("jan fisher p", stats.fisher_exact(t2)[1])
# danceability valid-only comparison
v=df.danceability>=0
print("dance>0.6 vs valid rest fisher p", stats.fisher_exact([[df.hit[df.danceability>0.6].sum(), ((df.danceability>0.6)&(df.hit==0)).sum()],[df.hit[v&(df.danceability<=0.6)].sum(), (v&(df.danceability<=0.6)&(df.hit==0)).sum()]])[1])
EOF
python3 -I /tmp/review_scripts_x1/check2.py /tmp/reviewer_87uy9qr0/songs.csv
```

### Ran

```bash
cat > /tmp/review_scripts_x1/check3.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
for c in [120,130,140,150,160,170,180,200]:
    m=df.duration_sec<=c; print("dur<=",c, m.sum(), round(df.hit[m].mean(),3), round(df.hit[~m].mean(),3))
for c in [25000,50000,75000,100000,150000,200000]:
    m=df.artist_followers>=c; print("fol>=",c, m.sum(), round(df.hit[m].mean(),3), round(df.hit[~m].mean(),3))
EOF
python3 -I /tmp/review_scripts_x1/check3.py /tmp/reviewer_87uy9qr0/songs.csv; rm -rf /tmp/review_scripts_x1
```
