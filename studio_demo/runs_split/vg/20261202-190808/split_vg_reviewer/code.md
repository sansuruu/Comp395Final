### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_doxipouc" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_doxipouc" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_doxipouc" && python -I - <<'EOF'
import csv, collections
rows = list(csv.DictReader(open('vgsales.csv', encoding='utf-8', newline='')))
print('rows', len(rows), 'cols', list(rows[0].keys()))
for r in rows: r['h'] = int(r['hit'])
N = len(rows); H = sum(r['h'] for r in rows)
print('overall', H, N, round(H/N,4))
print('blank Name', sum(1 for r in rows if not r['Name'].strip()))
print('Year blank', sum(1 for r in rows if not r['Year'].strip()), 'Publisher blank', sum(1 for r in rows if not r['Publisher'].strip()), 'Unknown', sum(1 for r in rows if r['Publisher']=='Unknown'))
print('Sonic rows:')
for i,r in enumerate(rows):
    if r['Name'].startswith('Sonic the Hedgehog') and r['Platform']=='PS3': print(i+2, r)
dups = collections.Counter((r['Name'],r['Platform']) for r in rows)
print('dup name+platform', [(k,v) for k,v in dups.items() if v>1])
print('platforms', collections.Counter(r['Platform'] for r in rows).most_common())
print('genres', collections.Counter(r['Genre'] for r in rows).most_common())
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_doxipouc" && python -I - <<'EOF'
import csv
rows = list(csv.DictReader(open('vgsales.csv', encoding='utf-8', newline='')))
for r in rows:
    r['h'] = int(r['hit']); r['y'] = int(r['Year']) if r['Year'].strip() else None
def st(name, f):
    g = [r for r in rows if f(r)]; o = [r for r in rows if not f(r)]
    hg = sum(r['h'] for r in g); ho = sum(r['h'] for r in o)
    print(f"{name:42s} in={hg}/{len(g)}={hg/len(g) if g else float('nan'):.3f}  else={ho}/{len(o)}={ho/len(o):.3f}")
print("1 StratAdv"); st('Strategy|Adventure', lambda r: r['Genre'] in ('Strategy','Adventure'))
print("2 Shooter PS2/PS3/X360"); st('Shooter & PS2|PS3|X360', lambda r: r['Genre']=='Shooter' and r['Platform'] in ('PS2','PS3','X360'))
print("   Shooter all"); st('Shooter', lambda r: r['Genre']=='Shooter')
print("3 Platform genre"); st('Genre Platform', lambda r: r['Genre']=='Platform')
print("4 DS/PSP/PSV"); st('DS|PSP|PSV', lambda r: r['Platform'] in ('DS','PSP','PSV'))
print("5 PS4"); st('PS4', lambda r: r['Platform']=='PS4')
print("6 PC"); st('PC', lambda r: r['Platform']=='PC')
print("7 Nintendo"); st('Nintendo', lambda r: r['Publisher']=='Nintendo')
st('Nintendo 2005+', lambda r: r['Publisher']=='Nintendo' and r['y'] and r['y']>=2005)
print("8 EA"); st('Electronic Arts', lambda r: r['Publisher']=='Electronic Arts')
print("9 five mid-tier"); st('5 publishers', lambda r: r['Publisher'] in ('Namco Bandai Games','Tecmo Koei','Konami Digital Entertainment','505 Games','D3Publisher'))
print("10 X360/PS3/PS4/XOne"); st('HD consoles', lambda r: r['Platform'] in ('X360','PS3','PS4','XOne'))
print("11 PSP/PSV"); st('PSP|PSV', lambda r: r['Platform'] in ('PSP','PSV'))
print("12 Year 2013-2014"); st('2013-2014', lambda r: r['y'] is not None and 2013<=r['y']<=2014)
print("--- extras for censoring/caveat checks")
for y in range(2005, 2018):
    g=[r for r in rows if r['y']==y]
    if g: print(y, len(g), round(sum(r['h'] for r in g)/len(g),3))
print('Year missing', sum(1 for r in rows if r['y'] is None), round(sum(r['h'] for r in rows if r['y'] is None)/max(1,sum(1 for r in rows if r['y'] is None)),3))
print('Unknown pub', sum(1 for r in rows if r['Publisher']=='Unknown'), round(sum(r['h'] for r in rows if r['Publisher']=='Unknown')/81,3))
EOF
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_doxipouc" && python -I - <<'EOF'
import csv, math
rows = list(csv.DictReader(open('vgsales.csv', encoding='utf-8', newline='')))
for r in rows:
    r['h']=int(r['hit']); r['y']=int(r['Year']) if r['Year'].strip() else None
def fisher_two(a,b,c,d):
    # two-sided Fisher exact via hypergeometric; a=in hit, b=in miss, c=out hit, d=out miss
    n1=a+b; n2=c+d; m=a+c; N=n1+n2
    def p(x): return math.comb(m,x)*math.comb(N-m,n1-x)/math.comb(N,n1)
    p0=p(a)
    return sum(p(x) for x in range(max(0,m-n2),min(m,n1)+1) if p(x)<=p0*(1+1e-9))
def t(name,f):
    g=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
    a=sum(r['h'] for r in g); b=len(g)-a; c=sum(r['h'] for r in o); d=len(o)-c
    print(f"{name:28s} {a}/{len(g)}={a/len(g):.3f} vs {c}/{len(o)}={c/len(o):.3f}  p={fisher_two(a,b,c,d):.4f}")
t('PS4', lambda r: r['Platform']=='PS4')
t('Platform genre', lambda r: r['Genre']=='Platform')
t('Platform genre, non-Nintendo', lambda r: r['Genre']=='Platform' and r['Publisher']!='Nintendo')
t('Nintendo pub', lambda r: r['Publisher']=='Nintendo')
t('Strat/Adv', lambda r: r['Genre'] in ('Strategy','Adventure'))
t('Shooter PS2/PS3/X360', lambda r: r['Genre']=='Shooter' and r['Platform'] in ('PS2','PS3','X360'))
t('Shooter (any platform)', lambda r: r['Genre']=='Shooter')
t('Year 2013-14', lambda r: r['y'] is not None and 2013<=r['y']<=2014)
t('PSP/PSV', lambda r: r['Platform'] in ('PSP','PSV'))
t('DS/PSP/PSV', lambda r: r['Platform'] in ('DS','PSP','PSV'))
t('HD consoles', lambda r: r['Platform'] in ('X360','PS3','PS4','XOne'))
t('EA', lambda r: r['Publisher']=='Electronic Arts')
t('5 mid-tier pubs', lambda r: r['Publisher'] in ('Namco Bandai Games','Tecmo Koei','Konami Digital Entertainment','505 Games','D3Publisher'))
t('PC', lambda r: r['Platform']=='PC')
print('Nintendo share of Platform genre:', sum(1 for r in rows if r['Genre']=='Platform' and r['Publisher']=='Nintendo'), '/', sum(1 for r in rows if r['Genre']=='Platform'))
print('Nintendo share of Strat/Adv:', sum(1 for r in rows if r['Genre'] in ('Strategy','Adventure') and r['Publisher']=='Nintendo'))
print('Nintendo share of Platform? PS4 rows that are 2015+ (hits):', sum(1 for r in rows if r['Platform']=='PS4' and r['y'] and r['y']>=2015), sum(1 for r in rows if r['Platform']=='PS4' and r['y'] and r['y']>=2015 and r['h']==1))
EOF
```
