### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_y_7m09xs" && ls -la && wc -l vgsales.csv && head -5 vgsales.csv && which python python3; python --version 2>&1
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_y_7m09xs" && python -I - <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('vgsales.csv', keep_default_na=False, na_values=[''])
print(df.shape); print(df.dtypes)
print(df.isna().sum())
print('dup full rows', df.duplicated().sum())
print('dup Name+Platform', df.duplicated(['Name','Platform']).sum())
print('Platforms', df.Platform.value_counts().to_dict())
print('Genres', df.Genre.value_counts().to_dict())
print('Year', sorted(df.Year.dropna().unique().tolist()))
print('Global range', df.Global_Sales.describe().to_dict())
s = df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales']].sum(axis=1)
print('sum mismatch >0.01', ((s-df.Global_Sales).abs()>0.011).sum())
print('hit mismatch', ((df.Global_Sales>=1).astype(int)!=df.hit).sum(), 'hit mean', df.hit.mean())
print('Global<100k rows', (df.Global_Sales<0.1).sum())
print('neg sales', (df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales','Global_Sales']]<0).sum().to_dict())
print('Rank dup', df.Rank.duplicated().sum(), 'Rank range', df.Rank.min(), df.Rank.max())
print('Name ws', (df.Name!=df.Name.str.strip()).sum())
print('Publisher unique', df.Publisher.nunique())
print(df[df.duplicated(['Name','Platform'],keep=False)].sort_values('Name').head(20).to_string())
print(df[df.Name.isna()].to_string() if df.Name.isna().any() else 'no name na')
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_y_7m09xs" && python -I - <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('vgsales.csv', keep_default_na=False, na_values=[''])
s = df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales']].sum(axis=1)
print(df.loc[(s-df.Global_Sales).abs()>0.011, ['Name','Platform','NA_Sales','EU_Sales','JP_Sales','Other_Sales','Global_Sales']].to_string())
print('Year>2016', df[df.Year>2016][['Name','Platform','Year','Global_Sales']].to_string())
print('Year>=2016 count', (df.Year>=2016).sum())
print('Global<0.1 & hit', ((df.Global_Sales<0.1)&(df.hit==1)).sum())
print('Name with platform-level near 1.0', df[(df.Global_Sales>0.99)&(df.Global_Sales<1.01)][['Name','Platform','Global_Sales','hit']].to_string())
print(df.groupby('Genre').hit.agg(['mean','size']).round(3).sort_values('mean').to_string())
print(df.groupby('Platform').hit.agg(['mean','size']).round(3).sort_values('mean').to_string())
print(df.groupby(df.Year.fillna(0)//5*5).hit.agg(['mean','size']).round(3).to_string())
g = df.groupby(['Genre','Platform']).hit.agg(['mean','size']).reset_index()
print(g[g['size']>=100].sort_values('mean',ascending=False).round(3).head(25).to_string())
print(g[g['size']>=100].sort_values('mean').round(3).head(10).to_string())
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_y_7m09xs" && python -I - <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('vgsales.csv', keep_default_na=False, na_values=[''])
df['era'] = pd.cut(df.Year, [0,1999,2005,2010,2017], labels=['<=1999','2000-05','2006-10','2011+']).astype(str)
df.loc[df.Year.isna(),'era']='unknown'
# era-adjusted (indirect standardization) hit rate for genre and platform: observed/expected within era
base = df.groupby('era').hit.mean()
def adj(col):
    exp = df.groupby(['era',col]).hit.transform('size')  # placeholder
    e = df.era.map(base)
    r = df.groupby(col).apply(lambda g: g.hit.sum()/e[g.index].sum()).round(2)
    return r
print('genre O/E era-adjusted'); print(adj('Genre').sort_values().to_string())
print('platform O/E era-adjusted'); print(adj('Platform').sort_values().to_string())
# Within-platform genre effect for major consoles
maj = ['PS2','PS3','X360','Wii','DS','PSP','PC','PS4','3DS','PS']
sub = df[df.Platform.isin(maj)]
print(sub.pivot_table(index='Genre', columns='Platform', values='hit', aggfunc='mean').round(2).to_string())
print(sub.pivot_table(index='Genre', columns='Platform', values='hit', aggfunc='size').to_string())
# Shooter/Platform/Adventure by era
print(df[df.Genre.isin(['Shooter','Adventure','Action'])].pivot_table(index='Genre', columns='era', values='hit', aggfunc='mean').round(3).to_string())
print(df.groupby('era').hit.agg(['mean','size']).round(3).to_string())
print(df[df.Platform.isin(['PSP','PSV','DS','3DS'])].pivot_table(index='Platform', columns='era', values='hit', aggfunc=['mean','size']).round(3).to_string())
EOF
```

### Wrote `analysis.py`

```
import json
import pandas as pd

df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])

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
    m = mask(conds)
    inside, outside = df.hit[m], df.hit[~m]
    return {
        "statement": name,
        "group": conds,
        "hit_rate_in_group": round(inside.mean(), 4),
        "hit_rate_elsewhere": round(outside.mean(), 4),
        "n_in_group": int(m.sum()),
    }


candidates = [
    ("Shooter games hit at about 19%, versus about 12% for all other games.",
     [["Genre", "==", "Shooter"]]),
    ("Platformer games (Genre = Platform) hit at about 22%, the highest of any genre.",
     [["Genre", "==", "Platform"]]),
    ("Adventure and Strategy games are the least likely to hit, at about 4% combined.",
     [["Genre", "in", ["Adventure", "Strategy"]]]),
    ("Shooters on X360 hit at about 29%, above both the X360 average and the Shooter average.",
     [["Genre", "==", "Shooter"], ["Platform", "==", "X360"]]),
    ("Shooters on PC hit at only about 6%, far below Shooters on consoles.",
     [["Genre", "==", "Shooter"], ["Platform", "==", "PC"]]),
    ("PSP and PSV games rarely hit, at about 4% combined.",
     [["Platform", "in", ["PSP", "PSV"]]]),
    ("PS4 and Xbox One games hit at about 20%, the highest rate of any current-generation platform.",
     [["Platform", "in", ["PS4", "XOne"]]]),
]

results = [evaluate(s, c) for s, c in candidates]
for r in results:
    print(r)

# Robustness checks
print("Shooter excl. PC:", evaluate("", [["Genre", "==", "Shooter"], ["Platform", "!=", "PC"]]))
print("Platform genre excl. PC:", evaluate("", [["Genre", "==", "Platform"], ["Platform", "!=", "PC"]]))
print("Shooter 2006+:", evaluate("", [["Genre", "==", "Shooter"], ["Year", ">=", 2006]]))
print("Shooter 2006+ rest:", evaluate("", [["Genre", "!=", "Shooter"], ["Year", ">=", 2006]]))
print("Adv/Strat 2006+:", evaluate("", [["Genre", "in", ["Adventure", "Strategy"]], ["Year", ">=", 2006]]))
print("Adv/Strat excl. PC:", evaluate("", [["Genre", "in", ["Adventure", "Strategy"]], ["Platform", "!=", "PC"]]))
print("X360 overall:", evaluate("", [["Platform", "==", "X360"]]))
print("Shooter overall:", evaluate("", [["Genre", "==", "Shooter"]]))
print("PC overall:", evaluate("", [["Platform", "==", "PC"]]))
print("PSP/PSV 2006+ vs rest 2006+:", evaluate("", [["Platform", "in", ["PSP", "PSV"]], ["Year", ">=", 2006]]))
print("PS4/XOne vs 2013+ others:", evaluate("", [["Platform", "in", ["PS4", "XOne"]], ["Year", ">=", 2013]]))

with open("insights.json", "w") as f:
    json.dump(results, f, indent=1)

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_y_7m09xs" && python -I analysis.py && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv',keep_default_na=False,na_values=['']);print(df.loc[df.Name.str.contains('Rocksmith'),['Name','Platform','NA_Sales','EU_Sales','JP_Sales','Other_Sales','Global_Sales','hit']].to_string())"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_y_7m09xs" && python -I -c "
import re
p='analysis.py'; s=open(p).read()
s=s.replace('Adventure and Strategy games are the least likely to hit, at about 4% combined.','Adventure and Strategy games are the two least likely genres to hit, at about 4% combined.')
s=s.replace('PS4 and Xbox One games hit at about 20%, the highest rate of any current-generation platform.','PS4 and Xbox One games hit at about 20%, versus about 12% for the rest of the dataset.')
open(p,'w').write(s)" && python -I analysis.py > /dev/null && python -I -c "import json;[print(r['statement'],r['hit_rate_in_group'],r['hit_rate_elsewhere'],r['n_in_group']) for r in json.load(open('insights.json'))]"
```
