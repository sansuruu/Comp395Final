### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_glc9wpmv" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_glc9wpmv" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',errors='replace')))
print(len(rows), rows[0].keys())
for c in ['Platform','Genre','hit']:
    print(c, collections.Counter(r[c] for r in rows).most_common(40))
print('blank names',sum(1 for r in rows if not r['Name'].strip()))
print('dup name+platform',len(rows)-len({(r['Name'],r['Platform']) for r in rows}))
print('dup full rows',len(rows)-len({tuple(r.values()) for r in rows}))
print('whitespace issues', sum(1 for r in rows for k in r if r[k]!=r[k].strip()))
print('unique names',len({r['Name'] for r in rows}))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_glc9wpmv" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
c=collections.Counter((r['Name'],r['Platform']) for r in rows)
print([ (k,v) for k,v in c.items() if v>1])
print([r for r in rows if c[(r['Name'],r['Platform'])]>1])
N=len(rows); H=sum(int(r['hit']) for r in rows); base=H/N
print('base',base,H)
def stat(f,label):
    g=[r for r in rows if f(r)]; h=sum(int(r['hit']) for r in g)
    o=[r for r in rows if not f(r)]; ho=sum(int(r['hit']) for r in o)
    return (label,len(g),round(h/len(g),3) if g else None, round(ho/len(o),3))
for col in ['Genre','Platform']:
    vals=sorted({r[col] for r in rows})
    out=[stat(lambda r,v=v:r[col]==v,f'{col}={v}') for v in vals]
    for o in sorted(out,key=lambda x:-(x[2] or 0)): print(o)
print()
for p in ['PS2','DS','PS3','Wii','X360','PSP','PS','PC','XB','GBA','GC','3DS','PSV','PS4','N64','XOne','WiiU','SNES','SAT']:
    for gn in ['Action','Sports','Role-Playing','Shooter','Platform','Misc','Racing']:
        s=stat(lambda r,p=p,gn=gn:r['Platform']==p and r['Genre']==gn,f'{p}&{gn}')
        if s[1]>=40: print(s)
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst1_glc9wpmv" && python -I -c "
import csv
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
def s(name,f):
    g=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
    print(name, len(g), round(sum(int(r['hit']) for r in g)/len(g),4), round(sum(int(r['hit']) for r in o)/len(o),4))
s('shooter', lambda r:r['Genre']=='Shooter')
s('platform genre', lambda r:r['Genre']=='Platform')
s('adv+strat', lambda r:r['Genre'] in ['Adventure','Strategy'])
s('shooter on PS2/PS3/X360', lambda r:r['Genre']=='Shooter' and r['Platform'] in ['PS2','PS3','X360'])
s('shooter on PS2/PS3/X360 vs other shooters', lambda r:r['Genre']=='Shooter' and r['Platform'] in ['PS2','PS3','X360'])
s('DS/PSP/PSV', lambda r:r['Platform'] in ['DS','PSP','PSV'])
s('PS4/XOne/WiiU', lambda r:r['Platform'] in ['PS4','XOne','WiiU'])
s('PS4', lambda r:r['Platform']=='PS4')
s('NES/GB', lambda r:r['Platform'] in ['NES','GB'])
s('Sports on DS/PSP/PSV', lambda r:r['Genre']=='Sports' and r['Platform'] in ['DS','PSP','PSV'])
s('Adv+Strat on PC', lambda r:r['Genre'] in ['Adventure','Strategy'] and r['Platform']=='PC')
"
```
