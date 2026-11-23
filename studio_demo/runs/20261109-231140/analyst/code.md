### Ran

```bash
ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
mkdir -p /tmp/analyst_scripts_j6r6 && cat > /tmp/analyst_scripts_j6r6/explore.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("songs.csv")
print(df.shape); print(df.isna().sum().sum(), "missing")
print(df.describe(include='all').T.to_string())
print("hit rate", df.hit.mean())
for c in ["genre","major_label","featured_artist","explicit","mode","release_month","release_day"]:
    g = df.groupby(c).hit.agg(['mean','size'])
    print(g.round(3).to_string()); print()
print(df.groupby("hit").playlist_adds.describe().to_string())
print(df[["danceability","energy","tempo_bpm","duration_sec","artist_followers","playlist_adds"]].corrwith(df.hit).round(3))
EOF
python3 -I /tmp/analyst_scripts_j6r6/explore.py 2>&1 | head -150
```

### Ran

```bash
cat > /tmp/analyst_scripts_j6r6/explore2.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("songs.csv")
print("danceability<0:", (df.danceability<0).sum(), " >1:", (df.danceability>1).sum())
print(df[df.danceability<0][["track_id","danceability","hit"]].to_string())
print("energy out of range:", ((df.energy<0)|(df.energy>1)).sum())
print("dup track_id:", df.track_id.duplicated().sum())
# followers bins
df["fol_bin"]=pd.qcut(df.artist_followers,5)
print(df.groupby("fol_bin",observed=True).hit.agg(['mean','size']).round(3))
df["dur_bin"]=pd.cut(df.duration_sec,[0,150,180,210,240,400])
print(df.groupby("dur_bin",observed=True).hit.agg(['mean','size']).round(3))
df["tempo_bin"]=pd.cut(df.tempo_bin if False else df.tempo_bpm,[0,90,110,130,150,400])
print(df.groupby("tempo_bin",observed=True).hit.agg(['mean','size']).round(3))
print(pd.crosstab(df.major_label,df.fol_bin,values=df.hit,aggfunc='mean').round(3))
print(pd.crosstab(df.major_label,df.dur_bin,values=df.hit,aggfunc='mean').round(3))
print(pd.crosstab(df.genre,df.major_label,values=df.hit,aggfunc='mean').round(3))
print(pd.crosstab(df.genre,df.major_label))
print(df.groupby(["major_label","featured_artist","explicit"]).hit.agg(['mean','size']).round(3))
print(df.groupby(["genre"]).hit.agg(['mean','size']).round(3))
EOF
python3 -I /tmp/analyst_scripts_j6r6/explore2.py 2>&1
```

### Ran

```bash
cat > /tmp/analyst_scripts_j6r6/explore3.py <<'EOF'
import pandas as pd, numpy as np, operator as op
df = pd.read_csv("songs.csv")
ops={"==":op.eq,"!=":op.ne,"<":op.lt,"<=":op.le,">":op.gt,">=":op.ge}
def mask(conds):
    m=pd.Series(True,index=df.index)
    for c,o,v in conds:
        m &= df[c].isin(v) if o=="in" else ops[o](df[c],v)
    return m
def rep(name,conds):
    m=mask(conds); a=df.hit[m]; b=df.hit[~m]
    print(f"{name}: n={m.sum()} in={a.mean():.3f} else={b.mean():.3f} lift={a.mean()/b.mean():.2f} hits_in={a.sum()} share_of_hits={a.sum()/df.hit.sum():.2f}")
rep("followers>=100k",[["artist_followers",">=",100000]])
rep("followers<10k",[["artist_followers","<",10000]])
rep("followers<10k & indie(no major)",[["artist_followers","<",10000],["major_label","==",0]])
rep("major & followers>=100k",[["major_label","==",1],["artist_followers",">=",100000]])
rep("major & not >=100k",[["major_label","==",1],["artist_followers","<",100000]])
rep("major_label==1",[["major_label","==",1]])
rep("major_label==0",[["major_label","==",0]])
rep("dur<=150",[["duration_sec","<=",150]])
rep("dur>=240",[["duration_sec",">=",240]])
rep("dur<=180",[["duration_sec","<=",180]])
rep("jazz",[["genre","==","jazz"]])
rep("electronic",[["genre","==","electronic"]])
rep("hip-hop",[["genre","==","hip-hop"]])
rep("genre in jazz,electronic,indie",[["genre","in",["jazz","electronic","indie"]]])
rep("genre in hip-hop,latin,pop,country",[["genre","in",["hip-hop","latin","pop","country"]]])
rep("major & explicit & featured",[["major_label","==",1],["explicit","==",1],["featured_artist","==",1]])
rep("major & explicit",[["major_label","==",1],["explicit","==",1]])
rep("major & explicit==0 & featured==0",[["major_label","==",1],["explicit","==",0],["featured_artist","==",0]])
rep("Jan release",[["release_month","==","Jan"]])
rep("May/Apr",[["release_month","in",["Apr","May"]]])
rep("featured",[["featured_artist","==",1]])
rep("explicit",[["explicit","==",1]])
# sentinel-excluded energy/dance
ok=df.danceability>=0
print("dance corr (valid)", df.loc[ok,"danceability"].corr(df.hit[ok]).round(3), "n valid",ok.sum(), "hit rate invalid", df.hit[~ok].mean().round(3))
print(df.loc[ok].groupby(pd.cut(df.loc[ok,"danceability"],[0,.4,.6,.8,1]),observed=True).hit.agg(['mean','size']).round(3))
print("energy corr", df.energy.corr(df.hit).round(3))
print(df.groupby(pd.cut(df.energy,[0,.3,.5,.7,1]),observed=True).hit.agg(['mean','size']).round(3))
# confounding: followers within major
print(df.groupby(["major_label",pd.cut(df.artist_followers,[0,10000,100000,5e6])],observed=True).hit.agg(['mean','size']).round(3))
# multi-variable logistic-ish: simple check
import statsmodels.formula.api as smf
EOF
python3 -I /tmp/analyst_scripts_j6r6/explore3.py 2>&1 | head -120
```

### Ran

```bash
cat > /tmp/analyst_scripts_j6r6/final.py <<'EOF'
import pandas as pd, json, operator as op
df = pd.read_csv("songs.csv")
ops={"==":op.eq,"!=":op.ne,"<":op.lt,"<=":op.le,">":op.gt,">=":op.ge}
def mask(conds):
    m=pd.Series(True,index=df.index)
    for c,o,v in conds:
        m &= df[c].isin(v) if o=="in" else ops[o](df[c],v)
    return m
groups = {
 "followers": [["artist_followers",">=",100000]],
 "indie_small": [["major_label","==",0],["artist_followers","<",10000]],
 "short": [["duration_sec","<=",150]],
 "genres": [["genre","in",["jazz","electronic","indie"]]],
 "dance": [["danceability",">",0.6]],
 "jan": [["release_month","==","Jan"]],
}
for k,g in groups.items():
    m=mask(g); print(k, m.sum(), round(df.hit[m].mean(),3), round(df.hit[~m].mean(),3))
EOF
python3 -I /tmp/analyst_scripts_j6r6/final.py
```

### Ran

```bash
cp /tmp/analyst_scripts_j6r6/final.py ./insight_check.py && python3 -I insight_check.py > insight_check_output.txt && rm -rf /tmp/analyst_scripts_j6r6 && cat insight_check_output.txt && ls
```
