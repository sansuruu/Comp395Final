### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_vbw86_u2" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_vbw86_u2" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
print(len(rows), rows[0].keys())
for c in ['Platform','Year','Publisher','hit']:
    vals=collections.Counter(r[c] for r in rows)
    print(c, 'blank=',vals.get('',0), 'distinct=',len(vals))
print(collections.Counter(r['hit'] for r in rows))
print(sorted(collections.Counter(r['Year'] for r in rows).items())[:5], sorted(collections.Counter(r['Year'] for r in rows).items())[-8:])
print(collections.Counter(r['Platform'] for r in rows).most_common(40))
print(collections.Counter(r['Publisher'] for r in rows).most_common(25))
d=collections.Counter((r['Name'],r['Platform']) for r in rows); print('dup name-platform', sum(1 for k,v in d.items() if v>1))
print('whitespace issues', sum(1 for r in rows for k in r if r[k] and r[k]!=r[k].strip()))
print([r for r in rows if r['Publisher'] and r['Publisher'] != r['Publisher'].strip()][:3])
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_vbw86_u2" && cat > analysis.py <<'EOF'
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
base=sum(int(r['hit']) for r in rows)/len(rows)
print('base',round(base,3))
d=collections.Counter((r['Name'],r['Platform']) for r in rows)
print('dup rows',[r for r in rows if d[(r['Name'],r['Platform'])]>1])
print('2017 rows',[ (r['Name'],r['Platform'],r['hit']) for r in rows if r['Year']=='2017'])
def grp(key, minn=40):
    g=collections.defaultdict(lambda:[0,0])
    for r in rows:
        k=key(r); g[k][0]+=1; g[k][1]+=int(r['hit'])
    out=[(k,n,h/n) for k,(n,h) in g.items() if n>=minn]
    return sorted(out,key=lambda x:-x[2])
print('PLATFORM'); [print(' ',k,n,round(p,3)) for k,n,p in grp(lambda r:r['Platform'],40)]
def era(r):
    if not r['Year']: return 'missing'
    y=int(r['Year'])
    return f"{(y//3)*3}-{(y//3)*3+2}"
print('YEAR bins'); [print(' ',k,n,round(p,3)) for k,n,p in sorted(grp(era,1),key=lambda x:x[0])]
print('PUBLISHER'); [print(' ',k,n,round(p,3)) for k,n,p in grp(lambda r:r['Publisher'] or 'MISSING',40)]
print('PLATFORM x decade')
def dec(r):
    return 'missing' if not r['Year'] else ('<=2000' if int(r['Year'])<=2000 else ('2001-2008' if int(r['Year'])<=2008 else '2009+'))
for k,n,p in grp(lambda r:(r['Platform'],dec(r)),40): print(' ',k,n,round(p,3))
EOF
python -I analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_vbw86_u2" && cat > analysis2.py <<'EOF'
import csv
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
def rate(f):
    s=[r for r in rows if f(r)]; n=len(s); h=sum(int(r['hit']) for r in s)
    return n, round(h/n,3) if n else None
NINT=lambda r:r['Publisher']=='Nintendo'
LOW=['Tecmo Koei','D3Publisher','Unknown','Nippon Ichi Software','Idea Factory','5pb']
print('Nintendo', rate(NINT), 'not', rate(lambda r: not NINT(r)))
for p in ['DS','Wii','3DS','GBA','GC','N64','SNES']:
    print(' nint on',p, rate(lambda r:NINT(r) and r['Platform']==p), 'others', rate(lambda r:not NINT(r) and r['Platform']==p))
print('LOW', rate(lambda r:r['Publisher'] in LOW), 'rest', rate(lambda r:r['Publisher'] not in LOW))
print('PSP/PSV', rate(lambda r:r['Platform'] in ['PSP','PSV']), 'rest', rate(lambda r:r['Platform'] not in ['PSP','PSV']))
print('PSV', rate(lambda r:r['Platform']=='PSV'))
print('EA', rate(lambda r:r['Publisher']=='Electronic Arts'), 'rest', rate(lambda r:r['Publisher']!='Electronic Arts'))
print('EA on PS3', rate(lambda r:r['Publisher']=='Electronic Arts' and r['Platform']=='PS3'), 'PS3 others', rate(lambda r:r['Publisher']!='Electronic Arts' and r['Platform']=='PS3'))
print('EA on X360', rate(lambda r:r['Publisher']=='Electronic Arts' and r['Platform']=='X360'), 'X360 others', rate(lambda r:r['Publisher']!='Electronic Arts' and r['Platform']=='X360'))
print('EA on PS2', rate(lambda r:r['Publisher']=='Electronic Arts' and r['Platform']=='PS2'), 'PS2 others', rate(lambda r:r['Publisher']!='Electronic Arts' and r['Platform']=='PS2'))
print('EA on DS', rate(lambda r:r['Publisher']=='Electronic Arts' and r['Platform']=='DS'), 'DS others', rate(lambda r:r['Publisher']!='Electronic Arts' and r['Platform']=='DS'))
print('Year 1983-1991', rate(lambda r:r['Year'] and 1983<=int(r['Year'])<=1991), 'rest', rate(lambda r:r['Year'] and not (1983<=int(r['Year'])<=1991)))
print('Year>=2015', rate(lambda r:r['Year'] and int(r['Year'])>=2015), 'Year 2010-2014', rate(lambda r:r['Year'] and 2010<=int(r['Year'])<=2014))
print('Year missing', rate(lambda r:not r['Year']))
print('Nintendo by year 2009+', rate(lambda r:NINT(r) and r['Year'] and int(r['Year'])>=2009))
print('Nintendo by year <2009', rate(lambda r:NINT(r) and r['Year'] and int(r['Year'])<2009))
print('Platform HD gen PS3/X360/PS4/XOne', rate(lambda r:r['Platform'] in ['PS3','X360','PS4','XOne']), 'rest', rate(lambda r:r['Platform'] not in ['PS3','X360','PS4','XOne']))
print('Activision on PS3/X360', rate(lambda r:r['Publisher']=='Activision' and r['Platform'] in ['PS3','X360']), 'PS3/X360 others', rate(lambda r:r['Publisher']!='Activision' and r['Platform'] in ['PS3','X360']))
EOF
python -I analysis2.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_vbw86_u2" && cat > final_check.py <<'EOF'
import csv
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
def ev(conds,r):
    for c,op,v in conds:
        x=r[c]
        if c=='Year':
            if x=='': return False
            x=int(x); v=int(v) if not isinstance(v,list) else v
        if op=='==': ok=x==v
        elif op=='!=': ok=x!=v
        elif op=='<': ok=x<v
        elif op=='<=': ok=x<=v
        elif op=='>': ok=x>v
        elif op=='>=': ok=x>=v
        elif op=='in': ok=x in v
        if not ok: return False
    return True
G={
 'nintendo':[["Publisher","==","Nintendo"]],
 'ea_ps2_ps3_x360':[["Publisher","==","Electronic Arts"],["Platform","in",["PS2","PS3","X360"]]],
 'low_pub':[["Publisher","in",["Tecmo Koei","D3Publisher","Nippon Ichi Software","Idea Factory","5pb"]]],
 'sony_handheld':[["Platform","in",["PSP","PSV"]]],
 'era_83_91':[["Year",">=",1983],["Year","<=",1991]],
}
for k,c in G.items():
    ing=[r for r in rows if ev(c,r)]; out=[r for r in rows if not ev(c,r)]
    n=len(ing); h=sum(int(r['hit']) for r in ing)
    m=len(out); hh=sum(int(r['hit']) for r in out)
    print(k, n, round(h/n,3), 'elsewhere', m, round(hh/m,3))
EOF
python -I final_check.py
```
