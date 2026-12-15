"""Build a table-level experimental archive. Python 3, NumPy, SciPy, Matplotlib."""
from pathlib import Path
import csv
import numpy as np
from scipy.constants import h,hbar,c,atomic_mass
from scipy.special import jv
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
mpl.rcParams.update({'svg.hashsalt':'atlas','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
out=Path("results")
out.mkdir(exist_ok=True)
def write(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
data=[]; curves=[]; checks=[]; events=[]
def rec(src,loc,kind,series,xaxis,x,yaxis,y,unit='fraction',u='',v=None):
    data.append(['https://arxiv.org/pdf/'+src,loc,kind,series,xaxis,x,yaxis,y,unit,u,u if v is None else v])
def sweep(label,kind,xunit,x,yunit,y,levels):
    x=np.array(x); y=np.array(y)
    assert len(x)==len(y) and np.isfinite(y).all() and np.all(np.diff(x)>0)
    if kind!='reported':
        curves.extend([label,kind,xunit,a,yunit,'%.10g'%b] for a,b in zip(x,y))
    for level in levels:
        idx=np.nonzero(np.diff(y>=level))[0]
        if not len(idx):
            events.append([label,kind,xunit,yunit,level,'always_at_or_above' if y[0]>=level else 'always_below',x[0],x[-1],y[0],y[-1],'','',y.min(),y.max()])
        for i in idx:
            j=i+1
            events.append([label,kind,xunit,yunit,level,'up' if y[j]>y[i] else 'down',x[i],x[j],y[i],y[j],x[j+1] if j+1<len(x) else '',y[j+1] if j+1<len(x) else '',y[j:].min(),y[j:].max()])
def check(label,key,ref,calc):
    checks.append([label,key,ref,calc,calc-ref])
fig,axes=plt.subplots(3,2,figsize=(12,12))
ax=axes.flat
blue,red,grey='#116990','#bc4d21','#506276'
# Table I Monz and S1 Omran. Numeric values are fractions.
ions=[2,3,4,5,6,8,10,12,14]
atoms=[4,8,12,16,20]
def ghz(label,n,p,dp,co,dc,f,df,panel,color):
    source,tab=('1009.6126','I') if panel==0 else ('1905.05721','S1')
    for key,y,e in [('population',p,dp),('coherence',co,dc),('fidelity',f,df)]:
        for size,val,unc in zip(n,y,e):
            rec(source,tab,'inferred' if label=='corrected' else 'reported',label,'sites',size,key,val,'fraction',unc)
        sweep(label+'_'+key,'reported','sites',n,key,y,[.5,.7,.9])
    for a,b,d,k in zip(p,co,f,n):
        check(label+' F=(P+C)/2',k,d,(a+b)/2)
        assert abs(d-(a+b)/2)<.0011
    ax[panel].errorbar(n,f,yerr=df,fmt='o-',color=color,label=label,capsize=3)
ghz('ions',ions,[.995,.976,.975,.960,.916,.847,.670,.533,.562],[.0007,.002,.002,.004,.004,.004,.008,.009,.011],[.978,.965,.939,.929,.868,.787,.582,.416,.454],[.003,.006,.005,.008,.008,.007,.009,.010,.013],[.986,.970,.957,.944,.892,.817,.626,.474,.508],[.002,.003,.003,.005,.004,.004,.006,.007,.009],0,blue)
ghz('uncorrected',atoms,[.893,.797,.695,.629,.585],[.006,.008,.009,.012,.014],[.710,.516,.371,.282,.211],[.012,.011,.010,.011,.011],[.801,.657,.533,.455,.398],[.007,.007,.007,.008,.009],1,red)
ghz('corrected',atoms,[.946,.892,.824,.791,.782],[.010,.017,.021,.029,.032],[.759,.598,.462,.373,.301],[.011,.016,.019,.019,.018],[.852,.745,.643,.582,.542],[.007,.012,.014,.017,.018],1,blue)
for i in [0,1]:
    ax[i].axhline(.5,ls=':',color=grey,label='50% witness benchmark')
    ax[i].set(xticks=[2,4,6,8,10,12,14] if i==0 else atoms,ylim=(.32,1.04))
for s,val,err in [('single_before',8,1),('single_after',95,7),('balanced_eight',324,42)]:
    rec('1009.6126','p3','fit',s,'ions',8 if s=='balanced_eight' else 1,'coherence_time',val,'ms',err)
# ibmqx5. Normalized temporal decay, no invented initial populations.
T=[48.34,26.15,16.11,12.25,10.83,7.63,6.32,5.49]
E=[1.56,1.67,.89,.62,.75,.36,.83,.38]
K=[44.4,24.52,17.21,14.75,10.97,9.88,5.99,5.40]
ts=np.arange(0,40.01,.5)
for n,(t,e,k) in enumerate(zip(T,E,K),1):
    rec('1712.07080','I','fit','ibmqx5','qubits',n,'T2',t,'us',e)
    rec('1712.07080','II','published_model','ibmqx5','qubits',n,'T2',k,'us')
    check('ibmqx5 T2 us',n,t,k)
    for name,tau in [('fit',t),('lower',t-e),('upper',t+e),('calibration',k)]:
        y=np.exp(-ts/tau)
        sweep('IBM_'+str(n)+'_'+name,'exponential','us',ts,'relative_coherence',y,[.9,.5,.1])
        if name=='fit' and n in [1,2,4,8]:
            ax[2].plot(ts,y,label=str(n)+' qubits')
# Collision gas, Table 1
gas='H2 D2 He CH4 Ne N2 Air Ar CO2 Kr Xe SF6'.split()
masses=[2,4,4,16,20.2,28,28.8,39.9,44,83.8,131.3,146]
p0=[4.6,8,10.7,8.1,13.2,11.5,10.5,10.8,8.9,12.9,10.6,11.3]
err=[.7,1.2,1.6,1.2,2,1.7,1.6,1.6,1.3,1.9,1.6,1.7]
theory=[7.3,9.2,13.8,7.9,16,11.3,11.3,11.8,None,12.4,11.5,None]
p=np.linspace(0,25,101)
for g,m,o,e,t in zip(gas,masses,p0,err,theory):
    rec('quant-ph/0307238','1','fit',g,'gas_mass_u',m,'p0',o,'1e-7_mbar',e)
    if t:
        rec('quant-ph/0307238','1','published_model',g,'gas_mass_u',m,'p0',t,'1e-7_mbar')
        check('C70 p0 in 1e-7 mbar',g,o,t)
    for name,scale in [('fit',o),('lower',o-e),('upper',o+e),('theory',t)]:
        if scale is None: continue
        y=np.exp(-p/scale)
        sweep('C70_'+g+'_'+name,'collision','1e-7_mbar',p,'relative_visibility',y,[.9,.5,.1])
        if name=='fit' and g in ['H2','He','Ar','Ne']: ax[3].plot(p,y,label=g)
# L12 KDTLI. Average signed Fourier components, then take absolute value.
def l12(mean,mode,points=801):
    v=np.linspace(10,165,points)
    weight=np.exp(-4*np.log(2)*((v-mean)/30)**2)
    weight/=weight.sum()
    P=power[:,None]
    phi=8*np.sqrt(2*np.pi)*410e-30*P/(hbar*c*945e-6*v)
    xi=.105*h/(266e-9**2*10123*atomic_mass*v)
    z=phi*(np.pi*xi if mode=='classical' else np.sin(np.pi*xi))
    a=8/np.sqrt(2*np.pi)*1.7e-21*532e-9*P/(h*c*945e-6*v)*np.sin(np.pi*xi/2)**2
    if mode=='phase_only': a*=0
    # (z-a)/(z+a) J2(sqrt(z²-a²)) continued through the imaginary regime
    u=(z-a)*(z+a)
    root=np.sqrt(u+0j)
    kernel=np.full_like(u,1/8)
    np.divide(jv(2,root).real,u,out=kernel,where=abs(u)>1e-10)
    coeff=np.exp(-a)*(z-a)**2*kernel
    return 2*np.sinc(110/266)**2*np.abs(np.sum(coeff*weight,axis=1))
power=np.linspace(0,2,201)
for mode in ['quantum','classical','phase_only']:
    for mean in [80,85,90]:
        y=l12(mean,mode)
        sweep('L12_'+mode+str(mean),'grating','W',power,'visibility',y,[.1,.2,.3])
        if mean==85:
            assert np.max(abs(y-l12(mean,mode,1601)))<1e-6
            check('L12 at 1 W '+mode,85,.08 if mode=='classical' else .33,y[100])
            ax[4].plot(power,y,label=mode.replace('_',' '))
            print(mode,'V at 1W',y[100],'peak',y.max(),'P',power[y.argmax()])
rec('1310.8343','Fig3a','fit','L12','approx_W',1,'visibility',.33,'fraction',.02)
rec('1310.8343','Fig3a','published_model','L12','approx_W',1,'visibility',.08)
ax[4].errorbar(1,.33,yerr=.02,fmt='ko',label='observed fit')
# Memory. Per-cycle fitted rates and a symmetric, independent logical flip channel.
cycles=np.arange(0,251)
for name,d,e,de,L,dL in [('neural',7,.00143,.00003,2.14,.02),('matching',7,.00171,.00003,2.04,.02),('realtime',5,.0035,.0001,2,.1),('offline',5,.00269,.00008,2.18,.09)]:
    for key,val,unc in [('logical_error',e,de),('suppression_factor',L,dL)]:
        rec('2408.13687','p3' if d==7 else 'p6','fit',name,'distance',d,key,val,'ratio',unc)
    for tag,eps in [('central',e),('lower',e-de),('upper',e+de)]:
        y=(1+(1-2*eps)**cycles)/2
        sweep('memory_'+name+'_'+tag,'logical_flip','cycles',cycles,'ideal_start_survival',y,[.99,.95,.90,.8])
        if tag=='central': ax[5].plot(cycles,y,label='d'+str(d)+' '+name)
for lab,val,unc in [('logical',291,6),('best_physical',119,13),('median_physical',85,7)]:
    rec('2408.13687','p3','reported',lab,'comparison_distance',7,'lifetime',val,'us',unc)
check('memory lifetime ratio','d7',2.4,291/119)
rec('2408.13687','Fig3','fit','repetition','distance_range','5-11','suppression_factor',8.4,'ratio',.1)
rec('2408.13687','Fig3','approximate','repetition','departure_at_distance',15,'apparent_floor',1e-10,'error_per_cycle')
for x,v,lo,hi in [('best',-4.9,.4,.5),('near_Tc',3.8,'',''),('hot',1,'','')]:
    rec('1005.1922','Fig3 and text','reported','split_Rb','regime',x,'noise_vs_binomial',v,'dB',lo,hi)
    check('split gas vs independent',x,10**(v/10),1)
write('published','source location kind series x_name x observable value unit err_minus err_plus',data)
for mechanism in ['exponential','collision','grating','logical_flip']:
    write(mechanism,'series mechanism x_unit x observable value',[r for r in curves if r[1]==mechanism])
write('boundaries','series kind x_unit observable level status x_before_or_start x_after_or_end y_before_or_start y_after_or_end next_x next_y tail_min tail_max',events)
write('checks','comparison case reference reconstructed difference',checks)
print('rows published, models, boundaries, checks',len(data),len(curves),len(events),len(checks))
print('largest GHZ rounding discrepancy',max(abs(r[-1]) for r in checks[:19]))
for i,(title,x,y) in enumerate([
    ('Trapped ions  /  measured','Ions','GHZ fidelity'),
    ('Neutral atoms  /  measured and inferred','Atoms','GHZ fidelity'),
    ('Superconducting qubits  /  fits','Delay (µs)','Normalized coherence'),
    ('C₇₀ molecules  /  fits','Gas pressure (10⁻⁷ mbar)','Relative visibility'),
    ('810-atom molecule  /  calculation','Laser power (W)','Fringe visibility'),
    ('Encoded memory  /  model','Correction cycles','Correct readout')]):
    a=ax[i]
    a.set_xlabel(x); a.set_ylabel(y)
    a.set_title(title,loc='left',fontsize=12,fontweight='bold',pad=10)
    a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    a.grid(axis='y',alpha=.2); a.legend(frameon=False,fontsize=8,ncol=2)
fig.subplots_adjust(hspace=.53,wspace=.27,top=.89,bottom=.08,left=.09,right=.97)
fig.text(.09,.957,'Where does the response change?',fontsize=22,fontweight='bold')
fig.text(.09,.923,'Points with error bars are published estimates. Lines in the top row join measured sizes. Other lines are models.',fontsize=11)
fig.text(.09,.018,'Different observables have different meanings. A 50% fidelity crossing alone cannot establish collapse.',fontsize=10)
fig.savefig(out/'atlas.svg',metadata={'Date':None})
