### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_xnu_gkfd" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_xnu_gkfd" && mkdir -p "$TEMP/vgscript" && cat > "$TEMP/vgscript/explore.py" <<'EOF'
import sys, csv, collections
path = sys.argv[1]
rows = list(csv.DictReader(open(path, encoding='utf-8')))
print("rows", len(rows))
print("hit values", collections.Counter(r['hit'] for r in rows))
for col in ['Platform','Year','Publisher']:
    miss = sum(1 for r in rows if r[col].strip()=='' )
    print(col, "missing", miss, "distinct", len(set(r[col] for r in rows)))
print("years", collections.Counter(r['Year'] for r in rows if not r['Year'].replace('.','',1).isdigit()))
print("dup name-platform", sum(v-1 for v in collections.Counter((r['Name'],r['Platform']) for r in rows).values() if v>1))
print("dup full rows", sum(v-1 for v in collections.Counter(tuple(r.values()) for r in rows).values() if v>1))
print("names blank", sum(1 for r in rows if not r['Name'].strip()))
# hit consistency vs. sales? not available
def rate(sub):
    return (sum(int(r['hit']) for r in sub)/len(sub) if sub else None, len(sub))
print("overall", rate(rows))
print("\nPlatform:")
for p,c in collections.Counter(r['Platform'] for r in rows).most_common():
    print(f"  {p:8s} {rate([r for r in rows if r['Platform']==p])} ")
print("\nPublisher top by n (n>=30):")
pubs = collections.Counter(r['Publisher'] for r in rows)
for p,c in pubs.most_common(40):
    if c>=30: print(f"  {p!r:40s} {rate([r for r in rows if r['Publisher']==p])}")
print("\nYear by decade:")
for d in sorted(set(r['Year'][:3] for r in rows if r['Year'].strip())):
    print(" ", d, rate([r for r in rows if r['Year'][:3]==d]))
EOF
python -I "$TEMP/vgscript/explore.py" vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_xnu_gkfd" && cat > "$TEMP/vgscript/explore2.py" <<'EOF'
import sys, csv, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
def rate(sub): return (round(sum(int(r['hit']) for r in sub)/len(sub),3) if sub else None, len(sub))
yrs=[int(r['Year']) for r in rows if r['Year'].strip()]
print("year range", min(yrs), max(yrs))
print("year missing hit", rate([r for r in rows if not r['Year'].strip()]))
print("pub missing/unknown", rate([r for r in rows if not r['Publisher'].strip()]), rate([r for r in rows if r['Publisher']=='Unknown']))
print("dup", [ (r['Name'],r['Platform'],r['Year'],r['Publisher'],r['hit']) for r in rows if sum(1 for q in rows if q['Name']==r['Name'] and q['Platform']==r['Platform'])>1])
print("\nNintendo by platform:")
N=[r for r in rows if r['Publisher']=='Nintendo']
for p in sorted(set(r['Platform'] for r in N), key=lambda p:-len([r for r in N if r['Platform']==p])):
    print(" ",p, rate([r for r in N if r['Platform']==p]))
print("Nintendo non-DS/Wii/3DS/GB/NES etc:", rate([r for r in N if r['Platform'] not in('DS','Wii','3DS')]))
print("\nNon-Nintendo DS/Wii/3DS:", rate([r for r in rows if r['Publisher']!='Nintendo' and r['Platform'] in ('DS','Wii','3DS')]))
print("Nintendo DS/Wii/3DS:", rate([r for r in N if r['Platform'] in ('DS','Wii','3DS')]))
print("\nEA by platform:")
E=[r for r in rows if r['Publisher']=='Electronic Arts']
for p in sorted(set(r['Platform'] for r in E), key=lambda p:-len([r for r in E if r['Platform']==p]))[:10]:
    print(" ",p, rate([r for r in E if r['Platform']==p]))
print("\nYear bins 5y (all):")
for lo in range(1980,2020,5):
    print(" ",lo, rate([r for r in rows if r['Year'].strip() and lo<=int(r['Year'])<lo+5]))
print("\nPlatform x era (n>=50):")
for p in ['PS2','PS3','X360','PS4','XOne','Wii','DS','3DS','PSP','PC','PS','XB','GBA','GC']:
    print(" ",p, 'pre2007', rate([r for r in rows if r['Platform']==p and r['Year'].strip() and int(r['Year'])<2007]), '2007+', rate([r for r in rows if r['Platform']==p and r['Year'].strip() and int(r['Year'])>=2007]))
print("\nPublisher x Year pre/post 2008 (n>=30):")
pubs=collections.Counter(r['Publisher'] for r in rows)
for p,c in pubs.most_common(15):
    print(" ",p, rate([r for r in rows if r['Publisher']==p and r['Year'].strip() and int(r['Year'])<2008]), rate([r for r in rows if r['Publisher']==p and r['Year'].strip() and int(r['Year'])>=2008]))
print("\nHandhelds vs home (rough):")
hh={'DS','PSP','3DS','PSV','GB','GBA'}
print(" handheld", rate([r for r in rows if r['Platform'] in hh]), " other", rate([r for r in rows if r['Platform'] not in hh]))
print("\nPS4/XOne/WiiU/3DS/PSV era (2013+) by platform:", [(p,rate([r for r in rows if r['Platform']==p and r['Year'].strip() and int(r['Year'])>=2013])) for p in ['PS4','XOne','WiiU','3DS','PSV','PC']])
print("\nNumber of platform rows per name:")
cnt=collections.Counter(r['Name'] for r in rows)
for k in [1,2,3]:
    print(" ",k, rate([r for r in rows if cnt[r['Name']]==k]) if k<3 else rate([r for r in rows if cnt[r['Name']]>=3]))
EOF
python -I "$TEMP/vgscript/explore2.py" vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_xnu_gkfd" && cat > analysis.py <<'EOF'
"""Compute hit rates for candidate insight groups from vgsales.csv and write insights.json."""
import sys, csv, json

rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
for r in rows:
    r['hit'] = int(r['hit'])
    r['yr'] = int(r['Year']) if r['Year'].strip() else None

OPS = {'==': lambda a, b: a == b, '!=': lambda a, b: a != b,
       '<': lambda a, b: a is not None and a < b, '<=': lambda a, b: a is not None and a <= b,
       '>': lambda a, b: a is not None and a > b, '>=': lambda a, b: a is not None and a >= b,
       'in': lambda a, b: a in b}
COL = {'Platform': 'Platform', 'Publisher': 'Publisher', 'Year': 'yr'}

def match(r, conds):
    return all(OPS[op](r[COL[c]], v) for c, op, v in conds)

def stats(conds):
    g = [r for r in rows if match(r, conds)]
    e = [r for r in rows if not match(r, conds)]
    return dict(hit_rate_in_group=round(sum(r['hit'] for r in g) / len(g), 3),
                hit_rate_elsewhere=round(sum(r['hit'] for r in e) / len(e), 3),
                n_in_group=len(g))

CANDIDATES = {
 'nintendo': [['Publisher', '==', 'Nintendo']],
 'ea_console': [['Publisher', '==', 'Electronic Arts'], ['Platform', 'in', ['PS2', 'PS3', 'X360']]],
 'handheld': [['Platform', 'in', ['DS', 'PSP', 'PSV', '3DS', 'GB', 'GBA']]],
 'mid2000s': [['Year', '>=', 2005], ['Year', '<=', 2009]],
 'ubisoft_post2008': [['Publisher', '==', 'Ubisoft'], ['Year', '>=', 2008]],
 'low_pubs': [['Publisher', 'in', ['Namco Bandai Games', 'Tecmo Koei']]],
 'psv_2013': [['Platform', '==', 'PSV'], ['Year', '>=', 2013]],
 'nintendo_wii_3ds_ds': [['Publisher', '==', 'Nintendo'], ['Platform', 'in', ['DS', 'Wii', '3DS']]],
}
out = {k: stats(v) | {'group': v} for k, v in CANDIDATES.items()}
print(json.dumps(out, indent=1))
EOF
python -I analysis.py vgsales.csv
```
