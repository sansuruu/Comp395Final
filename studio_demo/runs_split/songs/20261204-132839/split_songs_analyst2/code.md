### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_ykyd351x" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_ykyd351x" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.track_id.duplicated().sum(), df.track_id.nunique())
for c in ['genre','major_label','featured_artist','explicit','release_month','release_day','hit']:
    print(df[c].value_counts(dropna=False).to_dict())
print(df.artist_followers.describe())
print((df.artist_followers<0).sum(), df.artist_followers.isna().sum())
print(df.playlist_adds.describe())
print(df.hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_ykyd351x" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
df['fol_q']=pd.qcut(df.artist_followers,4,labels=['Q1','Q2','Q3','Q4'])
def r(m,name):
    print(f'{name:55s} n={m.sum():5d} hit_in={df.hit[m].mean():.3f} hit_out={df.hit[~m].mean():.3f}')
for c in ['major_label','featured_artist','explicit']: r(df[c]==1,c)
r(df.release_day=='Fri','Fri'); 
for d in df.release_day.unique(): r(df.release_day==d,'day '+d)
for m in df.release_month.unique(): r(df.release_month==m,'month '+m)
print(df.groupby('fol_q',observed=True).hit.agg(['mean','size']))
print(df.groupby('genre').hit.agg(['mean','size']))
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']))
print(df.groupby(['major_label','explicit']).hit.agg(['mean','size']))
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).unstack())
print(df.groupby(['genre','explicit']).hit.agg(['mean','size']).unstack())
print(df.groupby(['genre','fol_q'],observed=True).hit.mean().unstack().round(3))
print(df.groupby(['genre','featured_artist']).hit.agg(['mean','size']).unstack().round(3))
print(df.groupby(['genre','release_day']).hit.agg(['mean','size']).unstack().round(2))
print(df.groupby(['explicit','featured_artist','major_label']).hit.agg(['mean','size']).round(3))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_ykyd351x" && python -I -c "
import pandas as pd, numpy as np
from scipy import stats
df=pd.read_csv('songs.csv')
t=df.artist_followers.quantile(0.75); print('q75',t, (df.artist_followers>=t).sum())
q=df.artist_followers>=t
print('Q4 hit',df.hit[q].mean(),'else',df.hit[~q].mean(), q.sum())
print(pd.crosstab(df.major_label,q,values=df.hit,aggfunc='mean').round(3)); print(pd.crosstab(df.major_label,q))
print(pd.crosstab(df.genre=='hip-hop',df.major_label,values=df.hit,aggfunc='mean').round(3))
print(pd.crosstab(df.genre=='hip-hop',df.major_label))
def test(m,name):
    ct=pd.crosstab(m,df.hit); c2,p,_,_=stats.chi2_contingency(ct); print(f'{name}: p={p:.4f}')
test(df.major_label==1,'major'); test(q,'followers Q4'); test(df.featured_artist==1,'feat'); test(df.explicit==1,'explicit')
test(df.release_day,'day'); test(df.release_month,'month'); test(df.genre,'genre')
print(df.groupby(['genre']).apply(lambda g: pd.Series({'n':len(g)})).T)
# major label within featured
for g in [['hip-hop'],['pop','latin']]:
    m=df.genre.isin(g)
    print(g, df.hit[m&(df.major_label==1)&(df.featured_artist==1)].agg(['mean','size']).tolist())
hh=(df.genre=='hip-hop')&(df.explicit==1)
print('hh explicit', df.hit[hh].mean(), hh.sum(), df.hit[(df.genre=='hip-hop')&(df.explicit==0)].mean())
m=(df.genre.isin(['pop','latin']))&(df.featured_artist==1)
print('pop/latin feat', df.hit[m].mean(), m.sum(), df.hit[df.genre.isin(['pop','latin'])&(df.featured_artist==0)].mean())
m2=(df.major_label==1)&q
print('major & Q4', df.hit[m2].mean(), m2.sum(), 'major & not Q4', df.hit[(df.major_label==1)&~q].mean(), 'nonmajor Q4', df.hit[(df.major_label==0)&q].mean())
print('thu', df.hit[df.release_day=='Thu'].mean(), (df.release_day=='Thu').sum())
print('jan', df.hit[df.release_month=='Jan'].mean())
print('indie or jazz', df.hit[df.genre.isin(['indie','jazz'])].mean(), df.genre.isin(['indie','jazz']).sum())
print('explicit hip-hop major', df.hit[hh & (df.major_label==1)].mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_ykyd351x" && cat > analysis.py <<'EOF'
import json
import pandas as pd

df = pd.read_csv("songs.csv")
OPS = {"==": lambda s, v: s == v, ">=": lambda s, v: s >= v, "in": lambda s, v: s.isin(v)}
FOLLOW_Q4 = int(df.artist_followers.quantile(0.75))  # 82976

def mask(conds):
    m = pd.Series(True, index=df.index)
    for col, op, val in conds:
        m &= OPS[op](df[col], val)
    return m

insights = [
    ("Major-label releases hit about 2.7x as often as independent releases (22.8% vs 8.4%).",
     [["major_label", "==", 1]]),
    (f"Songs by artists in the top quartile of followers (>= {FOLLOW_Q4:,}) hit at 24.5%, versus 9.7% for everyone else.",
     [["artist_followers", ">=", FOLLOW_Q4]]),
    ("Major-label hip-hop songs are the strongest genre pocket, hitting 33.6% versus 7.7% for non-hip-hop songs, which is the same rate as...",
     [["genre", "==", "hip-hop"], ["major_label", "==", 1]]),
    ("Explicit hip-hop songs hit at 24.9%, about twice the 12.1% rate of non-explicit hip-hop songs.",
     [["genre", "==", "hip-hop"], ["explicit", "==", 1]]),
    ("Pop and latin songs with a guest artist hit at 27.7%, versus 12.8% for pop and latin songs without one.",
     [["genre", "in", ["pop", "latin"]], ["featured_artist", "==", 1]]),
    ("Indie and jazz songs almost never hit (4.2%), so they are the weakest group to sign.",
     [["genre", "in", ["indie", "jazz"]]]),
]

out = []
for statement, conds in insights:
    m = mask(conds)
    out.append({
        "statement": statement,
        "group": conds,
        "hit_rate_in_group": round(df.hit[m].mean(), 3),
        "hit_rate_elsewhere": round(df.hit[~m].mean(), 3),
        "n_in_group": int(m.sum()),
    })
print(json.dumps(out, indent=1))
EOF
python -I analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_ykyd351x" && python - <<'EOF'
import re
src = open("analysis.py").read()
src = src.replace('"Major-label hip-hop songs are the strongest genre pocket, hitting 33.6% versus 7.7% for non-hip-hop songs, which is the same rate as..."',
 '"Major-label hip-hop songs are the strongest pocket, hitting 33.6% versus 11.8% for all other songs."')
src = src.replace('"Explicit hip-hop songs hit at 24.9%, about twice the 12.1% rate of non-explicit hip-hop songs."',
 '"Explicit hip-hop songs hit at 24.9%, versus 11.9% for all other songs."')
src = src.replace('"Pop and latin songs with a guest artist hit at 27.7%, versus 12.8% for pop and latin songs without one."',
 '"Pop and latin songs with a guest artist hit at 27.7%, versus 12.2% for all other songs."')
src = src.replace('"Indie and jazz songs almost never hit (4.2%), so they are the weakest group to sign."',
 '"Indie and jazz songs hit at only 4.2%, versus 14.9% for all other songs, so they are the weakest group to sign."')
src = src.replace("print(json.dumps(out, indent=1))",
 "data_issues = [\n {'column': 'playlist_adds', 'issue': 'Counted through Dec 31, 2025, so it is measured after the 8-week hit window and would leak the outcome; I excluded it from every rate.'},\n {'column': 'artist_followers', 'issue': 'Heavily right-skewed (median 30k, mean 90k, max 3.4M); I used quartile cutoffs instead of raw values.'},\n {'column': 'release_day', 'issue': 'Holds weekday abbreviations, not day of month; the name is misleading, so I read it as weekday as the codebook says. Timing showed no signal (day p=0.76, month p=0.37).'},\n {'column': None, 'issue': 'Several groups are small (e.g., hip-hop major-label n=107, explicit hip-hop n=169) and the hit rates are noisy, so treat the magnitudes as estimates.'},\n]\nprint(json.dumps({'insights': out, 'data_issues': data_issues}, indent=1))")
open("analysis.py","w").write(src)
EOF
python -I analysis.py > insights.json && cat insights.json
```
