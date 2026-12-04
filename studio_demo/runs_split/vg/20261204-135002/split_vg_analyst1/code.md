### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1k7xpm5_" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1k7xpm5_" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
print(len(rows), rows[0].keys())
for k in ['Platform','Genre','hit']:
    print(k, collections.Counter(r[k] for r in rows).most_common(40))
print('blank names',sum(1 for r in rows if not r['Name'].strip()))
print('dup rows',len(rows)-len(set(tuple(r.values()) for r in rows)))
print('dup name+platform',len(rows)-len(set((r['Name'],r['Platform']) for r in rows)))
print('whitespace issues',sum(1 for r in rows for v in r.values() if v!=v.strip()))
print('hit rate',sum(int(r['hit']) for r in rows)/len(rows))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1k7xpm5_" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
c=collections.Counter((r['Name'],r['Platform']) for r in rows)
for k,v in c.items():
    if v>1: print(k,v,[r for r in rows if (r['Name'],r['Platform'])==k])
names=collections.Counter(r['Name'] for r in rows)
print('multi-platform names',sum(1 for v in names.values() if v>1))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1k7xpm5_" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
N=len(rows); base=sum(r['h'] for r in rows)/N
def rate(f):
    g=[r for r in rows if f(r)]; n=len(g); h=sum(r['h'] for r in g)
    return n,h,(h/n if n else 0)
print('base',base)
for col in ['Genre','Platform']:
    print('---',col)
    for v in sorted(set(r[col] for r in rows), key=lambda v:-rate(lambda r:r[col]==v)[2]):
        n,h,p=rate(lambda r:r[col]==v); print(f'{v:14s} n={n:5d} hits={h:4d} rate={p:.3f}')
print('--- genre x platform (n>=80), top and bottom')
combos=[]
for g in set(r['Genre'] for r in rows):
  for p in set(r['Platform'] for r in rows):
    n,h,pr=rate(lambda r:r['Genre']==g and r['Platform']==p)
    if n>=80: combos.append((pr,n,h,g,p))
for c in sorted(combos,reverse=True)[:10]: print('%.3f n=%d h=%d %s %s'%c)
print('...')
for c in sorted(combos)[:10]: print('%.3f n=%d h=%d %s %s'%c)
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1k7xpm5_" && python -I -c "
import csv
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
def show(name,f):
    g=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
    n=len(g); h=sum(r['h'] for r in g)
    print(f'{name:45s} n={n:5d} rate={h/n:.3f} elsewhere={sum(r[\"h\"] for r in o)/len(o):.3f} n_else={len(o)}')
show('Shooter',lambda r:r['Genre']=='Shooter')
show('Shooter on X360',lambda r:r['Genre']=='Shooter' and r['Platform']=='X360')
show('Adventure or Strategy',lambda r:r['Genre'] in('Adventure','Strategy'))
show('Platform DS',lambda r:r['Platform']=='DS')
show('Handheld (DS,3DS,PSP,PSV,GB,GBA)',lambda r:r['Platform'] in('DS','3DS','PSP','PSV','GB','GBA'))
show('Home console gen 7-8 (X360,PS3,Wii)',lambda r:r['Platform'] in('X360','PS3','Wii'))
show('PS4',lambda r:r['Platform']=='PS4')
show('Sports',lambda r:r['Genre']=='Sports')
show('Sports on PS2/X360/PS3/Wii',lambda r:r['Genre']=='Sports' and r['Platform'] in ('PS2','X360','PS3','Wii'))
show('Action on handhelds',lambda r:r['Genre']=='Action' and r['Platform'] in('DS','3DS','PSP','PSV','GB','GBA'))
show('Racing on PS2',lambda r:r['Genre']=='Racing' and r['Platform']=='PS2')
show('Racing',lambda r:r['Genre']=='Racing')
show('Shooter on PC',lambda r:r['Genre']=='Shooter' and r['Platform']=='PC')
show('RPG',lambda r:r['Genre']=='Role-Playing')
show('Puzzle',lambda r:r['Genre']=='Puzzle')
show('Adventure on PSP/DS/3DS/PSV',lambda r:r['Genre']=='Adventure' and r['Platform'] in('DS','3DS','PSP','PSV'))
show('Adventure',lambda r:r['Genre']=='Adventure')
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_1k7xpm5_" && python -I -c "
import csv
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
f=lambda r:r['Platform'] in('DS','3DS','PSP','PSV')
g=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
print(len(g),sum(r['h'] for r in g)/len(g), len(o), sum(r['h'] for r in o)/len(o))
f=lambda r:r['Genre'] in('Adventure','Strategy')
g=[r for r in rows if f(r)]; print(len(g), sum(r['h'] for r in g)/len(g))
"
```
