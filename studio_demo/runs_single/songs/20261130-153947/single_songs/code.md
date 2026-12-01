### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_9zilh7ui" && ls -la && cat codebook.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
mkdir -p /c/Users/andre/AppData/Local/Temp/analysis_scripts && cat > /c/Users/andre/AppData/Local/Temp/analysis_scripts/profile.py <<'EOF'
import pandas as pd, sys
df = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False)
print(df.shape)
for c in df.columns:
    s = df[c]
    print(f"\n== {c}: blanks={(s.str.strip()=='').sum()} unique={s.nunique()} dup_rows_note")
    print(s.value_counts().head(15).to_string() if s.nunique()<40 else s.head(3).tolist())
print("\nfull-row duplicates:", df.duplicated().sum())
print("track_id duplicates:", df.track_id.duplicated().sum())
num = ['artist_followers','danceability','energy','tempo_bpm','duration_sec','playlist_adds']
d = df.copy()
for c in num:
    d[c+'_n'] = pd.to_numeric(d[c], errors='coerce')
    bad = d[d[c+'_n'].isna()][c]
    print(c, 'non-numeric:', bad.unique()[:10], len(bad))
    print(d[c+'_n'].describe().round(3).to_string())
print('hit values', df.hit.unique())
EOF
cd "C:/Users/andre/AppData/Local/Temp/single_songs_9zilh7ui" && python -I /c/Users/andre/AppData/Local/Temp/analysis_scripts/profile.py songs.csv
```

### Ran

```bash
cat > /c/Users/andre/AppData/Local/Temp/analysis_scripts/explore.py <<'EOF'
import pandas as pd, numpy as np, sys
df = pd.read_csv(sys.argv[1])
print("danceability==-1:", (df.danceability==-1).sum(), " <0:", (df.danceability<0).sum(), " >1:", (df.danceability>1).sum())
print(df[df.danceability<0].hit.value_counts().to_dict(), df[df.danceability<0][['genre','energy','tempo_bpm']].head(3).to_string())
print("near-dup rows excl id:", df.drop(columns='track_id').duplicated().sum())
print("overall hit rate", df.hit.mean().round(4))
print("\nhit by genre"); print(df.groupby('genre').hit.agg(['mean','size']).round(3).sort_values('mean').to_string())
for c in ['major_label','featured_artist','explicit','mode','release_month','release_day']:
    print("\nhit by", c); print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string())
print("\nbinned numeric hit rates")
for c,q in [('artist_followers',5),('danceability',5),('energy',5),('tempo_bpm',5),('duration_sec',5),('playlist_adds',5)]:
    b = pd.qcut(df[c].rank(method='first'), q, labels=False)
    print(c, df.groupby(b).agg(lo=(c,'min'),hi=(c,'max'),hit=('hit','mean'),n=('hit','size')).round(3).to_string())
print("\ncorr with hit"); print(df.select_dtypes('number').corr()['hit'].round(3).to_string())
print("\nfollowers >1M hit", df[df.artist_followers>1e6].hit.agg(['mean','size']).round(3).to_dict())
print(pd.crosstab(df.release_day, df.release_month))
EOF
cd "C:/Users/andre/AppData/Local/Temp/single_songs_9zilh7ui" && python -I /c/Users/andre/AppData/Local/Temp/analysis_scripts/explore.py songs.csv
```

### Ran

```bash
cat > /c/Users/andre/AppData/Local/Temp/analysis_scripts/confound.py <<'EOF'
import pandas as pd, numpy as np, sys
df = pd.read_csv(sys.argv[1])
df = df[df.danceability>=0].copy()   # sentinel -1 treated as missing
print("n after dropping dance sentinel:", len(df), "hit", round(df.hit.mean(),3))
df['big'] = df.artist_followers>=113452   # top quintile of followers
df['short'] = df.duration_sec<195
df['hiDance'] = df.danceability>0.767
def rate(mask, label):
    s=df[mask]; o=df[~mask]
    print(f"{label:70s} in={s.hit.mean():.3f} n={len(s):4d} | else={o.hit.mean():.3f} n={len(o)}")
rate(df.major_label==1,"major_label=1")
print("-- major label within follower strata")
for b in [False,True]:
    rate((df.major_label==1)&(df.big==b), f"major=1 big={b}")
    rate((df.major_label==0)&(df.big==b), f"major=0 big={b}")
print("-- followers top quintile by label")
rate(df.big,"big followers (top quintile)")
rate(df.big&(df.major_label==0),"indie-label big")
rate(df.big&(df.major_label==1),"major big")
print("-- genre")
for g in ['hip-hop','latin','pop','jazz','indie','electronic','rock','country']:
    rate(df.genre==g, f"genre={g}")
print("-- duration within genre (short vs not)")
for g in df.genre.unique():
    s=df[df.genre==g]
    print(g, round(s[s.short].hit.mean(),3), int(s.short.sum()), round(s[~s.short].hit.mean(),3), int((~s.short).sum()))
print("-- short songs by label/followers")
rate(df.short,"duration<195")
rate(df.short&(df.major_label==1),"short major")
rate(df.short&df.big,"short big")
rate(df.short&(df.major_label==0)&(~df.big),"short indie small")
print("-- danceability within genre")
rate(df.hiDance,"danceability>0.767")
for g in ['hip-hop','pop','indie','jazz']:
    s=df[df.genre==g]
    print(g,"hiDance",round(s[s.hiDance].hit.mean(),3),int(s.hiDance.sum()),"else",round(s[~s.hiDance].hit.mean(),3))
print("-- explicit/featured")
rate(df.explicit==1,"explicit"); rate(df.featured_artist==1,"featured")
rate((df.explicit==1)&(df.genre=='hip-hop'),"hip-hop explicit")
rate((df.genre=='hip-hop')&(df.major_label==1),"hip-hop major")
rate((df.genre=='hip-hop')&(df.big),"hip-hop big")
print("-- regression (logit) if statsmodels available")
try:
    import statsmodels.formula.api as smf
    m = smf.logit("hit ~ major_label + np.log(artist_followers) + duration_sec + danceability + energy + explicit + featured_artist + C(genre)", data=df).fit(disp=0)
    print(m.summary2().tables[1].round(3).to_string())
except Exception as e: print("no statsmodels:", e)
EOF
cd "C:/Users/andre/AppData/Local/Temp/single_songs_9zilh7ui" && python -I /c/Users/andre/AppData/Local/Temp/analysis_scripts/confound.py songs.csv
```

### Ran

```bash
cat > /c/Users/andre/AppData/Local/Temp/analysis_scripts/final.py <<'EOF'
import pandas as pd, numpy as np, sys
df = pd.read_csv(sys.argv[1])
print("tempo<60:", (df.tempo_bpm<60).sum(), df[df.tempo_bpm<60].hit.agg(['mean','size']).round(3).to_dict())
print("tempo<50:", (df.tempo_bpm<50).sum())
print("Friday share:", round((df.release_day=='Fri').mean(),3))
def grp(conds):
    m = np.ones(len(df),bool)
    for c,op,v in conds:
        s=df[c]
        m &= {'==':s==v,'>':s>v,'>=':s>=v,'<':s<v,'<=':s<=v,'!=':s!=v,'in':s.isin(v)}[op].values
    return m
def show(name, conds):
    m=grp(conds)
    print(f"{name}: n={m.sum()} in={df.hit[m].mean():.3f} elsewhere={df.hit[~m].mean():.3f} (n={(~m).sum()})")
show("A major+big(>=113452)", [['major_label','==',1],['artist_followers','>=',113452]])
for t in [50000,100000,150000,200000]:
    show(f"A sens major+followers>={t}", [['major_label','==',1],['artist_followers','>=',t]])
show("A2 followers>=113452 any label", [['artist_followers','>=',113452]])
show("B hip-hop", [['genre','==','hip-hop']])
show("B2 hip-hop major", [['genre','==','hip-hop'],['major_label','==',1]])
show("C indie/jazz", [['genre','in',['indie','jazz']]])
show("D short <195", [['duration_sec','<',195]])
show("D2 short <195 major", [['duration_sec','<',195],['major_label','==',1]])
show("E dance>0.767", [['danceability','>',0.767]])
show("E2 dance>0.767 hip-hop/pop", [['danceability','>',0.767],['genre','in',['hip-hop','pop']]])
show("F featured", [['featured_artist','==',1]])
show("G hip-hop + big + major", [['genre','==','hip-hop'],['artist_followers','>=',113452],['major_label','==',1]])
EOF
cd "C:/Users/andre/AppData/Local/Temp/single_songs_9zilh7ui" && python -I /c/Users/andre/AppData/Local/Temp/analysis_scripts/final.py songs.csv
```

### Ran

```bash
cd /c/Users/andre/AppData/Local/Temp/analysis_scripts && python - <<'EOF'
import re
src=open('final.py').read()
src=src.replace("""        m &= {'==':s==v,'>':s>v,'>=':s>=v,'<':s<v,'<=':s<=v,'!=':s!=v,'in':s.isin(v)}[op].values""",
"""        if op=='in': r=s.isin(v)
        else: r=eval('s '+op+' v')
        m &= np.asarray(r)""")
open('final.py','w').write(src)
EOF
cd "C:/Users/andre/AppData/Local/Temp/single_songs_9zilh7ui" && python -I /c/Users/andre/AppData/Local/Temp/analysis_scripts/final.py songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_songs_9zilh7ui" && mkdir -p analysis && cp /c/Users/andre/AppData/Local/Temp/analysis_scripts/*.py analysis/ && rm -rf /c/Users/andre/AppData/Local/Temp/analysis_scripts && cat > insights.json <<'EOF'
{"insights": [
 {"statement": "Major-label songs by artists with at least 100,000 followers hit at about 29% versus 11% for all other songs, and this gap holds across follower thresholds from 50k to 200k.",
  "group": [["major_label", "==", 1], ["artist_followers", ">=", 100000]],
  "hit_rate_in_group": 0.286, "hit_rate_elsewhere": 0.112, "n_in_group": 392},
 {"statement": "Hip-hop songs hit at about 21% versus 12% for all other genres, and the effect stays positive after controlling for label, followers, danceability, duration and other genres in a logistic regression.",
  "group": [["genre", "==", "hip-hop"]],
  "hit_rate_in_group": 0.205, "hit_rate_elsewhere": 0.116, "n_in_group": 633},
 {"statement": "Indie and jazz songs are the weakest performers, hitting at about 6% versus 15% for all other genres.",
  "group": [["genre", "in", ["indie", "jazz"]]],
  "hit_rate_in_group": 0.056, "hit_rate_elsewhere": 0.150, "n_in_group": 486},
 {"statement": "Songs in the top danceability quintile (above 0.767) hit at about 21% versus 12% for the rest, and the effect is strongest within hip-hop and pop (28% vs 12%).",
  "group": [["danceability", ">", 0.767]],
  "hit_rate_in_group": 0.210, "hit_rate_elsewhere": 0.116, "n_in_group": 599},
 {"statement": "Songs shorter than 195 seconds hit at about 17% versus 12% for longer songs; among major-label releases the gap is larger (about 27% vs 11%).",
  "group": [["duration_sec", "<", 195]],
  "hit_rate_in_group": 0.167, "hit_rate_elsewhere": 0.115, "n_in_group": 1160},
 {"statement": "Songs with a featured guest artist hit at about 17% versus 12% without one, a smaller effect that is still significant in the regression.",
  "group": [["featured_artist", "==", 1]],
  "hit_rate_in_group": 0.166, "hit_rate_elsewhere": 0.125, "n_in_group": 760}
 ],
 "data_issues": [
  {"column": "danceability", "issue": "127 rows have the impossible value -1 (the documented range is 0 to 1); I treated them as missing in the confounder checks, and the danceability group's elsewhere rate still includes them since they are not in the group."},
  {"column": "playlist_adds", "issue": "Counted through Dec 31, 2025, after the 8-week hit window, and nearly every hit falls in its top quintile, so it is an outcome-contaminated leakage column; I excluded it from all insights."},
  {"column": "release_day", "issue": "Friday accounts for 39% of songs versus 10-16% for each other day, which looks like a default or fill value; I kept it but did not use it in any insight since hit rates barely differ by day."},
  {"column": "tempo_bpm", "issue": "33 songs are below 60 BPM (12 below 50), which may be half-tempo detection errors; I kept them and did not use tempo in any insight."},
  {"column": null, "issue": "No blanks, duplicate track_ids, duplicate rows, or unexpected categories were found; release_month values match the codebook's January to June range."}
 ]}
EOF
python -I -c "import json;d=json.load(open('insights.json'));print(len(d['insights']),len(d['data_issues']))"; ls
```
