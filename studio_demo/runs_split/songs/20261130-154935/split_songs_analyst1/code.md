### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_cy8qpj7t" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_cy8qpj7t" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.dtypes); print(df.isna().sum()); print(df.describe(include='all').T.to_string())
print(df.track_id.duplicated().sum(), df.duplicated().sum())
print(df.genre.value_counts(dropna=False).to_string())
print(df['key'].value_counts(dropna=False).to_string())
print(df['mode'].value_counts(dropna=False).to_string())
print(df.hit.value_counts(dropna=False).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_cy8qpj7t" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print((df.danceability<0).sum(), (df.danceability>1).sum(), df.loc[df.danceability<0,['track_id','genre','danceability','hit']].to_string())
print(df.loc[df.danceability<0].hit.mean())
print((df.tempo_bpm<60).sum(), (df.tempo_bpm>180).sum())
print(df.loc[df.tempo_bpm<60,['track_id','genre','tempo_bpm','hit']].to_string())
print(df.loc[df.duration_sec<100,['track_id','genre','duration_sec','hit']].to_string())
print(df.groupby('genre').hit.agg(['mean','size']).to_string())
print(df.groupby('hit')[['danceability','energy','tempo_bpm','duration_sec']].median().to_string())
print(df.groupby('hit')[['danceability','energy','tempo_bpm','duration_sec']].mean().to_string())
print(df.genre.unique())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_cy8qpj7t" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
d=df[df.danceability>=0].copy()
print('base valid dance', len(d), d.hit.mean())
d['dur']=pd.cut(df.duration_sec,[0,150,180,210,240,270,400])
df['dur']=pd.cut(df.duration_sec,[0,150,180,210,240,270,400])
print(df.groupby('dur',observed=True).hit.agg(['mean','size']).to_string())
df['tem']=pd.cut(df.tempo_bpm,[0,80,100,120,140,160,250])
print(df.groupby('tem',observed=True).hit.agg(['mean','size']).to_string())
print(df.groupby('mode').hit.agg(['mean','size']).to_string())
print(df.groupby('key').hit.agg(['mean','size']).sort_values('mean').to_string())
d['dan']=pd.cut(d.danceability,[0,0.4,0.5,0.6,0.7,0.8,1])
print(d.groupby('dan',observed=True).hit.agg(['mean','size']).to_string())
df['en']=pd.cut(df.energy,[0,0.3,0.45,0.6,0.75,0.9,1])
print(df.groupby('en',observed=True).hit.agg(['mean','size']).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_cy8qpj7t" && python -I -c "
import pandas as pd, numpy as np
from scipy import stats
df=pd.read_csv('songs.csv')
d=df[df.danceability>=0].copy()
print('corr dur-genre'); print(df.groupby('genre').duration_sec.median().to_string())
print(stats.chi2_contingency(pd.crosstab(df.key,df.hit))[1], stats.chi2_contingency(pd.crosstab(df['mode'],df.hit))[1])
print('dur<=180 overall', df[df.duration_sec<=180].hit.agg(['mean','size']).tolist(), 'rest', df[df.duration_sec>180].hit.mean())
print(df.groupby(df.duration_sec<=180).hit.agg(['mean','size']).to_string())
print(df.groupby(['genre',df.duration_sec<=180]).hit.agg(['mean','size']).unstack().to_string())
print(d.groupby(['genre',d.danceability>0.6]).hit.agg(['mean','size']).unstack().to_string())
print('dance>0.6 & dur<=180:', d[(d.danceability>0.6)&(d.duration_sec<=180)].hit.agg(['mean','size']).tolist())
print('dance>0.6 & dur>180:', d[(d.danceability>0.6)&(d.duration_sec>180)].hit.agg(['mean','size']).tolist())
print(d.groupby(['genre']).danceability.median().to_string())
print('energy<=0.3', df[df.energy<=0.3].hit.agg(['mean','size']).tolist(), 'rest', df[df.energy>0.3].hit.mean())
print('tempo<80', df[df.tempo_bpm<80].hit.agg(['mean','size']).tolist())
print('tempo<80 & energy<0.3', df[(df.tempo_bpm<80)&(df.energy<=0.3)].hit.agg(['mean','size']).tolist())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_cy8qpj7t" && python -I -c "
import pandas as pd, numpy as np
from scipy import stats
df=pd.read_csv('songs.csv')
def rep(name,mask):
    g=df[mask]; e=df[~mask]
    p=stats.fisher_exact([[g.hit.sum(),len(g)-g.hit.sum()],[e.hit.sum(),len(e)-e.hit.sum()]])[1]
    print(f'{name}: in={g.hit.mean():.4f} n={len(g)} elsewhere={e.hit.mean():.4f} n_else={len(e)} p={p:.2g}')
rep('dur<=180', df.duration_sec<=180)
rep('dur<=180 & dance>0.6', (df.duration_sec<=180)&(df.danceability>0.6))
rep('pop & dur<=180', (df.genre=='pop')&(df.duration_sec<=180))
rep('hiphop & dur<=180', (df.genre=='hip-hop')&(df.duration_sec<=180))
rep('energy<=0.3', df.energy<=0.3)
rep('dance>0.7', df.danceability>0.7)
rep('dance<=0.4 valid', (df.danceability>=0)&(df.danceability<=0.4))
rep('tempo<80', df.tempo_bpm<80)
rep('dur>240', df.duration_sec>240)
rep('dur<=180 & energy>0.3', (df.duration_sec<=180)&(df.energy>0.3))
rep('dur<=180 & dance>0.6 & energy>0.3', (df.duration_sec<=180)&(df.danceability>0.6)&(df.energy>0.3))
print(df[(df.duration_sec<=180)&(df.danceability>0.6)].genre.value_counts().to_string())
"
```
