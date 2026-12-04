### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_2yrmclyb" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_2yrmclyb" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_2yrmclyb" && python -I - <<'EOF'
import pandas as pd
df = pd.read_csv("songs.csv")
print(df.shape, df.isna().sum().sum(), "NA;", df.track_id.duplicated().sum(), "dup ids")
print("base", round(df.hit.mean(),4))
print(df.genre.value_counts().to_dict())
print(df["mode"].value_counts().to_dict(), df.major_label.value_counts().to_dict())
print("dance<0:", (df.danceability<0).sum(), " dance>1:", (df.danceability>1).sum())
print("followers min/median/max", df.artist_followers.min(), df.artist_followers.median(), df.artist_followers.max())
print("dur range", df.duration_sec.min(), df.duration_sec.max(), "tempo", df.tempo_bpm.min(), df.tempo_bpm.max())
print("release months", sorted(df.release_month.unique()))
print("playlist_adds range", df.playlist_adds.min(), df.playlist_adds.max())
def rate(name, m):
    print(f"{name:45s} in={df.hit[m].mean():.3f} n={int(m.sum())}  else={df.hit[~m].mean():.3f} n_else={int((~m).sum())}")
d=df.duration_sec; g=df.genre; mj=df.major_label; ex=df.explicit; fe=df.featured_artist
rate("dur<=180", d<=180)
rate("dur>240", d>240)
rate("pop & dur<=180", (g=='pop')&(d<=180))
rate("hip-hop & major", (g=='hip-hop')&(df['mode']=='major'))
rate("dance>=0.7", df.danceability>=0.7)
rate("dance>=0.7 (valid rows only as base)", df.danceability>=0.7)
rate("jazz", g=='jazz')
rate("energy<=0.3", df.energy<=0.3)
rate("major", mj==1)
rate("followers>112777.8", df.artist_followers>112777.8)
rate("major & hip-hop", (mj==1)&(g=='hip-hop'))
rate("major & hiphop & explicit", (mj==1)&(g=='hip-hop')&(ex==1))
rate("major & hiphop & clean", (mj==1)&(g=='hip-hop')&(ex==0))
rate("nonmajor & indie|jazz", (mj==0)&g.isin(['indie','jazz']))
rate("nonmajor & indie", (mj==0)&(g=='indie'))
rate("nonmajor & jazz", (mj==0)&(g=='jazz'))
rate("featured", fe==1)
rate("featured & indep", (fe==1)&(mj==0))
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_2yrmclyb" && python -I - <<'EOF'
import pandas as pd, math
df = pd.read_csv("songs.csv")
def z(a, b):
    # two-proportion z-test on (group mask, rest mask)
    x1, n1 = df.hit[a].sum(), a.sum(); x2, n2 = df.hit[b].sum(), b.sum()
    p = (x1+x2)/(n1+n2); se = math.sqrt(p*(1-p)*(1/n1+1/n2))
    zz = (x1/n1 - x2/n2)/se
    return round(zz,2), round(math.erfc(abs(zz)/math.sqrt(2)),4)
d=df.duration_sec; g=df.genre; mj=df.major_label; ex=df.explicit; dan=df.danceability
tests = {
 "1 short<=180": (d<=180),
 "2 long>240": (d>240),
 "3 pop&short": (g=='pop')&(d<=180),
 "4 hiphop&major mode": (g=='hip-hop')&(df['mode']=='major'),
 "5 dance>=0.7": (dan>=0.7),
 "6 jazz": (g=='jazz'),
 "7 energy<=0.3": (df.energy<=0.3),
 "8 major": (mj==1),
 "9 top followers": (df.artist_followers>112777.8),
 "10 major&hiphop": (mj==1)&(g=='hip-hop'),
 "11 major&hiphop&explicit": (mj==1)&(g=='hip-hop')&(ex==1),
 "12 nonmajor&indie|jazz": (mj==0)&g.isin(['indie','jazz']),
}
for k,m in tests.items():
    print(k, "in", round(df.hit[m].mean(),3), int(m.sum()), "z,p(two-sided)=", z(m, ~m))
print()
print("genre rates:", df.groupby('genre').hit.agg(['mean','size']).sort_values('mean').round(3).to_string())
print()
print("pop overall", round(df.hit[g=='pop'].mean(),3), "pop long", round(df.hit[(g=='pop')&(d>180)].mean(),3), "non-pop short", round(df.hit[(g!='pop')&(d<=180)].mean(),3))
print("hiphop by mode:", df[g=='hip-hop'].groupby('mode').hit.agg(['mean','size']).round(3).to_dict())
print("dance -1 rows:", (dan<0).sum(), "hit rate", round(df.hit[dan<0].mean(),3), "valid rest", round(df.hit[dan>=0].mean(),3))
print("dance>=0.7 vs valid rest", round(df.hit[dan>=0.7].mean(),3), round(df.hit[(dan>=0)&(dan<0.7)].mean(),3), int(((dan>=0)&(dan<0.7)).sum()))
print("dance-1 rows genre?", df[dan<0].genre.value_counts().head(3).to_dict())
print()
ht=(mj==1)&(g=='hip-hop')
print("major hiphop explicit vs clean:", round(df.hit[ht&(ex==1)].mean(),3), int((ht&(ex==1)).sum()), round(df.hit[ht&(ex==0)].mean(),3), int((ht&(ex==0)).sum()))
print("explicit vs clean z,p:", z(ht&(ex==1), ht&(ex==0)))
print("explicit in major overall:", round(df.hit[(mj==1)&(ex==1)].mean(),3), round(df.hit[(mj==1)&(ex==0)].mean(),3))
print("indep explicit:", round(df.hit[(mj==0)&(ex==1)].mean(),3), round(df.hit[(mj==0)&(ex==0)].mean(),3))
print()
print("major share by top followers:", round(mj[df.artist_followers>112777.8].mean(),3), "overall", round(mj.mean(),3))
print("within major: top followers", round(df.hit[(mj==1)&(df.artist_followers>112777.8)].mean(),3), "rest", round(df.hit[(mj==1)&(df.artist_followers<=112777.8)].mean(),3))
print("within indep: top followers", round(df.hit[(mj==0)&(df.artist_followers>112777.8)].mean(),3), "rest", round(df.hit[(mj==0)&(df.artist_followers<=112777.8)].mean(),3))
print()
print("short within major vs indep:", round(df.hit[(mj==1)&(d<=180)].mean(),3), round(df.hit[(mj==0)&(d<=180)].mean(),3))
print("dance>=0.7 within major vs indep:", round(df.hit[(mj==1)&(dan>=0.7)].mean(),3), round(df.hit[(mj==0)&(dan>=0.7)].mean(),3))
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_reviewer_2yrmclyb" && python -I - <<'EOF'
import pandas as pd, json
df = pd.read_csv("songs.csv")
d=df.duration_sec; g=df.genre; mj=df.major_label; ex=df.explicit
def row(name, m):
    return dict(name=name, rate_in=round(df.hit[m].mean(),3), n_in=int(m.sum()), rate_else=round(df.hit[~m].mean(),3), n_else=int((~m).sum()))
for r in [
 row("1 short<=180", d<=180),
 row("2 long>240", d>240),
 row("4 hip-hop", g=='hip-hop'),
 row("5 dance>=0.7", df.danceability>=0.7),
 row("6 jazz", g=='jazz'),
 row("8 major", mj==1),
 row("9 top followers", df.artist_followers>112777.8),
 row("10 major hip-hop", (mj==1)&(g=='hip-hop')),
 row("11 explicit major hip-hop", (mj==1)&(g=='hip-hop')&(ex==1)),
 row("12 indie/jazz non-major", (mj==0)&g.isin(['indie','jazz'])),
]: print(r)
print("clean major hiphop", round(df.hit[(mj==1)&(g=='hip-hop')&(ex==0)].mean(),3), int(((mj==1)&(g=='hip-hop')&(ex==0)).sum()))
print("major ratio", round(df.hit[mj==1].mean()/df.hit[mj==0].mean(),2))
EOF
```
