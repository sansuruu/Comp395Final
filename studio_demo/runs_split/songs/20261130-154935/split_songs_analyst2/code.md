### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_qn14fjf2" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_qn14fjf2" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.track_id.duplicated().sum(), 'dup ids')
for c in ['genre','release_month','release_day','major_label','featured_artist','explicit','hit']:
    print(df[c].value_counts(dropna=False).to_dict())
print(df.artist_followers.describe())
print((df.artist_followers<0).sum(), 'neg followers')
print(df.playlist_adds.describe())
print(df.hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_qn14fjf2" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
df['big_followers']=(df.artist_followers>=100000).astype(int)
df['fol_q']=pd.qcut(df.artist_followers,4,labels=['Q1','Q2','Q3','Q4'])
for c in ['major_label','featured_artist','explicit','big_followers','fol_q','release_month','release_day','genre']:
    print(df.groupby(c,observed=True).hit.agg(['mean','size']).round(3).to_string()); print()
# pairwise groups
out=[]
cols=['genre','major_label','featured_artist','explicit','release_month','release_day','fol_q']
for i,a in enumerate(cols):
  for b in cols[i+1:]:
    for (va,vb),g in df.groupby([a,b],observed=True):
      if len(g)<40: continue
      rest=df.drop(g.index)
      out.append((a,va,b,vb,len(g),round(g.hit.mean(),3),round(rest.hit.mean(),3)))
o=pd.DataFrame(out,columns=['a','va','b','vb','n','hr','rest']).assign(lift=lambda x:x.hr/x.rest)
print(o.sort_values('lift',ascending=False).head(15).to_string())
print(o.sort_values('lift').head(10).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_qn14fjf2" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import chi2_contingency
import statsmodels.formula.api as smf
df=pd.read_csv('songs.csv')
print('Q4 cutoff', df.artist_followers.quantile(.75), 'Q3',df.artist_followers.quantile(.5))
df['q4']=(df.artist_followers>df.artist_followers.quantile(.75)).astype(int)
df['big']=(df.artist_followers>=100000).astype(int)
for c in ['major_label','featured_artist','explicit','q4','big','genre','release_month','release_day']:
    p=chi2_contingency(pd.crosstab(df[c],df.hit))[1]; print(c,'p=%.4f'%p)
m=smf.logit('hit~major_label+featured_artist+explicit+np.log(artist_followers)+C(genre)+C(release_month)+C(release_day)',df).fit(disp=0)
print(m.summary2().tables[1].round(3).to_string())
g=df[(df.genre=='hip-hop')&(df.major_label==1)]; print('hiphop major n',len(g),g.hit.mean())
print('q4 major', df[(df.q4==1)&(df.major_label==1)].hit.agg(['mean','size']).round(3).tolist(), df[~((df.q4==1)&(df.major_label==1))].hit.mean().round(3))
f=df[(df.q4==1)&(df.featured_artist==1)]; print('q4 feat',len(f),f.hit.mean().round(3), df[~((df.q4==1)&(df.featured_artist==1))].hit.mean().round(3))
print('q4 feat major', df[(df.q4==1)&(df.featured_artist==1)&(df.major_label==1)].hit.agg(['mean','size']).round(3).tolist())
print('q1-2 indep', df[(df.q4==0)&(df.major_label==0)&(df.artist_followers<df.artist_followers.quantile(.5))].hit.agg(['mean','size']).round(3).tolist())
print('q4 indie', df[(df.q4==1)&(df.major_label==0)].hit.agg(['mean','size']).round(3).tolist())
print('q4 by indep/major within', df.groupby(['major_label','q4']).hit.agg(['mean','size']).round(3).to_string())
print('indie+jazz', df[df.genre.isin(['indie','jazz'])].hit.agg(['mean','size']).round(3).tolist(), df[~df.genre.isin(['indie','jazz'])].hit.mean().round(3))
print(df.groupby('genre').hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['genre','q4']).hit.agg(['mean','size']).round(3).unstack().to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_qn14fjf2" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
ops={'==':lambda s,v:s==v,'>':lambda s,v:s>v,'<=':lambda s,v:s<=v}
defs={
 'A':[['major_label','==',1]],
 'B':[['artist_followers','>',82976]],
 'C':[['major_label','==',1],['artist_followers','>',82976]],
 'D':[['featured_artist','==',1],['artist_followers','>',82976]],
 'E':[['genre','==','hip-hop'],['major_label','==',1]],
 'F':[['major_label','==',0],['artist_followers','<=',30348]],
 'G':[['genre','in',['indie','jazz']]],
}
for k,conds in defs.items():
    m=pd.Series(True,index=df.index)
    for c,o,v in conds:
        m&= df[c].isin(v) if o=='in' else ops[o](df[c],v)
    print(k,m.sum(),round(df.hit[m].mean(),3),round(df.hit[~m].mean(),3))
"
```
