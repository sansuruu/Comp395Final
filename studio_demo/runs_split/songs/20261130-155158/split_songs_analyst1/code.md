### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst1_t5th7z6q" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst1_t5th7z6q" && python -c "
import pandas as pd
df=pd.read_csv('songs.csv', dtype=str, keep_default_na=False)
print(df.shape)
for c in df.columns:
    vc=df[c].value_counts(dropna=False)
    print(c, 'nunique', df[c].nunique(), 'blank', (df[c].str.strip()=='').sum())
print(df.genre.value_counts().to_string())
print(df['key'].value_counts().to_string())
print(df['mode'].value_counts().to_string())
print(df['hit'].value_counts().to_string())
print('dup track_id', df.track_id.duplicated().sum(), 'dup rows', df.duplicated().sum())
for c in ['danceability','energy','tempo_bpm','duration_sec']:
    s=pd.to_numeric(df[c], errors='coerce')
    print(c, 'nonnum', (s.isna()&(df[c]!='')).sum(), df[c][s.isna()].unique()[:10], s.describe().to_dict())
"
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst1_t5th7z6q" && python -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
print('dance<0',(df.danceability<0).sum(), 'dance==-1', (df.danceability==-1).sum(), 'dance>1',(df.danceability>1).sum())
print(df[df.danceability<0].head(8).to_string())
print(df.groupby('genre').hit.agg(['mean','size']).round(3).to_string())
print(df.groupby('mode').hit.agg(['mean','size']).round(3).to_string())
print(df.groupby('key').hit.agg(['mean','size']).round(3).sort_values('mean').to_string())
d=df[df.danceability>=0]
for c,b in [('duration_sec',[0,150,180,210,240,270,400]),('tempo_bpm',[0,90,100,110,120,130,140,160,250]),('danceability',[-2,0.3,0.5,0.6,0.7,0.8,1.1]),('energy',[0,0.3,0.45,0.6,0.75,0.9,1.1])]:
    g=pd.cut(d[c],b)
    print(d.groupby(g,observed=True).hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst1_t5th7z6q" && python -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
print('hit rate among dance==-1:', df[df.danceability==-1].hit.mean())
d=df[df.danceability>=0].copy()
print('clean n', len(d), 'base', d.hit.mean().round(3))
conds={
 'dur<=180':d.duration_sec<=180,
 'dur>210':d.duration_sec>210,
 'dur<=210':d.duration_sec<=210,
 'dance>=0.7':d.danceability>=0.7,
 'dance<0.5':d.danceability<0.5,
 'energy<0.3':d.energy<0.3,
 'energy 0.3-0.75':(d.energy>0.3)&(d.energy<=0.75),
 'tempo>=140':d.tempo_bpm>=140,
 'tempo<100':d.tempo_bpm<100,
 'major':d['mode']=='major',
 'key A or A#':d.key.isin(['A','A#']),
 'genre pop':d.genre=='pop',
 'genre hip-hop':d.genre=='hip-hop',
 'genre latin':d.genre=='latin',
 'genre indie/jazz':d.genre.isin(['indie','jazz']),
}
for k,m in conds.items():
    a=d[m].hit; b=d[~m].hit
    odds,p=fisher_exact([[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]])
    print(f'{k:20s} n={m.sum():4d} in={a.mean():.3f} out={b.mean():.3f} p={p:.2g}')
print()
# pairwise
res=[]
ks=list(conds)
for i in range(len(ks)):
  for j in range(i+1,len(ks)):
    m=conds[ks[i]]&conds[ks[j]]
    if m.sum()<60: continue
    a=d[m].hit; b=d[~m].hit
    odds,p=fisher_exact([[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]])
    res.append((p,ks[i],ks[j],m.sum(),a.mean(),b.mean()))
for r in sorted(res)[:12]: print(r[0].__format__('.2g'), r[1],'&',r[2], 'n=',r[3], 'in=%.3f out=%.3f'%(r[4],r[5]))
"
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_songs_analyst1_t5th7z6q" && python -c "
import pandas as pd
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
G={
'dur<=210':df.duration_sec<=210,
'dur>270':df.duration_sec>270,
'pop&dur<=180':(df.genre=='pop')&(df.duration_sec<=180),
'hiphop&dur<=210':(df.genre=='hip-hop')&(df.duration_sec<=210),
'indie|jazz':df.genre.isin(['indie','jazz']),
'energy<0.3':df.energy<0.3,
'dance>=0.7 (valid)':(df.danceability>=0.7),
'dance>=0.7&dur<=210':(df.danceability>=0.7)&(df.duration_sec<=210),
'energy .3-.75&dur<=210':(df.energy>0.3)&(df.energy<=0.75)&(df.duration_sec<=210),
}
for k,m in G.items():
    a=df[m].hit; b=df[~m].hit
    _,p=fisher_exact([[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]])
    print(f'{k:24s} n={m.sum():4d} hits={a.sum():3d} in={a.mean():.3f} elsewhere={b.mean():.3f} p={p:.2g}')
print(df.groupby('genre').duration_sec.median())
print(df[df.duration_sec<=210].groupby('genre').hit.mean().round(3).to_string())
print(df[df.duration_sec>210].groupby('genre').hit.mean().round(3).to_string())
"
```
