### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_sp7wh0cc" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv && which python python3; python --version 2>&1
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_sp7wh0cc" && python - <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv")
print(df.shape); print(df.dtypes); print(df.isna().sum())
print("hit mean", df.hit.mean(), df.hit.value_counts().to_dict())
print("dup rows", df.duplicated().sum(), "dup name+platform", df.duplicated(["Name","Platform"]).sum())
print(df.Platform.value_counts().to_string())
print(df.Year.describe())
print(sorted(df.Year.dropna().unique())[:5], sorted(df.Year.dropna().unique())[-8:])
print((df.Year%1!=0).sum() if df.Year.notna().all() else "")
print(df.Publisher.nunique())
print(df.Publisher.value_counts().head(15).to_string())
print(df[df.Publisher.str.strip()!=df.Publisher].shape if df.Publisher.notna().any() else "")
print(df[df.Publisher.isin(['Unknown'])].shape)
print(df.Publisher.dropna().str.strip().str.lower().nunique(), df.Publisher.nunique())
print(df.Platform.str.strip().nunique())
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_sp7wh0cc" && python - <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv")
print(df[df.duplicated(["Name","Platform"],keep=False)])
print(df.Publisher.value_counts().loc[lambda s: s.index.str.contains("nknown|^\\s*$|N/A",regex=True)])
print(df[df.Publisher.isna()].head(3)); print(df[df.Publisher.isna()].hit.mean())
print(df[df.Year.isna()].hit.mean(), df[df.Year.isna()].shape)
print(df.groupby("Year").hit.agg(["mean","size"]).tail(12).to_string())
print(df.groupby("Platform").hit.agg(["mean","size"]).sort_values("size",ascending=False).to_string())
pub = df.groupby("Publisher").hit.agg(["mean","size"])
print(pub[pub["size"]>=60].sort_values("mean",ascending=False).to_string())
df["Decade"]=(df.Year//5*5)
print(df.groupby("Decade").hit.agg(["mean","size"]).to_string())
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_sp7wh0cc" && python - <<'EOF'
import pandas as pd
df = pd.read_csv("vgsales.csv")
df = df.drop(index=1705)  # incomplete duplicate Sonic PS3 row
N=df.Publisher.eq("Nintendo")
def show(mask,label):
    print(f"{label}: n={mask.sum()} rate={df.hit[mask].mean():.3f} elsewhere={df.hit[~mask].mean():.3f}")
show(N,"Nintendo all")
show(N&(df.Year>=2005),"Nintendo 2005+")
show(~N&(df.Year>=2005),"non-Nintendo 2005+")
show(N&df.Platform.isin(["Wii","DS","3DS","WiiU","GC","N64"]),"Nintendo on Nintendo platforms")
show(N&~df.Platform.isin(["Wii","DS","3DS","WiiU","GC","N64","GB","NES","SNES","GBA"]),"Nintendo on other platforms")
show(df.Platform.isin(["X360","PS3","PS4","XOne"]),"HD gen (X360/PS3/PS4/XOne)")
show(df.Platform.isin(["PSV","PSP"]),"PSP/Vita")
show(df.Platform.isin(["PS4"]),"PS4")
show(df.Platform.isin(["PS4","XOne"]),"PS4/XOne")
show(df.Platform.isin(["PSP","PSV"]),"PSP/PSV")
show(df.Platform.isin(["PC"]),"PC")
show(df.Platform.isin(["DS","3DS"]),"DS/3DS")
show(df.Platform.isin(["Wii","WiiU"]),"Wii/WiiU")
show(df.Year.between(2008,2012),"Year 2008-2012")
show(df.Year.between(2013,2014),"Year 2013-2014")
show(df.Year>=2015,"Year 2015+")
show(df.Publisher.isin(["Namco Bandai Games","Tecmo Koei","Konami Digital Entertainment","505 Games","D3Publisher"]),"Low publishers")
show(df.Publisher.isin(["Electronic Arts"]),"EA")
show(df.Publisher.eq("Unknown"),"Unknown pub")
show(df.Year.isna(),"Year missing")
print(df.groupby(["Platform"]).Year.agg(["min","max"]).loc[["PS4","PSV","X360","PS3","PSP","3DS","XOne","WiiU"]])
print(df[df.Publisher.eq("Nintendo")].groupby("Platform").hit.agg(["mean","size"]).to_string())
print(df[df.Publisher.isin(["Electronic Arts","Activision","Ubisoft"])].groupby("Platform").hit.agg(["mean","size"]).loc[lambda t:t['size']>=20].to_string())
print(df[df.Publisher.eq("Nintendo")&df.Year.ge(2005)].groupby("Platform").hit.agg(["mean","size"]).to_string())
EOF
```
