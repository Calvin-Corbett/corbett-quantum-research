from pathlib import Path
import pandas as pd
import numpy as np
p=Path('results')
df=pd.read_csv(p/'published.csv')
rows=[]
for label in ['ions','uncorrected','corrected']:
    a=df[df.series==label].pivot(index='x',columns='observable',values='value')
    a.index=a.index.astype(int)
    a=a.sort_index()
    for left,right in list(zip(a.index,a.index[1:]))+[(a.index.min(),a.index.max())]:
        delta=a.loc[left]-a.loc[right]
        pc=delta.population/2
        cc=delta.coherence/2
        rows.append([label,left,right,pc,cc,delta.fidelity,cc/(pc+cc) if pc+cc else np.nan])
        if left==a.index.min() and right==a.index.max():print(label,rows[-1])
pd.DataFrame(rows,columns=['series','from_N','to_N','population_term','coherence_term','reported_drop','coherence_share_of_reconstruction']).to_csv(p/'contributions.csv',index=False,float_format='%.8g')
for key in ['T2','p0']:
    a=df[df.observable==key].pivot(index=['series','x'],columns='kind',values='value').dropna()
    print(key,len(a),np.mean(abs(a.published_model/a.fit-1)),(a.published_model>a.fit).sum())
