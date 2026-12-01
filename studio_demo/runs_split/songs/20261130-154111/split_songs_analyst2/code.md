### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_eep0za86" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_eep0za86" && python -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.dtypes); print(df.isna().sum()); print(df.describe(include='all').T.to_string())
for c in ['genre','release_month','release_day','major_label','featured_artist','explicit','hit']:
    print(df[c].value_counts(dropna=False).to_string()); print()
print('dup ids', df.track_id.duplicated().sum(), 'dup rows', df.duplicated().sum())
print(df.artist_followers.apply(type).value_counts())
print((df.artist_followers<0).sum())
print(df.sort_values('artist_followers').tail(5).to_string())
print(df.playlist_adds.describe())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_eep0za86" && python -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
base=df.hit.mean(); print('base',round(base,3))
for c in ['major_label','featured_artist','explicit','release_month','release_day','genre']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string()); print()
df['fol_q']=pd.qcut(df.artist_followers,5,labels=False)
print(df.groupby('fol_q').artist_followers.agg(['min','max']).to_string())
print(df.groupby('fol_q').hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['major_label','explicit']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['genre','explicit']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['genre','featured_artist']).hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_eep0za86" && python -c "
import pandas as pd, numpy as np
from scipy import stats
df=pd.read_csv('songs.csv')
df['top_fol']=(df.artist_followers>=113401).astype(int)
print(pd.crosstab(df.major_label,df.top_fol))
print(df.groupby(['top_fol','major_label']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['major_label','featured_artist','explicit']).hit.agg(['mean','size']).round(3).to_string())
def test(mask,name):
    a=df[mask].hit; b=df[~mask].hit
    t=stats.fisher_exact([[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]])
    print(name, round(a.mean(),3), len(a), round(b.mean(),3), len(b), 'p=%.4f'%t[1])
test(df.major_label==1,'major')
test(df.artist_followers>=113401,'top fol')
test((df.major_label==1)&(df.featured_artist==1),'maj+feat')
test((df.major_label==0)&(df.featured_artist==1),'indie+feat')
test((df.genre=='hip-hop')&(df.major_label==1),'hiphop major')
test(df.genre.isin(['indie','jazz']),'indie/jazz')
test(df.release_day=='Thu','thu')
test(df.release_month=='Jan','jan')
test((df.major_label==1)&(df.explicit==1),'maj+explicit')
test((df.genre=='hip-hop')&(df.explicit==1),'hiphop explicit')
test(df.artist_followers>=113401,'x')
print(df.groupby('genre').artist_followers.median())
print(df[df.major_label==1].groupby('top_fol').hit.mean())
" 2>&1
```

### Wrote `hit_analysis.py`

```
"""Hit-driver analysis for songs.csv (artist and release columns only)."""
import json
import pandas as pd
from scipy import stats

df = pd.read_csv("songs.csv")

# Top-quintile artist followers threshold (computed, not hard-coded from memory)
fol_cut = int(df.artist_followers.quantile(0.8, interpolation="higher"))

GROUPS = {
    "major_label_1": [["major_label", "==", 1]],
    "top_quintile_followers": [["artist_followers", ">=", fol_cut]],
    "hip_hop_major": [["genre", "==", "hip-hop"], ["major_label", "==", 1]],
    "indie_or_jazz": [["genre", "in", ["indie", "jazz"]]],
    "major_explicit": [["major_label", "==", 1], ["explicit", "==", 1]],
    "independent_featured": [["major_label", "==", 0], ["featured_artist", "==", 1]],
}

OPS = {
    "==": lambda s, v: s == v,
    "!=": lambda s, v: s != v,
    "<": lambda s, v: s < v,
    "<=": lambda s, v: s <= v,
    ">": lambda s, v: s > v,
    ">=": lambda s, v: s >= v,
    "in": lambda s, v: s.isin(v),
}


def mask_for(conditions):
    m = pd.Series(True, index=df.index)
    for col, op, val in conditions:
        m &= OPS[op](df[col], val)
    return m


results = {}
for name, conds in GROUPS.items():
    m = mask_for(conds)
    a, b = df.hit[m], df.hit[~m]
    p = stats.fisher_exact(
        [[a.sum(), len(a) - a.sum()], [b.sum(), len(b) - b.sum()]]
    )[1]
    results[name] = dict(
        conditions=conds,
        hit_rate_in_group=round(a.mean(), 3),
        hit_rate_elsewhere=round(b.mean(), 3),
        n_in_group=int(m.sum()),
        p_value=float(p),
    )
    print(name, results[name])

print("overall hit rate", round(df.hit.mean(), 3), "followers cut", fol_cut)

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_eep0za86" && python hit_analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_eep0za86" && python hit_analysis.py && python -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.groupby('release_day').hit.agg(['mean','size']).round(3).loc[['Thu','Fri']])
"
```
