### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_6s7cp5jj" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_6s7cp5jj" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -3 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_6s7cp5jj" && python -I - vgsales.csv <<'EOF'
import sys, pandas as pd
d = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False)
print("shape", d.shape, "hit values", d.hit.value_counts().to_dict())
d["hit"] = d.hit.astype(int)
d["yr"] = pd.to_numeric(d.Year, errors="coerce")
print("overall", round(d.hit.mean(),4), "n", len(d))
print("blank counts", (d=="").sum().to_dict())
print("dup Name+Platform:", d.duplicated(["Name","Platform"], keep=False).sum())
print(d[d.duplicated(["Name","Platform"], keep=False)].to_string())
def rep(label, m):
    n=int(m.sum()); k=int(d.hit[m].sum()); e=d.hit[~m]
    print(f"{label:32s} n={n:5d} k={k:4d} in={k/n if n else float('nan'):.3f} elsewhere={e.mean():.3f} (n_else={len(e)})")
print("\n-- genre")
rep("Shooter", d.Genre=="Shooter")
rep("Genre==Platform", d.Genre=="Platform")
rep("Strategy|Adventure", d.Genre.isin(["Strategy","Adventure"]))
rep("Shooter & X360", (d.Genre=="Shooter")&(d.Platform=="X360"))
print("\n-- platform")
rep("DS|PSP|PSV", d.Platform.isin(["DS","PSP","PSV"]))
rep("DS|PSP|PSV|3DS|GB|GBA", d.Platform.isin(["DS","PSP","PSV","3DS","GB","GBA"]))
rep("X360", d.Platform=="X360")
rep("PSV", d.Platform=="PSV")
rep("PSV & yr>=2013", (d.Platform=="PSV")&(d.yr>=2013))
print("\n-- publisher")
rep("Nintendo", d.Publisher=="Nintendo")
rep("EA", d.Publisher=="Electronic Arts")
rep("EA & PS2|PS3|X360", (d.Publisher=="Electronic Arts")&d.Platform.isin(["PS2","PS3","X360"]))
rep("Namco|Tecmo", d.Publisher.isin(["Namco Bandai Games","Tecmo Koei"]))
rep("Namco", d.Publisher=="Namco Bandai Games")
rep("Tecmo", d.Publisher=="Tecmo Koei")
rep("Ubisoft", d.Publisher=="Ubisoft")
rep("Ubisoft & yr>=2008", (d.Publisher=="Ubisoft")&(d.yr>=2008))
rep("Ubisoft & yr<2008", (d.Publisher=="Ubisoft")&(d.yr<2008))
print("\n-- year")
rep("2005-2009", d.yr.between(2005,2009))
rep("Year blank", d.Year=="")
print("\nPublisher top 15 by n:")
for p,c in d.Publisher.value_counts().head(15).items():
    print(f"  {p!r:32s} n={c:4d} rate={d.hit[d.Publisher==p].mean():.3f}")
print("\nPlatform counts:")
print(d.groupby("Platform").hit.agg(["mean","size"]).sort_values("size",ascending=False).round(3).to_string())
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_6s7cp5jj" && python -I - vgsales.csv <<'EOF'
import sys, pandas as pd
d = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False)
d["hit"]=d.hit.astype(int); d["yr"]=pd.to_numeric(d.Year, errors="coerce")
hh=["DS","PSP","PSV","3DS","GB","GBA"]
def r(m): 
    n=int(m.sum()); return f"n={n:4d} k={int(d.hit[m].sum()):3d} rate={d.hit[m].mean() if n else float('nan'):.3f}"
print("Platform-genre, Nintendo pub:", r((d.Genre=="Platform")&(d.Publisher=="Nintendo")))
print("Platform-genre, not Nintendo:", r((d.Genre=="Platform")&(d.Publisher!="Nintendo")))
print("Shooter, not X360:", r((d.Genre=="Shooter")&(d.Platform!="X360")))
print("Shooter, not EA:", r((d.Genre=="Shooter")&(d.Publisher!="Electronic Arts")))
print("Strat/Adv, non-handheld:", r(d.Genre.isin(["Strategy","Adventure"])&~d.Platform.isin(hh)))
print("Strat/Adv, handheld:", r(d.Genre.isin(["Strategy","Adventure"])&d.Platform.isin(hh)))
print("Strat/Adv on non-handheld elsewhere:", r(~d.Genre.isin(["Strategy","Adventure"])&~d.Platform.isin(hh)))
print("Handheld, not Nintendo:", r(d.Platform.isin(hh)&(d.Publisher!="Nintendo")))
print("Handheld, Nintendo:", r(d.Platform.isin(hh)&(d.Publisher=="Nintendo")))
print("Non-handheld, not Nintendo:", r(~d.Platform.isin(hh)&(d.Publisher!="Nintendo")))
print("Nintendo, DS/Wii/3DS:", r((d.Publisher=="Nintendo")&d.Platform.isin(["DS","Wii","3DS"])))
print("Nintendo, other platforms:", r((d.Publisher=="Nintendo")&~d.Platform.isin(["DS","Wii","3DS"])))
print("Non-Nintendo, DS/Wii/3DS:", r((d.Publisher!="Nintendo")&d.Platform.isin(["DS","Wii","3DS"])))
print("Nintendo, Platform genre:", r((d.Publisher=="Nintendo")&(d.Genre=="Platform")))
print("Nintendo, not platform genre:", r((d.Publisher=="Nintendo")&(d.Genre!="Platform")))
print("Namco|Tecmo, non-handheld:", r(d.Publisher.isin(["Namco Bandai Games","Tecmo Koei"])&~d.Platform.isin(hh)))
print("Namco|Tecmo, handheld:", r(d.Publisher.isin(["Namco Bandai Games","Tecmo Koei"])&d.Platform.isin(hh)))
print("Namco|Tecmo, other:", r(~d.Publisher.isin(["Namco Bandai Games","Tecmo Koei"])&~d.Platform.isin(hh)))
print("EA PS2|PS3|X360:", r((d.Publisher=="Electronic Arts")&d.Platform.isin(["PS2","PS3","X360"])))
print("EA other platforms:", r((d.Publisher=="Electronic Arts")&~d.Platform.isin(["PS2","PS3","X360"])))
print("X360 not EA:", r((d.Platform=="X360")&(d.Publisher!="Electronic Arts")))
print("PSV pre2013:", r((d.Platform=="PSV")&(d.yr<2013)))
print("PSV any year:", r(d.Platform=="PSV"))
print("PSV blank year:", r((d.Platform=="PSV")&d.yr.isna()))
print("PSV hit rows:"); print(d[(d.Platform=="PSV")&(d.hit==1)].to_string())
print("Ubisoft 2008+:", r((d.Publisher=="Ubisoft")&(d.yr>=2008)))
print("Ubisoft pre2008:", r((d.Publisher=="Ubisoft")&(d.yr<2008)))
print("Ubisoft, any year:", r(d.Publisher=="Ubisoft"))
print("Ubisoft, year blank:", r((d.Publisher=="Ubisoft")&d.yr.isna()))
print("\nUbisoft by year bins:")
for lo,hi in [(0,2005),(2005,2008),(2008,2011),(2011,2017)]:
    print(lo,hi, r((d.Publisher=="Ubisoft")&d.yr.between(lo,hi-1)))
print("Name dup check (Need for Speed / Madden) rows counted separately, fine.")
print("Sonic:", d[d.Name.str.contains("Sonic the Hedgehog")&(d.Platform=="PS3")].to_string())
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_6s7cp5jj" && python -I - vgsales.csv <<'EOF'
import sys, pandas as pd
d = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False)
d["hit"]=d.hit.astype(int); d["yr"]=pd.to_numeric(d.Year, errors="coerce")
hh=["DS","PSP","PSV","3DS","GB","GBA"]
def rep(label,m):
    n=int(m.sum()); k=int(d.hit[m].sum())
    print(f"{label:34s} n={n:5d} k={k:4d} in={k/n:.3f} elsewhere={d.hit[~m].mean():.3f} n_else={int((~m).sum())}")
rep("2 platformer non-Nintendo", (d.Genre=="Platform")&(d.Publisher!="Nintendo"))
rep("9 handheld6 non-Nintendo", d.Platform.isin(hh)&(d.Publisher!="Nintendo"))
rep("5 DS|PSP|PSV non-Nintendo", d.Platform.isin(["DS","PSP","PSV"])&(d.Publisher!="Nintendo"))
rep("12 PSV only", d.Platform=="PSV")
rep("6 X360", d.Platform=="X360")
rep("1 Shooter", d.Genre=="Shooter")
rep("3 Strat|Adv", d.Genre.isin(["Strategy","Adventure"]))
rep("4 Shooter X360", (d.Genre=="Shooter")&(d.Platform=="X360"))
rep("7 Nintendo", d.Publisher=="Nintendo")
rep("8 EA PS2|PS3|X360", (d.Publisher=="Electronic Arts")&d.Platform.isin(["PS2","PS3","X360"]))
rep("10 Namco|Tecmo", d.Publisher.isin(["Namco Bandai Games","Tecmo Koei"]))
rep("11 Ubisoft 2008+", (d.Publisher=="Ubisoft")&(d.yr>=2008))
print("\nGenre x Platform combos n>=30, top 6 by rate:")
g=d.groupby(["Genre","Platform"]).hit.agg(["mean","size"]); g=g[g["size"]>=30].sort_values("mean",ascending=False)
print(g.head(6).round(3).to_string())
print("\nPlatformer genre by publisher (n>=10):")
p=d[d.Genre=="Platform"].groupby("Publisher").hit.agg(["mean","size"]); print(p[p["size"]>=10].round(3).to_string())
EOF
```
