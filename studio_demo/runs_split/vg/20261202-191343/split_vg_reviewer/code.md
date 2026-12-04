### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_n15dub_k" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_n15dub_k" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
mkdir -p "C:/Users/andre/AppData/Local/Temp/review_scripts_vg" && cat > "C:/Users/andre/AppData/Local/Temp/review_scripts_vg/check.py" <<'EOF'
import sys, math
import pandas as pd
pd.set_option("display.width", 200)
path = sys.argv[1]
df = pd.read_csv(path, keep_default_na=False)
print("shape", df.shape, "hit values", df.hit.value_counts().to_dict())
print("overall", round(df.hit.mean(),4), int(df.hit.sum()))
print("dup rows", df.duplicated().sum(), "dup name+platform", df.duplicated(["Name","Platform"]).sum())
print(df[df.duplicated(["Name","Platform"], keep=False)].to_string())
print("unique names", df.Name.nunique())
print("Year blank", (df.Year.astype(str).str.strip()=="").sum())
print("Publisher blank", (df.Publisher.str.strip()=="").sum(), "Unknown", (df.Publisher=="Unknown").sum())
print("Genre counts\n", df.Genre.value_counts().to_string())
print("Platform counts\n", df.Platform.value_counts().to_string())
def show(label, m):
    n = int(m.sum()); inr = df.hit[m].mean(); out = df.hit[~m].mean()
    print(f"{label:55s} in={df.hit[m].sum()}/{n}={inr:.3f} elsewhere={out:.3f}")
show("Nintendo", df.Publisher=="Nintendo")
show("EA", df.Publisher=="Electronic Arts")
show("PS4 or XOne & Year>=2014", df.Platform.isin(["PS4","XOne"]) & (df.Year.astype(str)!="") & (pd.to_numeric(df.Year, errors="coerce")>=2014))
show("DS/PSP/PSV & Year>=2010", df.Platform.isin(["DS","PSP","PSV"]) & (pd.to_numeric(df.Year, errors="coerce")>=2010))
show("Namco/Konami/Tecmo", df.Publisher.isin(["Namco Bandai Games","Konami Digital Entertainment","Tecmo Koei"]))
show("Nintendo & DS", (df.Publisher=="Nintendo")&(df.Platform=="DS"))
show("DS", df.Platform=="DS")
show("Shooter & PS2/PS3/X360", (df.Genre=="Shooter")&df.Platform.isin(["PS2","PS3","X360"]))
show("Shooter", df.Genre=="Shooter")
show("Action & PS2/PS3/X360", (df.Genre=="Action")&df.Platform.isin(["PS2","PS3","X360"]))
show("Strategy or Adventure", df.Genre.isin(["Strategy","Adventure"]))
show("Strategy or Adventure & PS2/PS3/X360", df.Genre.isin(["Strategy","Adventure"])&df.Platform.isin(["PS2","PS3","X360"]))
show("DS/PSP/PSV", df.Platform.isin(["DS","PSP","PSV"]))
show("PC", df.Platform=="PC")
show("PS4", df.Platform=="PS4")
show("PS2/PS3/X360", df.Platform.isin(["PS2","PS3","X360"]))
EOF
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_n15dub_k" && python -I "C:/Users/andre/AppData/Local/Temp/review_scripts_vg/check.py" vgsales.csv
```

### Ran

```bash
cat > "C:/Users/andre/AppData/Local/Temp/review_scripts_vg/check2.py" <<'EOF'
import sys
import pandas as pd
df = pd.read_csv(sys.argv[1], keep_default_na=False)
df["Y"] = pd.to_numeric(df.Year, errors="coerce")
def r(m): return f"{df.hit[m].mean():.3f} ({int(df.hit[m].sum())}/{int(m.sum())})"
print("Nintendo by platform:")
n = df[df.Publisher=="Nintendo"]
print(n.groupby("Platform").hit.agg(["mean","size"]).sort_values("size", ascending=False).head(10).round(3).to_string())
print("Nintendo on DS", r((df.Publisher=="Nintendo")&(df.Platform=="DS")), "| non-Nintendo DS", r((df.Publisher!="Nintendo")&(df.Platform=="DS")))
print("Nintendo non-DS", r((df.Publisher=="Nintendo")&(df.Platform!="DS")), "| non-Nintendo non-DS", r((df.Publisher!="Nintendo")&(df.Platform!="DS")))
for p in ["Namco Bandai Games","Konami Digital Entertainment","Tecmo Koei"]:
    print(p, r(df.Publisher==p))
print("2014+ PS4/XOne", r(df.Platform.isin(["PS4","XOne"])&(df.Y>=2014)))
print("2014+ other platforms", r((df.Y>=2014)&~df.Platform.isin(["PS4","XOne"])))
print("PS4 or XOne any year", r(df.Platform.isin(["PS4","XOne"])))
print("PS4 only", r(df.Platform=="PS4"), "XOne only", r(df.Platform=="XOne"))
print("PS4 any year vs elsewhere", r(df.Platform=="PS4"), r(df.Platform!="PS4"))
print("Year>=2014 total", r(df.Y>=2014))
print("Year>=2014 & PS4/XOne vs 2014+ other:", r(df.Platform.isin(["PS4","XOne"])&(df.Y>=2014)))
print("Sonic PS3", df[(df.Name.str.startswith("Sonic the Hedgehog"))&(df.Platform=="PS3")].to_string())
EOF
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_n15dub_k" && python -I "C:/Users/andre/AppData/Local/Temp/review_scripts_vg/check2.py" vgsales.csv
```

### Ran

```bash
rm -rf "C:/Users/andre/AppData/Local/Temp/review_scripts_vg" && ls "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_n15dub_k"
```
