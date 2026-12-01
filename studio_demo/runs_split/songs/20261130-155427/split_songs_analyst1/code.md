### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_4gsotqne" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_4gsotqne" && python -I -c "
import csv,collections
rows=list(csv.DictReader(open('songs.csv',encoding='utf-8')))
print(len(rows))
for c in rows[0].keys():
    vals=[r[c] for r in rows]
    empty=sum(1 for v in vals if v.strip()=='' )
    print(c,'empty',empty,'unique',len(set(vals)))
print(collections.Counter(r['genre'] for r in rows).most_common())
print(collections.Counter(r['hit'] for r in rows))
print(collections.Counter(r['mode'] for r in rows))
print(collections.Counter(r['key'] for r in rows).most_common())
print('dup ids',len(rows)-len(set(r['track_id'] for r in rows)))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_4gsotqne" && python -I -c "
import csv,statistics as s
rows=list(csv.DictReader(open('songs.csv',encoding='utf-8')))
for c in ['danceability','energy','tempo_bpm','duration_sec']:
    v=[float(r[c]) for r in rows]
    v.sort()
    print(c,'min',v[0],'p1',v[15],'med',s.median(v),'p99',v[-16],'max',v[-1],'n<=0',sum(x<=0 for x in v))
    print('  lowest',v[:5],'highest',v[-5:])
print('tempo zero-ish',sum(1 for r in rows if float(r['tempo_bpm'])<50 or float(r['tempo_bpm'])>220))
print('dur <60 or >600',sum(1 for r in rows if float(r['duration_sec'])<60 or float(r['duration_sec'])>600))
print('dance out of 0-1',sum(1 for r in rows if not 0<=float(r['danceability'])<=1), 'energy',sum(1 for r in rows if not 0<=float(r['energy'])<=1))
print('whitespace/case genre issues', set(r['genre'] for r in rows))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_4gsotqne" && python -I -c "
import csv
rows=list(csv.DictReader(open('songs.csv',encoding='utf-8')))
for r in rows:
    r['hit']=int(r['hit']); 
    for c in ['danceability','energy','tempo_bpm','duration_sec']: r[c]=float(r[c])
base=sum(r['hit'] for r in rows)/len(rows); print('base',round(base,3))
def rate(g): 
    n=len(g); return n, round(sum(r['hit'] for r in g)/n,3) if n else None
def qbins(col, rs, k=4):
    v=sorted(r[col] for r in rs); cuts=[v[int(len(v)*i/k)] for i in range(1,k)]
    out=[]
    for i in range(k):
        lo=cuts[i-1] if i>0 else -1e9; hi=cuts[i] if i<k-1 else 1e9
        g=[r for r in rs if (r[col]>=lo if i>0 else True) and (r[col]<hi if i<k-1 else True)]
        out.append((round(lo,3) if i>0 else None, round(hi,3) if i<k-1 else None, rate(g)))
    return out
valid=[r for r in rows if r['danceability']>=0]
for col,rs in [('duration_sec',rows),('tempo_bpm',rows),('danceability',valid),('energy',rows)]:
    print(col); [print('  ',x) for x in qbins(col,rs,5)]
for m in ['major','minor']: print(m, rate([r for r in rows if r['mode']==m]))
for g in sorted(set(r['genre'] for r in rows)): print(g, rate([r for r in rows if r['genre']==g]))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_4gsotqne" && python -I -c "
import csv
rows=list(csv.DictReader(open('songs.csv',encoding='utf-8')))
for r in rows:
    r['hit']=int(r['hit'])
    for c in ['danceability','energy','tempo_bpm','duration_sec']: r[c]=float(r[c])
def st(g,label):
    n=len(g); h=sum(r['hit'] for r in g); print(f'{label}: n={n} rate={h/n:.3f} hits={h}') if n else print(label,'empty')
def rest(g,ids): return [r for r in rows if id(r) not in ids]
S=lambda f,rs: [r for r in rs if f(r)]
ids=lambda g: set(id(r) for r in g)
# duration
g=S(lambda r:r['duration_sec']<=176,rows); st(g,'dur<=176'); st(rest(g,ids(g)),'  elsewhere')
g=S(lambda r:r['duration_sec']>233,rows); st(g,'dur>233'); st(rest(g,ids(g)),'  elsewhere')
# danceability
V=[r for r in rows if r['danceability']>=0]
g=S(lambda r:r['danceability']>=0.77,V); st(g,'dance>=0.77 valid'); st(rest(g,ids(g)) if False else [r for r in V if id(r) not in ids(g)],'  elsewhere')
# dance x dur
g=S(lambda r:r['danceability']>=0.77 and r['duration_sec']<=200,V); st(g,'dance>=.77 & dur<=200'); 
# within genre stratified duration
for gen in ['pop','hip-hop','rock','country','electronic','latin','indie','jazz']:
    a=S(lambda r:r['genre']==gen and r['duration_sec']<=200,rows); b=S(lambda r:r['genre']==gen and r['duration_sec']>200,rows)
    print(gen,'short<=200',len(a),round(sum(r['hit'] for r in a)/max(len(a),1),3),'long',len(b),round(sum(r['hit'] for r in b)/max(len(b),1),3))
print('genre dance hi/lo')
for gen in ['pop','hip-hop','rock','country','electronic','latin','indie','jazz']:
    a=S(lambda r:r['genre']==gen and r['danceability']>=0.77,V); b=S(lambda r:r['genre']==gen and 0<=r['danceability']<0.77,V)
    print(gen,len(a),round(sum(r['hit'] for r in a)/max(len(a),1),3),len(b),round(sum(r['hit'] for r in b)/max(len(b),1),3))
# keys
import collections
k=collections.defaultdict(list)
for r in rows: k[r['key']].append(r['hit'])
print(sorted([(kk,len(v),round(sum(v)/len(v),3)) for kk,v in k.items()],key=lambda x:-x[2]))
print('genre jazz/indie dur', sum(r['duration_sec'] for r in rows if r['genre']=='jazz')/81)
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst1_4gsotqne" && cat > analysis_insights.py <<'EOF'
import csv, json, math

rows = list(csv.DictReader(open('songs.csv', encoding='utf-8')))
for r in rows:
    r['hit'] = int(r['hit'])
    for c in ['danceability', 'energy', 'tempo_bpm', 'duration_sec']:
        r[c] = float(r[c])

OPS = {
    '==': lambda a, b: a == b, '!=': lambda a, b: a != b,
    '<': lambda a, b: a < b, '<=': lambda a, b: a <= b,
    '>': lambda a, b: a > b, '>=': lambda a, b: a >= b,
    'in': lambda a, b: a in b,
}

def in_group(r, conds):
    # danceability -1.0 is a sentinel for missing; it never satisfies a range condition on the valid scale
    return all(OPS[op](r[col], val) for col, op, val in conds)

def stats(conds):
    g = [r for r in rows if in_group(r, conds)]
    e = [r for r in rows if not in_group(r, conds)]  # literal complement over all 1,500 songs
    n = len(g)
    return {
        'n_in_group': n,
        'hit_rate_in_group': round(sum(r['hit'] for r in g) / n, 3),
        'hit_rate_elsewhere': round(sum(r['hit'] for r in e) / len(e), 3),
    }

groups = {
    'short': [['duration_sec', '<=', 176]],
    'long': [['duration_sec', '>', 233]],
    'danceable': [['danceability', '>=', 0.77]],
    'pop_hiphop_short': [['genre', 'in', ['pop', 'hip-hop']], ['duration_sec', '<=', 200]],
    'jazz_indie': [['genre', 'in', ['jazz', 'indie']]],
}
for name, conds in groups.items():
    print(name, stats(conds))
EOF
python -I analysis_insights.py
```
