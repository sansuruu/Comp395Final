### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && ls -la && cat codebook.md && wc -l vgsales.csv && head -5 vgsales.csv && python -c "import pandas; print(pandas.__version__)"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print('dup full rows', df.duplicated().sum())
print('dup name+platform', df.duplicated(['Name','Platform']).sum())
print('Rank dup', df.Rank.duplicated().sum(), df.Rank.min(), df.Rank.max())
print(df.Platform.value_counts().to_string())
print(df.Genre.value_counts(dropna=False).to_string())
print(df.Year.value_counts(dropna=False).sort_index().to_string())
print(df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales','Global_Sales']].describe().to_string())
s=df[['NA_Sales','EU_Sales','JP_Sales','Other_Sales']].sum(axis=1)
d=(s-df.Global_Sales).abs()
print('sum mismatch >0.011:', (d>0.011).sum())
print(df[d>0.011].head(10).to_string())
print('hit mismatch', ((df.Global_Sales>=1).astype(int)!=df.hit).sum(), 'hit vals', df.hit.value_counts().to_dict())
print('global<0.1', (df.Global_Sales<0.1).sum(), 'global min', df.Global_Sales.min())
print('Name with whitespace', (df.Name!=df.Name.str.strip()).sum())
print('Publisher top', df.Publisher.value_counts().head(5).to_dict(), 'nunique',df.Publisher.nunique())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df[df.duplicated(['Name','Platform'],keep=False)].sort_values('Name').to_string())
print(df[df.Year==2017].to_string())
print('Global<0.1 hits', ((df.Global_Sales<0.1)&(df.hit==1)).sum())
print('Global==1 exactly', (df.Global_Sales==1).sum())
print(df[df.Global_Sales<0.1].Global_Sales.describe())
print('Rank order check: sorted by rank global monotone?', (df.sort_values('Rank').Global_Sales.diff().dropna()>0).sum())
print(df[df.Platform.isin(['PCFX','GG','WS','3DO','TG16','SCD','NG'])].to_string())
print('Name with multi platforms', df.Name.value_counts().head(5).to_dict())
print('Year NaN rows hits', df[df.Year.isna()].hit.mean(), 'Publisher NaN hit', df[df.Publisher.isna()].hit.mean())
print(df[df.Publisher.isna()].head(5).to_string())
print('Genre value check', sorted(df.Genre.unique()))
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print('overall', df.hit.mean(), df.hit.sum())
g=df.groupby('Genre').hit.agg(['mean','sum','size']).sort_values('mean',ascending=False); print(g.round(3).to_string())
p=df.groupby('Platform').hit.agg(['mean','sum','size']).sort_values('mean',ascending=False); print(p.round(3).to_string())
pg=df.groupby(['Platform','Genre']).hit.agg(['mean','sum','size'])
print(pg[pg['size']>=60].sort_values('mean',ascending=False).head(25).round(3).to_string())
print(pg[pg['size']>=60].sort_values('mean').head(10).round(3).to_string())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('vgsales.csv')
# platform-adjusted genre effect: observed - expected given platform mix
pr=df.groupby('Platform').hit.transform('mean')
df['exp_p']=pr
ge=df.groupby('Genre').agg(obs=('hit','mean'),exp=('exp_p','mean'),n=('hit','size'))
ge['diff']=ge.obs-ge.exp
print(ge.sort_values('diff',ascending=False).round(3).to_string())
# within-platform shooter vs rest, for platforms with >=100 rows
big=df.groupby('Platform').size(); big=big[big>=100].index
sub=df[df.Platform.isin(big)]
rows=[]
for pl,d in sub.groupby('Platform'):
    s=d[d.Genre=='Shooter'];r=d[d.Genre!='Shooter']
    if len(s)>=20: rows.append((pl,len(s),round(s.hit.mean(),3),round(r.hit.mean(),3)))
print(pd.DataFrame(rows,columns=['Plat','n_shoot','shoot','rest']).to_string())
# year
y=df.groupby(df.Year.fillna(0)).hit.agg(['mean','size']); print(y.round(3).to_string())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('vgsales.csv')
def cmp(mask,label):
    a=df[mask];b=df[~mask]
    print(f'{label}: in={a.hit.mean():.3f} n={len(a)} | out={b.hit.mean():.3f} n={len(b)}')
    # within-platform: for platforms with >=30 rows in both sides
    rows=[]
    for pl,d in df.groupby('Platform'):
        x=d[mask.loc[d.index]]; y=d[~mask.loc[d.index]]
        if len(x)>=15 and len(y)>=15: rows.append((pl,len(x),x.hit.mean(),len(y),y.hit.mean()))
    r=pd.DataFrame(rows,columns=['pl','nin','rin','nout','rout']); r['d']=r.rin-r.rout
    print('  within-platform platforms:',len(r),' in>out in',(r.d>0).sum(),' weighted diff', round(np.average(r.d,weights=r.nin+r.nout),3))
    print(r.round(3).to_string(index=False))
cmp(df.Genre=='Platform','I1 Platform genre')
cmp(df.Genre.isin(['Adventure','Strategy']),'I2 Adv/Strat')
cmp((df.Genre=='Shooter')&df.Platform.isin(['PS2','PS3','X360','PS4','XOne']),'I3 shooter big consoles')
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('vgsales.csv')
hh=['DS','3DS','PSP','PSV','GBA']
hc=['PS3','X360','PS4','XOne','Wii','PS2']
df['hh']=df.Platform.isin(hh)
print('handheld', df[df.hh].hit.mean(), df.hh.sum(), '| other', df[~df.hh].hit.mean())
# genre-adjusted expected for handheld rows: use genre rate among non-handheld rows
gr=df[~df.hh].groupby('Genre').hit.mean()
d=df[df.hh].copy(); d['exp']=d.Genre.map(gr)
print('handheld genre-expected', d.exp.mean().round(3), 'observed', d.hit.mean().round(3))
# year-window 2008-2012 comparison
w=df[df.Year.between(2008,2012)]
print('2008-12 window handheld', w[w.hh].hit.mean().round(3), len(w[w.hh]), 'other', w[~w.hh].hit.mean().round(3))
for p in hh+['PC']+hc: 
    s=w[w.Platform==p]; print(p, len(s), round(s.hit.mean(),3) if len(s) else None)
print('PC overall', df[df.Platform=='PC'].hit.mean().round(3))
print('console home list', df[df.Platform.isin(hc)].hit.mean().round(3))
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('vgsales.csv')
def cmp(mask,label,minn=15):
    a=df[mask];b=df[~mask]
    rows=[]
    for pl,d in df.groupby('Platform'):
        m=mask.loc[d.index]; x=d[m]; y=d[~m]
        if len(x)>=minn and len(y)>=minn: rows.append((pl,len(x),x.hit.mean(),len(y),y.hit.mean()))
    r=pd.DataFrame(rows,columns=['pl','nin','rin','nout','rout']); r['d']=r.rin-r.rout
    print(f'{label}: in={a.hit.mean():.3f} n={len(a)} | out={b.hit.mean():.3f} | within-platform in<out in {(r.d<0).sum()}/{len(r)}, wdiff {np.average(r.d,weights=r.nin+r.nout):.3f}')
cmp(df.Platform=='PC','PC')
cmp(df.Genre=='Puzzle','Puzzle')
cmp(df.Genre=='Puzzle','Puzzle minn30',30)
cmp(df.Platform.isin(['DS','3DS','PSP','PSV','GBA'])&df.Genre.isin(['Adventure','Strategy']),'handheld adv/strat')
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('vgsales.csv')
def cmp(mask,label,minn=15):
    a=df[mask];b=df[~mask]
    rows=[]
    for pl,d in df.groupby('Platform'):
        m=mask.loc[d.index]; x=d[m]; y=d[~m]
        if len(x)>=minn and len(y)>=minn: rows.append((pl,len(x),x.hit.mean(),len(y),y.hit.mean()))
    r=pd.DataFrame(rows,columns=['pl','nin','rin','nout','rout']); r['d']=r.rin-r.rout
    wd=np.average(r.d,weights=r.nin+r.nout) if len(r) else float('nan')
    print(f'{label}: in={a.hit.mean():.3f} n={len(a)} | out={b.hit.mean():.3f} | within-platform in<out {(r.d<0).sum()}/{len(r)} wdiff {wd:.3f}')
    return r
r=cmp(df.Genre=='Puzzle','Puzzle')
print(r.round(3).to_string(index=False))
r=cmp(df.Platform.isin(['DS','3DS','PSP','PSV','GBA'])&df.Genre.isin(['Adventure','Strategy']),'handheld adv/strat')
print(df[df.Platform=='PC'].hit.agg(['mean','size']))
"

```

### Wrote `analysis.py`

```
"""Hit-rate analysis for vgsales.csv. Run: python -I analysis.py (from this folder)."""
import json
import numpy as np
import pandas as pd

raw = pd.read_csv("vgsales.csv")

# --- cleaning -------------------------------------------------------------
# Same game, same platform, same year listed twice (Madden NFL 13 PS3 2012 with a
# 0.01M near-duplicate row; Wii de Asobu: Metroid Prime listed twice with identical
# sales). Keep the row with the higher Global_Sales.
df = raw.sort_values("Global_Sales", ascending=False)
df = df[~df.duplicated(["Name", "Platform", "Year"], keep="first")].copy()
df = df.sort_index()
print(f"rows raw={len(raw)} after dedupe={len(df)}")
print(f"overall hit rate={df.hit.mean():.4f} hits={df.hit.sum()}")

def group_stats(mask, label):
    a, b = df[mask], df[~mask]
    # within-platform check: for each platform with >=15 rows on both sides
    rows = []
    for pl, d in df.groupby("Platform"):
        m = mask.loc[d.index]
        x, y = d[m], d[~m]
        if len(x) >= 15 and len(y) >= 15:
            rows.append((pl, len(x), x.hit.mean(), len(y), y.hit.mean()))
    r = pd.DataFrame(rows, columns=["pl", "nin", "rin", "nout", "rout"])
    r["d"] = r.rin - r.rout
    wd = np.average(r.d, weights=r.nin + r.nout) if len(r) else float("nan")
    print(f"\n{label}: in={a.hit.mean():.4f} n={len(a)} hits={a.hit.sum()} | "
          f"elsewhere={b.hit.mean():.4f} n={len(b)}")
    print(f"  within-platform: in>out on {(r.d > 0).sum()}/{len(r)} platforms, weighted diff={wd:+.3f}")
    return {"n_in_group": int(len(a)), "hit_rate_in_group": round(float(a.hit.mean()), 4),
            "hit_rate_elsewhere": round(float(b.hit.mean()), 4)}

big5 = ["PS2", "PS3", "X360", "PS4", "XOne"]
handheld = ["DS", "3DS", "PSP", "PSV", "GBA"]

specs = {
    "shooter_big_consoles": (
        (df.Genre == "Shooter") & df.Platform.isin(big5),
        [["Genre", "==", "Shooter"], ["Platform", "in", big5]]),
    "platform_genre": (
        df.Genre == "Platform",
        [["Genre", "==", "Platform"]]),
    "adventure_strategy": (
        df.Genre.isin(["Adventure", "Strategy"]),
        [["Genre", "in", ["Adventure", "Strategy"]]]),
    "handheld": (
        df.Platform.isin(handheld),
        [["Platform", "in", handheld]]),
    "puzzle": (
        df.Genre == "Puzzle",
        [["Genre", "==", "Puzzle"]]),
}

out = {}
for k, (mask, cond) in specs.items():
    stats = group_stats(mask, k)
    out[k] = {"group": cond, **stats}

print("\n" + json.dumps(out, indent=1))

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_5yl__8r4" && python -I analysis.py
```
