### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_5dx9yfk4" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
mkdir -p "$TEMP/vg_scripts" && cat > "$TEMP/vg_scripts/explore.py" << 'EOF'
import sys, csv, collections
path = sys.argv[1]
rows = list(csv.DictReader(open(path, encoding='utf-8')))
print("rows", len(rows), "cols", list(rows[0].keys()))
for c in rows[0].keys():
    miss = sum(1 for r in rows if r[c].strip() in ('', 'N/A', 'NA'))
    vals = collections.Counter(r[c] for r in rows)
    print(c, "missing", miss, "unique", len(vals))
hit = collections.Counter(r['hit'] for r in rows); print("hit", hit)
print("dup name+platform", sum(v-1 for v in collections.Counter((r['Name'],r['Platform']) for r in rows).values() if v>1))
print("dup full rows", sum(v-1 for v in collections.Counter(tuple(r.values()) for r in rows).values() if v>1))
print("years", sorted(collections.Counter(r['Year'] for r in rows).items())[:5], sorted(collections.Counter(r['Year'] for r in rows).items())[-6:])
print("platforms", collections.Counter(r['Platform'] for r in rows).most_common())
print("hit values weird", [r for r in rows if r['hit'] not in ('0','1')][:3])
print("whitespace names", sum(1 for r in rows if r['Name']!=r['Name'].strip() or r['Publisher']!=r['Publisher'].strip()))
EOF
python -I "$TEMP/vg_scripts/explore.py" vgsales.csv
```

### Ran

```bash
cat > "$TEMP/vg_scripts/analyze.py" << 'EOF'
import sys, csv, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
for r in rows:
    r['hit']=int(r['hit']); r['yr']=int(r['Year']) if r['Year'] else None
base = sum(r['hit'] for r in rows)/len(rows)
print("base", round(base,4), len(rows))
print("dup:", [r for r in rows if sum(1 for x in rows if x['Name']==r['Name'] and x['Platform']==r['Platform'])>1])
print("2017:", [(r['Name'],r['Platform'],r['Publisher']) for r in rows if r['yr']==2017])
def grp(key):
    d=collections.defaultdict(lambda:[0,0])
    for r in rows:
        k=key(r); d[k][0]+=r['hit']; d[k][1]+=1
    return d
print("\n-- by platform (n>=50)")
for k,(h,n) in sorted(grp(lambda r:r['Platform']).items(), key=lambda x:-x[1][0]/x[1][1]):
    if n>=50: print(k,n,round(h/n,3))
print("\n-- by era")
def era(r):
    y=r['yr']
    if y is None: return 'missing'
    return f"{y//5*5}-{y//5*5+4}"
for k,(h,n) in sorted(grp(era).items(), key=lambda x:str(x[0])):
    print(k,n,round(h/n,3))
print("\n-- publisher (n>=40)")
pub=grp(lambda r:r['Publisher'])
for k,(h,n) in sorted(pub.items(), key=lambda x:-x[1][0]/x[1][1]):
    if n>=40: print(k,n,round(h/n,3))
print("\n-- publisher n>=20 top rates")
for k,(h,n) in sorted(pub.items(), key=lambda x:-x[1][0]/x[1][1])[:20]:
    if n>=20: print(k,n,h,round(h/n,3))
print("\n-- platform x era (hit rate, n)")
pe=grp(lambda r:(r['Platform'],era(r)))
for k,(h,n) in sorted(pe.items(), key=lambda x:-x[1][0]/x[1][1]):
    if n>=40: print(k,n,round(h/n,3))
EOF
python -I "$TEMP/vg_scripts/analyze.py" vgsales.csv
```

### Ran

```bash
cat > "$TEMP/vg_scripts/analyze2.py" << 'EOF'
import sys, csv, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
for r in rows:
    r['hit']=int(r['hit']); r['yr']=int(r['Year']) if r['Year'] else None
def rate(sel):
    s=[r for r in rows if sel(r)]; h=sum(r['hit'] for r in s); return len(s), h, round(h/len(s),3) if s else None
print("Nintendo", rate(lambda r:r['Publisher']=='Nintendo'))
print("non-Nintendo", rate(lambda r:r['Publisher']!='Nintendo'))
print("\nNintendo vs others within platform:")
for p in ['Wii','DS','3DS','GC','N64','SNES','GBA','WiiU','PS2','PS3','X360','PS4','PC','PSP','XB']:
    a=rate(lambda r:r['Platform']==p and r['Publisher']=='Nintendo'); b=rate(lambda r:r['Platform']==p and r['Publisher']!='Nintendo')
    print(p, 'Nin', a, 'other', b)
print("\nEA/Activision/Ubisoft/Sony/Microsoft overall:")
for p in ['Electronic Arts','Activision','Ubisoft','Sony Computer Entertainment','Microsoft Game Studios','Namco Bandai Games','Konami Digital Entertainment']:
    print(p, rate(lambda r:r['Publisher']==p))
print("\nmissing/unknown pub:", rate(lambda r:r['Publisher']=='' ), rate(lambda r:r['Publisher']=='Unknown'))
print("missing year:", rate(lambda r:r['yr'] is None))
# multi-platform
cnt=collections.Counter(r['Name'] for r in rows)
d=collections.defaultdict(lambda:[0,0])
for r in rows:
    k=min(cnt[r['Name']],4); d[k][0]+=r['hit']; d[k][1]+=1
print("\nplatform rows per game name -> (n, hits, rate):")
for k in sorted(d): print(k, d[k][1], d[k][0], round(d[k][0]/d[k][1],3))
# Name-level: any hit on any platform vs
# year-within-platform for PS2/DS/Wii, recent vs old
print("\nPS3 pub Nintendo none; Activision rate by platform")
for p in ['X360','PS3','PS2','DS','Wii','PC','PS4','XOne']:
    print(p, [ (pub, rate(lambda r,pub=pub:r['Platform']==p and r['Publisher']==pub)) for pub in ['Electronic Arts','Activision','Ubisoft']])
EOF
python -I "$TEMP/vg_scripts/analyze2.py" vgsales.csv
```

### Ran

```bash
cat > "$TEMP/vg_scripts/verify.py" << 'EOF'
import sys, csv, json
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
for r in rows:
    r['hit']=int(r['hit']); r['Year']=float(r['Year']) if r['Year'] else None
OPS={'==':lambda a,b:a==b,'!=':lambda a,b:a!=b,'<':lambda a,b:a is not None and a<b,'<=':lambda a,b:a is not None and a<=b,
     '>':lambda a,b:a is not None and a>b,'>=':lambda a,b:a is not None and a>=b,'in':lambda a,b:a in b}
def match(r,conds):
    return all(OPS[op](r[c],v) for c,op,v in conds)
cands = json.load(open(sys.argv[2]))
for name,conds in cands.items():
    g=[r for r in rows if match(r,conds)]; e=[r for r in rows if not match(r,conds)]
    print(f"{name}: n={len(g)} hits={sum(r['hit'] for r in g)} rate={sum(r['hit'] for r in g)/len(g):.3f} | elsewhere n={len(e)} rate={sum(r['hit'] for r in e)/len(e):.3f}")
EOF
cat > "$TEMP/vg_scripts/cands.json" << 'EOF'
{
"nintendo": [["Publisher","==","Nintendo"]],
"EA": [["Publisher","==","Electronic Arts"]],
"namco": [["Publisher","==","Namco Bandai Games"]],
"ps4_x360_ps3": [["Platform","in",["PS4","X360","PS3"]]],
"dsp_psv": [["Platform","in",["DS","PSP","PSV"]]],
"nintendo_wii_ds_3ds_gc_wiiu": [["Publisher","==","Nintendo"],["Platform","in",["Wii","DS","3DS","GC","WiiU"]]],
"ea_ps2_x360_ps3_wii": [["Publisher","==","Electronic Arts"],["Platform","in",["PS2","X360","PS3","Wii"]]],
"ps2": [["Platform","==","PS2"]],
"psv": [["Platform","==","PSV"]],
"yr_le_1989": [["Year","<=",1989]],
"yr_2015_plus": [["Year",">=",2015]],
"ms_game_studios": [["Publisher","==","Microsoft Game Studios"]],
"unknown_pub": [["Publisher","in",["Unknown",""]]]
}
EOF
python -I "$TEMP/vg_scripts/verify.py" vgsales.csv "$TEMP/vg_scripts/cands.json"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_5dx9yfk4" && mkdir -p analysis && cp "$TEMP/vg_scripts/"*.py "$TEMP/vg_scripts/cands.json" analysis/ && rm -rf "$TEMP/vg_scripts" && python -I analysis/verify.py vgsales.csv analysis/cands.json | head -3 && ls analysis
```
