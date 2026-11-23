### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/reviewer_f9_0xcb6" && ls -la && cat codebook.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l songs.csv && head -3 songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/reviewer_f9_0xcb6" && python -I -c "
import pandas as pd
from scipy.stats import chi2_contingency
df=pd.read_csv('songs.csv')
print(df.shape, df.hit.sum(), round(df.hit.mean(),3), df.isna().sum().sum(), df.track_id.duplicated().sum())
print(df.release_month.value_counts().to_dict())
print(df.genre.value_counts().to_dict())
fthr=df.artist_followers.quantile(0.8); print('p80',fthr)
print('min hit playlist', df[df.hit==1].playlist_adds.min())
def g(name,m):
    a=df[m].hit; b=df[~m].hit
    ct=[[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]]
    print(f'{name:14s} n={m.sum():4d} in={a.mean():.3f} else={b.mean():.3f} p={chi2_contingency(ct)[1]:.2g} hits_in={a.sum()}')
g('major',df.major_label==1)
g('fol>=116648.6',df.artist_followers>=116648.6)
g('fol>=p80',df.artist_followers>=fthr)
g('major_hiphop',(df.major_label==1)&(df.genre=='hip-hop'))
g('jazz_elec',df.genre.isin(['jazz','electronic']))
g('dur<=150',df.duration_sec<=150)
g('jan',df.release_month=='Jan')
print(df.groupby('genre').hit.agg(['mean','size']).round(3))
print(df.groupby('release_month').hit.agg(['mean','size']).round(3))
print(df.groupby(['major_label','genre']).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.cut(df.duration_sec,[0,120,150,180,210,240,300,1000])).hit.agg(['mean','size']).round(3))
"
```
