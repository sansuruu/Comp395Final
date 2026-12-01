### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs__gzipvi8" && ls -la && cat codebook.md && echo ---- && head -5 songs.csv && wc -l songs.csv && python -c "import pandas, numpy; print(pandas.__version__)"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs__gzipvi8" && mkdir -p ../single_songs_analysis_scripts 2>/dev/null; cat > ../single_songs_analysis_scripts/profile.py <<'EOF'
import pandas as pd, numpy as np
pd.set_option('display.width',200); pd.set_option('display.max_columns',50)
df = pd.read_csv('songs.csv', dtype=str, keep_default_na=False)
print(df.shape)
for c in df.columns:
    s = df[c]
    print(f"\n== {c}: blanks={(s.str.strip()=='').sum()} unique={s.nunique()}")
    if s.nunique() <= 30:
        print(s.value_counts(dropna=False).to_dict())
    else:
        num = pd.to_numeric(s, errors='coerce')
        bad = s[num.isna() & (s.str.strip()!='')]
        print("non-numeric:", bad.unique()[:20], "count", len(bad))
        print(num.describe().to_dict())
print("dup track_id:", df.track_id.duplicated().sum(), "dup full rows:", df.duplicated().sum())
print("whitespace/case issues:", {c:(df[c]!=df[c].str.strip()).sum() for c in df.columns})
EOF
python -I ../single_songs_analysis_scripts/profile.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs__gzipvi8" && cat > ../single_songs_analysis_scripts/check.py <<'EOF'
import pandas as pd, numpy as np
pd.set_option('display.width',200); pd.set_option('display.max_columns',50)
df = pd.read_csv('songs.csv')
print("danceability<0:", (df.danceability<0).sum(), "rows:\n", df[df.danceability<0])
print("danceability<=0:", (df.danceability<=0).sum(), " energy out of [0,1]:", ((df.energy<0)|(df.energy>1)).sum())
print("tempo<40:", (df.tempo_bpm<40).sum(), df.loc[df.tempo_bpm<40, ['track_id','tempo_bpm','genre']].to_string())
print("duration<90:", (df.duration_sec<90).sum())
print(df.loc[df.duration_sec<100].to_string())
print("followers<100:", (df.artist_followers<100).sum())
print("playlist_adds top:\n", df.nlargest(8,'playlist_adds')[['track_id','genre','release_month','playlist_adds','hit']])
print("playlist_adds vs hit by month:\n", df.groupby('release_month').agg(n=('hit','size'),hit=('hit','mean'),pl_med=('playlist_adds','median')))
print("hit by month:\n", df.groupby('release_month').hit.mean())
print("hit by release_day:\n", df.groupby('release_day').agg(n=('hit','size'),hit=('hit','mean')))
print("hit by major:", df.groupby('major_label').hit.agg(['size','mean']))
print("playlist_adds by hit:", df.groupby('hit').playlist_adds.describe())
print("hit==1 & playlist<100:", ((df.hit==1)&(df.playlist_adds<100)).sum())
print("duplicate rows excluding track_id:", df.drop(columns='track_id').duplicated().sum())
print("track ids sequential:", (df.track_id.str[1:].astype(int).diff().dropna()==1).all(), df.track_id.iloc[[0,-1]].tolist())
EOF
python -I ../single_songs_analysis_scripts/check.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs__gzipvi8" && cat > ../single_songs_analysis_scripts/explore.py <<'EOF'
import pandas as pd, numpy as np
from scipy.stats import chi2_contingency
pd.set_option('display.width',200); pd.set_option('display.max_columns',50)
df = pd.read_csv('songs.csv')
df['dance'] = df.danceability.where(df.danceability>=0)
df['log_fol'] = np.log10(df.artist_followers)
print("overall hit", df.hit.mean().round(4))
for c in ['genre','key','mode','release_month','release_day','major_label','featured_artist','explicit']:
    g = df.groupby(c).hit.agg(['size','mean']).round(3)
    p = chi2_contingency(pd.crosstab(df[c], df.hit))[1]
    print(f"\n{c} p={p:.4g}\n", g.to_string())
for c in ['artist_followers','energy','dance','tempo_bpm','duration_sec']:
    q = pd.qcut(df[c], 5, duplicates='drop')
    print(f"\n{c} quintile hit:\n", df.groupby(q, observed=True).hit.agg(['size','mean']).round(3).to_string())
print("\nbivariate correlations with hit (spearman):")
print(df[['major_label','featured_artist','explicit','dance','energy','tempo_bpm','duration_sec','log_fol','hit']].corr(method='spearman')['hit'].round(3))
print("\nmajor x explicit:\n", df.groupby(['major_label','explicit']).hit.agg(['size','mean']).round(3))
print("\nmajor x genre:\n", df.groupby(['genre','major_label']).hit.agg(['size','mean']).round(3).unstack())
print("\nmajor x fol quintile:\n", df.assign(fq=pd.qcut(df.artist_followers,4)).groupby(['fq','major_label'],observed=True).hit.agg(['size','mean']).round(3))
EOF
python -I ../single_songs_analysis_scripts/explore.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs__gzipvi8" && cat > ../single_songs_analysis_scripts/model.py <<'EOF'
import pandas as pd, numpy as np
import statsmodels.formula.api as smf
pd.set_option('display.width',200)
df = pd.read_csv('songs.csv')
df['dance_ok'] = (df.danceability>=0).astype(int)
df['dance'] = df.danceability.where(df.danceability>=0)
df['log_fol'] = np.log10(df.artist_followers)
d = df[df.dance_ok==1].copy()
m = smf.logit('hit ~ major_label + log_fol + duration_sec + dance + energy + tempo_bpm + featured_artist + explicit + C(genre) + C(mode) + C(release_month) + C(release_day)', data=d).fit(disp=0)
print(m.summary2().tables[1].round(3).to_string())
# duration within genre
print("\nduration quintile within genre-adjusted (mean residual rate):")
df['short'] = (df.duration_sec<=175).astype(int)
print(df.groupby(['genre','short']).hit.agg(['size','mean']).round(3).unstack().to_string())
print("\ndance within genre (>=0 rows) top vs rest:")
d['dtop'] = (d.dance>=0.771).astype(int)
print(d.groupby(['genre','dtop']).hit.agg(['size','mean']).round(3).unstack().to_string())
print("\nhip-hop x major:", df[df.genre=='hip-hop'].groupby('major_label').hit.agg(['size','mean']).round(3).to_dict())
print("followers>113k x major:", df.assign(top=df.artist_followers>113411).groupby(['top','major_label']).hit.agg(['size','mean']).round(3).to_string())
print("short x major:", df.groupby(['short','major_label']).hit.agg(['size','mean']).round(3).to_string())
print("\nshort x followers:", df.assign(top=df.artist_followers>113411).groupby(['short','top']).hit.agg(['size','mean']).round(3).to_string())
EOF
python -I ../single_songs_analysis_scripts/model.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs__gzipvi8" && mv ../single_songs_analysis_scripts ./analysis_scripts && cat > ./analysis_scripts/final.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('songs.csv')
ops = {'==':lambda s,v:s==v,'!=':lambda s,v:s!=v,'<':lambda s,v:s<v,'<=':lambda s,v:s<=v,'>':lambda s,v:s>v,'>=':lambda s,v:s>=v,'in':lambda s,v:s.isin(v)}
def mask(conds):
    m = pd.Series(True,index=df.index)
    for c,o,v in conds: m &= ops[o](df[c],v)
    return m
G = {
 'major': [["major_label","==",1]],
 'major_hiphop': [["major_label","==",1],["genre","==","hip-hop"]],
 'big_followers': [["artist_followers",">=",100000]],
 'low_genre': [["genre","in",["indie","jazz"]]],
 'dance_high': [["danceability",">=",0.771]],
 'long_songs': [["duration_sec",">",233]],
 'featured_or_explicit_none': None,
 'featured': [["featured_artist","==",1]],
 'explicit': [["explicit","==",1]],
}
for k,conds in G.items():
    if conds is None: continue
    m = mask(conds)
    ins, out = df.hit[m], df.hit[~m]
    valid_out = df[~m & (df.danceability>=0 if any(c[0]=='danceability' for c in conds) else True)].hit
    print(f"{k}: n={m.sum()} rate_in={ins.mean():.4f} rate_out_all={out.mean():.4f} (n={len(out)}) rate_out_validdance={valid_out.mean():.4f}")
# sensitivity: major label within follower quartile
q = pd.qcut(df.artist_followers,4,labels=False)
print(df.groupby([q,'major_label']).hit.mean().unstack().round(3))
print("dance sentinel rows hit rate:", df.hit[df.danceability<0].mean().round(3), "n", (df.danceability<0).sum())
EOF
python -I ./analysis_scripts/final.py
```
