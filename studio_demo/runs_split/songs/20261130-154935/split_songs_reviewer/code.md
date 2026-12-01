### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_0g6r_cfj" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_0g6r_cfj" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_0g6r_cfj" && python -I -c "
import pandas as pd
from scipy.stats import fisher_exact
df=pd.read_csv('songs.csv')
print('rows',len(df),'hits',df.hit.sum(),'rate',round(df.hit.mean(),4),'dup',df.track_id.duplicated().sum(),'na',int(df.isna().sum().sum()))
print('dance<0',(df.danceability<0).sum(),'dance>1',(df.danceability>1).sum(),'tempo<60',(df.tempo_bpm<60).sum())
print('quartiles followers', df.artist_followers.quantile([.25,.5,.75]).tolist())
print('release_day', df.release_day.value_counts().to_dict())
print('genres', df.genre.value_counts().to_dict())
G={
 '1 dur<=180':(df.duration_sec<=180),
 '2 dur<=180 & dance>0.6':(df.duration_sec<=180)&(df.danceability>0.6),
 '3 pop & dur<=180':(df.genre=='pop')&(df.duration_sec<=180),
 '4 energy<=0.3':(df.energy<=0.3),
 '5 dur>240':(df.duration_sec>240),
 '6 tempo<80':(df.tempo_bpm<80),
 '7 major==1':(df.major_label==1),
 '8 followers>82976':(df.artist_followers>82976),
 '9 major & fol>82976':(df.major_label==1)&(df.artist_followers>82976),
 '10 feat & fol>82976':(df.featured_artist==1)&(df.artist_followers>82976),
 '11 hiphop & major':(df.genre=='hip-hop')&(df.major_label==1),
 '12 indep & fol<=30348':(df.major_label==0)&(df.artist_followers<=30348),
}
for k,m in G.items():
    g=df[m]; e=df[~m]
    p=fisher_exact([[g.hit.sum(),len(g)-g.hit.sum()],[e.hit.sum(),len(e)-e.hit.sum()]])[1]
    print(f'{k:28s} n={len(g):4d} in={g.hit.mean():.3f} n_else={len(e):4d} else={e.hit.mean():.3f} p={p:.2g}')
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_0g6r_cfj" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.groupby('genre').agg(med_dur=('duration_sec','median'),n=('hit','size')).to_string())
t=df.groupby(['genre',df.duration_sec<=180]).hit.agg(['mean','size']).unstack()
print(t.round(3).to_string())
print('dance values <0:', sorted(df.loc[df.danceability<0,'danceability'].unique())[:5], df.loc[df.danceability<0,'danceability'].min(), (df.danceability==-1).sum())
print('tempo<60 min', df.tempo_bpm.min(), 'n<60', (df.tempo_bpm<60).sum())
print('dance valid rest rate (>=0, not in dur group):')
v=df[df.danceability>=0]
g=v[(v.duration_sec<=180)&(v.danceability>0.6)]; e=v[~((v.duration_sec<=180)&(v.danceability>0.6))]
print(round(g.hit.mean(),3),len(g),round(e.hit.mean(),3),len(e))
"

```
