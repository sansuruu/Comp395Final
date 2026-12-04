### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_vg_analyst1_rdyga6_c" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv && which python python3; python --version 2>&1; python -c "import pandas; print(pandas.__version__)" 2>&1
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_vg_analyst1_rdyga6_c" && mkdir -p ../vg_scripts_c && cat > ../vg_scripts_c/explore.py <<'EOF'
import pandas as pd, sys
p = sys.argv[1]
df = pd.read_csv(p, dtype=str, keep_default_na=False)
print(df.shape, df.columns.tolist())
print("blank counts:", (df == "").sum().to_dict())
print("dup rows:", df.duplicated().sum(), " dup Name+Platform:", df.duplicated(["Name","Platform"]).sum())
print("whitespace issues:", {c: int((df[c] != df[c].str.strip()).sum()) for c in df.columns})
print("hit values:", df.hit.value_counts().to_dict())
print("Platforms:", df.Platform.value_counts().to_dict())
print("Genres:", df.Genre.value_counts().to_dict())
d = df.copy(); d["hit"] = d.hit.astype(int)
print("overall hit rate", d.hit.mean().round(4))
print(d.groupby("Genre").hit.agg(["mean","size"]).sort_values("mean", ascending=False).round(3))
print(d.groupby("Platform").hit.agg(["mean","size"]).sort_values("mean", ascending=False).round(3))
print("dup Name+Platform rows:"); print(df[df.duplicated(["Name","Platform"], keep=False)].head(20).to_string())
print("Names with trailing/odd chars sample:", df.Name[df.Name.str.contains(r"[^\x00-\x7f]")].head(5).tolist())
EOF
python -I ../vg_scripts_c/explore.py vgsales.csv
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_vg_analyst1_rdyga6_c" && cat > ../vg_scripts_c/cells.py <<'EOF'
import pandas as pd, sys
sys.stdout.reconfigure(encoding="utf-8")
d = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False); d["hit"]=d.hit.astype(int)
tot = d.hit.mean()
print("Rows with non-ascii names:", d.Name.str.contains(r"[^\x00-\x7f]").sum())
print(d[d.duplicated(["Name","Platform"], keep=False)].to_string())
g = d.groupby(["Platform","Genre"]).hit.agg(["mean","sum","size"]).reset_index()
g = g[g["size"]>=30].sort_values("mean", ascending=False)
print(g.round(3).to_string())
# top platforms with n>=100: genre hit rates
big = d[d.Platform.isin(d.Platform.value_counts()[lambda s: s>=100].index)]
print("platform n>=100 rate:", d.Platform.value_counts()[lambda s: s>=100].sum())
print(big.groupby("Genre").hit.agg(["mean","size"]).sort_values("mean").round(3))
print("Genre x Platform for Platform genre:"); print(d[d.Genre=="Platform"].groupby("Platform").hit.agg(["mean","size"]).round(3).to_string())
EOF
python -I ../vg_scripts_c/cells.py vgsales.csv
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_vg_analyst1_rdyga6_c" && cat > ../vg_scripts_c/groups.py <<'EOF'
import pandas as pd, sys, math
d = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False); d["hit"]=d.hit.astype(int)
ops = {"==":lambda s,v:s==v,"in":lambda s,v:s.isin(v),"!=":lambda s,v:s!=v}
def mask(conds):
    m = pd.Series(True,index=d.index)
    for c,o,v in conds: m &= ops[o](d[c],v)
    return m
def wilson(k,n,z=1.96):
    if n==0: return (0,0)
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return round(c-h,3), round(c+h,3)
G = {
 "shooter": [["Genre","==","Shooter"]],
 "platformer": [["Genre","==","Platform"]],
 "strat_adv": [["Genre","in",["Strategy","Adventure"]]],
 "puzzle": [["Genre","==","Puzzle"]],
 "x360_shooter": [["Genre","==","Shooter"],["Platform","==","X360"]],
 "handheld_old": [["Platform","in",["DS","PSP","PSV"]]],
 "x360": [["Platform","==","X360"]],
 "ps4": [["Platform","==","PS4"]],
 "ps2_shooter": [["Genre","==","Shooter"],["Platform","==","PS2"]],
 "ps3_shooter": [["Genre","==","Shooter"],["Platform","==","PS3"]],
 "shooter_not_x360": [["Genre","==","Shooter"],["Platform","!=","X360"]],
 "ds_psp_psv_strat": [["Platform","in",["DS","PSP","PSV"]],["Genre","in",["Strategy","Adventure","Puzzle"]]],
}
for k,c in G.items():
    m = mask(c); n=int(m.sum()); r=d.hit[m].mean(); e=d.hit[~m].mean()
    print(f"{k:18s} n={n:5d} in={r:.3f} CI={wilson(d.hit[m].sum(),n)} elsewhere={e:.3f} k={d.hit[m].sum()}")
EOF
python -I ../vg_scripts_c/groups.py vgsales.csv
```

### Ran

```bash
cd "C:\Users\andre\AppData\Local\Temp\split_vg_analyst1_rdyga6_c" && mv "../vg_scripts_c" "./analysis_scripts" && ls -R . && python -I analysis_scripts/groups.py vgsales.csv | head -2
```
