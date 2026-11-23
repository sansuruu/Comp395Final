### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_n6_05clo" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_n6_05clo" && python -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.isna().sum().sum()); print(df.hit.mean())
print(df.describe().T)
for c in ['genre','major_label','featured_artist','explicit','mode','release_month','release_day']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3))
print(df.track_id.duplicated().sum())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_n6_05clo" && python -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
num=['artist_followers','danceability','energy','tempo_bpm','duration_sec','playlist_adds']
for c in num:
    print(c, df.groupby('hit')[c].median().round(3).to_dict())
df['fol_q']=pd.qcut(df.artist_followers,5,labels=False)
print(df.groupby('fol_q').hit.agg(['mean','size']).round(3))
print(df.groupby(pd.qcut(df.playlist_adds,5)).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.qcut(df.energy,5)).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.qcut(df.danceability,5)).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.cut(df.duration_sec,[0,150,180,210,240,270,400])).hit.agg(['mean','size']).round(3))
print(df.groupby(pd.cut(df.tempo_bpm,[0,100,120,140,200])).hit.agg(['mean','size']).round(3))
print(df.groupby(['major_label','genre']).hit.agg(['mean','size']).round(3))
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3))
print(df.groupby(['major_label','explicit']).hit.agg(['mean','size']).round(3))
print(df.groupby(['major_label','fol_q']).hit.agg(['mean','size']).round(3))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_n6_05clo" && python -c "
import pandas as pd, numpy as np
from sklearn.tree import DecisionTreeClassifier, export_text
df=pd.read_csv('songs.csv')
print(df[df.hit==1].playlist_adds.min(), df[df.hit==0].playlist_adds.max())
pre=df.drop(columns=['track_id','playlist_adds','hit'])
X=pd.get_dummies(pre,columns=['genre','key','mode','release_month','release_day'],drop_first=False).astype(float)
t=DecisionTreeClassifier(max_depth=3,min_samples_leaf=60,random_state=0).fit(X,df.hit)
print(export_text(t,feature_names=list(X.columns)))
print('leaf-level mean by tree printed above')
print('tree acc', t.score(X,df.hit))
" 2>&1 | tail -60
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/analyst_n6_05clo" && python -c "
import pandas as pd, numpy as np
from scipy.stats import chi2_contingency, fisher_exact
df=pd.read_csv('songs.csv')
fthr=df.artist_followers.quantile(0.8); print('fol p80',fthr)
print('playlist>1181 hits', df[df.playlist_adds>1181].hit.agg(['sum','size']).tolist())
groups={
 'major':df.major_label==1,
 'fol_top20':df.artist_followers>=fthr,
 'indie_feat':(df.major_label==0)&(df.featured_artist==1),
 'jazz_elec':df.genre.isin(['jazz','electronic']),
 'major_hiphop':(df.major_label==1)&(df.genre=='hip-hop'),
 'major_explicit':(df.major_label==1)&(df.explicit==1),
 'short_le150':df.duration_sec<=150,
 'short_le180':df.duration_sec<=180,
 'jan':df.release_month=='Jan',
 'major_fol_top20':(df.major_label==1)&(df.artist_followers>=fthr),
 'dance_top20':df.danceability>=df.danceability.quantile(0.8),
}
for k,m in groups.items():
    a=df[m].hit; b=df[~m].hit
    ct=[[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]]
    print(f'{k:16s} n={m.sum():4d} in={a.mean():.3f} else={b.mean():.3f} p={chi2_contingency(ct)[1]:.2g} sum={a.sum()}')
print(df[df.genre.isin(['jazz','electronic'])].hit.agg(['mean','size']))
print(df[df.genre.isin(['jazz','electronic'])&(df.major_label==1)].hit.agg(['mean','size']))
"
```
