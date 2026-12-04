### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && ls -la && cat codebook.md && wc -l vgsales.csv && head -5 vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print('dup rows', df.duplicated().sum())
print('dup name+platform', df.duplicated(['Name','Platform']).sum())
print(df.describe().T)
print(df.Platform.value_counts().to_string())
print(df.Genre.value_counts().to_string())
print(df.Year.value_counts().sort_index().to_string())
print('sum check diff', (df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales']].sum(axis=1)-df.Global_Sales).abs().describe())
print('hit mismatch', ((df.Global_Sales>=1).astype(int)!=df.hit).sum(), df.hit.value_counts().to_dict())
print('neg', (df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales','Global_Sales']]<0).sum().to_dict())
print('min global', df.Global_Sales.min())
print('rank dup', df.Rank.duplicated().sum(), 'rank range', df.Rank.min(), df.Rank.max())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print('rows global<0.1:', (df.Global_Sales<0.1).sum(), ' <0.2:', (df.Global_Sales<0.2).sum())
print(df[df.Global_Sales<0.1].Global_Sales.value_counts().head().to_dict())
print(df[df.duplicated(['Name','Platform'],keep=False)].sort_values('Name').to_string())
print('name whitespace', (df.Name!=df.Name.str.strip()).sum(), 'pub ws', (df.Publisher.dropna()!=df.Publisher.dropna().str.strip()).sum())
print('publisher count', df.Publisher.nunique())
print(df.Publisher.value_counts().head(15).to_string())
print(df[df.Year.isna()].Platform.value_counts().head(10).to_dict())
print(df[df.Year>=2016].to_string())
print(df[df.Publisher.isna()].head(12).to_string())
print(df.Rank.sort_values().head(12).tolist())
print('hit by platform sample')
print(df[df.Rank.isin([1,2,5,6])].shape)
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df.Publisher.value_counts().head(8).to_dict())
print('year missing platforms', df[df.Year.isna()].Platform.value_counts().head(8).to_dict())
print('pub missing sample'); print(df[df.Publisher.isna()][['Name','Platform','Year','Global_Sales']].head(8).to_string())
print('year 2017 rows'); print(df[df.Year==2017][['Name','Platform','Year','Global_Sales']].to_string())
print('year>2016 hit', df[df.Year>=2017].hit.tolist())
print('rank gaps: rank<=10', sorted(df.Rank[df.Rank<=10].tolist()))
print('hit rate overall', df.hit.mean())
print('publisher case dupes', df.Publisher.dropna().str.lower().nunique(), df.Publisher.dropna().nunique())
print('genre/platform strip ok', (df.Genre!=df.Genre.str.strip()).sum(), (df.Platform!=df.Platform.str.strip()).sum())
print('name variants same lower', df.Name.str.lower().str.strip().nunique(), df.Name.nunique())
print('sales rounding: global 0 rows', (df.Global_Sales==0).sum())
print('region sum mismatch >0.02', ((df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales']].sum(axis=1)-df.Global_Sales).abs()>0.021).sum())
" 2>&1 | head -120
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
pd.set_option('display.width',200)
df=pd.read_csv('vgsales.csv')
o=df.hit.mean()
g=df.groupby('Genre').hit.agg(['mean','size']).sort_values('mean',ascending=False); print(g.round(3).to_string())
p=df.groupby('Platform').hit.agg(['mean','size']).sort_values('mean',ascending=False); print(p[p['size']>=100].round(3).to_string())
c=df.groupby(['Genre','Platform']).hit.agg(['mean','size']).reset_index()
c=c[c['size']>=100].sort_values('mean',ascending=False); print(c.round(3).head(25).to_string())
print(c.round(3).tail(10).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
pd.set_option('display.width',200)
df=pd.read_csv('vgsales.csv')
yr=df.groupby('Year').hit.mean()
df['exp']=df.Year.map(yr).fillna(df.hit.mean())
print('year-hit', yr.round(2).loc[1995:2016].to_dict())
for k in ['Genre','Platform']:
    t=df.groupby(k).agg(obs=('hit','mean'),exp=('exp','mean'),n=('hit','size'))
    t['ratio']=t.obs/t.exp; print(t[t.n>=100].sort_values('ratio',ascending=False).round(3).to_string())
c=df.groupby(['Genre','Platform']).agg(obs=('hit','mean'),exp=('exp','mean'),n=('hit','size'),hits=('hit','sum'))
c['ratio']=c.obs/c.exp
print(c[c.n>=100].sort_values('ratio',ascending=False).round(3).head(15).to_string())
print(c[c.n>=100].sort_values('ratio').round(3).head(10).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd, numpy as np
pd.set_option('display.width',200)
df=pd.read_csv('vgsales.csv')
def w(k,n):
    if n==0: return (np.nan,np.nan)
    z=1.96; p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return (round(c-h,3),round(c+h,3))
# within-platform Shooter vs rest
rows=[]
for pf,s in df.groupby('Platform'):
    a=s[s.Genre=='Shooter']; b=s[s.Genre!='Shooter']
    if len(a)>=30 and len(b)>=30: rows.append((pf,len(a),round(a.hit.mean(),3),len(b),round(b.hit.mean(),3)))
t=pd.DataFrame(rows,columns=['plat','n_sh','hr_sh','n_other','hr_other']); t['diff']=t.hr_sh-t.hr_other; print(t.round(3).to_string()); print('platforms where shooter>other', (t['diff']>0).sum(), 'of', len(t))
# within-year: shooter vs other per year
y=df.groupby('Year').apply(lambda s: pd.Series({'sh':s[s.Genre=='Shooter'].hit.mean(),'ot':s[s.Genre!='Shooter'].hit.mean(),'n':(s.Genre=='Shooter').sum()}))
y=y[y.n>=20]; print('years shooter>other', (y.sh>y.ot).sum(),'of',len(y))
print(y.round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd, numpy as np
pd.set_option('display.width',220)
df=pd.read_csv('vgsales.csv')
yr=df.groupby('Year').hit.mean(); df['exp']=df.Year.map(yr).fillna(df.hit.mean())
def ev(name, mask):
    g=df[mask]; o=df[~mask]
    print(f'{name}: n={len(g)} hr={g.hit.mean():.3f} elsewhere={o.hit.mean():.3f} year_exp={g.exp.mean():.3f} ratio={g.hit.mean()/g.exp.mean():.2f}')
ev('shooter_console', (df.Genre=='Shooter')&df.Platform.isin(['PS2','PS3','X360','XB']))
ev('adv_strat', df.Genre.isin(['Adventure','Strategy']))
ev('handheld', df.Platform.isin(['DS','PSP','PSV','3DS','GBA']))
ev('nextgen', df.Platform.isin(['PS4','XOne']))
ev('PC', df.Platform=='PC')
ev('Platform_genre', df.Genre=='Platform')
ev('Racing', df.Genre=='Racing')
ev('Sports', df.Genre=='Sports')
# within-platform checks for adv_strat and handheld
for name,flag in [('adv_strat',df.Genre.isin(['Adventure','Strategy'])),('handheld_vs_home',df.Platform.isin(['DS','PSP','PSV','3DS','GBA']))]:
    d=df.assign(f=flag).groupby('Platform' if 'handheld' not in name else 'Genre').apply(lambda s: pd.Series({'in':s[s.f].hit.mean(),'out':s[~s.f].hit.mean(),'n_in':s.f.sum(),'n_out':(~s.f).sum()}))
    d=d[(d.n_in>=30)&(d.n_out>=30)]; print(name); print(d.round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
pd.set_option('display.width',220)
df=pd.read_csv('vgsales.csv')
ng=df[df.Platform.isin(['PS4','XOne'])]
print('nextgen by year', ng.groupby('Year').hit.agg(['mean','size']).round(3).to_string())
print('nextgen by platform', ng.groupby('Platform').hit.agg(['mean','size']).round(3).to_string())
print('gen Platform by platform'); t=df[df.Genre=='Platform'].groupby('Platform').hit.agg(['mean','size']); print(t[t['size']>=20].round(3).to_string())
print('Platform-genre vs other within platform')
d=df.assign(f=df.Genre=='Platform').groupby('Platform').apply(lambda s: pd.Series({'in':s[s.f].hit.mean(),'out':s[~s.f].hit.mean(),'n_in':s.f.sum()}))
print(d[d.n_in>=30].round(3).to_string())
print('PC within genre'); pc=df.assign(f=df.Platform=='PC').groupby('Genre').apply(lambda s: pd.Series({'pc':s[s.f].hit.mean(),'other':s[~s.f].hit.mean(),'n_pc':s.f.sum()})); print(pc.round(3).to_string())
print('Strategy alone', df[df.Genre=='Strategy'].hit.mean().round(3), 'Adventure alone', df[df.Genre=='Adventure'].hit.mean().round(3))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
pd.set_option('display.width',220)
df=pd.read_csv('vgsales.csv')
yr=df.groupby('Year').hit.mean(); df['exp']=df.Year.map(yr).fillna(df.hit.mean())
hd=['PS2','PS3','X360','XB']
g=df.Platform.isin(hd)
print('HD-era console group', df[g].hit.mean().round(3), df[~g].hit.mean().round(3), g.sum())
a=df[(df.Genre=='Action')]
d=a.assign(f=a.Platform.isin(hd)).groupby('f').hit.agg(['mean','size']); print(d.round(3))
ac=df.assign(f=(df.Genre=='Action')&df.Platform.isin(hd)); print('action hd', ac[ac.f].hit.mean().round(3), ac[ac.f].shape[0], 'action elsewhere', ac[(df.Genre=='Action')&~df.Platform.isin(hd)].hit.mean().round(3))
for pub in ['Nintendo','Electronic Arts','Activision','Ubisoft']:
    s=df[df.Publisher==pub]; print(pub, len(s), round(s.hit.mean(),3), 'exp', round(s.exp.mean(),3), 'ratio', round(s.hit.mean()/s.exp.mean(),2))
print('Publisher missing hit', df[df.Publisher.isna()].hit.mean().round(3), df.Publisher.isna().sum())
print('Year missing hit', df[df.Year.isna()].hit.mean().round(3), df.Year.isna().sum())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
pd.set_option('display.width',220)
df=pd.read_csv('vgsales.csv')
f=df.Publisher=='Nintendo'
d=df.assign(f=f).groupby('Platform').apply(lambda s: pd.Series({'nin':s[s.f].hit.mean(),'other':s[~s.f].hit.mean(),'n_nin':s.f.sum(),'n_oth':(~s.f).sum()}))
print(d[(d.n_nin>=20)].round(3).to_string())
print('nintendo by platform'); print(df[f].groupby('Platform').hit.agg(['mean','size']).round(3).to_string())
ea=(df.Publisher=='Electronic Arts')
d2=df.assign(f=ea).groupby('Platform').apply(lambda s: pd.Series({'ea':s[s.f].hit.mean(),'other':s[~s.f].hit.mean(),'n_ea':s.f.sum()}))
print(d2[d2.n_ea>=50].round(3).to_string())
"
```

### Wrote `analysis.py`

```
"""Hit-rate analysis of vgsales.csv. Run: python -I analysis.py (from this folder)."""
import json
import pandas as pd

df = pd.read_csv("vgsales.csv")

# Year-adjusted baseline: average hit rate of all rows released in the same year.
year_rate = df.groupby("Year").hit.mean()
df["year_expected"] = df.Year.map(year_rate).fillna(df.hit.mean())

HD = ["PS2", "PS3", "X360", "XB"]
HANDHELD = ["DS", "GB", "GBA", "3DS", "PSP", "PSV"]

groups = {
    "shooter_hd": [("Genre", "==", "Shooter"), ("Platform", "in", HD)],
    "adventure_strategy": [("Genre", "in", ["Adventure", "Strategy"])],
    "handheld": [("Platform", "in", HANDHELD)],
    "platformer": [("Genre", "==", "Platform")],
    "nintendo": [("Publisher", "==", "Nintendo")],
}


def mask_for(conds):
    m = pd.Series(True, index=df.index)
    for col, op, val in conds:
        s = df[col]
        if op == "==":
            m &= s == val
        elif op == "in":
            m &= s.isin(val)
        else:
            raise ValueError(op)
    return m


results = {}
for name, conds in groups.items():
    m = mask_for(conds)
    g, o = df[m], df[~m]
    results[name] = dict(
        n_in_group=int(m.sum()),
        hit_rate_in_group=round(g.hit.mean(), 3),
        hit_rate_elsewhere=round(o.hit.mean(), 3),
        year_adjusted_ratio=round(g.hit.mean() / g.year_expected.mean(), 2),
    )

# Within-platform checks (the group's rate vs. the same platform's other rows).
def within_platform(col, val, min_n=20):
    rows = []
    for pf, s in df.groupby("Platform"):
        a = s[s[col] == val] if col != "Genre_in" else s
        b = s[s[col] != val]
        if len(a) >= min_n and len(b) >= min_n:
            rows.append((pf, a.hit.mean() - b.hit.mean()))
    return sum(d > 0 for _, d in rows), len(rows)

print(json.dumps(results, indent=1))
print("Nintendo: platforms where Nintendo > other publishers:",
      within_platform("Publisher", "Nintendo"))
print("Platformer: platforms where Platform-genre > others:",
      within_platform("Genre", "Platform"))
print("Shooter: platforms where Shooter > others (n>=30):",
      within_platform("Genre", "Shooter", 30))

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_in9z8qlw" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
hh=['DS','GB','GBA','3DS','PSP','PSV']
f=df.Platform.isin(hh)
d=df.assign(f=f).groupby('Genre').apply(lambda s: pd.Series({'hh':s[s.f].hit.mean(),'other':s[~s.f].hit.mean(),'n_hh':s.f.sum()}))
print(d.round(3).to_string()); print('genres handheld lower:', (d.hh<d.other).sum(), 'of', len(d))
"
```
