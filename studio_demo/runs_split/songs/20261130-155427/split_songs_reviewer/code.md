### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_8h0exml8" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_8h0exml8" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_8h0exml8" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape, df.hit.mean().round(3), df.isna().sum().sum(), df.track_id.duplicated().sum())
print('dance -1:', (df.danceability<0).sum(), 'dance range', df.danceability.min(), df.danceability.max())
print('energy range', df.energy.min(), df.energy.max(), 'dur', df.duration_sec.min(), df.duration_sec.max())
def show(name, m):
    g=df[m]; o=df[~m]
    print(f'{name}: n={len(g)} in={g.hit.mean():.3f} elsewhere={o.hit.mean():.3f}')
show('A1 dur<=176', df.duration_sec<=176)
show('A2 dur>233', df.duration_sec>233)
show('A3 dance>=0.77 (valid only)', (df.danceability>=0.77))
show('A4 pop/hiphop dur<=200', df.genre.isin(['pop','hip-hop'])&(df.duration_sec<=200))
show('A5 jazz/indie', df.genre.isin(['jazz','indie']))
show('B6 major', df.major_label==1)
show('B7 major & fol>=112778', (df.major_label==1)&(df.artist_followers>=112778))
show('B8 major & hiphop', (df.major_label==1)&(df.genre=='hip-hop'))
show('B9 indep & fol<=8429', (df.major_label==0)&(df.artist_followers<=8429))
show('B10 major & explicit', (df.major_label==1)&(df.explicit==1))
show('B11 featured', df.featured_artist==1)
print('quantiles fol 0.8', df.artist_followers.quantile(0.8), 'dur quartiles', df.duration_sec.quantile([.2,.8]).tolist())
print('tempo>=138.5 rate', df[df.tempo_bpm>=138.5].hit.mean().round(3), (df.tempo_bpm>=138.5).sum())
print('expl indep', df[(df.major_label==0)&(df.explicit==1)].hit.mean().round(3), 'expl major within feat', df.groupby(['major_label','featured_artist']).hit.mean().round(3).to_dict())
print(df.groupby('genre').hit.agg(['mean','size']).round(3).to_string())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_8h0exml8" && python -I -c "
import pandas as pd
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
def t(name,m,base=None):
    g=df[m]; o=df[~m] if base is None else df[base & ~m]
    p=fisher_exact([[g.hit.sum(),len(g)-g.hit.sum()],[o.hit.sum(),len(o)-o.hit.sum()]])[1]
    print(f'{name}: n={len(g)} in={g.hit.mean():.3f} elsewhere={o.hit.mean():.3f} (n_else={len(o)}) p={p:.3f}')
valid=df.danceability>=0
t('1 dur<=176', df.duration_sec<=176)
t('2 dur>233', df.duration_sec>233)
t('3 dance>=0.77 valid-elsewhere', df.danceability>=0.77, valid)
t('3 dance>=0.77 all-elsewhere', df.danceability>=0.77)
t('4 pop/hh<=200', df.genre.isin(['pop','hip-hop'])&(df.duration_sec<=200))
t('4b pop/hh all', df.genre.isin(['pop','hip-hop']))
t('5 jazz/indie', df.genre.isin(['jazz','indie']))
t('6 major', df.major_label==1)
t('7 major&fol>=112778', (df.major_label==1)&(df.artist_followers>=112778))
t('7b major&fol>=112778 vs major rest', (df.major_label==1)&(df.artist_followers>=112778), df.major_label==1)
t('8 major&hiphop', (df.major_label==1)&(df.genre=='hip-hop'))
t('8b major&hiphop vs major rest', (df.major_label==1)&(df.genre=='hip-hop'), df.major_label==1)
t('8c indep hiphop', (df.major_label==0)&(df.genre=='hip-hop'))
t('9 indep&fol<=8429', (df.major_label==0)&(df.artist_followers<=8429))
t('10 major&explicit', (df.major_label==1)&(df.explicit==1))
t('10b major&explicit vs major nonexplicit', (df.major_label==1)&(df.explicit==1), df.major_label==1)
t('10c indep explicit vs indep nonexplicit', (df.major_label==0)&(df.explicit==1), df.major_label==0)
t('11 featured', df.featured_artist==1)
t('11b featured within major', (df.major_label==1)&(df.featured_artist==1), df.major_label==1)
t('11c featured within indep', (df.major_label==0)&(df.featured_artist==1), df.major_label==0)
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3))
print('major explicit 2x2'); print(df.groupby(['major_label','explicit']).hit.agg(['mean','size']).round(3))
print('dur<=176 within genre pop/hh vs others'); 
for gname,m in [('pophh',df.genre.isin(['pop','hip-hop'])),('other',~df.genre.isin(['pop','hip-hop']))]:
    s=df[m]; print(gname, s[s.duration_sec<=200].hit.agg(['mean','size']).round(3).tolist(), s[s.duration_sec>200].hit.agg(['mean','size']).round(3).tolist())
print('dur<=176 within major / indep'); 
for mj in [0,1]:
    s=df[df.major_label==mj]; print(mj, s[s.duration_sec<=176].hit.agg(['mean','size']).round(3).tolist(), s[s.duration_sec>176].hit.agg(['mean','size']).round(3).tolist())
"

```
