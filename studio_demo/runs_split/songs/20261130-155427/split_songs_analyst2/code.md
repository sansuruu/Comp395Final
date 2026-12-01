### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_d9xzn2b7" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_d9xzn2b7" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.duplicated().sum(), df.track_id.duplicated().sum())
for c in ['genre','major_label','featured_artist','explicit','release_month','release_day','hit']:
    print(df[c].value_counts(dropna=False).to_dict())
print(df.artist_followers.describe())
print((df.artist_followers<0).sum())
print(df.groupby('release_month').hit.agg(['mean','size']))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_d9xzn2b7" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
for c in ['major_label','featured_artist','explicit','release_day','genre']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string()); print()
df['fol_bin']=pd.qcut(df.artist_followers,5)
print(df.groupby('fol_bin',observed=True).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.groupby(['major_label','explicit']).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.groupby(['genre','release_day']).hit.size().unstack().fillna(0).astype(int).to_string())
print(df.groupby(['genre','release_day']).hit.mean().unstack().round(2).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_d9xzn2b7" && python -I -c "
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
def test(name,mask):
    g=df[mask]; o=df[~mask]
    t=[[g.hit.sum(),len(g)-g.hit.sum()],[o.hit.sum(),len(o)-o.hit.sum()]]
    p=fisher_exact(t)[1]
    print(f'{name}: in={g.hit.mean():.3f} n={len(g)} out={o.hit.mean():.3f} p={p:.2g}')
test('major',df.major_label==1)
test('major & hiphop',(df.major_label==1)&(df.genre=='hip-hop'))
test('fol>=112778',df.artist_followers>=112778)
test('major & explicit',(df.major_label==1)&(df.explicit==1))
test('major & not explicit',(df.major_label==1)&(df.explicit==0))
test('featured',df.featured_artist==1)
test('featured & major',(df.featured_artist==1)&(df.major_label==1))
test('Thu',df.release_day=='Thu')
test('Fri',df.release_day=='Fri')
test('Jan',df.release_month=='Jan')
test('Apr',df.release_month=='Apr')
test('expl',df.explicit==1)
test('indep major & fol>=112778',(df.major_label==1)&(df.artist_followers>=112778))
test('no major & fol>=112778',(df.major_label==0)&(df.artist_followers>=112778))
test('no major & fol<8430',(df.major_label==0)&(df.artist_followers<8430))
print(df[df.major_label==1].hit.mean(), df[(df.major_label==0)].hit.mean())
print(df[(df.major_label==0)&(df.featured_artist==1)].hit.mean(), df[(df.major_label==0)&(df.featured_artist==0)].hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_d9xzn2b7" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
G={
'A':(df.major_label==1),
'B':(df.major_label==1)&(df.artist_followers>=112778),
'C':(df.major_label==1)&(df.genre=='hip-hop'),
'D':(df.major_label==0)&(df.artist_followers<=8429),
'E':(df.featured_artist==1)&(df.major_label==0),
'F':(df.major_label==1)&(df.explicit==1),
}
for k,m in G.items(): print(k, round(df[m].hit.mean(),3), m.sum(), round(df[~m].hit.mean(),3))
print(df.artist_followers.quantile(0.8))
print(df.groupby('major_label').artist_followers.median())
print(df.genre.value_counts().min())
"
```
