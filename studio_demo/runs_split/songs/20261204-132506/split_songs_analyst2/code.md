### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst2_uescwitm" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst2_uescwitm" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.track_id.duplicated().sum(), 'dup ids')
for c in ['genre','major_label','featured_artist','explicit','release_month','release_day','hit']:
    print(df[c].value_counts(dropna=False).to_dict())
print(df.artist_followers.describe())
print((df.artist_followers<0).sum(), 'neg followers')
print(df.artist_followers.isna().sum())
"
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst2_uescwitm" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
print('overall', df.hit.mean().round(3))
for c in ['major_label','featured_artist','explicit','genre','release_month','release_day']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string()); print()
df['fol_q']=pd.qcut(df.artist_followers,5,labels=False)
print(df.groupby('fol_q').agg(hit=('hit','mean'),n=('hit','size'),lo=('artist_followers','min'),hi=('artist_followers','max')).round(3).to_string())
print()
print(pd.crosstab([df.major_label],[df.featured_artist,df.explicit],values=df.hit,aggfunc='mean').round(3))
print(pd.crosstab(df.major_label,df.featured_artist,values=df.hit,aggfunc='mean').round(3))
"
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst2_uescwitm" && python -I -c "
import pandas as pd, numpy as np
from math import sqrt
df=pd.read_csv('songs.csv')
df['big']=(df.artist_followers>=113401).astype(int)
print('corr major-followers', df[['major_label','artist_followers']].corr(method='spearman').iloc[0,1].round(3))
print(pd.crosstab(df.major_label, df.big, values=df.hit, aggfunc='mean').round(3))
print(pd.crosstab(df.major_label, df.big))
print('---within indie/indep followers quintile')
print(df.groupby(['major_label','big']).hit.agg(['mean','size']).round(3))
def g(mask,name):
    s=df[mask]; o=df[~mask]
    p=s.hit.mean(); q=o.hit.mean(); n=len(s)
    print(f'{name}: n={n} in={p:.3f} else={q:.3f}')
g((df.major_label==1)&(df.featured_artist==1)&(df.explicit==1),'major+feat+explicit')
g((df.major_label==1)&(df.featured_artist==1),'major+feat')
g((df.major_label==0)&(df.featured_artist==0)&(df.explicit==0),'indie-ish plain')
g((df.genre=='jazz'),'jazz')
g((df.genre=='hip-hop')&(df.major_label==1),'hiphop major')
g((df.genre=='hip-hop'),'hiphop')
g((df.major_label==1)&(df.big==1),'major+big')
g((df.major_label==0)&(df.big==1),'indep+big')
g((df.major_label==1)&(df.big==0),'major+small')
g((df.major_label==0)&(df.big==0),'indep+small')
g((df.release_month.isin(['Jan','Jun'])),'Jan/Jun')
g((df.release_day=='Thu'),'Thu')
g((df.release_day=='Fri'),'Fri')
g((df.release_day=='Sun'),'Sun')
g((df.explicit==1)&(df.major_label==1),'explicit major')
g((df.major_label==1)&(df.genre=='pop'),'pop major')
g((df.major_label==1)&(df.featured_artist==0),'major no feat')
"
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst2_uescwitm" && python -I -c "
import pandas as pd
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
def g(mask,name):
    s=df[mask]; o=df[~mask]
    tab=[[s.hit.sum(),len(s)-s.hit.sum()],[o.hit.sum(),len(o)-o.hit.sum()]]
    p=fisher_exact(tab)[1]
    print(f'{name}: n={len(s)} in={s.hit.mean():.3f} else={o.hit.mean():.3f} p={p:.2g}')
g(df.major_label==1,'major')
g(df.artist_followers>=113401,'fol top quintile')
g(df.artist_followers>=113401,'x')
g((df.major_label==0)&(df.artist_followers<20680),'indep small (<=q2)')
g((df.major_label==0)&(df.featured_artist==1),'indep featured')
g((df.major_label==1)&(df.genre=='hip-hop'),'major hiphop')
g((df.major_label==1)&(df.explicit==1),'major explicit')
g((df.genre=='jazz'),'jazz')
g(df.release_month.isin(['Jan','Jun']),'Jan/Jun')
g((df.major_label==0)&(df.featured_artist==0)&(df.explicit==0),'indep plain')
print(df[(df.major_label==0)].hit.mean(), (df.major_label==0).sum())
print(df[(df.major_label==0)&(df.featured_artist==1)].shape)
print(df[(df.major_label==0)&(df.featured_artist==0)].hit.mean())
print(df[(df.major_label==1)&(df.featured_artist==0)].hit.mean())
print(df[(df.major_label==0)&(df.featured_artist==1)].hit.mean())
print(df[(df.major_label==0)&(df.artist_followers<20680)].shape)
print(df[(df.major_label==0)&(df.artist_followers<20680)].hit.mean())
print(df[(df.major_label==0)&(df.artist_followers<20680)&(df.featured_artist==0)].hit.mean())
" 2>&1
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst2_uescwitm" && cat > verify_insights.py <<'EOF'
import json, operator
import pandas as pd

OPS = {"==": operator.eq, "!=": operator.ne, "<": operator.lt, "<=": operator.le,
       ">": operator.gt, ">=": operator.ge, "in": lambda a, b: a.isin(b)}

df = pd.read_csv("songs.csv")

def mask(conds):
    m = pd.Series(True, index=df.index)
    for col, op, val in conds:
        m &= OPS[op](df[col], val) if op != "in" else df[col].isin(val)
    return m

insights = [
    ("major_label", [["major_label", "==", 1]]),
    ("top-quintile followers", [["artist_followers", ">=", 113401]]),
    ("hip-hop on major", [["genre", "==", "hip-hop"], ["major_label", "==", 1]]),
    ("explicit on major", [["explicit", "==", 1], ["major_label", "==", 1]]),
    ("independent, bottom-40% followers", [["major_label", "==", 0], ["artist_followers", "<=", 20680]]),
    ("jazz", [["genre", "==", "jazz"]]),
]
for name, conds in insights:
    m = mask(conds)
    print(f"{name}: n={m.sum()} in={df.hit[m].mean():.3f} elsewhere={df.hit[~m].mean():.3f}")
EOF
python -I verify_insights.py
```
