### Ran

```bash
mkdir -p "/c/Users/andre/AppData/Local/Temp/vg_review_scripts" && cat > "/c/Users/andre/AppData/Local/Temp/vg_review_scripts/check2.py" <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
df["hit"] = (df.Global_Sales >= 1).astype(int)
print("rows", len(df), "hit rate", round(df.hit.mean(),3), "min", df.Global_Sales.min())
print("hit mismatch", ((df.Global_Sales>=1).astype(int)!=df.hit).sum())
def chk(name, m, base=None):
    base = pd.Series(True, index=df.index) if base is None else base
    a = df[m & base]; b = df[~m & base]
    print(f"{name}: in={a.hit.mean():.3f} n={len(a)} | else={b.hit.mean():.3f} n={len(b)}")
G=df.Genre; P=df.Platform; Y=df.Year
chk("Adventure", G=="Adventure")
chk("Strategy", G=="Strategy")
chk("Shooter", G=="Shooter")
chk("Shooter 2008+", (G=="Shooter"), Y>=2008)
chk("Shooter 2008+ vs same-era", (G=="Shooter")&(Y>=2008), Y>=2008)
chk("Platform genre", G=="Platform")
chk("Racing PS2/PS3", (G=="Racing")&P.isin(["PS2","PS3"]))
chk("Racing", G=="Racing")
chk("PSV", P=="PSV")
chk("PSV 2011+", P=="PSV", Y>=2011)
chk("PSP", P=="PSP")
print("Year dist by platform (median):"); print(df.groupby("Platform").Year.median().round(0).to_string())
print("hit by year"); print(df.groupby("Year").hit.mean().round(2).to_string())
print("PSV genre mix"); print(df[P=="PSV"].Genre.value_counts().head(8).to_string())
print("dup Name+Platform", df.duplicated(["Name","Platform"]).sum())
print("Rank vs hit: hit mean by Rank decile"); print(df.groupby(pd.qcut(df.Rank,5)).hit.mean().round(3).to_string())
print("Sum of Global_Sales by Platform-genre subsets (games per platform) top", df.Platform.value_counts().head(5).to_string())
EOF
cd "/c/Users/andre/AppData/Local/Temp/vg_reviewer_aqjr51yv" && python -I "/c/Users/andre/AppData/Local/Temp/vg_review_scripts/check2.py" vgsales.csv
```

### Ran

```bash
cat > "/c/Users/andre/AppData/Local/Temp/vg_review_scripts/check3.py" <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
df["hit"] = (df.Global_Sales >= 1).astype(int)
d = df[df.Year>=2002]
def chk(name, d, m):
    print(f"{name}: in={d[m].hit.mean():.3f} n={m.sum()} | else={d[~m].hit.mean():.3f} n={(~m).sum()}")
G=d.Genre; P=d.Platform
chk("2002+ Adventure", d, G=="Adventure")
chk("2002+ Strategy", d, G=="Strategy")
chk("2002+ Platform genre", d, G=="Platform")
chk("2002+ Racing PS2/PS3", d, (G=="Racing")&P.isin(["PS2","PS3"]))
chk("2002+ PSV", d, P=="PSV")
chk("2002+ Shooter", d, G=="Shooter")
print("--- Racing PS2/PS3 confound checks (all years)")
R = df[df.Genre=="Racing"]
print(R.groupby("Platform").hit.agg(["mean","size"]).round(3).sort_values("size",ascending=False).head(8).to_string())
print("PS2 overall", round(df[df.Platform=="PS2"].hit.mean(),3), len(df[df.Platform=="PS2"]))
print("PS3 overall", round(df[df.Platform=="PS3"].hit.mean(),3), len(df[df.Platform=="PS3"]))
print("Non-racing on PS2/PS3", round(df[(df.Genre!="Racing")&df.Platform.isin(["PS2","PS3"])].hit.mean(),3))
print("Racing not PS2/PS3", round(df[(df.Genre=="Racing")&~df.Platform.isin(["PS2","PS3"])].hit.mean(),3), len(df[(df.Genre=="Racing")&~df.Platform.isin(["PS2","PS3"])]))
print("--- Shooter by era")
for lo,hi in [(1980,2007),(2008,2011),(2012,2017)]:
    e = df[(df.Year>=lo)&(df.Year<=hi)]
    m = e.Genre=="Shooter"
    print(lo,hi, "shooter", round(e[m].hit.mean(),3), m.sum(), "other", round(e[~m].hit.mean(),3))
print("--- PSV by genre")
V = df[df.Platform=="PSV"]
print(V.groupby("Genre").hit.agg(["mean","size"]).round(3).to_string())
print("Other platforms same genre, Action:", round(df[(df.Genre=="Action")&(df.Platform!="PSV")].hit.mean(),3))
print("PSV vs PSP-era-matched 2011+ others:", round(df[(df.Year>=2011)&(df.Platform!="PSV")].hit.mean(),3))
EOF
cd "/c/Users/andre/AppData/Local/Temp/vg_reviewer_aqjr51yv" && python -I "/c/Users/andre/AppData/Local/Temp/vg_review_scripts/check3.py" vgsales.csv
```

### Ran

```bash
cat > "/c/Users/andre/AppData/Local/Temp/vg_review_scripts/check4.py" <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
df["hit"] = (df.Global_Sales >= 1).astype(int)
m = (df.Genre=="Racing") & df.Platform.isin(["PS","PS2","PS3"])
print("Racing PS/PS2/PS3: in", round(df[m].hit.mean(),3), m.sum(), "| complement", round(df[~m].hit.mean(),3), (~m).sum())
m2 = (df.Genre=="Shooter") & (df.Year>=2008)
print("Shooter 2008+ complement", round(df[~m2].hit.mean(),3), "| same-era other", round(df[(~m2)&(df.Year>=2008)].hit.mean(),3), ((~m2)&(df.Year>=2008)).sum())
EOF
cd "/c/Users/andre/AppData/Local/Temp/vg_reviewer_aqjr51yv" && python -I "/c/Users/andre/AppData/Local/Temp/vg_review_scripts/check4.py" vgsales.csv; rm -rf "/c/Users/andre/AppData/Local/Temp/vg_review_scripts"; ls
```
