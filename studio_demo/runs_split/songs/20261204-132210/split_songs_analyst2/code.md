### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_c4on3_38" && ls -la && cat codebook.md && head -5 songs.csv && wc -l songs.csv
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_c4on3_38" && python -I -c "
import pandas as pd
df=pd.read_csv('songs.csv')
print(df.shape); print(df.dtypes); print(df.isna().sum())
print(df.track_id.duplicated().sum(), 'dup ids'); print(df.drop_duplicates().shape)
for c in ['genre','major_label','featured_artist','explicit','release_month','release_day','hit']:
    print(df[c].value_counts(dropna=False).to_dict())
print(df.artist_followers.describe())
print((df.artist_followers<0).sum(), 'neg followers')
print(df.hit.mean())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_c4on3_38" && python -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('songs.csv')
for c in ['major_label','featured_artist','explicit','release_month','release_day','genre']:
    print(df.groupby(c).hit.agg(['mean','size']).round(3).to_string()); print()
df['fol_bin']=pd.qcut(df.artist_followers,5)
print(df.groupby('fol_bin',observed=True).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.groupby(['major_label','featured_artist']).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.groupby(['major_label','explicit']).hit.agg(['mean','size']).round(3).to_string()); print()
print(df.groupby(['genre','major_label']).hit.agg(['mean','size']).round(3).unstack().to_string()); print()
print(df.groupby(['genre','explicit']).hit.agg(['mean','size']).round(3).unstack().to_string()); print()
print(df.groupby(['genre','release_day']).hit.agg(['mean']).round(2).unstack().to_string()); print()
print(df.groupby(['release_month']).hit.agg(['mean','size']).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_c4on3_38" && python -I -c "
import pandas as pd, numpy as np
from scipy import stats
df=pd.read_csv('songs.csv')
def rate(m): return round(df.loc[m,'hit'].mean(),3), int(m.sum())
top=df.artist_followers>112777.8
print('top fol', rate(top), 'else', rate(~top))
print('top fol by major', rate(top&(df.major_label==1)), rate(top&(df.major_label==0)))
print('fol top quint by major', df.assign(t=top).groupby(['major_label','t']).hit.agg(['mean','size']).round(3).to_string())
ind=df.major_label==0
print('indie featured', rate(ind&(df.featured_artist==1)), rate(ind&(df.featured_artist==0)))
print('major featured', rate((df.major_label==1)&(df.featured_artist==1)), rate((df.major_label==1)&(df.featured_artist==0)))
hh=(df.genre=='hip-hop')
print('hiphop major expl', rate(hh&(df.major_label==1)&(df.explicit==1)), rate(hh&(df.major_label==1)&(df.explicit==0)))
mj=(df.major_label==1)
print('major, expl', rate(mj&(df.explicit==1)), rate(mj&(df.explicit==0)))
print('major, hiphop', rate(mj&hh), 'major else', rate(mj&~hh))
print('nonmajor expl', rate(ind&(df.explicit==1)), rate(ind&(df.explicit==0)))
print('Jan', rate(df.release_month=='Jan'), 'rest', rate(df.release_month!='Jan'))
print('Thu', rate(df.release_day=='Thu'), 'rest', rate(df.release_day!='Thu'))
print('chi month', stats.chi2_contingency(pd.crosstab(df.release_month,df.hit))[1])
print('chi day', stats.chi2_contingency(pd.crosstab(df.release_day,df.hit))[1])
print('chi major', stats.chi2_contingency(pd.crosstab(df.major_label,df.hit))[1])
print('chi featured within indie', stats.chi2_contingency(pd.crosstab(df[ind].featured_artist,df[ind].hit))[1])
print('chi explicit within major', stats.chi2_contingency(pd.crosstab(df[mj].explicit,df[mj].hit))[1])
print('chi explicit within indie', stats.chi2_contingency(pd.crosstab(df[ind].explicit,df[ind].hit))[1])
print('chi top fol within major', stats.chi2_contingency(pd.crosstab(df[mj].artist_followers>112777.8,df[mj].hit))[1])
print('chi top fol within indie', stats.chi2_contingency(pd.crosstab(df[ind].artist_followers>112777.8,df[ind].hit))[1])
print('fol within major quintile', df[mj].groupby(pd.qcut(df[mj].artist_followers,4)).hit.agg(['mean','size']).round(3).to_string())
print('fol within indie quintile', df[ind].groupby(pd.qcut(df[ind].artist_followers,4)).hit.agg(['mean','size']).round(3).to_string())
print('major by genre hip-hop rate', rate(mj&hh))
print('point-biserial followers vs hit', stats.spearmanr(df.artist_followers, df.hit)[0])
print('genre-adjusted check, major-fed share', df.groupby('genre').major_label.mean().round(2).to_dict())
"
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_c4on3_38" && cat > hit_analysis.py <<'EOF'
import json
import pandas as pd

df = pd.read_csv("songs.csv")

groups = {
    "major_label_hiphop_explicit": [["major_label", "==", 1], ["genre", "==", "hip-hop"], ["explicit", "==", 1]],
    "major_label": [["major_label", "==", 1]],
    "top_followers": [["artist_followers", ">", 112777.8]],
    "indie_featured": [["major_label", "==", 0], ["featured_artist", "==", 1]],
    "major_hiphop": [["major_label", "==", 1], ["genre", "==", "hip-hop"]],
    "indie_jazz_indie": [["major_label", "==", 0], ["genre", "in", ["indie", "jazz"]]],
}

OPS = {
    "==": lambda s, v: s == v, "!=": lambda s, v: s != v,
    "<": lambda s, v: s < v, "<=": lambda s, v: s <= v,
    "robust": None,
    ">": lambda s, v: s > v, ">=": lambda s, v: s >= v,
    "in": lambda s, v: s.isin(v),
}

def mask(conds):
    m = pd.Series(True, index=df.index)
    for col, op, val in conds:
        m &= OPS[op](df[col], val)
    return m

for name, conds in groups.items():
    m = mask(conds)
    print(name, round(df.loc[m, "hit"].mean(), 3), int(m.sum()),
          "elsewhere", round(df.loc[~m, "hit"].mean(), 3), int((~m).sum()))
EOF
python -I hit_analysis.py
```

### Ran

```bash
cd "C:/Users/andre/AppData/Local/Temp/split_songs_analyst2_c4on3_38" && python -I hit_analysis.py
```
