### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv', keep_default_na=False, na_values=[''])
print(df.dtypes); print(df.shape)
print(df.isna().sum())
print('dup track_id', df.track_id.duplicated().sum(), 'full dup rows', df.duplicated().sum())
print(df.genre.value_counts(dropna=False))
print(df['key'].value_counts(dropna=False))
print(df['mode'].value_counts(dropna=False))
print(df.hit.value_counts(dropna=False))
print(df.describe(include='all').T)
for c in ['danceability','energy','tempo_bpm','duration_sec']:
    s=pd.to_numeric(df[c],errors='coerce'); print(c,'nonnumeric',(s.isna()&df[c].notna()).sum(), 'neg/zero',(s<=0).sum())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
print(df[['danceability','energy','tempo_bpm','duration_sec']].min())
z=df.danceability==0
print('dance0',z.sum(),'hit rate dance0',df.hit[z].mean(),'others',df.hit[~z].mean())
print(df[z].genre.value_counts())
print(df[z][['energy','tempo_bpm','duration_sec']].describe().T)
print('tempo<40',(df.tempo_bpm<40).sum(),'dur<60',(df.duration_sec<60).sum(), 'dur>300',(df.duration_sec>300).sum())
print(df.groupby('genre').hit.agg(['mean','size']))
print('hit rate overall', df.hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
neg=df.danceability<0
print('neg',neg.sum(), 'values', sorted(df.danceability[neg].unique())[:10], 'hit neg', df.hit[neg].mean(), 'hit others', df.hit[~neg].mean())
print(df[neg].genre.value_counts().head(10))
print(df.danceability[neg].describe())
print('dance>1',(df.danceability>1).sum(),'energy out',((df.energy<0)|(df.energy>1)).sum())
print(df[df.tempo_bpm<60][['tempo_bpm','hit']])
print(df[df.duration_sec>300])
print(df.duration_sec.describe())
print(df[neg].head(3))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
df.loc[df.danceability<0,'danceability']=np.nan
d=df.dropna(subset=['danceability'])
print('n dance valid',len(d),'hit',d.hit.mean())
for c in ['duration_sec','tempo_bpm','danceability','energy']:
    print(c, 'corr with hit', round(df[[c,'hit']].corr().iloc[0,1],3), 'quintile:')
    q=pd.qcut(df[c],5,duplicates='drop')
    print(df.groupby(q,observed=True).hit.agg(['mean','size']).round(3))
print(df.groupby('mode').hit.agg(['mean','size']).round(3))
print(df.groupby('key').hit.agg(['mean','size']).round(3).sort_values('mean'))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
df.loc[df.danceability<0,'danceability']=np.nan
df['short']=df.duration_sec<=212
df['dance_hi']=df.danceability>0.77
df['tempo_hi']=df.tempo_bpm>138.5
df['energy_mid']=df.energy.between(0.42,0.73)
def stat(mask,name):
    m=mask.fillna(False).astype(bool)
    a=df.hit[m]; b=df.hit[~m]
    tab=[[a.sum(),(1-a).sum()],[b.sum(),(1-b).sum()]]
    p=fisher_exact(tab)[1]
    return name, len(a), round(a.mean(),3), round(b.mean(),3), round(p,4)
rows=[]
for g in sorted(df.genre.unique()):
    gd=df.genre==g
    rows.append(stat(gd&df.short, g+' short'))
    rows.append(stat(gd&~df.short, g+' long'))
    rows.append(stat(gd&df.dance_hi, g+' dance_hi'))
for r in rows: print(r)
print(stat(df.short,'short overall'))
print(stat(df.dance_hi,'dance_hi overall'))
print(stat(df.short & df.dance_hi,'short&dance_hi'))
print(stat(df.short & ~df.dance_hi,'short&~dance'))
print(stat(df.dance_hi & df.tempo_hi,'dance&tempo_hi'))
print(stat(df.short & df.dance_hi & (df.genre=='pop'),'pop short dance'))
print(df.groupby('genre').apply(lambda x: x.hit[x.short].mean()-x.hit[~x.short].mean()).round(3))
" 2>&1 | grep -v Warning
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
df.loc[df.danceability<0,'danceability']=np.nan
def rep(name,m):
    m=m.fillna(False).astype(bool)
    a=df.hit[m]; b=df.hit[~m]
    p=fisher_exact([[a.sum(),(1-a).sum()],[b.sum(),(1-b).sum()]])[1]
    print(f'{name}: n={len(a)} in={a.mean():.3f} else={b.mean():.3f} (n_else={len(b)}) p={p:.4g}')
for t in [180,196,203,212,230]:
    rep(f'dur<={t}', df.duration_sec<=t)
rep('dur<=203 & pop', (df.duration_sec<=203)&(df.genre=='pop'))
rep('dur<=212 & pop', (df.duration_sec<=212)&(df.genre=='pop'))
rep('dur<=212 & hip-hop', (df.duration_sec<=212)&(df.genre=='hip-hop'))
rep('dance>0.77', df.danceability>0.77)
rep('dance>0.77 & dur<=212', (df.danceability>0.77)&(df.duration_sec<=212))
rep('genre electronic & dur>212', (df.genre=='electronic')&(df.duration_sec>212))
rep('electronic', df.genre=='electronic')
rep('genre jazz', df.genre=='jazz')
rep('hip-hop & dance>0.77', (df.genre=='hip-hop')&(df.danceability>0.77))
rep('latin & dance>0.77', (df.genre=='latin')&(df.danceability>0.77))
rep('dance<=0.49', df.danceability<=0.489)
print('missing dance hit rate', df.hit[df.danceability.isna()].mean(), df.danceability.isna().sum())
"
```

### Wrote `hit_analysis.py`

```
"""Reproduce the hit-driver insights in the write-up. Run: python -I hit_analysis.py"""
import numpy as np
import pandas as pd
from scipy.stats import fisher_exact

df = pd.read_csv("songs.csv")
df.loc[df.danceability < 0, "danceability"] = np.nan  # -1.0 is a missing-value sentinel

GROUPS = {
    "duration_sec <= 212": df.duration_sec <= 212,
    "pop & duration_sec <= 212": (df.genre == "pop") & (df.duration_sec <= 212),
    "hip-hop & duration_sec <= 212": (df.genre == "hip-hop") & (df.duration_sec <= 212),
    "danceability > 0.77": df.danceability > 0.77,
    "electronic & duration_sec > 212": (df.genre == "electronic") & (df.duration_sec > 212),
    "genre == jazz": df.genre == "jazz",
}

for name, mask in GROUPS.items():
    mask = mask.fillna(False).astype(bool)
    a, b = df.hit[mask], df.hit[~mask]
    p = fisher_exact([[a.sum(), (1 - a).sum()], [b.sum(), (1 - b).sum()]])[1]
    print(f"{name}: n={len(a)} in={a.mean():.3f} elsewhere={b.mean():.3f} p={p:.2g}")

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_0zllm4f5" && python -I hit_analysis.py
```
