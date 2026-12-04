### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_fon4hmim" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_fon4hmim" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_fon4hmim" && python -I -c "
import pandas as pd
from scipy import stats
df = pd.read_csv('songs.csv', dtype={'key': str})
print(df.shape, df.track_id.duplicated().sum(), df.isna().sum().sum())
print('overall hit', round(df.hit.mean(),4))
def cmp(name, m, base=None, ref=None):
    b = df if base is None else base
    mm = m.reindex(b.index).fillna(False).astype(bool)
    ins = b.loc[mm,'hit']; out = b.loc[~mm,'hit']
    tab=[[ins.sum(),len(ins)-ins.sum()],[out.sum(),len(out)-out.sum()]]
    p=stats.fisher_exact(tab)[1]
    print(f'{name}: n={len(ins)} in={ins.mean():.4f} else={out.mean():.4f} nelse={len(out)} p={p:.4g}')
v = df[df.danceability>=0]
print('dance -1 n', (df.danceability<0).sum(), 'hit', round(df[df.danceability<0].hit.mean(),4), 'tempo<60', (df.tempo_bpm<60).sum(), 'tempo>180', (df.tempo_bpm>180).sum())
print('A1-1', ); cmp('1 dur<=210', df.duration_sec<=210)
cmp('2 pop/hh dur<=200', (df.duration_sec<=200)&df.genre.isin(['pop','hip-hop']))
cmp('2 pop/hh dur<=200 vs all other', (df.duration_sec<=200)&df.genre.isin(['pop','hip-hop']))
cmp('2b pop/hh all dur', df.genre.isin(['pop','hip-hop']))
cmp('3 dance>=0.77', v.danceability>=0.77, base=v)
cmp('4 dance>=.77 & dur<=200', (v.danceability>=0.77)&(v.duration_sec<=200), base=v)
cmp('5 indie/jazz', df.genre.isin(['indie','jazz']))
cmp('6 major', df.major_label==1)
cmp('7 fol>=113401', df.artist_followers>=113401)
cmp('8 hiphop major', (df.genre=='hip-hop')&(df.major_label==1))
cmp('9 explicit major', (df.explicit==1)&(df.major_label==1))
cmp('10 indep fol<=20680', (df.major_label==0)&(df.artist_followers<=20680))
cmp('11 jazz', df.genre=='jazz')
print('followers quantiles', df.artist_followers.quantile([.2,.4,.6,.8]).round(0).tolist(), 'median', df.artist_followers.median(), 'max', df.artist_followers.max())
print('genre counts', df.genre.value_counts().to_dict())
print('jazz n', (df.genre=='jazz').sum(), 'indie n', (df.genre=='indie').sum())
print(df.groupby('genre').hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_fon4hmim" && python -I -c "
import pandas as pd
from scipy import stats
df = pd.read_csv('songs.csv', dtype={'key': str})
def r(m, b=None):
    b = df if b is None else b
    s=b[m.reindex(b.index)]; o=b[~m.reindex(b.index)]
    return f'n={len(s)} in={s.hit.mean():.3f} else={o.hit.mean():.3f} nelse={len(o)}'
print('== duration within genre')
for g in ['pop','hip-hop','other']:
    gm = df.genre.isin(['pop','hip-hop']) if g=='other' else df.genre==g
    if g=='other': gm = ~df.genre.isin(['pop','hip-hop'])
    b=df[gm]
    print(g, 'dur<=210', r(b.duration_sec<=210, b), '| dur<=200', r(b.duration_sec<=200,b))
print('== hip-hop major vs other')
hh=df.genre=='hip-hop'; mj=df.major_label==1
print('hiphop major vs non-major hiphop', r(mj, df[hh]))
print('major non-hiphop vs non-major non-hiphop', r(mj, df[~hh]))
print('hiphop major vs major non-hiphop', 'n',(hh&mj).sum(), round(df[hh&mj].hit.mean(),3), 'vs', round(df[mj&~hh].hit.mean(),3), 'n', (mj&~hh).sum())
print('== explicit within major / within all')
print('explicit within major', r(df.explicit==1, df[mj]))
print('explicit within indie', r(df.explicit==1, df[~mj]))
print('== major within follower quintile')
q = pd.qcut(df.artist_followers,5,labels=False)
for k in range(5):
    b=df[q==k]; print(k, 'major', round(b[b.major_label==1].hit.mean(),3), (b.major_label==1).sum(), 'indep', round(b[b.major_label==0].hit.mean(),3), (b.major_label==0).sum())
print('== followers within major label')
print('big follower within major', r(df.artist_followers>=113401, df[mj]))
print('big follower within indie', r(df.artist_followers>=113401, df[~mj]))
print('indep <=20680 share', round(((df.major_label==0)&(df.artist_followers<=20680)).sum()/1500,3), 'share <=20680', round((df.artist_followers<=20680).mean(),3))
print('indep <=20680 vs indep >20680', round(df[(df.major_label==0)&(df.artist_followers<=20680)].hit.mean(),3), round(df[(df.major_label==0)&(df.artist_followers>20680)].hit.mean(),3))
print('== genre/dur/dance confounds')
print('corr dur-dance', round(df.duration_sec.corr(df.danceability),3), 'corr major-fol spearman', round(df[['major_label','artist_followers']].corr('spearman').iloc[0,1],3))
print('release_month', df.release_month.value_counts().to_dict())
print('indie+jazz dur<=210 share', round(df[df.genre.isin(['indie','jazz'])].duration_sec.le(210).mean(),3))
print('jazz/indie ratio', round(df[df.genre=='jazz'].hit.mean()/df[df.genre!='jazz'].hit.mean(),3), round(df[df.genre=='indie'].hit.mean(),3))
print('jazz vs others (ratio)', round(df[df.genre=='jazz'].hit.mean()/df[df.genre!='jazz'].hit.mean(),3))
print('dance>=0.77 within genre share', df[df.danceability>=0.77].genre.value_counts().to_dict())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_fon4hmim" && python -I -c "
import pandas as pd
from scipy import stats
df = pd.read_csv('songs.csv', dtype={'key': str})
mj = df.major_label==1
t=[[df[mj&(df.explicit==1)].hit.sum(), (mj&(df.explicit==1)).sum()-df[mj&(df.explicit==1)].hit.sum()],[df[mj&(df.explicit==0)].hit.sum(), (mj&(df.explicit==0)).sum()-df[mj&(df.explicit==0)].hit.sum()]]
print('explicit within major table', t, 'p', round(stats.fisher_exact(t)[1],4))
v=df[df.danceability>=0]
print('dance>=0.77 p within valid', round(stats.fisher_exact([[v[v.danceability>=0.77].hit.sum(), (v.danceability>=0.77).sum()-v[v.danceability>=0.77].hit.sum()],[v[v.danceability<0.77].hit.sum(), (v.danceability<0.77).sum()-v[v.danceability<0.77].hit.sum()]])[1],5))
print('valid else rate', round(v[v.danceability<0.77].hit.mean(),3), 'ratio', round(v[v.danceability>=0.77].hit.mean()/v[v.danceability<0.77].hit.mean(),2))
print('overall explicit-major else rate (other major)', round(df[mj&(df.explicit==0)].hit.mean(),3))
"
```
