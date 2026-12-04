### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_9i20_u7t" && ls -la && cat codebook.md && echo ---- && cat analyst1_report.md && echo ---- && cat analyst2_report.md
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_9i20_u7t" && cat analyst1_code.md && echo ---- && cat analyst2_code.md && echo ---- && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_9i20_u7t" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv',keep_default_na=False,dtype={'Year':str})
df['hit']=df['hit'].astype(int)
print('shape',df.shape,'base',round(df.hit.mean(),4))
print('dup full',df.duplicated().sum(),'dup name+plat',df.duplicated(['Name','Platform']).sum())
print('Genre values',sorted(df.Genre.unique()))
print('Platforms',df.Platform.value_counts().to_dict())
print('Publisher blank',(df.Publisher=='').sum(),'Unknown',(df.Publisher=='Unknown').sum(),'Year blank',(df.Year=='').sum())
def st(l,m):
    g=df[m];e=df[~m]
    print(f'{l:45s} n={len(g)} hits={g.hit.sum()} in={g.hit.mean():.3f} else={e.hit.mean():.3f}')
st('1 Shooter & X360/PS3/PS2',(df.Genre=='Shooter')&df.Platform.isin(['X360','PS3','PS2']))
st('1b Shooter',df.Genre=='Shooter')
st('2 Adventure/Strategy',df.Genre.isin(['Adventure','Strategy']))
st('2b Adventure',df.Genre=='Adventure')
st('2c Strategy',df.Genre=='Strategy')
st('3 handheld PSP,PSV,DS,3DS',df.Platform.isin(['PSP','PSV','DS','3DS']))
st('4 X360,PS3,PS4,XOne',df.Platform.isin(['X360','PS3','PS4','XOne']))
st('4b X360,PS3,PS4',df.Platform.isin(['X360','PS3','PS4']))
st('5 Genre==Platform',df.Genre=='Platform')
st('6 Nintendo',df.Publisher=='Nintendo')
st('7 EA',df.Publisher=='Electronic Arts')
st('8 Namco',df.Publisher=='Namco Bandai Games')
st('9 PS3/X360/PS4',df.Platform.isin(['PS3','X360','PS4']))
st('10 DS/PSP/PSV',df.Platform.isin(['DS','PSP','PSV']))
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_9i20_u7t" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv',keep_default_na=False,dtype={'Year':str})
df['hit']=df['hit'].astype(int)
def adj(name,g,adjcol):
    # compare group to non-group rows with same adjcol values (reweighted to group's mix)
    ng=df[~g]
    r_ng=ng.groupby(adjcol).hit.mean()
    gg=df[g]
    mix=gg[adjcol].value_counts()
    exp=sum(mix[k]*r_ng.get(k,float('nan')) for k in mix.index if k in r_ng.index)/mix[mix.index.isin(r_ng.index)].sum()
    print(f'{name:40s} n={len(gg):4d} rate={gg.hit.mean():.3f} raw_else={ng.hit.mean():.3f} adj_else({adjcol})={exp:.3f}')
adj('1 Shooter&X360/PS3/PS2', (df.Genre=='Shooter')&df.Platform.isin(['X360','PS3','PS2']),'Platform')
adj('1 Shooter&X360/PS3/PS2 [genre-adj]', (df.Genre=='Shooter')&df.Platform.isin(['X360','PS3','PS2']),'Genre')
adj('1b Shooter (all platforms)', df.Genre=='Shooter','Platform')
adj('2 Adv/Strat', df.Genre.isin(['Adventure','Strategy']),'Platform')
adj('3 handheld', df.Platform.isin(['PSP','PSV','DS','3DS']),'Genre')
adj('4 X360/PS3/PS4/XOne', df.Platform.isin(['X360','PS3','PS4','XOne']),'Genre')
adj('5 Genre==Platform', df.Genre=='Platform','Platform')
adj('5b Genre==Platform on non-handheld', (df.Genre=='Platform')&~df.Platform.isin(['PSP','PSV','DS','3DS','GBA']),'Platform')
adj('6 Nintendo', df.Publisher=='Nintendo','Platform')
adj('6b Nintendo', df.Publisher=='Nintendo','Genre')
adj('7 EA', df.Publisher=='Electronic Arts','Platform')
adj('8 Namco', df.Publisher=='Namco Bandai Games','Platform')
adj('8b Namco', df.Publisher=='Namco Bandai Games','Genre')
adj('9 PS3/X360/PS4', df.Platform.isin(['PS3','X360','PS4']),'Genre')
adj('10 DS/PSP/PSV', df.Platform.isin(['DS','PSP','PSV']),'Genre')
print()
print('Nintendo by platform:')
n=df[df.Publisher=='Nintendo'].groupby('Platform').hit.agg(['mean','size'])
o=df[df.Publisher!='Nintendo'].groupby('Platform').hit.agg(['mean','size'])
print(pd.concat([n,o],axis=1,keys=['nin','other']).dropna().query('nin.size>=5').round(3).to_string())
print()
print('EA by platform:')
n=df[df.Publisher=='Electronic Arts'].groupby('Platform').hit.agg(['mean','size'])
o=df[df.Publisher!='Electronic Arts'].groupby('Platform').hit.agg(['mean','size'])
print(pd.concat([n,o],axis=1,keys=['ea','other']).dropna().query('ea.size>=10').round(3).to_string())
print()
print('Namco by platform:')
n=df[df.Publisher=='Namco Bandai Games'].groupby('Platform').hit.agg(['mean','size'])
o=df[df.Publisher!='Namco Bandai Games'].groupby('Platform').hit.agg(['mean','size'])
print(pd.concat([n,o],axis=1,keys=['nam','other']).dropna().query('nam.size>=10').round(3).to_string())
print()
print('Publisher blank/unknown rate:', df[df.Publisher.isin(['','Unknown'])].hit.agg(['mean','size']).round(3).to_dict())
print('Dup rows:'); print(df[df.duplicated(['Name','Platform'],keep=False)].to_string())
print(df.Year[df.Year.str.strip()!=''].astype(int).describe().round(0).to_dict())
print('2017 rows:', (df.Year=='2017').sum(), '2015+:', ((df.Year!='')&(df.Year.astype(str).str.isnumeric()) & (df.Year.apply(lambda y: int(y) if y.isdigit() else 0)>=2015)).sum())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_9i20_u7t" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv',keep_default_na=False,dtype={'Year':str})
df['hit']=df['hit'].astype(int)
for pub in ['Nintendo','Electronic Arts','Namco Bandai Games']:
    m=df.Publisher==pub
    n=df[m].groupby('Platform').hit.agg(['mean','size'])
    o=df[~m].groupby('Platform').hit.agg(['mean','size'])
    t=n.join(o,lsuffix='_pub',rsuffix='_oth',how='inner')
    t=t[(t.size_pub>=5)]
    print(pub); print(t.round(3).to_string()); print()
print('Publisher blank/unknown:', df[df.Publisher.isin(['','Unknown'])].hit.agg(['mean','size']).round(3).to_dict())
print('Year blank:', (df.Year=='').sum(), 'Year 2017:', (df.Year=='2017').sum())
d=df[df.duplicated(['Name','Platform'],keep=False)]
print(d.to_string())
print('exact dup rows:', df.duplicated().sum())
# 2015+ rate
y=pd.to_numeric(df.Year,errors='coerce')
print('2015-2019 rate', df[(y>=2015)&(y<=2019)].hit.agg(['mean','size']).round(3).to_dict())
"

```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_reviewer_9i20_u7t" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv',keep_default_na=False,dtype={'Year':str})
df['hit']=df['hit'].astype(int)
h=df.Platform.isin(['PSP','PSV','DS','3DS'])
nin=df.Publisher=='Nintendo'
print('handheld non-Nintendo', df[h&~nin].hit.agg(['mean','size']).round(3).to_dict())
print('handheld non-Nintendo vs other non-Nintendo', df[~h&~nin].hit.agg(['mean','size']).round(3).to_dict())
print('Nintendo non-handheld', df[nin&~h].hit.agg(['mean','size']).round(3).to_dict())
print('Nintendo elsewhere (non-Nintendo)', df[~nin].hit.mean().round(3))
g=df.Genre.eq('Shooter')&df.Platform.isin(['X360','PS3','PS2'])
print('X360/PS3/PS2 non-shooter', df[df.Platform.isin(['X360','PS3','PS2'])&~df.Genre.eq('Shooter')].hit.agg(['mean','size']).round(3).to_dict())
"

```
