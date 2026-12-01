### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_qb074ejt" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_qb074ejt" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_qb074ejt" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
print(df.shape, 'dup ids', df.track_id.duplicated().sum(), 'nulls', int(df.isna().sum().sum()))
print('dance<0', (df.danceability<0).sum(), 'dance>1', (df.danceability>1).sum(), 'hit overall', round(df.hit.mean(),4))
print(df.genre.value_counts().to_dict())
print(df.release_month.value_counts().to_dict())
print(df.release_day.value_counts().to_dict())
print('mode', df.groupby('mode').hit.mean().round(3).to_dict())
print('tempo nonpos', (df.tempo_bpm<=0).sum(), 'dur<=0', (df.duration_sec<=0).sum())
df2=df.copy(); df2.loc[df2.danceability<0,'danceability']=np.nan
def rep(name,m,dfx=df):
    m=m.fillna(False).astype(bool)
    a=dfx.hit[m]; b=dfx.hit[~m]
    p=fisher_exact([[a.sum(),(1-a).sum()],[b.sum(),(1-b).sum()]])[1]
    print(f'{name}: n={len(a)} in={a.mean():.3f} else={b.mean():.3f} n_else={len(b)} p={p:.3g}')
print('--- analyst1')
rep('1 dur<=212', df.duration_sec<=212)
rep('2a pop&dur<=212', (df.genre=='pop')&(df.duration_sec<=212))
rep('3a hiphop&dur<=212', (df.genre=='hip-hop')&(df.duration_sec<=212))
rep('4 dance>0.77 (raw)', df.danceability>0.77)
rep('4 dance>0.77 (cleaned)', df2.danceability>0.77, df2)
rep('5 electronic&dur>212', (df.genre=='electronic')&(df.duration_sec>212))
rep('6 jazz', df.genre=='jazz')
print('--- analyst2')
rep('7 major', df.major_label==1)
rep('8 top fol >=113401', df.artist_followers>=113401)
print('fol quintile cut', df.artist_followers.quantile(0.8), df.artist_followers.quantile(0.8, interpolation='higher'))
rep('9 hiphop&major', (df.genre=='hip-hop')&(df.major_label==1))
rep('10 hiphop&explicit', (df.genre=='hip-hop')&(df.explicit==1))
rep('11 major&explicit', (df.major_label==1)&(df.explicit==1))
rep('12 indie|jazz', df.genre.isin(['indie','jazz']))
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_qb074ejt" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
def rep(name,m):
    m=m.astype(bool); a=df.hit[m]; b=df.hit[~m]
    p=fisher_exact([[a.sum(),(1-a).sum()],[b.sum(),(1-b).sum()]])[1]
    print(f'{name}: n={len(a)} in={a.mean():.3f} else={b.mean():.3f} n_else={len(b)} p={p:.3g}')
for t in [180,196,203,212,220,230]: rep(f'dur<={t}', df.duration_sec<=t)
print('dance<0 values', sorted(df.danceability[df.danceability<0].unique()))
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).sort_values('mean',ascending=False).head(6).to_string())
print('indie alone'); rep('indie', df.genre=='indie')
print('jazz alone'); rep('jazz', df.genre=='jazz')
rep('fol>=113401', df.artist_followers>=113401)
print('share fol>=113401', (df.artist_followers>=113401).mean())
rep('dance>0.77 & genre hiphop', (df.danceability>0.77))
print(df.groupby('genre').hit.agg(['mean','size']).round(3).to_string())
print(df.groupby('genre').apply(lambda x: x.hit[x.duration_sec<=212].mean()).round(3).to_string())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_qb074ejt" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
v=df[df.danceability>=0]
g=v.danceability>0.77
print('valid n',len(v),'in',g.sum(), round(v.hit[g].mean(),3), 'else', round(v.hit[~g].mean(),3), (~g).sum())
print('neg rows hit', round(df.hit[df.danceability<0].mean(),3), (df.danceability<0).sum())
"
```
