"""Material comparisons. Run inside this directory. All generated curves are models."""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.constants import elementary_charge as e
from scipy.optimize import brentq
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'svg.hashsalt':'solids1','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
out=Path('results'); out.mkdir(exist_ok=True)
def save(name,cols,rows):
    pd.DataFrame(rows,columns=cols.split()).to_csv(out/(name+'.csv'),index=False,float_format='%.10g')
fig,aa=plt.subplots(3,2,figsize=(12,12))
ax=aa.flat
# Kuzmin, parameters as reproduced in 0705.0195. Separate benchmark in 1702.05011.
mats=[('Fe',1044,4,.35),('Co',1385,2.5,.11),('Ni',631,2.5,.15)]
save('magnet_inputs','material Tc_K p s',mats)
def mag(T,tc,p,s):
    r=T/tc
    return np.cbrt(np.maximum(0,1-s*r**1.5-(1-s)*r**p))
rows=[]; events=[]
def event(name,x,u,y,level,x0,y0,lo,hi):
    events.append([name,x,u,y,level,x0,y0(lo),y0(x0),y0(hi),lo,hi])
for mat,tc,p,s in mats:
    T=np.arange(0,1501,1)
    y=mag(T,tc,p,s)
    assert np.all(np.diff(y)<=0) and y[0]==1 and y[tc]==0
    rows.extend(zip([mat]*len(T),T,y))
    ax[0].plot(T,y,label=mat)
    for lev in [.9,.5,.1,0]:
        f=lambda t:mag(t,tc,p,s)
        x=tc if not lev else brentq(lambda t:f(t)-lev,0,tc)
        event(mat,'temperature','K','relative_magnetization',lev,x,f,x-1,x+1)
    print(mat,'Tc K',tc,'M(300K)',f(300),'M(Tc-1)',f(tc-1))
save('magnetization','material T_K relative_M',rows)
# Table I of 1702.05011
bench=[['Fe',1132,926,1275,1068,1238,939,1412,1083,1043,1043],
['Co',1441,807,1611,979,1475,791,1637,902,1388,1388],
['Ni',509,432,580,478,486,431,578,459,633,633],
['Py',645,482,747,572,706,484,761,560,850,850],
['Fe30Co70',1564,927,1686,1105,1605,902,1733,1080,None,None],
['Fe50Co50',1650,1005,1862,1215,1634,982,1885,1165,1253,1370],
['Fe70Co30',1689,1060,1879,1267,1656,1010,1847,1211,None,None]]
save('curie_comparison_K','sample DLM_LDA_N DLM_LDA_LSF DLM_GGA_N DLM_GGA_LSF FM_LDA_N FM_LDA_LSF FM_GGA_N FM_GGA_LSF exp_low exp_high',bench)
# Hyperfine beat. 14 ns sets frequency scale, no fitted outer-line period.
r=-.57100
period=14.
outer=period*(1-r)/(1-3*r)
print('predicted outer ns',outer,'reported ~8.1')
assert abs(outer-8.1)<.05
t=np.arange(0,56.001,.1)
I=lambda t:np.cos(np.pi*t/period)**2
save('iron_foil','time_ns relative_interference_factor',zip(t,I(t)))
ax[1].plot(t,I(t),color='#a84222')
for j in range(8):
    x=3.5+7*j
    event('Fe57','delay','ns','interference_factor',.5,x,I,x-.5,x+.5)
# Single Fe on MgO, review eq 45. high dephasing-probability scenario
curr=np.linspace(0,100,401)
rows=[]
for t0 in [44,50,56]:
    rate0=1/t0
    rate=lambda i:.64*i*1e-21/e
    tau=lambda i:1/(rate0+rate(i))
    rows.extend(zip([t0]*len(curr),curr,tau(curr),np.exp(-10/tau(curr))))
    x=rate0/rate(1.)
    event('Fe_MgO_'+str(t0),'current','pA','T2_ns',t0/2,x,tau,x*.9,x*1.1)
    if t0==50: print('Fe T2 half-current pA',x,'T2(10pA) ns',tau(10.))
    ax[2].plot(curr,tau(curr),label=str(t0)+' ns baseline')
save('surface_spin','baseline_ns current_pA T2_ns relative_at_10ns_assuming_exponential',rows)
# Pierre tables I, II, III. D in cm²/s, tau in ns, L in micrometers.
ids='Ag6a Ag6b Ag6c Ag6d Ag5a Ag5b Au6 Cu6a Cu6b Cu6c Cu6d Cu5a Cu5b'.split()
D=[115,70,185,165,105,135,135,145,60,65,50,70,160]
tau=[9,12,22,12,2.9,3.5,11,.45,.95,.2,.35,1.8,.9]
length=[135,270,400,285,135,270,175,285,285,285,285,270,270]
A={'Ag6a':(.55,.73,.045),'Ag6b':(.51,.59,.05),'Ag6c':(.31,.37,.047),'Ag6d':(.47,.56,.044),'Au6':(.40,.67,.069)}
L=lambda d,time:np.sqrt(.1*d*time)
save('wire_inputs','sample wire_um D_cm2_s tau_ns_near_40mK still_rising derived_L_um A_theory A_fit B_fit',[[s,n,d,v,s in A,L(d,v),*A.get(s,(None,None,None))] for s,n,d,v in zip(ids,length,D,tau)])
print('length ranges',[(m,min(l),max(l)) for m in ['Ag6','Ag5','Au','Cu'] for l in [[L(d,v) for s,d,v in zip(ids,D,tau) if s.startswith(m)]]])
rows=[]
for s,(atheory,a,b) in A.items():
    temp=np.geomspace(.04,6,401)
    d=D[ids.index(s)]
    ee=lambda t:a*t**(2/3)
    ph=lambda t:b*t**3
    time=lambda t:1/(ee(t)+ph(t))
    cross=(a/b)**(3/7)
    print(s,'rates equal K',cross,'40mK fit and reported max ns',time(.04),tau[ids.index(s)])
    assert np.isclose(ee(cross),ph(cross))
    event(s,'temperature','K','phonon_fraction',.5,cross,lambda t:ph(t)*time(t),cross*.9,cross*1.1)
    for size in [1,5,10]:
        f=lambda t:L(d,time(t))
        if f(.04)>=size>=f(6):
            x=brentq(lambda t:f(t)-size,.04,6)
            event(s,'temperature','K','L_um',size,x,f,x*.99,x*1.01)
        else: events.append([s,'temperature','K','L_um',size,None,f(.04),None,f(6),.04,6])
    rows.extend(zip([s]*len(temp),temp,ee(temp),ph(temp),time(temp),L(d,time(temp))))
    ax[3].loglog(temp,time(temp),label=s)
    ax[4].loglog(temp,L(d,time(temp)),label=s)
save('transport','sample T_K ee_per_ns phonon_per_ns tau_ns L_um',rows)
# Permalloy. Check a finite wire geometry against inferred length.
temp=np.linspace(25,800,776)
py=lambda t:250*np.sqrt(25/t)
save('permalloy','T_mK L_nm',zip(temp,py(temp)))
ax[5].plot(temp,py(temp),color='#116990',label='Py scaling')
ax[5].scatter([25,120],[250,130],c='k',s=18,label='reported estimates')
ax[5].errorbar(80,175,yerr=25,color='k',fmt='o',ms=4)
for size in [145,330]:
    ax[5].axhline(size,ls=':',label=str(size)+' nm wire',color='#ac5011' if size==145 else 'gray')
    x=25*(250/size)**2
    if x>=25: event('Py','temperature','mK','L_nm',size,x,py,x-5,x+5)
    else: events.append(['Py','temperature','mK','L_nm',size,None,py(25),None,py(800),25,800])
print('Py 80,120 mK nm',py(80),py(120))
save('boundaries','system control unit observable level at_x y_before y_at y_after x_before x_after',events)
for i,(title,x,y) in enumerate([
('Bulk magnetic order','Temperature (K)','Spontaneous M / M(0)'),
('Iron-57 foil • two-line interference','Delay (ns)','Normalized factor'),
('Single iron spin on MgO','Tunnel current (pA)','Spin coherence time (ns)'),
('Silver and gold • time','Temperature (K)','Phase coherence time (ns)'),
('Silver and gold • distance','Temperature (K)','Phase coherence length (µm)'),
('Nickel–iron wire • geometry test','Temperature (mK)','Phase coherence length (nm)')]):
    a=ax[i]
    a.set_title(title,loc='left',fontweight='bold')
    a.set_xlabel(x); a.set_ylabel(y); a.grid(axis='y',alpha=.2)
    if i!=1:a.legend(frameon=False,ncol=2,fontsize=8)
fig.subplots_adjust(hspace=.53,wspace=.27,top=.89,bottom=.08,left=.09,right=.97)
fig.text(.09,.956,'What changes when a solid is cooled?',fontsize=21,fontweight='bold')
fig.text(.09,.925,'Lines are calculations using published parameters. Magnetic order, spin coherence and electron transport are distinct.',fontsize=10)
fig.text(.09,.018,'Iron foil shows a normalized beat without its decay envelope. A minimum here is interference, not evidence of collapse.',fontsize=10)
fig.savefig(out/'materials.svg',metadata={'Date':None})
