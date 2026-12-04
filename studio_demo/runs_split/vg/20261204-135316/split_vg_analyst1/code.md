### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_bqc8pdvu" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_bqc8pdvu" && python -I -c "import pandas; print(pandas.__version__)" 2>&1; python -I -c "import sys; print(sys.version)"
```

### Wrote `explore.py`

```
import pandas as pd

df = pd.read_csv("vgsales.csv", dtype=str, keep_default_na=False)
print("shape", df.shape)
print("empty cells per column:\n", (df == "").sum())
print("unique hit values:", df["hit"].unique())
df["hit"] = df["hit"].astype(int)
print("overall hit rate", round(df.hit.mean(), 4), "n", len(df))
print("exact duplicate rows:", df.duplicated().sum())
print("duplicate (Name,Platform):", df.duplicated(["Name", "Platform"]).sum())
print("whitespace issues:", sum((df[c] != df[c].str.strip()).sum() for c in df.columns))
print("unique names", df.Name.nunique(), "platforms", df.Platform.nunique(), "genres", df.Genre.nunique())
print("\nGenre counts and hit rate:")
g = df.groupby("Genre").hit.agg(["mean", "size"]).sort_values("size", ascending=False)
print(g.round(3))
print("\nPlatform counts and hit rate:")
p = df.groupby("Platform").hit.agg(["mean", "size"]).sort_values("size", ascending=False)
print(p.round(3).to_string())
print("\nGenre x Platform top combos n>=60 hit rate:")
x = df.groupby(["Genre", "Platform"]).hit.agg(["mean", "size"])
print(x[x["size"] >= 60].sort_values("mean", ascending=False).round(3).to_string())
print("\nLow-count platform/genre combos (n<30):", (x["size"] < 30).sum(), "of", len(x))
print("\nMultiplatform names:", df.Name.value_counts().head(5).to_dict())
print("\nHit rate for games with count of platform rows:")
cnt = df.groupby("Name").Name.transform("size")
print(df.groupby(cnt.clip(upper=4)).hit.agg(["mean", "size"]).round(3))

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_bqc8pdvu" && python -I explore.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_bqc8pdvu" && sed -i 's/for c in df.columns))/for c in ["Name","Platform","Genre"]))/' explore.py && python -I explore.py && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv',dtype=str,keep_default_na=False)
print(df[df.duplicated(['Name','Platform'],keep=False)].to_string())
print(sorted(df.Genre.unique())); print(sorted(df.Platform.unique()))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_bqc8pdvu" && cat > candidates.py <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv")
def stat(label, mask):
    g = df[mask]; e = df[~mask]
    print(f"{label:55s} n={len(g):5d} in={g.hit.mean():.3f} else={e.hit.mean():.3f} lift={g.hit.mean()/e.hit.mean():.2f}")
stat("Genre==Shooter", df.Genre=="Shooter")
stat("Genre==Shooter & Platform in X360,PS3,PS2", (df.Genre=="Shooter")&df.Platform.isin(["X360","PS3","PS2"]))
stat("Genre in Adventure,Strategy", df.Genre.isin(["Adventure","Strategy"]))
stat("Genre==Platform", df.Genre=="Platform")
stat("Platform in PSP,PSV", df.Platform.isin(["PSP","PSV"]))
stat("Platform==PSP", df.Platform=="PSP")
stat("Platform==DS", df.Platform=="DS")
stat("Platform==PS4", df.Platform=="PS4")
stat("Platform==X360", df.Platform=="X360")
stat("Platform in X360,PS3,PS4,XOne", df.Platform.isin(["X360","PS3","PS4","XOne"]))
stat("Genre==Action & Platform==PSV", (df.Genre=="Action")&(df.Platform=="PSV"))
stat("Genre==Sports & Platform in X360,PS2", (df.Genre=="Sports")&df.Platform.isin(["X360","PS2"]))
stat("Platform in NES,GB", df.Platform.isin(["NES","GB"]))
stat("Platform in PS2,PS3,X360,PS4,XOne,Wii,WiiU", df.Platform.isin(["PS2","PS3","X360","PS4","XOne","Wii","WiiU"]))
stat("Platform in PSP,PSV,DS,3DS", df.Platform.isin(["PSP","PSV","DS","3DS"]))
stat("Genre==Role-Playing & Platform==DS", (df.Genre=="Role-Playing")&(df.Platform=="DS"))
stat("Genre==Role-Playing & Platform==PSP", (df.Genre=="Role-Playing")&(df.Platform=="PSP"))
EOF
python -I candidates.py
```
