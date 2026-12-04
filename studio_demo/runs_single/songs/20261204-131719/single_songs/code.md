### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && ls -la && cat codebook.md && wc -l songs.csv && head -5 songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv',dtype=str,keep_default_na=False)
print(df.shape)
for c in df.columns:
    vc=df[c].value_counts(dropna=False)
    print('==',c,'nunique',df[c].nunique(),'blank',(df[c].str.strip()=='').sum())
    if df[c].nunique()<=30: print(vc.to_dict())
print('dup track_id',df.track_id.duplicated().sum(), 'full dup rows', df.duplicated().sum())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.describe(percentiles=[.001,.01,.5,.99,.999]).T.to_string())
print(df.dtypes.to_string())
print('nulls',df.isna().sum().sum())
print('followers<=0',(df.artist_followers<=0).sum(),'playlist<0',(df.playlist_adds<0).sum())
print('tempo<=0',(df.tempo_bpm<=0).sum(),'dur<=0',(df.duration_sec<=0).sum())
print(df.sort_values('playlist_adds').tail(8).to_string())
print(df.sort_values('artist_followers').tail(5).to_string())
print(df.sort_values('duration_sec').tail(5)[['track_id','duration_sec','hit']].to_string())
print(df.sort_values('tempo_bpm').tail(5)[['track_id','tempo_bpm','hit']].to_string())
print(df.groupby('hit')[['playlist_adds','artist_followers']].describe().T.to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
print('dance -1:',(df.danceability<0).sum(), df.loc[df.danceability<0,'hit'].mean(), 'hit rate normal', df.loc[df.danceability>=0,'hit'].mean())
d=df[df.danceability>=0]
print('n clean',len(d))
print('overall',df.hit.mean())
for c in ['genre','major_label','featured_artist','explicit','mode','release_month','release_day','key']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string()); print()
for c in ['artist_followers','danceability','energy','tempo_bpm','duration_sec']:
    x=d if c=='danceability' else df
    q=pd.qcut(x[c],5,duplicates='drop')
    print(x.groupby(q,observed=True).hit.agg(['mean','size']).round(3).to_string()); print()
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
df['ftier']=pd.qcut(df.artist_followers,5,labels=False)
print('major by follower tier'); print(df.groupby(['ftier','major_label']).hit.agg(['mean','size']).round(3).unstack().to_string())
print('followers by major', df.groupby('major_label').artist_followers.median())
print('genre mix by major'); print(pd.crosstab(df.genre,df.major_label,normalize='columns').round(3).to_string())
d=df[df.danceability>=0].copy()
d['dtier']=pd.qcut(d.danceability,3,labels=False)
print('dance tier by ftier'); print(d.groupby(['ftier','dtier']).hit.mean().round(3).unstack().to_string())
print('dance by major'); print(d.groupby(['major_label','dtier']).hit.agg(['mean','size']).round(3).unstack().to_string())
print('hiphop', df.assign(hh=df.genre=='hip-hop').groupby(['hh','major_label']).hit.agg(['mean','size']).round(3).to_string())
print('short dur', df.assign(s=df.duration_sec<=180).groupby(['s','major_label']).hit.agg(['mean','size']).round(3).to_string())
print('dur by ftier'); print(df.groupby('ftier').duration_sec.mean().round(1).to_string())
print(df.groupby('genre').danceability.apply(lambda s:(s<0).sum()).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
df['ftier']=pd.qcut(df.artist_followers,5,labels=False)
def ev(name,m):
    g=df[m]; e=df[~m]
    print(f'{name}: in={g.hit.mean():.3f} n={len(g)} else={e.hit.mean():.3f} n_else={len(e)} ratio={g.hit.mean()/e.hit.mean():.2f}')
ev('major',df.major_label==1)
ev('fol>113411',df.artist_followers>113411)
ev('hh&major',(df.genre=='hip-hop')&(df.major_label==1))
ev('dance>0.771',df.danceability>0.771)
ev('dur<=180',df.duration_sec<=180)
ev('indie/jazz',df.genre.isin(['indie','jazz']))
ev('explicit',df.explicit==1)
ev('featured',df.featured_artist==1)
ev('major&fol top',(df.major_label==1)&(df.artist_followers>113411))
# within-stratum checks
for nm,m in [('dance>0.771',df.danceability>0.771),('dur<=180',df.duration_sec<=180),('explicit',df.explicit==1),('featured',df.featured_artist==1),('fol top',df.artist_followers>113411)]:
    s=df.assign(m=m).groupby(['major_label']).apply(lambda x: pd.Series({'in':x[x.m].hit.mean(),'out':x[~x.m].hit.mean(),'n_in':x.m.sum()}))
    print(nm); print(s.round(3).to_string())
# followers top within major label
d=df[df.danceability>=0]
print('dance>0.771 valid-only else', d[d.danceability<=0.771].hit.mean(), len(d[d.danceability>0.771]))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
m=df.genre.isin(['indie','jazz'])
print(df.assign(m=m).groupby('major_label').apply(lambda x: pd.Series({'in':x[x.m].hit.mean(),'out':x[~x.m].hit.mean(),'n_in':x.m.sum()})).round(3).to_string())
print(df.assign(m=m).groupby(pd.qcut(df.artist_followers,5,labels=False)).apply(lambda x: pd.Series({'in':x[x.m].hit.mean(),'out':x[~x.m].hit.mean(),'n_in':x.m.sum()})).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && cat > analysis.py <<'EOF'
import json
import pandas as pd

df = pd.read_csv("songs.csv")
OPS = {"==": lambda s, v: s == v, "!=": lambda s, v: s != v, "<": lambda s, v: s < v,
       "<=": lambda s, v: s <= v, ">": lambda s, v: s > v, ">=": lambda s, v: s >= v,
       "in": lambda s, v: s.isin(v)}

def mask(group):
    m = pd.Series(True, index=df.index)
    for col, op, val in group:
        m &= OPS[op](df[col], val)
    return m

specs = [
    ("Major-label releases hit about twice as often as independent releases, and the gap persists within every artist-follower tier.",
     [["major_label", "==", 1]]),
    ("Songs by artists with more than 113,411 followers (the top fifth) hit at about 2.6 times the rate of all other songs.",
     [["artist_followers", ">", 113411]]),
    ("Hip-hop songs released on a major label hit at the highest rate of any genre-label combination.",
     [["genre", "==", "hip-hop"], ["major_label", "==", 1]]),
    ("Songs with danceability above 0.771 (top fifth of valid values) hit more than 1.8 times as often as the rest.",
     [["danceability", ">", 0.771]]),
    ("Songs 180 seconds or shorter hit about 1.5 times as often as longer songs, in both major and independent releases.",
     [["duration_sec", "<=", 180]]),
    ("Indie and jazz songs hit at barely a third of the rate of all other genres, and the gap holds at every artist-follower tier.",
     [["genre", "in", ["indie", "jazz"]]]),
]
insights = []
for stmt, group in specs:
    m = mask(group)
    insights.append({
        "statement": stmt,
        "group": group,
        "hit_rate_in_group": round(float(df.loc[m, "hit"].mean()), 3),
        "hit_rate_elsewhere": round(float(df.loc[~m, "hit"].mean()), 3),
        "n_in_group": int(m.sum()),
    })

data_issues = [
    {"column": "danceability", "issue": "127 rows hold -1, which is outside the 0-1 range and looks like a missing-value code; I excluded them from danceability-based groups' analysis (their hit rate, 14%, is near baseline) and did not treat -1 as a real value."},
    {"column": "playlist_adds", "issue": "Counted through Dec 31 2025, so it is a post-release outcome that accumulates after the 8-week hit window and would leak the answer; I excluded it from all predictors and insights."},
    {"column": "hit", "issue": "Defined as reaching the Top 200 within 8 weeks, but playlist_adds is measured over a much longer window; hit and playlist_adds are both outcomes, not signing-time inputs."},
    {"column": "release_day", "issue": "Friday holds 39% of releases (1,172 of 3,000) versus about 10% for each other day; this matches a typical Friday release pattern, so I kept it as recorded but did not draw conclusions from it."},
    {"column": "artist_followers", "issue": "Strongly skewed (median 32k, max 4.2M) and correlated with major_label; I checked the major-label and follower effects within each other's strata so neither is credited for the other."},
    {"column": None, "issue": "Checked for nulls, duplicate track_id values, duplicate rows, out-of-range categoricals and impossible numerics (zero or negative followers, tempo, duration); none found beyond the danceability sentinel."},
]

out = {"insights": insights, "data_issues": data_issues}
with open("insights.json", "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
EOF
python -I analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).sort_values('mean',ascending=False).head(6).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_5khovy6w" && python -I - <<'EOF'
import re
s=open("analysis.py").read()
s=s.replace("I excluded them from danceability-based groups' analysis (their hit rate, 14%, is near baseline) and did not treat -1 as a real value.",
 "the danceability group's condition (>0.771) excludes them, and they are not treated as real values; they still appear in the hit_rate_elsewhere pool, where their 14% hit rate barely moves the 11.7% baseline.")
s=s.replace("this matches a typical Friday release pattern, so I kept it as recorded but did not draw conclusions from it.",
 "it may reflect a release-day policy rather than a data error, so I kept it as recorded and used it in no insight.")
open("analysis.py","w").write(s)
EOF
python -I analysis.py > /dev/null && python -I -c "
import json;d=json.load(open('insights.json'));print(len(d['insights']),len(d['data_issues']))" && cat > report.md <<'EOF'
# What makes a song a hit? (2025 releases, n = 3,000)

Overall hit rate: 13.5%. Full analysis: `analysis.py`; numbers: `insights.json`.

Data issues handled: `danceability` sentinel -1 (127 rows); `playlist_adds` is a post-release outcome, excluded from all insights; `release_day` Friday concentration noted but unused; followers and major label checked against each other.
EOF
ls
```
