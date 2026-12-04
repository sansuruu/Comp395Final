### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && ls -la && cat codebook.md && wc -l vgsales.csv && head -5 vgsales.csv && which python python3; python --version 2>&1; python -c "import pandas; print(pandas.__version__)" 2>&1
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && cat > profile.py <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.describe(include="all").T.to_string())
for c in ["Platform","Genre"]:
    print(df[c].value_counts(dropna=False).to_string())
print("Publisher n:", df["Publisher"].nunique())
print("dup rows:", df.duplicated().sum(), " dup Name+Platform:", df.duplicated(["Name","Platform"]).sum())
s = df[["NA_Sales","EU_Sales","JP_Sales","Other_Sales"]].sum(axis=1)
diff = (s - df["Global_Sales"]).abs()
print("sum mismatch >0.011:", (diff>0.011).sum()); print(df[diff>0.011].head(10).to_string())
print("hit mismatch:", ((df.Global_Sales>=1).astype(int)!=df.hit).sum())
print("neg sales:", (df[["NA_Sales","EU_Sales","JP_Sales","Other_Sales","Global_Sales"]]<0).sum().to_dict())
print("Global<0.1:", (df.Global_Sales<0.1).sum(), " min global", df.Global_Sales.min())
print("Year values:", sorted(df.Year.dropna().unique())[:5], sorted(df.Year.dropna().unique())[-5:])
print("Rank dup:", df.Rank.duplicated().sum(), "Rank range", df.Rank.min(), df.Rank.max())
print(df[df.Name.str.strip()!=df.Name].shape, df.Name.str.contains(r"\s{2,}").sum())
print(df.Name.nunique())
EOF
python -I profile.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && cat > explore1.py <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])
print(df[df.duplicated(["Name","Platform"], keep=False)].sort_values("Name").to_string())
print(df.Publisher.value_counts().tail(8).to_string())
print([p for p in df.Publisher.unique() if p.strip().lower() in ("n/a","unknown","none","-","")])
print(df.Name[df.Name.str.contains(r"\s{2,}")].tolist())
print("Global <0.1 share:", (df.Global_Sales<0.1).mean())
print(df.groupby("Platform").Year.agg(["min","max","count"]).sort_values("count").to_string())
print("Year missing by platform:", df[df.Year.isna()].Platform.value_counts().head(8).to_dict())
print("Year missing hit rate:", df[df.Year.isna()].hit.mean(), df[df.Year.notna()].hit.mean())
print("Year 2016/2017 rows:", (df.Year>=2016).sum(), df[df.Year>=2016].Platform.value_counts().to_dict())
EOF
python -I explore1.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && cat > explore1.py <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])
pubs = df.Publisher.dropna().unique()
print([p for p in pubs if p.strip().lower() in ("n/a","unknown","none","-")])
print("Publisher missing with Year:", df[df.Publisher.isna()].Platform.value_counts().head(5).to_dict())
print("Name with double space:", df.Name[df.Name.str.contains(r"\s{2,}")].tolist())
print("Global <0.1 share:", (df.Global_Sales<0.1).mean())
print(df.groupby("Platform").Year.agg(["min","max","count"]).sort_values("count").to_string())
print("Year missing hit rate:", df[df.Year.isna()].hit.mean(), df[df.Year.notna()].hit.mean())
print("Rows Year>=2016:", (df.Year>=2016).sum(), df[df.Year>=2016].Platform.value_counts().to_dict())
print("Rank vs Global order violations:", (df.sort_values("Rank").Global_Sales.diff()>0).sum())
EOF
python -I explore1.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && cat > explore2.py <<'EOF'
import pandas as pd, numpy as np
pd.set_option("display.width",200)
df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])
print("Publisher Unknown n:", (df.Publisher=="Unknown").sum(), "hit rate", df[df.Publisher=="Unknown"].hit.mean())
print("overall", df.hit.mean(), len(df))
g = df.groupby("Genre").hit.agg(["mean","size","sum"]).sort_values("mean",ascending=False); print(g.to_string())
p = df.groupby("Platform").hit.agg(["mean","size"]).sort_values("mean",ascending=False); print(p[p["size"]>=100].to_string())
# year-adjusted: expected hit rate per row given Year bucket
df["yb"] = pd.cut(df.Year, [0,1999,2004,2009,2012,2020], labels=False)
df["yb"]=df["yb"].cat.add_categories(-1).fillna(-1) if hasattr(df["yb"],"cat") else df["yb"]
yb_rate = df.groupby("yb").hit.transform("mean")
df["excess"] = df.hit - yb_rate
print("Genre excess (year-adjusted):"); print(df.groupby("Genre").excess.agg(["mean","size"]).sort_values("mean",ascending=False).round(3).to_string())
print("Platform excess (year-adjusted), n>=100:"); pe=df.groupby("Platform").excess.agg(["mean","size"]); print(pe[pe["size"]>=100].sort_values("mean",ascending=False).round(3).to_string())
print("Genre x Platform hit rate, n>=60, top 25:")
gp = df.groupby(["Genre","Platform"]).hit.agg(["mean","size"]); gp=gp[gp["size"]>=60].sort_values("mean",ascending=False); print(gp.head(25).round(3).to_string()); print(gp.tail(8).round(3).to_string())
print("Genre share by platform era (hit by Year bucket):")
print(df.groupby("yb").hit.agg(["mean","size"]).round(3).to_string())
EOF
python -I explore2.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && cat > explore3.py <<'EOF'
import pandas as pd, numpy as np
pd.set_option("display.width",200)
df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])
d = df.dropna(subset=["Year"]).copy()
d["yb"] = pd.cut(d.Year, [1979,1999,2004,2009,2012,2017], labels=False)
d["cell_exp_pY"] = d.groupby(["Platform","yb"]).hit.transform("mean")
d["cell_exp_gY"] = d.groupby(["Genre","yb"]).hit.transform("mean")
# Genre effect adjusted for platform x era
d["exp_platera"] = d.groupby(["Platform","yb"]).hit.transform("mean")
print("Genre excess vs platform-era cell (leave-in):")
print(d.assign(ex=d.hit-d.exp_platera).groupby("Genre").ex.agg(["mean","size"]).round(3).sort_values("mean").to_string())
# Platform effect adjusted for genre x era
d["exp_genera"] = d.groupby(["Genre","yb"]).hit.transform("mean")
print("Platform excess vs genre-era cell:")
print(d.assign(ex=d.hit-d.exp_genera).groupby("Platform").ex.agg(["mean","size"]).query("size>=100").round(3).sort_values("mean").to_string())
# Platform type
home = {"PS","PS2","PS3","PS4","X360","XB","XOne","Wii","WiiU","GC","N64","SNES","NES","2600","GEN","SAT","DC","PS4"}
df["type"] = np.where(df.Platform.isin(["DS","3DS","PSP","PSV","GB","GBA","WS","NG","GG"]),"handheld",np.where(df.Platform.isin(["PC"]),"PC","console"))
print(df.groupby("type").hit.agg(["mean","size"]).round(3))
# Shooter on X360/PS3 concentration
s = df[(df.Genre=="Shooter")&(df.Platform.isin(["X360","PS3"]))]
print("Shooter X360/PS3 n, hits, distinct names:", len(s), s.hit.sum(), s.Name.nunique())
print("Top hit-contributing shooter franchises:", s[s.hit==1].Name.str.split(":").str[0].value_counts().head(10).to_dict())
print("Shooter X360/PS3 hit rate excluding Call of Duty / Battlefield / Halo / Gears / Medal of Honor:")
ex = s[~s.Name.str.contains("Call of Duty|Battlefield|Halo|Gears|Medal of Honor|Killzone|Uncharted|Destiny|Borderlands|Bioshock|Metal Gear", regex=True)]
print(len(ex), ex.hit.mean().round(3))
print("Shooter rest-of-genre hit rate on other platforms:", df[(df.Genre=="Shooter")&(~df.Platform.isin(["X360","PS3"]))].hit.mean().round(3), (df.Genre=="Shooter").sum())
print("Shooter hit rate by platform (n>=20):"); print(df[df.Genre=="Shooter"].groupby("Platform").hit.agg(["mean","size"]).query("size>=20").round(3).to_string())
# Platform genre per-platform
print("Platform genre by platform (n>=20):"); print(df[df.Genre=="Platform"].groupby("Platform").hit.agg(["mean","size"]).query("size>=20").round(3).to_string())
# Strategy & Adventure by platform
for g in ["Strategy","Adventure"]:
    print(g, "by platform n>=40:"); print(df[df.Genre==g].groupby("Platform").hit.agg(["mean","size"]).query("size>=40").round(3).to_string())
print("Strategy/Adventure publisher top:", df[df.Genre.isin(["Strategy","Adventure"])].Publisher.value_counts().head(5).to_dict())
print("Strategy/Adventure hits by Year:", df[df.Genre.isin(["Strategy","Adventure"])].groupby(pd.cut(df.Year,[1979,1999,2004,2009,2012,2017])).hit.mean().round(3).to_dict())
EOF
python -I explore3.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && cat > check_final.py <<'EOF'
import pandas as pd, numpy as np, json, sys
df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])
CONSOLE = ["PS","PS2","PS3","PS4","X360","XB","XOne","Wii","WiiU","GC","N64","SNES","NES","2600","SAT","DC","GEN"]
d = df.dropna(subset=["Year"]).copy()
d["yb"] = pd.cut(d.Year, [1979,1999,2004,2009,2012,2017], labels=False)
d["console"] = d.Platform.isin(CONSOLE)
d["exp"] = d.groupby(["console","yb"]).hit.transform("mean")
print("console vs non-console, era-adjusted:", d.groupby("console").apply(lambda x:(x.hit-x.exp).mean()).round(3).to_dict())
print(d.groupby(["console","yb"]).hit.mean().unstack().round(3).to_string())
print("PSV era-cell check:", d[d.Platform=="PSV"].hit.mean().round(3), d[d.Platform=="PSV"].Year.value_counts().sort_index().to_dict())
print("PS4 Year:", df[df.Platform=="PS4"].Year.value_counts().sort_index().to_dict())
EOF
python -I check_final.py 2>&1 | grep -v Warning
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_fpd0e6t_" && cat > evaluate.py <<'EOF'
import pandas as pd, numpy as np, json
df = pd.read_csv("vgsales.csv", keep_default_na=False, na_values=[""])
CONSOLE = ["PS","PS2","PS3","PS4","X360","XB","XOne","Wii","WiiU","GC","N64","SNES","NES","2600","SAT","DC","GEN"]
OPS = {"==":lambda s,v:s==v,"!=":lambda s,v:s!=v,"<":lambda s,v:s<v,"<=":lambda s,v:s<=v,">":lambda s,v:s>v,">=":lambda s,v:s>=v,"in":lambda s,v:s.isin(v)}
def mask(conds):
    m = pd.Series(True, index=df.index)
    for c,o,v in conds: m &= OPS[o](df[c], v).fillna(False).astype(bool)
    return m
groups = {
 "shooter": [["Genre","==","Shooter"]],
 "platform_genre": [["Genre","==","Platform"]],
 "strat_adv": [["Genre","in",["Strategy","Adventure"]]],
 "shooter_x360_ps3": [["Genre","==","Shooter"],["Platform","in",["X360","PS3"]]],
 "ps4": [["Platform","==","PS4"]],
 "psv": [["Platform","==","PSV"]],
 "console_2000": [["Platform","in",CONSOLE],["Year",">=",2000]],
}
for k,g in groups.items():
    m = mask(g)
    print(f"{k:18s} n={m.sum():5d} in={df.hit[m].mean():.4f} elsewhere={df.hit[~m].mean():.4f} n_else={(~m).sum()}")
# sanity: shooter excluding franchise concentration; console 2000 breakdown
m=mask(groups["console_2000"]); print("console2000 n",m.sum(), "nonconsole 2000+:", df.hit[(~df.Platform.isin(CONSOLE))&(df.Year>=2000)].mean().round(4), ((~df.Platform.isin(CONSOLE))&(df.Year>=2000)).sum())
print("PSV vs same-era (2011-2016) others:", df.hit[(df.Platform!="PSV")&(df.Year.between(2011,2016))].mean().round(4))
print("PS4 vs same-era (2013-2016) others:", df.hit[(df.Platform!="PS4")&(df.Year.between(2013,2016))].mean().round(4))
print("Shooter vs other genres same-era? all overall", df.hit.mean().round(4))
json.dump({k:[list(c) for c in v] for k,v in groups.items()}, open("groups.json","w"))
EOF
python -I evaluate.py
```
