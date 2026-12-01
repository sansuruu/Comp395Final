### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_6444kbs4" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_6444kbs4" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv',dtype=str,keep_default_na=False)
print(df.shape)
for c in df.columns:
    vc=df[c].value_counts(dropna=False)
    print(c, df[c].nunique(), (df[c]=='').sum(), vc.head(15).to_dict() if df[c].nunique()<40 else df[c].sample(8,random_state=1).tolist())
print('dup track_id', df.track_id.duplicated().sum())
print(df[df.duplicated(keep=False)].head())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_6444kbs4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
print(df.dtypes.to_dict())
f=df.artist_followers
print(f.describe().to_dict()); print('neg',(f<0).sum(),'zero',(f==0).sum())
print(f.quantile([.9,.95,.99,.999]).to_dict())
print(df.hit.mean())
for c in ['major_label','featured_artist','explicit','release_month','release_day','genre']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string()); print()
df['fq']=pd.qcut(f,5,duplicates='drop')
print(df.groupby('fq',observed=True).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_6444kbs4" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import chi2_contingency, fisher_exact
df=pd.read_csv('songs.csv')
def rate(m): return round(df.loc[m,'hit'].mean(),3), int(m.sum())
for c in ['release_month','release_day','explicit','featured_artist','genre']:
    t=pd.crosstab(df[c],df.hit); print(c, 'p=',round(chi2_contingency(t)[1],4))
big=df.artist_followers>=112778
print('big followers',rate(big),'rest',rate(~big))
print('big&major',rate(big&(df.major_label==1)),'big&indie',rate(big&(df.major_label==0)))
print('hiphop major+feat',rate((df.genre=='hip-hop')&(df.major_label==1)&(df.featured_artist==1)))
print('hiphop major',rate((df.genre=='hip-hop')&(df.major_label==1)))
print('major', rate(df.major_label==1), 'nonmajor', rate(df.major_label==0))
print('major&feat',rate((df.major_label==1)&(df.featured_artist==1)))
print('major&!explicit',rate((df.major_label==1)&(df.explicit==0)),'major&explicit',rate((df.major_label==1)&(df.explicit==1)))
print('major&followers>=112778', rate((df.major_label==1)&big), 'major&<', rate((df.major_label==1)&~big))
print('nonmajor&big', rate((df.major_label==0)&big))
print('nonmajor&followers<8430', rate((df.major_label==0)&(df.artist_followers<8430)))
print('Jan',rate(df.release_month=='Jan'),'Feb-Jun rest',rate(df.release_month!='Jan'))
print('jazz',rate(df.genre=='jazz'),'indie',rate(df.genre=='indie'))
print('thu',rate(df.release_day=='Thu'))
print('pop major feat',rate((df.genre=='pop')&(df.major_label==1)&(df.featured_artist==1)))
print('latin major',rate((df.genre=='latin')&(df.major_label==1)))
print('country major',rate((df.genre=='country')&(df.major_label==1)))
print('hiphop explicit', rate((df.genre=='hip-hop')&(df.explicit==1)), rate((df.genre=='hip-hop')&(df.explicit==0)))
print('nonmajor followers>=112778', rate((df.major_label==0)&big))
print(pd.crosstab([df.major_label],[df.artist_followers>=112778], values=df.hit, aggfunc='mean').round(3))
print(df.groupby(['major_label']).artist_followers.median())
print(df.groupby('hit').artist_followers.median())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_6444kbs4" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
def g(conds):
    m=pd.Series(True,index=df.index)
    for c,op,v in conds:
        s=df[c]
        m&={'==':s==v,'!=':s!=v,'<':s<v,'<=':s<=v,'>':s>v,'>=':s>=v,'in':s.isin(v)}[op]
    return m
groups={
 'major':[['major_label','==',1]],
 'big':[['artist_followers','>=',100000]],
 'major_big':[['major_label','==',1],['artist_followers','>=',100000]],
 'hh_major':[['genre','==','hip-hop'],['major_label','==',1]],
 'feat':[['featured_artist','==',1]],
 'hh_explicit':[['genre','==','hip-hop'],['explicit','==',1]],
 'jazz':[['genre','==','jazz']],
 'nonmajor_small':[['major_label','==',0],['artist_followers','<',8430]],
 'nonmajor_small2':[['major_label','==',0],['artist_followers','<',10000]],
 'ind_small':[['major_label','==',0],['artist_followers','<=',10000]],
}
for k,c in groups.items():
    m=g(c); print(k, round(df.hit[m].mean(),3), int(m.sum()), 'else', round(df.hit[~m].mean(),3))
print(df.artist_followers.quantile([.2,.8]).to_dict())
print('nonmajor <10000', df.hit[(df.major_label==0)&(df.artist_followers<10000)].agg(['mean','size']).to_dict())
print('hh+expl vs hh non', df.hit[(df.genre=='hip-hop')&(df.explicit==0)].mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_6444kbs4" && python -I -c "
import pandas as pd, operator as o
df=pd.read_csv('songs.csv')
OPS={'==':o.eq,'!=':o.ne,'<':o.lt,'<=':o.le,'>':o.gt,'>=':o.ge}
def g(conds):
    m=pd.Series(True,index=df.index)
    for c,op,v in conds:
        m&= df[c].isin(v) if op=='in' else OPS[op](df[c],v)
    return m
groups={
 'major':[['major_label','==',1]],
 'big':[['artist_followers','>=',100000]],
 'major_big':[['major_label','==',1],['artist_followers','>=',100000]],
 'hh_major':[['genre','==','hip-hop'],['major_label','==',1]],
 'feat':[['featured_artist','==',1]],
 'hh_explicit':[['genre','==','hip-hop'],['explicit','==',1]],
 'jazz':[['genre','==','jazz']],
 'nonmajor_small':[['major_label','==',0],['artist_followers','<',8430]],
 'nonmajor_lt10k':[['major_label','==',0],['artist_followers','<',10000]],
}
for k,c in groups.items():
    m=g(c); print(k, round(df.hit[m].mean(),3), int(m.sum()), 'else', round(df.hit[~m].mean(),3))
print(df.artist_followers.quantile([.2,.8]).to_dict())
"
```
