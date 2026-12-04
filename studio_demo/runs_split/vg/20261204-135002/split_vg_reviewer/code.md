### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_tljxhqo1" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_tljxhqo1" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -3 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
mkdir -p "$TEMP/vg_review_scripts" && cat > "$TEMP/vg_review_scripts/verify.py" <<'EOF'
import csv, sys, collections
path = sys.argv[1]
rows = list(csv.DictReader(open(path, encoding='utf-8', newline='')))
for r in rows: r['h'] = int(r['hit'])
N = len(rows); H = sum(r['h'] for r in rows)
print('rows', N, 'hits', H, 'base', round(H/N, 4))
print('hit values', collections.Counter(r['hit'] for r in rows))
print('blank Year', sum(1 for r in rows if not r['Year']), 'blank Publisher', sum(1 for r in rows if not r['Publisher']), 'Unknown pub', sum(1 for r in rows if r['Publisher']=='Unknown'))
print('Year range', min(int(r['Year']) for r in rows if r['Year']), max(int(r['Year']) for r in rows if r['Year']))
def show(tag, f):
    g = [r for r in rows if f(r)]; o = [r for r in rows if not f(r)]
    n = len(g); h = sum(r['h'] for r in g)
    m = len(o); hh = sum(r['h'] for r in o)
    print(f"{tag:6s} n={n:5d} rate={h/n if n else float('nan'):.4f} hits={h:4d} | elsewhere n={m} rate={hh/m:.4f}")
Y = lambda r: int(r['Year']) if r['Year'] else None
print('--- analyst 1')
show('1', lambda r: r['Genre']=='Shooter')
show('2', lambda r: r['Genre']=='Shooter' and r['Platform']=='X360')
show('3', lambda r: r['Genre'] in ('Adventure','Strategy'))
show('4', lambda r: r['Platform'] in ('DS','3DS','PSP','PSV'))
show('5', lambda r: r['Genre']=='Sports' and r['Platform'] in ('PS2','X360','PS3','Wii'))
show('6', lambda r: r['Platform']=='PS4')
print('--- analyst 2')
show('7', lambda r: r['Publisher']=='Nintendo')
show('7a', lambda r: r['Publisher']=='Nintendo' and r['Platform']=='DS')
show('7b', lambda r: r['Publisher']=='Nintendo' and r['Platform']=='GC')
show('7c', lambda r: r['Publisher']=='Nintendo' and r['Platform']=='Wii')
show('8', lambda r: r['Publisher']=='Electronic Arts' and r['Platform'] in ('PS2','PS3','X360'))
show('8b', lambda r: r['Publisher']=='Electronic Arts' and r['Platform']=='PS3')
show('8c', lambda r: r['Publisher']!='Electronic Arts' and r['Platform']=='PS3')
show('9', lambda r: r['Publisher'] in ('Tecmo Koei','D3Publisher','Nippon Ichi Software','Idea Factory','5pb'))
show('9x', lambda r: r['Publisher'] in ('Tecmo Koei','D3Publisher','Nippon Ichi Software','Idea Factory','5pb','Unknown',''))
show('10', lambda r: r['Platform'] in ('PSP','PSV'))
show('11', lambda r: r['Year'] and 1983 <= int(r['Year']) <= 1991)
show('12', lambda r: r['Platform'] in ('PS3','X360','PS4','XOne'))
print('--- extras')
show('PS4_year', lambda r: r['Platform']=='PS4' and r['Year']!='' and int(r['Year'])<=2013)
show('PS3/X360', lambda r: r['Platform'] in ('PS3','X360'))
show('Shoot_X360_vs_Xbox_all', lambda r: r['Genre']=='Shooter' and r['Platform']=='X360')
show('Nint_pre2009', lambda r: r['Publisher']=='Nintendo' and r['Year']!='' and int(r['Year'])<2009)
show('Nint_2009+', lambda r: r['Publisher']=='Nintendo' and r['Year']!='' and int(r['Year'])>=2009)
show('Platform_PS2', lambda r: r['Platform']=='PS2')
show('pre1992', lambda r: r['Year']!='' and int(r['Year'])<=1991)
show('post2013', lambda r: r['Year']!='' and int(r['Year'])>=2013)
show('2016', lambda r: r['Year']=='2016')
show('2017', lambda r: r['Year']=='2017')
print('Year counts 1983-1991:', collections.Counter(r['Year'] for r in rows if r['Year'] and 1983<=int(r['Year'])<=1991))
print('Sonic rows', [(r['Name'],r['Platform'],r['Year'],r['Publisher'],r['Genre'],r['hit']) for r in rows if r['Name'].startswith('Sonic the Hedgehog') and r['Platform']=='PS3'])
print('dup name+platform', sum(v-1 for v in collections.Counter((r['Name'],r['Platform']) for r in rows).values() if v>1))
print('multi-platform titles', sum(1 for v in collections.Counter(r['Name'] for r in rows).values() if v>1))
print('Platform counts', collections.Counter(r['Platform'] for r in rows).most_common())
print('Genre counts', collections.Counter(r['Genre'] for r in rows).most_common())
EOF
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_tljxhqo1" && python -I "$TEMP/vg_review_scripts/verify.py" vgsales.csv
```

### Ran

```bash
cat > "$TEMP/vg_review_scripts/check2.py" <<'EOF'
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8', newline='')))
for r in rows: r['h'] = int(r['hit'])
def rate(f, label):
    g = [r for r in rows if f(r)]
    n = len(g); h = sum(r['h'] for r in g)
    print(f"{label:55s} n={n:5d} hits={h:4d} rate={h/n if n else 0:.4f}")
print('Platform rates (n>=100):')
for p in sorted(set(r['Platform'] for r in rows)):
    n = sum(1 for r in rows if r['Platform']==p)
    if n >= 100: rate(lambda r: r['Platform']==p, p)
print('Sports: on PS2/X360/PS3/Wii vs sports elsewhere')
rate(lambda r: r['Genre']=='Sports' and r['Platform'] in ('PS2','X360','PS3','Wii'), 'sports on PS2/X360/PS3/Wii')
rate(lambda r: r['Genre']=='Sports' and r['Platform'] not in ('PS2','X360','PS3','Wii'), 'sports elsewhere')
rate(lambda r: r['Genre']!='Sports', 'non-sports')
print('EA like-for-like')
rate(lambda r: r['Publisher']=='Electronic Arts' and r['Platform'] in ('PS2','PS3','X360'), 'EA on PS2/PS3/X360')
rate(lambda r: r['Publisher']!='Electronic Arts' and r['Platform'] in ('PS2','PS3','X360'), 'non-EA on PS2/PS3/X360')
rate(lambda r: r['Publisher']!='Electronic Arts', 'non-EA all')
rate(lambda r: r['Publisher']=='Electronic Arts', 'EA all')
rate(lambda r: r['Publisher']=='Electronic Arts' and r['Platform'] not in ('PS2','PS3','X360'), 'EA on other platforms')
print('Low-hit publishers')
LOW=('Tecmo Koei','D3Publisher','Nippon Ichi Software','Idea Factory','5pb')
rate(lambda r: r['Publisher'] in LOW, 'low-hit pubs')
rate(lambda r: r['Publisher'] in LOW and r['Platform'] not in ('DS','3DS','PSP','PSV'), 'low-hit pubs, non-handheld')
rate(lambda r: r['Publisher'] not in LOW and r['Platform'] not in ('DS','3DS','PSP','PSV'), 'others, non-handheld')
for p in LOW: rate(lambda r: r['Publisher']==p, p)
print('Handheld overlap')
rate(lambda r: r['Platform'] in ('PSP','PSV'), 'PSP/PSV')
rate(lambda r: r['Platform'] in ('DS','3DS'), 'DS/3DS')
rate(lambda r: r['Platform'] in ('DS','3DS','PSP','PSV') and r['Genre'] in ('Adventure','Strategy'), 'handheld adv/strat')
rate(lambda r: r['Platform'] in ('DS','3DS','PSP','PSV') and r['Genre'] not in ('Adventure','Strategy'), 'handheld other genres')
rate(lambda r: r['Platform'] not in ('DS','3DS','PSP','PSV') and r['Genre'] in ('Adventure','Strategy'), 'nonhandheld adv/strat')
print('Shooter X360 vs shooter elsewhere')
rate(lambda r: r['Genre']=='Shooter' and r['Platform']=='X360', 'shooter X360')
rate(lambda r: r['Genre']=='Shooter' and r['Platform']!='X360', 'shooter other platforms')
rate(lambda r: r['Genre']!='Shooter' and r['Platform']=='X360', 'non-shooter X360')
print('Shooter vs others on same platforms (PS3, X360, PC)')
for p in ('PS3','X360','PC','PS2'):
    rate(lambda r: r['Genre']=='Shooter' and r['Platform']==p, f'shooter {p}')
    rate(lambda r: r['Genre']!='Shooter' and r['Platform']==p, f'non-shooter {p}')
print('Adventure/Strategy within non-handheld')
print('1983-1991 rows, year counts ok')
rate(lambda r: r['Year']!='' and 1983<=int(r['Year'])<=1991, '1983-1991')
rate(lambda r: r['Year']!='' and not (1983<=int(r['Year'])<=1991), 'other years (non-blank)')
rate(lambda r: r['Year']=='', 'blank year')
print('Nintendo by platform')
for p in ('DS','Wii','GC','3DS','GBA','N64','SNES','WiiU'):
    rate(lambda r: r['Publisher']=='Nintendo' and r['Platform']==p, f'NIN {p}')
    rate(lambda r: r['Publisher']!='Nintendo' and r['Platform']==p, f'nonNIN {p}')
EOF
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_tljxhqo1" && python -I "$TEMP/vg_review_scripts/check2.py" vgsales.csv
```
