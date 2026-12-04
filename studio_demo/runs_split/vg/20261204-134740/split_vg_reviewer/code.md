### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_eox7fsiu" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_eox7fsiu" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -3 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_eox7fsiu" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
print('N',len(rows),'hits',sum(int(r['hit']) for r in rows), round(sum(int(r['hit']) for r in rows)/len(rows),4))
print('cols',list(rows[0].keys()))
def s(name,f):
    g=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
    hg=sum(int(r['hit']) for r in g); ho=sum(int(r['hit']) for r in o)
    print(f'{name}: n={len(g)} rate={hg/len(g) if g else 0:.3f} elsewhere={ho/len(o):.3f} n_else={len(o)}')
s('1 Shooter', lambda r:r['Genre']=='Shooter')
s('2 Shooter PS2/PS3/X360', lambda r:r['Genre']=='Shooter' and r['Platform'] in ['PS2','PS3','X360'])
s('2b Shooter other platforms', lambda r:r['Genre']=='Shooter' and r['Platform'] not in ['PS2','PS3','X360'])
s('3 Adv/Strat', lambda r:r['Genre'] in ['Adventure','Strategy'])
s('4 DS/PSP/PSV', lambda r:r['Platform'] in ['DS','PSP','PSV'])
s('5 PS4', lambda r:r['Platform']=='PS4')
s('6 Platform genre', lambda r:r['Genre']=='Platform')
print()
s('A1 Nintendo', lambda r:r['Publisher']=='Nintendo')
s('A2 EA', lambda r:r['Publisher']=='Electronic Arts')
s('A3 Tecmo/Namco/Konami', lambda r:r['Publisher'] in ['Tecmo Koei','Namco Bandai Games','Konami Digital Entertainment'])
s('A4 PSP/PSV', lambda r:r['Platform'] in ['PSP','PSV'])
s('A5 PS4/X360', lambda r:r['Platform'] in ['PS4','X360'])
s('A6 Year<2000', lambda r:r['Year']!='' and int(r['Year'])<2000)
print()
print('dup name+plat', len(rows)-len({(r['Name'],r['Platform']) for r in rows}))
print('sonic', [r for r in rows if r['Name'].startswith('Sonic the Hedgehog') and r['Platform']=='PS3'])
print('blank year',sum(r['Year']=='' for r in rows),'blank pub',sum(r['Publisher']=='' for r in rows),'Unknown pub',sum(r['Publisher']=='Unknown' for r in rows))
print('2017',sum(r['Year']=='2017' for r in rows))
print('hit by plat counts', sorted(collections.Counter(r['Platform'] for r in rows).items(), key=lambda x:-x[1])[:25])
print('Genres', collections.Counter(r['Genre'] for r in rows))
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_eox7fsiu" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('vgsales.csv',encoding='utf-8')))
def rate(g): return (sum(int(r['hit']) for r in g)/len(g), len(g)) if g else (0,0)
# strongest genre x platform pairs, n>=100
pairs=collections.defaultdict(list)
for r in rows: pairs[(r['Genre'],r['Platform'])].append(r)
top=sorted([(rate(v),k) for k,v in pairs.items() if len(v)>=100], key=lambda x:-x[0][0])[:8]
for (h,n),k in top: print('pair',k,round(h,3),n)
print('Shooter X360 alone', rate([r for r in rows if r['Genre']=='Shooter' and r['Platform']=='X360']))
print('Shooter PS2', rate([r for r in rows if r['Genre']=='Shooter' and r['Platform']=='PS2']))
print('Shooter PS3', rate([r for r in rows if r['Genre']=='Shooter' and r['Platform']=='PS3']))
print('Platform genre excl Nintendo', rate([r for r in rows if r['Genre']=='Platform' and r['Publisher']!='Nintendo']), 'rest', rate([r for r in rows if r['Genre']!='Platform' and r['Publisher']!='Nintendo']))
print('Shooter excl Nintendo', rate([r for r in rows if r['Genre']=='Shooter' and r['Publisher']!='Nintendo']), 'rest', rate([r for r in rows if r['Genre']!='Shooter' and r['Publisher']!='Nintendo']))
for p in ['Tecmo Koei','Namco Bandai Games','Konami Digital Entertainment']: print(p, rate([r for r in rows if r['Publisher']==p]))
print('X360 alone', rate([r for r in rows if r['Platform']=='X360']), 'PS4 alone', rate([r for r in rows if r['Platform']=='PS4']))
print('Adventure', rate([r for r in rows if r['Genre']=='Adventure']), 'Strategy', rate([r for r in rows if r['Genre']=='Strategy']))
print('DS alone', rate([r for r in rows if r['Platform']=='DS']), 'PSP/PSV', rate([r for r in rows if r['Platform'] in ('PSP','PSV')]))
print('Nintendo', rate([r for r in rows if r['Publisher']=='Nintendo']), 'EA', rate([r for r in rows if r['Publisher']=='Electronic Arts']))
print('Year<2000', rate([r for r in rows if r['Year'] and int(r['Year'])<2000]), 'blank year', rate([r for r in rows if not r['Year']]))
print('dups', [(r['Name'],r['Platform'],r['hit']) for r in rows if sum(1 for x in rows if x['Name']==r['Name'] and x['Platform']==r['Platform'])>1])
"

```
