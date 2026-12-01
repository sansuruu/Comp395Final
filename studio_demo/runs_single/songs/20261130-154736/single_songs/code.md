### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_rb07_o69" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv && python --version
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_rb07_o69" && mkdir -p ../single_songs_scripts_x1 && cat > ../single_songs_scripts_x1/profile.py <<'EOF'
import pandas as pd, sys
pd.set_option('display.width', 200)
df = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False)
print(df.shape)
for c in df.columns:
    s = df[c]
    blanks = (s.str.strip()=='').sum()
    print('\n==', c, '| blanks:', blanks, '| unique:', s.nunique())
    num = pd.to_numeric(s, errors='coerce')
    nonnum = s[num.isna() & (s.str.strip()!='')]
    if len(nonnum)==0 and num.notna().sum()>0:
        print(num.describe().round(3).to_dict())
    else:
        vc = s.value_counts(dropna=False)
        print(vc.head(30).to_dict())
        if len(nonnum): print('non-numeric examples:', nonnum.value_counts().head(15).to_dict())
print('\nduplicate track_id:', df.track_id.duplicated().sum())
print('full-row duplicates:', df.duplicated().sum())
print('dup rows excluding id:', df.drop(columns='track_id').duplicated().sum())
EOF
python -I ../single_songs_scripts_x1/profile.py songs.csv 2>&1 | head -300
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_rb07_o69" && cat > ../single_songs_scripts_x1/checks.py <<'EOF'
import pandas as pd, numpy as np, sys
pd.set_option('display.width', 220); pd.set_option('display.max_columns', 30)
df = pd.read_csv(sys.argv[1])
print('danceability <0:', (df.danceability<0).sum(), ' ==-1:', (df.danceability==-1).sum(), ' >1:', (df.danceability>1).sum())
print(df[df.danceability<0].head(10).to_string())
print('danceability==0:', (df.danceability==0).sum(), ' energy in [0,1] ok:', df.energy.between(0,1).all())
print('\nhit by danceability bins'); print(df.groupby(pd.cut(df.danceability,[-2,-0.0001,0.2,0.4,0.6,0.8,1])).hit.agg(['mean','size']))
print('\ntempo <60:', (df.tempo_bpm<60).sum(), ' >180:', (df.tempo_bpm>180).sum())
print(df[df.tempo_bpm<60].to_string())
print('\nduration <120:', (df.duration_sec<120).sum(), ' >300:', (df.duration_sec>300).sum())
print('\nrelease_day x hit'); print(df.groupby('release_day').agg(n=('hit','size'), hit=('hit','mean'), playlist_med=('playlist_adds','median'), major=('major_label','mean')).round(3))
print('\nrelease_month x hit'); print(df.groupby('release_month').agg(n=('hit','size'), hit=('hit','mean')).round(3))
print('\nplaylist_adds non-integer?', (df.playlist_adds % 1 != 0).sum(), ' zero:', (df.playlist_adds==0).sum())
print('\nhit by playlist_adds quantile'); print(df.groupby(pd.qcut(df.playlist_adds,10)).hit.agg(['mean','size']).round(3))
print('\nartist_followers <1000:', (df.artist_followers<1000).sum())
print('\nfeatured x explicit x hit'); print(df.groupby(['genre']).agg(n=('hit','size'),hit=('hit','mean')).round(3))
EOF
python -I ../single_songs_scripts_x1/checks.py songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_rb07_o69" && cat > ../single_songs_scripts_x1/explore.py <<'EOF'
import pandas as pd, numpy as np, sys
pd.set_option('display.width', 220); pd.set_option('display.max_columns', 30)
df = pd.read_csv(sys.argv[1])
print('track ids sequential:', (df.track_id == ['T%05d'%i for i in range(1,3001)]).all())
print('hit=1 playlist_adds min:', df.loc[df.hit==1,'playlist_adds'].min(), ' hit=0 max:', df.loc[df.hit==0,'playlist_adds'].max())
df['dance_ok'] = df.danceability.where(df.danceability>=0)
df['lf'] = np.log10(df.artist_followers)
print('\nOVERALL hit rate', round(df.hit.mean(),4))
for c in ['genre','major_label','featured_artist','explicit','key','mode','release_month','release_day']:
    print('\n', df.groupby(c).hit.agg(['mean','size']).round(3).to_string())
print('\nfollowers quantiles'); print(df.groupby(pd.qcut(df.artist_followers,8)).hit.agg(['mean','size']).round(3).to_string())
for c in ['dance_ok','energy','tempo_bpm','duration_sec']:
    print('\n', c, 'by quintile'); print(df.groupby(pd.qcut(df[c],5)).hit.agg(['mean','size']).round(3).to_string())
print('\ncorr with hit:'); print(df[['major_label','featured_artist','explicit','dance_ok','energy','tempo_bpm','duration_sec','lf']].corrwith(df.hit).round(3))
EOF
python -I ../single_songs_scripts_x1/explore.py songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_rb07_o69" && cat > ../single_songs_scripts_x1/confound.py <<'EOF'
import pandas as pd, numpy as np, sys
pd.set_option('display.width', 220); pd.set_option('display.max_columns', 30)
df = pd.read_csv(sys.argv[1])
df['dance_ok'] = df.danceability.where(df.danceability>=0)
print('followers top-eighth by major:'); df['fq']=pd.qcut(df.artist_followers,4,labels=['q1','q2','q3','q4'])
print(pd.crosstab(df.fq, df.major_label))
print(df.groupby(['fq','major_label']).hit.agg(['mean','size']).round(3).to_string())
print('\nmajor by genre'); print(df.groupby('genre').major_label.mean().round(3).to_string())
print('\nduration x major'); print(df.groupby([pd.cut(df.duration_sec,[0,175,212,250,400]),'major_label']).hit.agg(['mean','size']).round(3).to_string())
print('\ndance x major'); print(df.groupby([pd.cut(df.dance_ok,[0,0.6,0.771,1.0]),'major_label']).hit.agg(['mean','size']).round(3).to_string())
print('\ndance mean by genre'); print(df.groupby('genre').dance_ok.mean().round(3).to_string())
print('\nduration mean by genre'); print(df.groupby('genre').duration_sec.mean().round(1).to_string())
print('\nlog followers vs major, dance, duration corr:'); print(np.corrcoef(np.log10(df.artist_followers), df.major_label)[0,1].round(3), df[['dance_ok','duration_sec','major_label']].corr().round(3))
try:
    import statsmodels.formula.api as smf
    d = df[df.dance_ok.notna()].copy(); d['lf']=np.log10(d.artist_followers)
    m = smf.logit('hit ~ major_label + lf + dance_ok + duration_sec + featured_artist + explicit + C(genre) + tempo_bpm + energy', data=d).fit(disp=0)
    print(m.summary2().tables[1].round(3).to_string())
except Exception as e: print('statsmodels missing or failed:', e)
EOF
python -I ../single_songs_scripts_x1/confound.py songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_rb07_o69" && cat > ../single_songs_scripts_x1/verify.py <<'EOF'
import pandas as pd, numpy as np, sys
pd.set_option('display.width', 220)
df = pd.read_csv(sys.argv[1])
print('danceability >=0 min:', df.loc[df.danceability>=0,'danceability'].min(), ' count in (-1,0):', ((df.danceability>-1)&(df.danceability<0)).sum())
def g(mask, name):
    inn = df[mask]; out = df[~mask]
    print(f"{name}: n={len(inn)} hit_in={inn.hit.mean():.3f} hit_out={out.hit.mean():.3f} | majorLabel0 in/out={df[mask&(df.major_label==0)].hit.mean():.3f}/{df[~mask&(df.major_label==0)].hit.mean():.3f} (n={len(df[mask&(df.major_label==0)])}) | majorLabel1 in/out={df[mask&(df.major_label==1)].hit.mean():.3f}/{df[~mask&(df.major_label==1)].hit.mean():.3f} (n={len(df[mask&(df.major_label==1)])})")
g(df.major_label==1, 'major_label==1')
for t in [50000,88000,100000,150000]: g(df.artist_followers>=t, f'followers>={t}')
for t in [0.7,0.75,0.8]: g(df.danceability>t, f'dance>{t}')
for t in [175,180,200]: g(df.duration_sec<=t, f'dur<={t}')
g(df.genre=='hip-hop','hip-hop')
g(df.genre.isin(['indie','jazz']),'indie|jazz')
g(df.featured_artist==1,'featured')
g((df.major_label==1)&(df.artist_followers>=88000),'major & followers>=88000')
g((df.major_label==1)&(df.danceability>0.75),'major & dance>0.75')
EOF
python -I ../single_songs_scripts_x1/verify.py songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_rb07_o69" && mkdir -p analysis && mv ../single_songs_scripts_x1/*.py analysis/ && rmdir ../single_songs_scripts_x1 && cat > analysis/final.py <<'EOF'
import pandas as pd, numpy as np, json, sys
df = pd.read_csv('songs.csv')
# Cleaning: danceability -1.0 is a sentinel for missing -> NaN; playlist_adds is post-outcome -> excluded from insights
df['danceability_clean'] = df.danceability.where(df.danceability >= 0)
df.to_csv('songs_clean.csv', index=False)
OPS = {'==': lambda s,v: s==v, '!=': lambda s,v: s!=v, '<': lambda s,v: s<v, '<=': lambda s,v: s<=v,
       '>': lambda s,v: s>v, '>=': lambda s,v: s>=v, 'in': lambda s,v: s.isin(v)}
def mask(group, d):
    m = pd.Series(True, index=d.index)
    for col, op, val in group: m &= OPS[op](d[col], val)
    return m
# Use the file's own column names; danceability is the raw column, so the -1 rows fail every '>' test.
groups = {
 'major': ([['major_label','==',1]], "Songs released on a major label hit at about twice the rate of independent releases."),
 'followers': ([['artist_followers','>=',88000]], "Songs by artists with 88,000 or more followers (roughly the top quarter) hit at about 2.5 times the rate of smaller artists."),
 'major_followers': ([['major_label','==',1],['artist_followers','>=',88000]], "Major-label songs by artists with 88,000+ followers are the highest-yield screen, hitting at close to 3 times the baseline."),
 'dance': ([['danceability','>',0.75]], "Songs with danceability above 0.75 hit at nearly twice the rate of less danceable songs."),
 'short': ([['duration_sec','<=',175]], "Songs 175 seconds or shorter hit more often than longer songs."),
 'hiphop': ([['genre','==','hip-hop']], "Hip-hop songs hit at nearly twice the baseline rate."),
 'indiejazz': ([['genre','in',['indie','jazz']]], "Indie and jazz songs rarely hit, at about a third of the baseline rate."),
}
base = df.hit.mean()
print('baseline', round(base,4))
out=[]
for k,(g,s) in groups.items():
    m = mask(g, df)
    hin, hout = df.hit[m].mean(), df.hit[~m].mean()
    # elsewhere excluding the danceability sentinel rows (danceability unknown)
    valid = df.danceability >= 0
    hout_valid = df.hit[(~m)&valid].mean() if any(c[0]=='danceability' for c in g) else hout
    print(f"{k}: n={m.sum()} in={hin:.4f} out={hout:.4f} out_valid={hout_valid:.4f}")
    out.append({'statement': s, 'group': g, 'hit_rate_in_group': round(hin,3), 'hit_rate_elsewhere': round(hout,3), 'n_in_group': int(m.sum())})
print(json.dumps({'insights': out}, indent=1))
EOF
python -I analysis/final.py
```

### Wrote `results.json`

```
{"insights": [
  {"statement": "Songs released on a major label hit at about twice the rate of independent releases.",
   "group": [["major_label", "==", 1]],
   "hit_rate_in_group": 0.208, "hit_rate_elsewhere": 0.094, "n_in_group": 1087},
  {"statement": "Songs by artists with 88,000 or more followers (roughly the top quarter) hit at about 2.5 times the rate of smaller artists.",
   "group": [["artist_followers", ">=", 88000]],
   "hit_rate_in_group": 0.245, "hit_rate_elsewhere": 0.098, "n_in_group": 751},
  {"statement": "Major-label songs by artists with 88,000+ followers hit at about 2.6 times the rate of all other songs, making this the strongest screen here.",
   "group": [["major_label", "==", 1], ["artist_followers", ">=", 88000]],
   "hit_rate_in_group": 0.287, "hit_rate_elsewhere": 0.110, "n_in_group": 429},
  {"statement": "Songs with danceability above 0.75 hit at nearly twice the rate of less danceable songs.",
   "group": [["danceability", ">", 0.75]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.114, "n_in_group": 699},
  {"statement": "Songs 175 seconds or shorter hit more often than longer songs.",
   "group": [["duration_sec", "<=", 175]],
   "hit_rate_in_group": 0.187, "hit_rate_elsewhere": 0.122, "n_in_group": 616},
  {"statement": "Hip-hop songs hit at nearly twice the baseline rate.",
   "group": [["genre", "==", "hip-hop"]],
   "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.116, "n_in_group": 633},
  {"statement": "Indie and jazz songs rarely hit, at about a third of the rate of other songs.",
   "group": [["genre", "in", ["indie", "jazz"]]],
   "hit_rate_in_group": 0.056, "hit_rate_elsewhere": 0.150, "n_in_group": 486}
],
"data_issues": [
  {"column": "danceability", "issue": "127 rows hold -1.0, outside the 0-1 range and most likely a missing-value code; I set them to missing in songs_clean.csv and kept them out of the danceability group, though they remain in the comparison rate (which shifts it by about 0.002)."},
  {"column": "playlist_adds", "issue": "Counted through December 31, 2025, long after the 8-week chart window, so it is an outcome-side measure that almost separates hits (no song with 1,190 or fewer adds is a hit); I excluded it from every insight and it must not be used as a predictor."},
  {"column": "tempo_bpm", "issue": "33 songs are below 60 BPM (minimum 34.9), which is implausible for most of these genres and likely reflects half-tempo tracking errors; I kept the values but used tempo in no insight, since its effect is weak."}
]}

```
