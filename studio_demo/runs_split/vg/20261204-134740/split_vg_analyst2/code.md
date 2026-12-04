### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_pnlinprm" && ls -la && cat codebook.md && head -5 vgsales.csv && wc -l vgsales.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_pnlinprm" && python -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df.shape); print(df.isna().sum()); print(df.hit.value_counts())
print(df.Year.value_counts().sort_index().to_string()[:1500])
print('dups full',df.duplicated().sum(),'dups name+platform',df.duplicated(['Name','Platform']).sum())
print(df.Platform.value_counts().to_string())
print(df.Publisher.nunique())
print(df.Publisher.value_counts().head(15).to_string())
print(sorted(df.Publisher.dropna().unique())[:40])
print(df.hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_pnlinprm" && python -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
print(df[df.duplicated(['Name','Platform'],keep=False)].to_string())
print(df[df.Year==2017].to_string())
print(df.groupby('Platform').hit.agg(['mean','size']).sort_values('mean').to_string())
d=df.dropna(subset=['Year']).copy(); d['Year']=d.Year.astype(int)
d['era']=pd.cut(d.Year,[1979,1989,1999,2005,2011,2017],labels=['80s','90s','00-05','06-11','12-17'])
print(d.groupby('era',observed=True).hit.agg(['mean','size']).to_string())
p=df.dropna(subset=['Publisher']).groupby('Publisher').hit.agg(['mean','size'])
print(p[p['size']>=60].sort_values('mean',ascending=False).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_vg_analyst2_pnlinprm" && python -c "
import pandas as pd
df=pd.read_csv('vgsales.csv')
def rep(name,mask):
    a=df[mask]; b=df[~mask]
    print(f'{name}: n={len(a)} rate={a.hit.mean():.3f} elsewhere={b.hit.mean():.3f} n_else={len(b)}')
rep('pub Nintendo', df.Publisher=='Nintendo')
rep('Nintendo on DS/Wii/3DS/WiiU/GB..', (df.Publisher=='Nintendo')&df.Platform.isin(['DS','Wii','3DS','WiiU']))
rep('plat PSP/PSV', df.Platform.isin(['PSP','PSV']))
rep('plat PS4/X360', df.Platform.isin(['PS4','X360']))
rep('pub low', df.Publisher.isin(['Tecmo Koei','Namco Bandai Games','Konami Digital Entertainment']))
rep('year missing', df.Year.isna())
rep('pub missing or Unknown', df.Publisher.isna()|(df.Publisher=='Unknown'))
rep('Year<2000', df.Year<2000)
rep('Year 2006-2011 PS3/X360/Wii', df.Year.between(2006,2011)&df.Platform.isin(['PS3','X360','Wii']))
rep('EA', df.Publisher=='Electronic Arts')
rep('Take-Two', df.Publisher=='Take-Two Interactive')
rep('Microsoft Game Studios', df.Publisher=='Microsoft Game Studios')
rep('plat Nintendo handheld GB/DS/GBA/3DS', df.Platform.isin(['GB','DS','GBA','3DS']))
print(df[df.Publisher.isin(['Namco Bandai Games','Konami Digital Entertainment','Tecmo Koei'])].groupby('Publisher').hit.agg(['mean','size']))
print(df[df.Publisher=='Nintendo'].groupby('Platform').hit.agg(['mean','size']).sort_values('size').to_string())
print(df[df.Platform.isin(['PSP','PSV'])].groupby('Platform').Year.agg(['min','max','size']))
"
```
