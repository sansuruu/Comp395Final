### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/vg_analyst_4lb60090" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
mkdir -p "C:/Users/andre/AppData/Local/Temp/vg_scripts" && cat > "C:/Users/andre/AppData/Local/Temp/vg_scripts/explore.py" <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
print(df.shape); print(df.dtypes); print(df.isna().sum())
print("dup rows:", df.duplicated().sum(), " dup Name+Platform:", df.duplicated(["Name","Platform"]).sum())
print("hit mismatch vs Global>=1:", ((df.Global_Sales>=1).astype(int)!=df.hit).sum(), "hit rate", df.hit.mean())
s = df[["NA_Sales","EU_Sales","JP_Sales","Other_Sales"]].sum(axis=1)
print("sum mismatch >0.01:", ((s-df.Global_Sales).abs()>0.011).sum())
print("min global", df.Global_Sales.min())
print(df.Platform.value_counts().to_string())
print(df.Genre.value_counts().to_string())
print(df.Year.describe())
EOF
cd "C:/Users/andre/AppData/Local/Temp/vg_analyst_4lb60090" && python -I "C:/Users/andre/AppData/Local/Temp/vg_scripts/explore.py" vgsales.csv
```

### Ran

```bash
cat > "C:/Users/andre/AppData/Local/Temp/vg_scripts/analyze.py" <<'EOF'
import sys, pandas as pd
pd.set_option("display.width", 200)
df = pd.read_csv(sys.argv[1])
print(df[df.duplicated(["Name","Platform"], keep=False)][["Rank","Name","Platform","Year","Genre","Global_Sales"]].to_string())
s = df[["NA_Sales","EU_Sales","JP_Sales","Other_Sales"]].sum(axis=1)
print(df[(s-df.Global_Sales).abs()>0.011][["Name","Platform","Global_Sales"]].assign(parts=s).to_string())
def t(g, n=15):
    r = df.groupby(g).hit.agg(["mean","size"]).sort_values("mean", ascending=False)
    print(r.round(3).to_string()); print()
t("Genre"); t("Platform", 30)
print("Publisher top by n>=100"); p = df.groupby("Publisher").hit.agg(["mean","size"]); print(p[p["size"]>=100].sort_values("mean",ascending=False).round(3).head(15).to_string()); print()
g = df.groupby(["Genre","Platform"]).hit.agg(["mean","size"]).reset_index()
print(g[g["size"]>=50].sort_values("mean",ascending=False).round(3).to_string())
df["Era"] = pd.cut(df.Year, [1979,1995,2001,2007,2011,2020], labels=["<=1995","96-01","02-07","08-11","12+"])
print(df.groupby("Era", observed=True).hit.agg(["mean","size"]).round(3))
print(df.groupby(["Era","Genre"], observed=True).hit.agg(["mean","size"]).round(3).unstack(0)["mean"].round(2).to_string())
EOF
cd "C:/Users/andre/AppData/Local/Temp/vg_analyst_4lb60090" && python -I "C:/Users/andre/AppData/Local/Temp/vg_scripts/analyze.py" vgsales.csv
```

### Ran

```bash
cat > "C:/Users/andre/AppData/Local/Temp/vg_scripts/check.py" <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
def chk(name, mask, base=None):
    base = df if base is None else df[base]
    a = df[mask]; b = base[~mask.loc[base.index]]
    print(f"{name}: in={a.hit.mean():.3f} n={len(a)} | elsewhere={b.hit.mean():.3f} n={len(b)}")
chk("Adventure", df.Genre=="Adventure")
chk("Strategy", df.Genre=="Strategy")
chk("Shooter", df.Genre=="Shooter")
chk("Shooter X360", (df.Genre=="Shooter")&(df.Platform=="X360"))
chk("Shooter Year>=2008", (df.Genre=="Shooter")&(df.Year>=2008), df.Year>=2008)
chk("Shooter Year>=2012", (df.Genre=="Shooter")&(df.Year>=2012), df.Year>=2012)
chk("PSV", df.Platform=="PSV")
chk("PSP", df.Platform=="PSP")
chk("PSV or PSP", df.Platform.isin(["PSV","PSP"]))
chk("PSV or PSP, Year>=2011", df.Platform.isin(["PSV","PSP"]) & (df.Year>=2011), df.Year>=2011)
chk("Racing PS2/PS/PS3", (df.Genre=="Racing")&df.Platform.isin(["PS","PS2","PS3"]))
chk("Racing", df.Genre=="Racing")
chk("Action PSV", (df.Genre=="Action")&(df.Platform=="PSV"))
chk("Sports Year>=2012", (df.Genre=="Sports")&(df.Year>=2012), df.Year>=2012)
chk("Puzzle", df.Genre=="Puzzle")
chk("Platform genre", df.Genre=="Platform")
chk("Nintendo published", df.Publisher=="Nintendo")
chk("Nintendo Wii", (df.Publisher=="Nintendo")&(df.Platform=="Wii"))
chk("Sports Wii", (df.Genre=="Sports")&(df.Platform=="Wii"))
chk("Shooter PS3", (df.Genre=="Shooter")&(df.Platform=="PS3"))
chk("Sports PS3", (df.Genre=="Sports")&(df.Platform=="PS3"))
chk("Shooter X360 or PS3", (df.Genre=="Shooter")&df.Platform.isin(["X360","PS3"]))
chk("Adventure in 2002+", (df.Genre=="Adventure")&(df.Year>=2002), df.Year>=2002)
print(df[df.Genre=="Adventure"].Platform.value_counts().head(8).to_string())
print(df[(df.Genre=="Adventure")].groupby("Year").hit.mean().round(2).tail(12).to_string())
EOF
cd "C:/Users/andre/AppData/Local/Temp/vg_analyst_4lb60090" && python -I "C:/Users/andre/AppData/Local/Temp/vg_scripts/check.py" vgsales.csv
```

### Ran

```bash
cat > "C:/Users/andre/AppData/Local/Temp/vg_scripts/era.py" <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1]); d = df[df.Year>=2002]
def chk(n, m):
    print(f"{n} (2002+): in={d[m].hit.mean():.3f} n={m.sum()} | else={d[~m].hit.mean():.3f} n={(~m).sum()}")
chk("Racing on PS/PS2/PS3", (d.Genre=="Racing")&d.Platform.isin(["PS2","PS3"]))
chk("Racing", d.Genre=="Racing")
chk("Platform genre", d.Genre=="Platform")
chk("Strategy", d.Genre=="Strategy")
chk("Adventure", d.Genre=="Adventure")
chk("PSV", d.Platform=="PSV")
EOF
cd "C:/Users/andre/AppData/Local/Temp/vg_analyst_4lb60090" && python -I "C:/Users/andre/AppData/Local/Temp/vg_scripts/era.py" vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/vg_analyst_4lb60090" && cat > insights.py <<'EOF'
import json, sys
import pandas as pd
df = pd.read_csv(sys.argv[1])
OPS = {"==": lambda s, v: s == v, "!=": lambda s, v: s != v, "<": lambda s, v: s < v,
       "<=": lambda s, v: s <= v, ">": lambda s, v: s > v, ">=": lambda s, v: s >= v,
       "in": lambda s, v: s.isin(v)}
GROUPS = [
    ("Adventure games are almost never hits: 2.8% of them reach 1M copies versus 13.5% of all other games.",
     [["Genre", "==", "Adventure"]]),
    ("Strategy games rarely hit: 5.0% reach 1M copies versus 13.0% of other games.",
     [["Genre", "==", "Strategy"]]),
    ("Shooters released since 2008 hit at 23.1%, well above the 9.3% for other games from those years.",
     [["Genre", "==", "Shooter"], ["Year", ">=", 2008]]),
    ("Platformer games (Genre = Platform) hit at 22.0%, versus 12.2% for all other games.",
     [["Genre", "==", "Platform"]]),
    ("Racing games on PS2 or PS3 hit at 25.8%, about double the 12.3% for other games.",
     [["Genre", "==", "Racing"], ["Platform", "in", ["PS2", "PS3"]]]),
    ("PS Vita games almost never hit: 2.2% reach 1M copies versus 13.0% elsewhere.",
     [["Platform", "==", "PSV"]]),
]
out = []
for stmt, conds in GROUPS:
    m = pd.Series(True, index=df.index)
    for c, op, v in conds:
        m &= OPS[op](df[c], v)
    out.append({"statement": stmt, "group": conds,
                "hit_rate_in_group": round(df.hit[m].mean(), 3),
                "hit_rate_elsewhere": round(df.hit[~m].mean(), 3),
                "n_in_group": int(m.sum())})
    print(out[-1]["n_in_group"], out[-1]["hit_rate_in_group"], out[-1]["hit_rate_elsewhere"], conds)
with open("insights.json", "w") as f:
    json.dump({"insights": out}, f, indent=1)
print(json.dumps({"insights": out}))
EOF
python -I insights.py vgsales.csv; rm -f "C:/Users/andre/AppData/Local/Temp/vg_scripts/"*.py; rmdir "C:/Users/andre/AppData/Local/Temp/vg_scripts"; ls
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/vg_analyst_4lb60090" && sed -i 's|Shooters released since 2008 hit at 23.1%, well above the 9.3% for other games from those years.|Shooters released since 2008 hit at 23.1%, versus 12.3% for all other games.|; s|Racing games on PS2 or PS3 hit at 25.8%, about double the 12.3% for other games.|Racing games on PS2 or PS3 hit at 25.6%, about double the 12.4% for other games.|' insights.py && python -I insights.py vgsales.csv | tail -1 && python -I -c "import json;print(len(json.load(open('insights.json'))['insights']))"
```
