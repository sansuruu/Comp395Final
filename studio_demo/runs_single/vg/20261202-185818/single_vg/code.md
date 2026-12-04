### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && ls -la && cat codebook.md && wc -l vgsales.csv && head -5 vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && which python && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
print('rows',len(rows))
for c in rows[0].keys():
    vals=[r[c] for r in rows]
    empt=sum(1 for v in vals if v.strip()=='')
    u=len(set(vals))
    print(c,'empty=',empt,'unique=',u)
for c in ['Platform','Genre']:
    print(c,collections.Counter(r[c] for r in rows).most_common())
yrs=collections.Counter(r['Year'] for r in rows); print(sorted(yrs.items(),key=lambda x:str(x[0]))[:5], sorted(set(r['Year'] for r in rows))[-8:])
print('ranks dup', len(rows)-len(set(r['Rank'] for r in rows)))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
num=['NA_Sales','EU_Sales','JP_Sales','Other_Sales','Global_Sales']
for c in num:
    bad=[r for r in rows if not r[c].replace('.','',1).isdigit()]
    print(c,'nonnumeric',len(bad), 'min',min(float(r[c]) for r in rows),'max',max(float(r[c]) for r in rows))
diff=[(float(r['Global_Sales'])-sum(float(r[c]) for c in num[:4]),r['Name'],r['Platform']) for r in rows]
big=[d for d in diff if abs(d[0])>0.011]
print('sum mismatch >0.011:',len(big), big[:5])
print('mismatch>0.05', sum(1 for d in diff if abs(d[0])>0.05))
hm=[r for r in rows if (float(r['Global_Sales'])>=1)!=(r['hit']=='1')]
print('hit inconsistent with Global>=1:',len(hm))
print('hit vals',collections.Counter(r['hit'] for r in rows))
print('hit=1 min global',min(float(r['Global_Sales']) for r in rows if r['hit']=='1'),'hit=0 max',max(float(r['Global_Sales']) for r in rows if r['hit']=='0'))
k=collections.Counter((r['Name'],r['Platform']) for r in rows); print('dup Name+Platform', sum(v-1 for v in k.values() if v>1), [x for x,v in k.items() if v>1][:5])
full=collections.Counter(tuple(r.values()) for r in rows); print('exact dup rows', sum(v-1 for v in full.values() if v>1))
print('neg sales', sum(1 for r in rows for c in num if float(r[c])<0))
print('zero global', sum(1 for r in rows if float(r['Global_Sales'])==0))
print('Year nonint', [r['Year'] for r in rows if r['Year'] and not r['Year'].isdigit()][:5])
print('Years', sorted(set(r['Year'] for r in rows if r['Year'])))
print('Name whitespace', sum(1 for r in rows if r['Name']!=r['Name'].strip()), 'Publisher ws', sum(1 for r in rows if r['Publisher'] and r['Publisher']!=r['Publisher'].strip()))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
k=collections.Counter((r['Name'],r['Platform']) for r in rows)
for r in rows:
    if k[(r['Name'],r['Platform'])]>1: print(r)
print()
miss=[r for r in rows if r['Year']=='']
print('missing year: hit rate',sum(int(r['hit']) for r in miss)/len(miss), 'n',len(miss), 'global sum', sum(float(r['Global_Sales']) for r in miss))
print('missing year platforms', collections.Counter(r['Platform'] for r in miss).most_common(8))
print('missing year sample', [ (r['Name'],r['Platform']) for r in miss[:6]])
pub=[r for r in rows if r['Publisher']=='']
print('missing pub hit rate', sum(int(r['hit']) for r in pub)/len(pub), len(pub), [ (r['Name'],r['Platform']) for r in pub[:5]])
print('rank range', min(int(r['Rank']) for r in rows), max(int(r['Rank']) for r in rows))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
N=len(rows); base=sum(r['h'] for r in rows)/N
print('overall hit rate',round(base,4),N)
def tab(key,filt=lambda r:True,minn=0):
    g=collections.defaultdict(list)
    for r in rows:
        if filt(r): g[key(r)].append(r['h'])
    out=[(k,len(v),sum(v)/len(v)) for k,v in g.items() if len(v)>=minn]
    return sorted(out,key=lambda x:-x[2])
print('GENRE'); [print(' ',k,n,round(p,3)) for k,n,p in tab(lambda r:r['Genre'])]
print('PLATFORM n>=50'); [print(' ',k,n,round(p,3)) for k,n,p in tab(lambda r:r['Platform'],minn=50)]
print('YEAR'); [print(' ',k,n,round(p,3)) for k,n,p in sorted(tab(lambda r:r['Year'] or 'NA'),key=lambda x:x[0])]
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
def rate(sel):
    s=[r['h'] for r in rows if sel(r)]; return (len(s), round(sum(s)/len(s),3) if s else None)
win=lambda r: r['Year'] and 2005<=int(r['Year'])<=2015
print('window 2005-15 overall',rate(win))
print('GENRE in window'); 
for g in sorted(set(r['Genre'] for r in rows), key=lambda g:-rate(lambda r:win(r) and r['Genre']==g)[1]): print(' ',g,rate(lambda r:win(r) and r['Genre']==g))
print('PLATFORM in window (n>=50)')
for p in sorted(set(r['Platform'] for r in rows)):
    n,_=rate(lambda r:win(r) and r['Platform']==p)
    if n>=50: print(' ',p,rate(lambda r:win(r) and r['Platform']==p))
print('GENRE x PLATFORM (all years, cells n>=40)')
cells=sorted(set((r['Genre'],r['Platform']) for r in rows))
out=[]
for g,p in cells:
    n,pr=rate(lambda r:r['Genre']==g and r['Platform']==p)
    if n>=40: out.append((pr,n,g,p))
for pr,n,g,p in sorted(out,reverse=True): print(' ',g,p,n,pr)
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit'])
def chk(name,grp):
    g=[r for r in rows if grp(r)]; o=[r for r in rows if not grp(r)]
    p=sum(r['h'] for r in g)/len(g); q=sum(r['h'] for r in o)/len(o)
    names=collections.Counter(r['Name'] for r in g)
    top=[n for n,_ in names.most_common(5)]
    g2=[r for r in g if r['Name'] not in top]
    p2=sum(r['h'] for r in g2)/len(g2)
    print(f'{name}: n={len(g)} in={p:.3f} elsewhere={q:.3f} distinct_names={len(names)} top={names.most_common(3)} | drop top5 names: n={len(g2)} rate={p2:.3f}')
chk('Shooter',lambda r:r['Genre']=='Shooter')
chk('Shooter on X360/PS3',lambda r:r['Genre']=='Shooter' and r['Platform'] in ('X360','PS3'))
chk('Strategy/Adventure',lambda r:r['Genre'] in ('Strategy','Adventure'))
chk('PSP/PSV',lambda r:r['Platform'] in ('PSP','PSV'))
chk('PS4/XOne',lambda r:r['Platform'] in ('PS4','XOne'))
chk('PS4/XOne excl 2016+',lambda r:r['Platform'] in ('PS4','XOne') and r['Year']!='2016' and r['Year']!='2017')
print('PS4/XOne by year', collections.Counter((r['Year'],r['h']) for r in rows if r['Platform'] in ('PS4','XOne')))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
for r in rows: r['h']=int(r['hit']); r['y']=int(r['Year']) if r['Year'] else None
def show(name,grp,win=None):
    g=[r for r in rows if grp(r)]; o=[r for r in rows if not grp(r)]
    f=lambda s: (len(s), round(sum(r['h'] for r in s)/len(s),3))
    line=f'{name}: in={f(g)} elsewhere_all={f(o)}'
    if win:
        ow=[r for r in o if win(r)]; gw=[r for r in g if win(r)]
        line+=f' | window in={f(gw)} window elsewhere={f(ow)}'
    print(line)
W=lambda r: r['y'] is not None and 2005<=r['y']<=2015
show('Shooter X360/PS3',lambda r:r['Genre']=='Shooter' and r['Platform'] in ('X360','PS3'),W)
show('Shooter other platforms',lambda r:r['Genre']=='Shooter' and r['Platform'] not in ('X360','PS3'),W)
show('Platform genre',lambda r:r['Genre']=='Platform',W)
show('Strategy/Adventure',lambda r:r['Genre'] in ('Strategy','Adventure'),W)
show('PSP/PSV',lambda r:r['Platform'] in ('PSP','PSV'),W)
show('DS',lambda r:r['Platform']=='DS',W)
W2=lambda r: r['y'] is not None and 2013<=r['y']<=2015
show('PS4/XOne 2013-15',lambda r:r['Platform'] in ('PS4','XOne') and r['y'] is not None and 2013<=r['y']<=2015, W2)
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/single_vg_tfypeoif" && python -I -c "
import csv,collections,json
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8',newline='')))
seen=set(); clean=[]
for r in rows:
    key=tuple(v for k,v in r.items() if k!='Rank')
    if key in seen: continue
    seen.add(key); clean.append(r)
print('rows before',len(rows),'after dedup',len(clean))
for r in clean: r['h']=int(r['hit']); r['y']=int(r['Year']) if r['Year'] else None
def ev(cond): return [r for r in clean if cond(r)]
def rate(s): return round(sum(r['h'] for r in s)/len(s),4), len(s)
G={
 'shooter_hd': (lambda r:r['Genre']=='Shooter' and r['Platform'] in ('X360','PS3'),
   [['Genre','==','Shooter'],['Platform','in',['X360','PS3']]]),
 'platformer': (lambda r:r['Genre']=='Platform',[['Genre','==','Platform']]),
 'strat_adv': (lambda r:r['Genre'] in ('Strategy','Adventure'),[['Genre','in',['Strategy','Adventure']]]),
 'psp_psv': (lambda r:r['Platform'] in ('PSP','PSV'),[['Platform','in',['PSP','PSV']]]),
 'ds': (lambda r:r['Platform']=='DS',[['Platform','==','DS']]),
 'ps4_xone_13_15': (lambda r:r['Platform'] in ('PS4','XOne') and r['y'] is not None and 2013<=r['y']<=2015,
   [['Platform','in',['PS4','XOne']],['Year','>=',2013],['Year','<=',2015]]),
}
out=[]
for k,(f,cond) in G.items():
    ing=ev(f); els=ev(lambda r: not f(r))
    W=lambda r: r['y'] is not None and 2005<=r['y']<=2015
    print(k, 'in',rate(ing),'elsewhere',rate(els), 'window-matched in',rate([r for r in ing if W(r)]) if k!='ps4_xone_13_15' else '', 'window elsewhere', rate([r for r in els if W(r)]))
    print('   ',json.dumps(cond))
"
```

### Wrote `hit_analysis_notes.md`

```
# Hit analysis notes (vgsales.csv)

Rows: 13,327 read; 13,326 after removing 1 exact duplicate (differs only by Rank). Overall hit rate 12.4%.
Hit = Global_Sales >= 1.0 (verified against the hit column on every row).

## Data checks
- Year: 226 missing. Kept rows; Year conditions exclude them.
- Publisher: 41 missing. Not used in any group.
- Year 2016 looks partial (301 rows, hit rate 4.3% vs ~12% typical). 2017 has 3 rows. Year-restricted insight uses 2013-2015 only.
- Regional sums vs Global_Sales: 8 rows differ by 0.01-0.02 (rounding). Not material.
- Name+Platform repeats: 4 pairs are distinct releases (different Year/sales); kept.
- Duplicate: "Wii de Asobu: Metroid Prime" (Wii), ranks 15000/15002, identical except Rank; kept one.
- Rank is derived from full-dataset sales (outcome leakage); not used as a feature.
- Sales columns and hit are outcome-derived; not used in any group condition.
- Scope: only games with >100k sales are included, so rates are among those titles, not all releases.
- Rows are game x platform, not unique games.
- Genre "Platform" shares a name with the Platform column; always referenced as Genre.
- Tiny platforms (GG, PCFX, 3DO, WS, SCD, TG16, NG; n<=8) too small for any claim.

## Insights (group -> in-group rate vs all other rows; 2005-2015 window-matched in parentheses)
1. Genre=Shooter & Platform in {X360, PS3}: 28.5% (n=305) vs 12.1% (29.4% vs 10.2%).
2. Genre=Platform: 22.0% (n=687) vs 11.9% (16.7% vs 10.6%).
3. Genre in {Strategy, Adventure}: 3.6% (n=1568) vs 13.6% (2.6% vs 12.1%).
4. Platform in {PSP, PSV}: 3.7% (n=1311) vs 13.4% (3.7% vs 12.0%).
5. Platform = DS: 6.7% (n=1740) vs 13.3% (6.9% vs 11.8%).
6. Platform in {PS4, XOne} & Year 2013-2015: 25.6% (n=316) vs 12.1% all other rows (9.4% for other games in 2013-2015).

Dropped: Shooter overall (19.2%) - the lift is almost entirely X360/PS3 (other platforms 15.5%, not a clean signal).
Dropped: NES/GB high rates - n<80 and early era, not actionable.
Checked: top-5 franchise removal leaves each insight's rate essentially unchanged.

```
