### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1afiffxm" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1afiffxm" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
print(len(rows), rows[0].keys())
for c in ['Platform','Genre','hit']:
    print(c, collections.Counter(r[c] for r in rows).most_common(40))
print('blank name',sum(1 for r in rows if not r['Name'].strip()))
print('dup rows',len(rows)-len({(r['Name'],r['Platform'],r['Genre'],r['hit']) for r in rows}))
print('dup name+platform',len(rows)-len({(r['Name'],r['Platform']) for r in rows}))
print('whitespace issues',sum(1 for r in rows for k in r if r[k]!=r[k].strip()))
print('genre variants',sorted({r['Genre'] for r in rows}))
" 2>&1 | head -80
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1afiffxm" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
N=len(rows); H=sum(r['h'] for r in rows); print('overall',H/N,H,N)
print('dup', [r for r in rows if sum(1 for s in rows if s['Name']==r['Name'] and s['Platform']==r['Platform'])>1])
def rate(f):
    g=[r for r in rows if f(r)]; n=len(g); h=sum(r['h'] for r in g)
    o=[r for r in rows if not f(r)]; ho=sum(r['h'] for r in o)
    return n,h,round(h/n,3) if n else None, round(ho/len(o),3)
print('--GENRE')
for g in sorted({r['Genre'] for r in rows}): print(g, rate(lambda r:r['Genre']==g))
print('--PLATFORM')
for p in sorted({r['Platform'] for r in rows}, key=lambda p:-sum(1 for r in rows if r['Platform']==p)): print(p, rate(lambda r:r['Platform']==p))
print('--GENRE x PLATFORM (n>=40)')
combos=collections.Counter((r['Genre'],r['Platform']) for r in rows)
out=[]
for (g,p),c in combos.items():
    if c>=40:
        n,h,rt,ro=rate(lambda r:r['Genre']==g and r['Platform']==p); out.append((rt,g,p,n,h,ro))
for x in sorted(out,reverse=True): print(x)
" 2>&1
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1afiffxm" && python -I -c "
import csv
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
def st(name,f):
    g=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
    print(name, len(g), sum(r['h'] for r in g), round(sum(r['h'] for r in g)/len(g),3), round(sum(r['h'] for r in o)/len(o),3))
st('StratAdv',lambda r:r['Genre'] in ['Strategy','Adventure'])
st('Shooter',lambda r:r['Genre']=='Shooter')
st('Platform genre',lambda r:r['Genre']=='Platform')
st('Shooter HD/PS2',lambda r:r['Genre']=='Shooter' and r['Platform'] in ['X360','PS3','PS2'])
st('Handheld DS/PSP/PSV',lambda r:r['Platform'] in ['DS','PSP','PSV'])
st('PC',lambda r:r['Platform']=='PC')
st('PS4',lambda r:r['Platform']=='PS4')
st('X360',lambda r:r['Platform']=='X360')
st('Action/Sports X360',lambda r:r['Platform']=='X360' and r['Genre'] in ['Action','Sports'])
st('Adv/Strat DS? ',lambda r:r['Genre'] in ['Strategy','Adventure','Puzzle'])
st('Puzzle',lambda r:r['Genre']=='Puzzle')
st('Shooter on PS2/PS3/X360 ',lambda r:r['Genre']=='Shooter' and r['Platform'] in ['X360','PS3','PS2'])
"
```
