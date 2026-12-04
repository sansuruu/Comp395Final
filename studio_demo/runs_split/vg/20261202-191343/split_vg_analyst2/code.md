### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_2udv07q0" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_2udv07q0" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.hit.value_counts())
print('dup rows',df.duplicated().sum(), 'dup name+platform', df.duplicated(['Name','Platform']).sum())
print(df.Year.describe())
print(df.Year[df.Year.notna()].apply(lambda y: y!=int(y)).sum())
print(df.Platform.value_counts().head(40))
print(df.Publisher.nunique())
print(df.Publisher.value_counts().head(25))
print(df.groupby(df.Year.isna()).hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_2udv07q0" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df[df.duplicated(['Name','Platform'],keep=False)])
print(df[df.Publisher.isna()].head(5))
print(df[df.Publisher=='Unknown'].hit.agg(['mean','size']))
g=df.groupby('Platform').hit.agg(['mean','size']).sort_values('size',ascending=False)
print(g.head(20).round(3))
y=df.groupby(pd.cut(df.Year,[1979,1989,1999,2004,2008,2012,2017])).hit.agg(['mean','size']); print(y.round(3))
p=df.groupby('Publisher').hit.agg(['mean','size']); p=p[p['size']>=40].sort_values('mean',ascending=False); print(p.round(3))
print('overall',df.hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_2udv07q0" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
df=df[~((df.Name=='Sonic the Hedgehog')&(df.Platform=='PS3')&df.Year.isna())]
n=df[df.Publisher=='Nintendo']
print(n.groupby('Platform').hit.agg(['mean','size']).round(3))
nn=df[df.Publisher!='Nintendo']; print('nintendo elsewhere',nn.hit.mean().round(3))
nd=df[(df.Publisher=='Nintendo')&(df.Platform.isin(['DS','Wii','3DS','GB','GBA','NES','SNES','N64','GC','WiiU']))]
print('nintendo platforms only',nd.hit.agg(['mean','size']).round(3))
print('nintendo on non-nintendo platforms', df[(df.Publisher=='Nintendo')&~df.Platform.isin(['DS','Wii','3DS','GB','GBA','NES','SNES','N64','GC','WiiU'])].hit.agg(['mean','size']))
# platform-by-era
df['era']=pd.cut(df.Year,[1979,1999,2005,2009,2013,2017],labels=['<=1999','2000-05','2006-09','2010-13','2014-17'])
print(df.pivot_table(index='Platform',columns='era',values='hit',aggfunc='mean',observed=True).round(2).loc[['PS2','PS3','X360','PS4','XOne','PS','DS','Wii','3DS','PSP','PSV','PC']])
print(df.pivot_table(index='Platform',columns='era',values='hit',aggfunc='size',observed=True).loc[['PS2','PS3','X360','PS4','XOne','PS','DS','Wii','3DS','PSP','PSV','PC']])
print('year missing hit', df[df.Year.isna()].hit.agg(['mean','size']))
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_2udv07q0" && python -I -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
df=df[~((df.Name=='Sonic the Hedgehog')&(df.Platform=='PS3')&df.Year.isna())]
def show(label,m):
    print(f'{label:45s} in={df[m].hit.mean():.3f} n={m.sum()}  elsewhere={df[~m].hit.mean():.3f}')
show('Nintendo',df.Publisher=='Nintendo')
show('Nintendo on DS',(df.Publisher=='Nintendo')&(df.Platform=='DS'))
show('DS non-Nintendo',(df.Publisher!='Nintendo')&(df.Platform=='DS'))
show('PS4 or XOne, Year>=2014',df.Platform.isin(['PS4','XOne'])&(df.Year>=2014))
show('Year>=2014 other platforms',(df.Year>=2014)&~df.Platform.isin(['PS4','XOne']))
show('PS4 or XOne any year',df.Platform.isin(['PS4','XOne']))
show('Handheld PSP/PSV/DS',df.Platform.isin(['PSP','PSV','DS']))
show('Handheld PSP/PSV/DS, Year>=2010',df.Platform.isin(['PSP','PSV','DS'])&(df.Year>=2010))
show('Namco/Konami/Tecmo',df.Publisher.isin(['Namco Bandai Games','Konami Digital Entertainment','Tecmo Koei']))
show('Year 1980-1989',(df.Year<=1989))
show('Year 2014-2017 & PS4',(df.Year>=2014)&(df.Platform=='PS4'))
show('EA',df.Publisher=='Electronic Arts')
show('Year 2006-2009 PS3 or X360',df.Platform.isin(['PS3','X360'])&df.Year.between(2006,2009))
show('Publisher missing/Unknown',df.Publisher.isna()|(df.Publisher=='Unknown'))
show('Year missing',df.Year.isna())
print(len(df))
"
```

### Wrote `insights.json`

```
{"insights": [
  {"statement": "Nintendo-published games hit at 43.8%, nearly four times the 11.2% rate for all other publishers.",
   "group": [["Publisher", "==", "Nintendo"]],
   "hit_rate_in_group": 0.438, "hit_rate_elsewhere": 0.112, "n_in_group": 267},
  {"statement": "Electronic Arts games hit at 27.3%, more than double the 11.2% rate for all other publishers.",
   "group": [["Publisher", "==", "Electronic Arts"]],
   "hit_rate_in_group": 0.273, "hit_rate_elsewhere": 0.112, "n_in_group": 565},
  {"statement": "Games released in 2014 or later on PS4 or Xbox One hit at 20.3%, almost three times the 6.9% rate for 2014+ releases on other platforms.",
   "group": [["Platform", "in", ["PS4", "XOne"]], ["Year", ">=", 2014]],
   "hit_rate_in_group": 0.203, "hit_rate_elsewhere": 0.122, "n_in_group": 241},
  {"statement": "Games released in 2010 or later on the handheld DS, PSP or PS Vita hit at only 3.3%, against 13.5% for everything else.",
   "group": [["Platform", "in", ["DS", "PSP", "PSV"]], ["Year", ">=", 2010]],
   "hit_rate_in_group": 0.033, "hit_rate_elsewhere": 0.135, "n_in_group": 603},
  {"statement": "Games from Namco Bandai, Konami and Tecmo Koei hit at only 4.4%, against 13.7% for all other publishers.",
   "group": [["Publisher", "in", ["Namco Bandai Games", "Konami Digital Entertainment", "Tecmo Koei"]]],
   "hit_rate_in_group": 0.044, "hit_rate_elsewhere": 0.137, "n_in_group": 820},
  {"statement": "Within the DS, Nintendo-published games hit at 32.1% versus 4.6% for other publishers' DS games, so the Nintendo advantage is not just platform mix.",
   "group": [["Publisher", "==", "Nintendo"], ["Platform", "==", "DS"]],
   "hit_rate_in_group": 0.321, "hit_rate_elsewhere": 0.124, "n_in_group": 56}
 ],
 "data_issues": [
  {"column": "Name", "issue": "Sonic the Hedgehog on PS3 appears twice; I dropped the copy with missing Year and Publisher (hit=0) and kept the complete row (hit=1), leaving 6,684 rows."},
  {"column": "Year", "issue": "108 rows (after dedup) have no Year, and their hit rate is 7.4% versus 12.6% for dated rows, so missingness is not random; I kept them as missing and left them out of Year-based groups."},
  {"column": "Publisher", "issue": "22 rows are blank and 91 are coded 'Unknown' with a 1.1% hit rate; I treated both as missing and kept them out of publisher groups."},
  {"column": "hit", "issue": "The hit flag is derived from Global_Sales, which is not in this file, so I could not verify it against sales figures."},
  {"column": null, "issue": "Every game sold at least 100,000 copies, so the hit rates measure the share of 100k+ sellers that reached 1M, not the share of all releases; the rates are not comparable to the full market."},
  {"column": "Name", "issue": "The file has one row per game per platform, so rows are not independent (a multi-platform game counts several times), and n_in_group counts game-platform rows."}
]}

```
