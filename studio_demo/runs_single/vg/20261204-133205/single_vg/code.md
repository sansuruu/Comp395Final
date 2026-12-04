### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && ls -la && cat codebook.md && wc -l vgsales.csv && head -5 vgsales.csv && python -c "import pandas, sys; print(pandas.__version__)"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print('dup full rows',df.duplicated().sum())
print('dup Name+Platform',df.duplicated(['Name','Platform']).sum())
print('Rank dup',df.Rank.duplicated().sum(), df.Rank.min(), df.Rank.max())
print(df.Platform.value_counts().to_string())
print(df.Genre.value_counts(dropna=False).to_string())
print(df.Year.value_counts(dropna=False).sort_index().to_string())
d=df.NA_Sales+df.EU_Sales+df.JP_Sales+df.Other_Sales-df.Global_Sales
print('sum mismatch >0.011',(d.abs()>0.011).sum()); print(df[d.abs()>0.011].head(20).to_string())
print('hit mismatch',((df.Global_Sales>=1).astype(int)!=df.hit).sum())
print(df.describe().to_string())
print('global<0.1',(df.Global_Sales<0.1).sum(), 'global<0.1 hit',((df.Global_Sales<0.1)&(df.hit==1)).sum())
print('zero regions', (df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales']]==0).sum().to_dict())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df[df.duplicated(['Name','Platform'],keep=False)].sort_values(['Name','Platform']).to_string())
s=df.sort_values('Rank')
print('rank monotone violations', (s.Global_Sales.diff()>0).sum())
print(s[s.Global_Sales.diff()>0].head(10).to_string())
print('names w/ whitespace', (df.Name!=df.Name.str.strip()).sum(), 'publisher ws', (df.Publisher.dropna()!=df.Publisher.dropna().str.strip()).sum())
print('name lower dup', df.assign(n=df.Name.str.lower().str.strip()).duplicated(['n','Platform']).sum())
print(df[df.Year==2017].to_string())
print(df[df.Year.isna()].Global_Sales.describe())
print('publisher nunique',df.Publisher.nunique())
print(df.Publisher.value_counts().head(15).to_string())
print(df[df.Publisher.isna()].head(10).to_string())
print('rows Global<0.1:', (df.Global_Sales<0.1).sum(), ' Global<0.1 & hit', ((df.Global_Sales<0.1)&(df.hit==1)).sum())
print(df.Global_Sales.round(2).value_counts().head(5).to_string())
print('Rank within Name variants:', df[df.Name.str.contains('Mario Kart Wii')].to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
base=df.hit.mean(); print('base',round(base,3), df.hit.sum())
g=df.groupby('Genre').hit.agg(['mean','sum','size']).sort_values('mean',ascending=False); print(g.round(3).to_string())
p=df.groupby('Platform').hit.agg(['mean','sum','size']).sort_values('mean',ascending=False); print(p[p['size']>=100].round(3).to_string())
df['era']=pd.cut(df.Year,[1979,1994,1999,2004,2009,2012,2017],labels=['<=94','95-99','00-04','05-09','10-12','13-17'])
print(df.groupby('era',observed=False).hit.agg(['mean','size']).round(3).to_string())
print(df.groupby(['era','Genre'],observed=False).hit.mean().unstack().round(2).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
df['era']=pd.cut(df.Year,[1979,1994,1999,2004,2009,2012,2017],labels=False).fillna(-1)
# expected from genre x era baseline
ge=df.groupby(['Genre','era']).hit.transform('mean')
df['exp']=ge
for p in df.Platform.value_counts().index[:25]:
    s=df[df.Platform==p]
    if len(s)>=100: print(f'{p:6s} n={len(s):5d} obs={s.hit.mean():.3f} exp={s.exp.mean():.3f} ratio={s.hit.mean()/s.exp.mean():.2f}')
print('--- genre obs vs era-only expected')
ee=df.groupby('era').hit.transform('mean')
for gname in df.Genre.unique():
    s=df[df.Genre==gname]; print(f'{gname:13s} n={len(s):5d} obs={s.hit.mean():.3f} exp_era={ee[s.index].mean():.3f} ratio={s.hit.mean()/ee[s.index].mean():.2f}')
print('--- genre x platform cells n>=80, sorted by rate')
c=df.groupby(['Genre','Platform']).hit.agg(['mean','size']); c=c[c['size']>=80].sort_values('mean',ascending=False); print(c.round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && cat > analysis.py <<'EOF'
import json
import pandas as pd

df = pd.read_csv("vgsales.csv")
df["era"] = pd.cut(df["Year"], [1979, 1994, 1999, 2004, 2009, 2012, 2017], labels=False).fillna(-1)

OPS = {
    "==": lambda s, v: s == v,
    "!=": lambda s, v: s != v,
    "<": lambda s, v: s < v,
    "<=": lambda s, v: s <= v,
    ">": lambda s, v: s > v,
    ">=": lambda s, v: s >= v,
    "in": lambda s, v: s.isin(v),
}

def mask(conds):
    m = pd.Series(True, index=df.index)
    for col, op, val in conds:
        m &= OPS[op](df[col], val)
    return m

def evaluate(name, conds):
    g = mask(conds)
    inside, outside = df[g], df[~g]
    # era x genre matched baseline: expected hit rate for the group's own era/genre mix
    cell = df.groupby(["Genre", "era"]).hit.mean()
    exp = df[g].set_index(["Genre", "era"]).index.map(cell).to_series().mean()
    return {
        "name": name,
        "conds": conds,
        "n_in_group": int(g.sum()),
        "hits_in_group": int(inside.hit.sum()),
        "hit_rate_in_group": round(inside.hit.mean(), 3),
        "hit_rate_elsewhere": round(outside.hit.mean(), 3),
        "expected_given_genre_era": round(exp, 3),
    }

CANDIDATES = {
    "platformer_genre": [["Genre", "==", "Platform"]],
    "shooter": [["Genre", "==", "Shooter"]],
    "adventure_strategy": [["Genre", "in", ["Adventure", "Strategy"]]],
    "console_7_8gen": [["Platform", "in", ["PS3", "X360", "PS4", "XOne"]]],
    "handheld": [["Platform", "in", ["DS", "PSP", "PSV", "3DS", "GBA"]]],
    "shooter_ps3_x360": [["Genre", "==", "Shooter"], ["Platform", "in", ["PS3", "X360"]]],
    "shooter_2013plus": [["Genre", "==", "Shooter"], ["Year", ">=", 2013]],
    "platformer_2013plus": [["Genre", "==", "Platform"], ["Year", ">=", 2013]],
    "puzzle": [["Genre", "==", "Puzzle"]],
    "shooter_pc": [["Genre", "==", "Shooter"], ["Platform", "==", "PC"]],
}

if __name__ == "__main__":
    out = [evaluate(k, v) for k, v in CANDIDATES.items()]
    for r in out:
        print(r)
    with open("candidates.json", "w") as f:
        json.dump(out, f, indent=1)
EOF
python -I analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && python -I - <<'EOF'
import re
src = open("analysis.py").read()
old = src[src.index("def evaluate"):src.index("CANDIDATES = {")]
new = '''def evaluate(name, conds):
    g = mask(conds)
    inside, outside = df[g], df[~g]
    era_rate = df.groupby("era").hit.mean()
    genre_era_rate = df.groupby(["Genre", "era"]).hit.mean()
    exp_era = df.loc[g, "era"].map(era_rate).mean()
    exp_genre_era = pd.Series(list(zip(df.loc[g, "Genre"], df.loc[g, "era"]))).map(genre_era_rate).mean()
    return {
        "name": name,
        "conds": conds,
        "n_in_group": int(g.sum()),
        "hits_in_group": int(inside.hit.sum()),
        "hit_rate_in_group": round(float(inside.hit.mean()), 3),
        "hit_rate_elsewhere": round(float(outside.hit.mean()), 3),
        "expected_same_era": round(float(exp_era), 3),
        "expected_same_genre_era": round(float(exp_genre_era), 3),
    }

'''
src = src.replace(old, new)
open("analysis.py", "w").write(src)
EOF
python -I analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_212q2dmx" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
m=df.Name.str.contains('Game Boy Advance Video|weekly JP sales|Video Volume',case=False)
print('non-game-like names', m.sum(), df[m].hit.sum())
print('name 2017 rows', (df.Year==2017).sum())
print('zero JP', (df.JP_Sales==0).sum(), 'zero NA', (df.NA_Sales==0).sum())
print('region-sum mismatch rows', (((df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales']].sum(axis=1)-df.Global_Sales).abs())>0.011).sum())
" && python -I analysis.py > /dev/null && ls
```
