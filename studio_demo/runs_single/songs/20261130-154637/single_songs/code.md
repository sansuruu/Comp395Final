### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_nqzksyy4" && ls -la && cat codebook.md && wc -l songs.csv && head -5 songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_nqzksyy4" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv', dtype=str, keep_default_na=False)
print(df.shape)
for c in df.columns:
    vc=df[c].value_counts(dropna=False)
    print('==',c,'nunique',df[c].nunique(),'empty',(df[c].str.strip()=='').sum())
    if df[c].nunique()<=25: print(vc.to_dict())
    else: print(df[c].head(3).tolist())
print('dup track_id', df.track_id.duplicated().sum(), 'full dup rows', df.duplicated().sum())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_nqzksyy4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
print(df.describe().T.to_string())
print(df.dtypes.to_string())
for c in ['danceability','energy','tempo_bpm','duration_sec','artist_followers','playlist_adds']:
    s=df[c]; q1,q3=s.quantile([.25,.75]); iqr=q3-q1
    print(c,'nan',s.isna().sum(),'out of IQR fence',((s<q1-3*iqr)|(s>q3+3*iqr)).sum(), 'zeros',(s==0).sum())
print(df.sort_values('tempo_bpm').head(4)[['track_id','tempo_bpm']].to_string())
print(df.sort_values('tempo_bpm').tail(4)[['track_id','tempo_bpm']].to_string())
print(df.sort_values('duration_sec').head(4)[['track_id','duration_sec','genre']].to_string())
print(df.sort_values('duration_sec').tail(4)[['track_id','duration_sec','genre']].to_string())
print(df.sort_values('artist_followers').tail(5)[['track_id','artist_followers','hit']].to_string())
print(df.groupby('hit')['playlist_adds'].describe().to_string())
print(df.groupby('hit')[['artist_followers','energy','danceability']].mean().to_string())
print(pd.crosstab(df.release_day, df.release_month).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_nqzksyy4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
neg=df[df.danceability<0]
print('neg dance',len(neg), neg.danceability.unique()[:5], 'hit rate neg',neg.hit.mean(), neg.genre.value_counts().to_dict())
print('dance>1',(df.danceability>1).sum())
d=df[df.danceability>=0]
print('overall',df.hit.mean(), 'excl neg dance', d.hit.mean())
for c in ['genre','major_label','featured_artist','explicit','mode','key','release_month','release_day']:
    g=df.groupby(c).hit.agg(['mean','size']).round(3); print(g.to_string())
df['fol_q']=pd.qcut(df.artist_followers,5,labels=False)
print(df.groupby('fol_q').hit.agg(['mean','size']).round(3).to_string())
for c in ['energy','danceability','tempo_bpm','duration_sec']:
    dd=d if c=='danceability' else df
    q=pd.qcut(dd[c],5,duplicates='drop')
    print(c); print(dd.groupby(q,observed=True).hit.agg(['mean','size']).round(3).to_string())
print('corr with hit (excl neg dance):'); print(d[['major_label','artist_followers','featured_artist','explicit','danceability','energy','tempo_bpm','duration_sec','playlist_adds','hit']].corr()['hit'].round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_nqzksyy4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
df.loc[df.danceability<0,'danceability']=np.nan
print(df[['major_label','artist_followers','duration_sec','danceability','explicit','featured_artist']].corr().round(2).to_string())
print(pd.crosstab(df.genre, df.major_label, values=df.hit, aggfunc='mean').round(3).to_string())
print(df.groupby('genre')[['duration_sec','danceability','artist_followers']].mean().round(1).to_string())
print('followers by major', df.groupby('major_label').artist_followers.median().to_dict())
for t in [50000,100000,200000,500000]:
    g=df[df.artist_followers>t]; print('fol>',t,round(g.hit.mean(),3),len(g), 'rest',round(df[df.artist_followers<=t].hit.mean(),3))
df['fb']=pd.cut(df.artist_followers,[0,10000,50000,200000,1e9])
print(pd.crosstab(df.fb, df.major_label, values=df.hit, aggfunc='mean').round(3).to_string())
print(pd.crosstab(df.fb, df.major_label).to_string())
d=df.dropna(subset=['danceability'])
print('dance>=0.75', round(d[d.danceability>=0.75].hit.mean(),3), (d.danceability>=0.75).sum(), 'rest', round(d[d.danceability<0.75].hit.mean(),3))
print('dance>=0.75 within major 0', round(d[(d.danceability>=0.75)&(d.major_label==0)].hit.mean(),3), ((d.danceability>=0.75)&(d.major_label==0)).sum(), round(d[(d.danceability<0.75)&(d.major_label==0)].hit.mean(),3))
print('dance>=0.75 within major 1', round(d[(d.danceability>=0.75)&(d.major_label==1)].hit.mean(),3), round(d[(d.danceability<0.75)&(d.major_label==1)].hit.mean(),3))
print('dur<=175 by genre'); print(df.assign(s=df.duration_sec<=175).pivot_table(index='genre',columns='s',values='hit',aggfunc='mean').round(3).to_string())
print('dur<=175 within major', df.groupby(['major_label', df.duration_sec<=175]).hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_nqzksyy4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
df.loc[df.danceability<0,'danceability']=np.nan
ops={'==':lambda s,v:s==v,'>=':lambda s,v:s>=v,'<=':lambda s,v:s<=v,'>':lambda s,v:s>v,'<':lambda s,v:s<v}
def mask(conds):
    m=pd.Series(True,index=df.index)
    for c,o,v in conds: m&=ops[o](df[c],v)
    return m
cands={
 'major':[['major_label','==',1]],
 'fol200k':[['artist_followers','>',200000]],
 'dance075':[['danceability','>=',0.75]],
 'dur175':[['duration_sec','<=',175]],
 'hiphop':[['genre','==','hip-hop']],
 'feat':[['featured_artist','==',1]],
 'explicit':[['explicit','==',1]],
 'maj_dur175':[['major_label','==',1],['duration_sec','<=',175]],
 'maj_dance':[['major_label','==',1],['danceability','>=',0.75]],
 'indie_fol200':[['major_label','==',0],['artist_followers','>',200000]],
}
for k,c in cands.items():
    m=mask(c); print(k, 'n',m.sum(),'hit_in',round(df.hit[m].mean(),3),'hit_else',round(df.hit[~m].mean(),3), 'n_else', (~m).sum())
# control checks
m=mask([['major_label','==',1]])
print('dance within follower bands (maj 0):')
for lo,hi in [(0,50000),(50000,1e9)]:
    s=(df.artist_followers>lo)&(df.artist_followers<=hi)
    a=df[s&(df.danceability>=0.75)].hit; b=df[s&(df.danceability<0.75)].hit
    print(lo,hi,round(a.mean(),3),len(a),round(b.mean(),3),len(b))
print('explicit within major', df.groupby(['major_label','explicit']).hit.agg(['mean','size']).round(3).to_string())
print('feat within major', df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3).to_string())
print('dance valid count', df.danceability.notna().sum())
"
```
