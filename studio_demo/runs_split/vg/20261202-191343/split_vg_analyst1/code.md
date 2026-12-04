### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_rbnj5wkr" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv && which python python3; python --version 2>&1; python -c "import pandas; print(pandas.__version__)" 2>&1
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_rbnj5wkr" && cat > explore.py <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv", keep_default_na=False)
print(df.shape); print(df.dtypes)
print("empty names:", (df.Name.str.strip()=="").sum(), "empty plat:", (df.Platform.str.strip()=="").sum(), "empty genre:", (df.Genre.str.strip()=="").sum())
print("hit values:", df.hit.value_counts(dropna=False).to_dict())
print("overall hit rate:", round(df.hit.mean(),3))
print("dup rows:", df.duplicated().sum(), "dup name+platform:", df.duplicated(["Name","Platform"]).sum())
print("Genre counts:\n", df.Genre.value_counts())
print("Platform counts:\n", df.Platform.value_counts())
print("Whitespace issues:", (df.Genre!=df.Genre.str.strip()).sum(), (df.Platform!=df.Platform.str.strip()).sum())
print(df[df.duplicated(["Name","Platform"], keep=False)].sort_values("Name").head(20).to_string())
EOF
python explore.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_rbnj5wkr" && cat > analyze.py <<'EOF'
import pandas as pd
pd.set_option("display.width", 200)
df = pd.read_csv("vgsales.csv", keep_default_na=False)
base = df.hit.mean()
g = df.groupby("Genre").hit.agg(["mean","sum","count"]).sort_values("mean", ascending=False)
print(g.round(3)); print()
p = df.groupby("Platform").hit.agg(["mean","sum","count"]).sort_values("mean", ascending=False)
print(p.round(3).to_string()); print()
gp = df.groupby(["Platform","Genre"]).hit.agg(["mean","sum","count"])
print(gp[gp["count"]>=40].sort_values("mean", ascending=False).round(3).to_string()); print()
# hit rate by platform era proxy
print("Action on PS2:", df[(df.Genre=="Action")&(df.Platform=="PS2")].hit.agg(["mean","count"]).round(3).tolist())
# genre hit rate excluding platforms with count <40
big = p[p["count"]>=100].index
sub = df[df.Platform.isin(big)]
print("Genre within big platforms:\n", sub.groupby("Genre").hit.agg(["mean","count"]).sort_values("mean",ascending=False).round(3))
print("Platform share of hits, sum hits per platform:")
print(df.groupby("Platform").hit.sum().sort_values(ascending=False).head(10))
EOF
python analyze.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_rbnj5wkr" && cat > groups.py <<'EOF'
import pandas as pd, numpy as np, math, json
df = pd.read_csv("vgsales.csv", keep_default_na=False)
def ev(name, mask):
    n = int(mask.sum()); h = int(df.hit[mask].sum())
    rin = h/n; rout = (df.hit[~mask].sum())/(~mask).sum()
    p = df.hit.mean()
    se = math.sqrt(p*(1-p)*(1/n+1/(~mask).sum()))
    z = (rin-rout)/se
    print(f"{name}: in {h}/{n}={rin:.3f} | elsewhere {rout:.3f} | z={z:.2f}")
ev("Shooter", df.Genre=="Shooter")
ev("Shooter on PS2/PS3/X360", (df.Genre=="Shooter")&df.Platform.isin(["PS2","PS3","X360"]))
ev("Shooter not on PS2/PS3/X360", (df.Genre=="Shooter")&~df.Platform.isin(["PS2","PS3","X360"]))
ev("Strategy or Adventure", df.Genre.isin(["Strategy","Adventure"]))
ev("DS/PSP/PSV", df.Platform.isin(["DS","PSP","PSV"]))
ev("PC", df.Platform=="PC")
ev("PS2/PS3/X360", df.Platform.isin(["PS2","PS3","X360"]))
ev("Action on PS2/PS3/X360", (df.Genre=="Action")&df.Platform.isin(["PS2","PS3","X360"]))
ev("PS4", df.Platform=="PS4")
ev("Shooter on X360", (df.Genre=="Shooter")&(df.Platform=="X360"))
ev("Role-Playing", df.Genre=="Role-Playing")
ev("Puzzle", df.Genre=="Puzzle")
ev("Strategy", df.Genre=="Strategy")
ev("Adventure", df.Genre=="Adventure")
ev("DS", df.Platform=="DS")
ev("PSP", df.Platform=="PSP")
ev("PSV", df.Platform=="PSV")
ev("Misc", df.Genre=="Misc")
ev("Sports on Wii", (df.Genre=="Sports")&(df.Platform=="Wii"))
ev("NES or GB", df.Platform.isin(["NES","GB"]))
ev("Strategy or Adventure on PS2/PS3/X360", df.Genre.isin(["Strategy","Adventure"])&df.Platform.isin(["PS2","PS3","X360"]))
print("unique games:", df.Name.nunique(), "rows:", len(df))
print("games with >1 platform row:", (df.Name.value_counts()>1).sum())
EOF
python groups.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_rbnj5wkr" && cat > final_json.py <<'EOF'
import pandas as pd, json
df = pd.read_csv("vgsales.csv", keep_default_na=False)
C = {
 "shooter_consoles": [["Genre","==","Shooter"],["Platform","in",["PS2","PS3","X360"]]],
 "action_consoles": [["Genre","==","Action"],["Platform","in",["PS2","PS3","X360"]]],
 "strat_adv": [["Genre","in",["Strategy","Adventure"]]],
 "handheld": [["Platform","in",["DS","PSP","PSV"]]],
 "pc": [["Platform","==","PC"]],
 "ps4": [["Platform","==","PS4"]],
}
def mask(conds):
    m = pd.Series(True, index=df.index)
    for c,op,v in conds:
        s = df[c]
        m &= {"==":s==v,"!=":s!=v,"in":s.isin(v)}[op]
    return m
out = {}
for k,conds in C.items():
    m = mask(conds)
    out[k] = dict(n=int(m.sum()), rin=round(df.hit[m].mean(),3), rout=round(df.hit[~m].mean(),3))
    print(k, out[k])
json.dump(out, open("insight_stats.json","w"), indent=1)
EOF
python final_json.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_rbnj5wkr" && python - <<'EOF'
import re
src = open("final_json.py").read()
src = src.replace('        m &= {"==":s==v,"!=":s!=v,"in":s.isin(v)}[op]',
'        cond = (s==v) if op=="==" else (s!=v) if op=="!=" else s.isin(v)\n        m &= cond')
open("final_json.py","w").write(src)
EOF
python final_json.py
```
