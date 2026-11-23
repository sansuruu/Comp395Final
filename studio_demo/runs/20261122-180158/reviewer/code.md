### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/reviewer_1a36xqmu" && ls -la && cat codebook.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l songs.csv && head -3 songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/reviewer_1a36xqmu" && python -I -c "
import pandas as pd
pd.set_option('display.width',200)
df=pd.read_csv('songs.csv')
print(df.shape, df.isna().sum().sum(), df.track_id.duplicated().sum(), 'dup')
print('dance -1:', (df.danceability<0).sum(), 'out-of-range>1:', (df.danceability>1).sum())
def show(name,m):
    g=df[m]; o=df[~m]
    print(f'{name:40s} n={len(g):4d} hit_in={g.hit.mean():.3f} hit_out={o.hit.mean():.3f} hits_in={g.hit.sum()}')
show('major & fol>116648', (df.major_label==1)&(df.artist_followers>116648))
show('indep & fol<=22522', (df.major_label==0)&(df.artist_followers<=22522))
show('hiphop & major', (df.genre=='hip-hop')&(df.major_label==1))
show('explicit & major', (df.explicit==1)&(df.major_label==1))
show('jazz', df.genre=='jazz')
show('dur<=150', df.duration_sec<=150)
show('jan', df.release_month=='Jan')
show('major', df.major_label==1)
print(df.groupby('genre').hit.agg(['mean','size']).round(3).sort_values('mean').to_string())
print(df.release_month.value_counts().to_dict())
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['major_label',pd.cut(df.artist_followers,[0,22522,116648,1e9])]).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.cut(df.duration_sec,[0,150,180,210,240,1000])).hit.agg(['mean','size']).round(3))
print(df.groupby('genre').duration_sec.median().round(0).to_dict())
print(df.groupby('explicit').hit.agg(['mean','size']).round(3))
print(df.groupby('major_label').hit.agg(['mean','size']).round(3))
print('playlist_adds vs hit:', df.groupby('hit').playlist_adds.agg(['min','max']).to_dict())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/reviewer_1a36xqmu" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
for t in [120,135,140,150,160,170,180]:
    m=df.duration_sec<=t; print('dur<=',t, m.sum(), round(df.loc[m,'hit'].mean(),3), round(df.loc[~m,'hit'].mean(),3))
print('dur<=150 by major', df[df.duration_sec<=150].groupby('major_label').hit.agg(['mean','size']).round(3).to_dict())
print('dur<=150 by genre', df[df.duration_sec<=150].genre.value_counts().to_dict())
# short vs long within genre
s=df.groupby(['genre',df.duration_sec<=150]).hit.agg(['mean','size']).round(3); print(s.to_string())
print('explicit within major: ', df[df.major_label==1].groupby('explicit').hit.agg(['mean','size']).round(3).to_dict())
print('hiphop within major: ', df[df.major_label==1].assign(hh=lambda d:d.genre=='hip-hop').groupby('hh').hit.agg(['mean','size']).round(3).to_dict())
print('major & big, vs major small/mid:', df[df.major_label==1].assign(b=lambda d:d.artist_followers>116648).groupby('b').hit.agg(['mean','size']).round(3).to_dict())
from math import comb
def p_ge(k,n,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
print('p short', p_ge(27,87,0.123))
print('p jan', p_ge(49,249,0.122))
print('p hiphop major', p_ge(34,111,0.12))
print('p explicit major within', p_ge(38,146,0.187))
print('playlist overlap: hits with adds<1180', ((df.hit==1)&(df.playlist_adds<1180)).sum(), 'nonhits >1180', ((df.hit==0)&(df.playlist_adds>1180)).sum())
"

```
