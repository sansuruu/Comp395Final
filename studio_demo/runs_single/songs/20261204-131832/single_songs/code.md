### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_iv_tk0s7" && ls -la && cat codebook.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_iv_tk0s7" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv', dtype=str, keep_default_na=False)
print(df.shape)
for c in df.columns:
    vc=df[c].value_counts(dropna=False)
    print('==',c,'nunique',df[c].nunique(), 'empty', (df[c].str.strip()=='').sum())
    if df[c].nunique()<40: print(vc.to_dict())
print('dup track_id', df.track_id.duplicated().sum(), 'dup full rows', df.duplicated().sum())
print(df.track_id[~df.track_id.str.match(r'^T\d{5}$')].tolist()[:20])
for c in ['major_label','featured_artist','explicit','hit','artist_followers','danceability','energy','tempo_bpm','duration_sec','playlist_adds']:
    x=pd.to_numeric(df[c],errors='coerce')
    print(c,'nonnum',(x.isna()).sum(), x.describe().round(3).to_dict())
    print('  nonnum vals', df[c][x.isna()].unique()[:10])
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_iv_tk0s7" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.dtypes.to_dict())
print('dance<0',(df.danceability<0).sum(),'dance>1',(df.danceability>1).sum(), df.danceability[df.danceability<0].value_counts().to_dict())
print('tempo<60',(df.tempo_bpm<60).sum(),'tempo>180',(df.tempo_bpm>180).sum())
print(df.tempo_bpm.sort_values().head(12).tolist(), df.tempo_bpm.sort_values().tail(5).tolist())
print(df.duration_sec.sort_values().head(8).tolist())
print(df.playlist_adds.sort_values().tail(8).tolist())
print(df.artist_followers.sort_values().head(5).tolist())
print('hit rate by month', df.groupby('release_month').hit.mean().round(3).to_dict())
print('hit by day', df.groupby('release_day').hit.agg(['mean','size']).round(3).to_dict())
print('genre hit', df.groupby('genre').hit.agg(['mean','size']).round(3))
print('mode hit', df.groupby('mode').hit.agg(['mean','size']).round(3))
print('major', df.groupby('major_label').hit.agg(['mean','size']).round(3))
print('hit playlist', df.groupby('hit').playlist_adds.describe().round(1))
print('pl min by month', df.groupby('release_month').playlist_adds.median())
print('neg-danceability rows'); print(df[df.danceability<0].head(3).to_string())
print(df.groupby(df.danceability<0).hit.agg(['mean','size']))
print('dup features', df.drop(columns=['track_id']).duplicated().sum())
print('followers vs hit', df.groupby(pd.qcut(df.artist_followers,5)).hit.mean().round(3).tolist())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_iv_tk0s7" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
df['dance']=df.danceability.where(df.danceability>=0)
for c in ['featured_artist','explicit']: print(c, df.groupby(c).hit.agg(['mean','size']).round(3).to_dict('index'))
for c in ['energy','dance','tempo_bpm','duration_sec']:
    print(c, df.groupby(pd.qcut(df[c],4,duplicates='drop')).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby('major_label').artist_followers.median())
print(pd.crosstab(df.genre, df.major_label, values=df.hit, aggfunc='mean').round(3))
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3))
print(df[['artist_followers','energy','dance','tempo_bpm','duration_sec','explicit','featured_artist','major_label']].corr(method='spearman').round(2).to_string())
print('hip-hop & explicit', df[(df.genre=='hip-hop')].groupby('explicit').hit.agg(['mean','size']).round(3).to_dict('index'))
print('followers top quintile & major', df[df.artist_followers>=df.artist_followers.quantile(.8)].groupby('major_label').hit.agg(['mean','size']).round(3).to_dict('index'))
print('major & follower bins', df.groupby(['major_label', pd.qcut(df.artist_followers,4)]).hit.agg(['mean','size']).round(3).to_string())
print('energy by genre', df.groupby('genre').energy.mean().round(2).to_dict())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_iv_tk0s7" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
df['dance']=df.danceability.where(df.danceability>=0)
d=df.dropna(subset=['dance'])
print('dance q within major', d.groupby(['major_label',pd.qcut(d.dance,4)]).hit.agg(['mean','size']).round(3).to_string())
print('dance by genre mean', d.groupby('genre').dance.mean().round(2).to_dict())
print('explicit within non-hiphop', df[df.genre!='hip-hop'].groupby('explicit').hit.agg(['mean','size']).round(3).to_dict('index'))
print('explicit within major/indie', df.groupby(['major_label','explicit']).hit.agg(['mean','size']).round(3).to_string())
print('duration within major', df.groupby(['major_label',pd.cut(df.duration_sec,[0,181,227,400])]).hit.agg(['mean','size']).round(3).to_string())
print('followers top q', df[df.artist_followers>df.artist_followers.quantile(.8)].hit.agg(['mean','size']))
print('followers >88023 ', df[df.artist_followers>88023].hit.agg(['mean','size']))
print('followers >88023 & dance top', df[(df.artist_followers>88023)&(d.dance>0.748)].hit.agg(['mean','size']) if False else '')
print('hiphop', df[df.genre=='hip-hop'].hit.agg(['mean','size']))
print('hiphop & not major', df[(df.genre=='hip-hop')&(df.major_label==0)].hit.agg(['mean','size']))
print('hiphop major ', df[(df.genre=='hip-hop')&(df.major_label==1)].hit.agg(['mean','size']))
print('hiphop and dance>.748', d[(d.genre=='hip-hop')&(d.dance>0.748)].hit.agg(['mean','size']))
print('explicit hiphop & big', df[(df.genre=='hip-hop')&(df.explicit==1)&(df.artist_followers>88023)].hit.agg(['mean','size']))
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_iv_tk0s7" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
valid=df.danceability>=0
q75=df.loc[valid,'danceability'].quantile(.75); print('dance q75',q75)
def ev(name, mask, base=None):
    base = pd.Series(True,index=df.index) if base is None else base
    g=df[mask & base]; e=df[~mask & base]
    print(f'{name}: n={len(g)} hit={g.hit.mean():.3f} elsewhere n={len(e)} hit={e.hit.mean():.3f}')
ev('major', df.major_label==1)
ev('followers>88023', df.artist_followers>88023)
ev('hiphop', df.genre=='hip-hop')
ev('dance>0.748 (valid)', df.danceability>0.748, valid)
ev('dur<=181', df.duration_sec<=181)
ev('indie/jazz', df.genre.isin(['indie','jazz']))
ev('featured', df.featured_artist==1)
ev('major & followers>88023', (df.major_label==1)&(df.artist_followers>88023))
ev('hiphop & explicit', (df.genre=='hip-hop')&(df.explicit==1))
# within-label checks for dance and duration already done; check combined
ev('dance>0.748 & dur<=181', (df.danceability>0.748)&(df.duration_sec<=181), valid)
print(df.genre.isin(['indie','jazz']).sum())
"

```
