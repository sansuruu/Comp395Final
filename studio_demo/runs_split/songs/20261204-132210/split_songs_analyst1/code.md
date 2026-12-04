### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_mdub0t7j" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_mdub0t7j" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.describe(include='all').T.to_string())
print(df.hit.value_counts(dropna=False))
print(df.genre.value_counts(dropna=False))
print(df['mode'].value_counts(dropna=False))
print(df['key'].value_counts(dropna=False))
print('dup ids', df.track_id.duplicated().sum(), 'dup rows', df.duplicated().sum())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_mdub0t7j" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
print('dance<0',(df.danceability<0).sum(),'dance>1',(df.danceability>1).sum(), 'dance==-1', (df.danceability==-1).sum())
print(df[df.danceability<0].hit.mean(), df[df.danceability>=0].hit.mean())
print(df.sort_values('tempo_bpm').head(5).to_string()); print(df.sort_values('tempo_bpm').tail(3).to_string())
print('dur<60',(df.duration_sec<60).sum())
print(df.groupby('hit')[['danceability','energy','tempo_bpm','duration_sec']].median())
d=df[df.danceability>=0]
print('hit rate overall valid dance', d.hit.mean(), len(d))
print(df.groupby('genre').hit.agg(['mean','size']).sort_values('mean'))
print(df.groupby('mode').hit.agg(['mean','size']))
print(df.groupby('key').hit.agg(['mean','size']).sort_values('mean'))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_mdub0t7j" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
v=df[df.danceability>=0].copy()
print('valid base', v.hit.mean(), len(v))
for c,bins in [('duration_sec',[0,150,180,210,240,270,400]),('tempo_bpm',[0,90,100,110,120,130,140,200]),('energy',[0,.3,.4,.5,.6,.7,.8,1]),('danceability',[-.01,.4,.5,.6,.7,.8,1])]:
    g=v.groupby(pd.cut(v[c],bins)).hit.agg(['mean','size']); print(g.to_string()); print()
print(v.groupby(['genre','mode']).hit.agg(['mean','size']).query('size>=30').to_string())
# dur x energy
print(v.groupby([pd.cut(v.duration_sec,[0,180,240,400]), pd.cut(v.energy,[0,.5,1])]).hit.agg(['mean','size']).to_string())
print(v.groupby([pd.cut(v.duration_sec,[0,180,240,400]), pd.cut(v.danceability,[-.01,.6,1])]).hit.agg(['mean','size']).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_mdub0t7j" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
def m(conds):
    g=pd.Series(True,index=df.index)
    for c,o,v in conds:
        s=df[c]
        g&={'==':s==v,'<=':s<=v,'>=':s>=v,'<':s<v,'>':s>v,'!=':s!=v}[o]
    return g
cands={
 'short':[['duration_sec','<=',180]],
 'short_dance':[['duration_sec','<=',180],['danceability','>=',0.6]],
 'long':[['duration_sec','>',240]],
 'dance_hi':[['danceability','>=',0.7]],
 'hiphop_major':[['genre','==','hip-hop'],['mode','==','major']],
 'hiphop':[['genre','==','hip-hop']],
 'jazz':[['genre','==','jazz']],
 'lowenergy':[['energy','<=',0.3]],
 'indie':[['genre','==','indie']],
 'pop':[['genre','==','pop']],
 'pop_short':[['genre','==','pop'],['duration_sec','<=',180]],
 'hiphop_short':[['genre','==','hip-hop'],['duration_sec','<=',180]],
}
for k,c in cands.items():
    g=m(c); print(k, round(df.hit[g].mean(),3), g.sum(), round(df.hit[~g].mean(),3))
print(df[df.danceability>=0].groupby(pd.cut(df.duration_sec,[0,180,240,400])).hit.mean())
"
```
