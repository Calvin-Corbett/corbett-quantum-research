"""Retrospective response matching. Run from this directory."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.constants import Avogadro,hbar
out=Path('results');out.mkdir(exist_ok=True)
w=pd.read_csv('../2026-12-solids/results/wire_inputs.csv').set_index('sample').dropna(subset=['A_fit'])
silver=list(w.index[:4])
assert silver==['Ag6a','Ag6b','Ag6c','Ag6d']
# SEM widths and thicknesses from Pierre et al. Table I.
areas=dict(zip(silver,[65*45,100*45,105*55,90*35]))
train=np.array([.08,.2,.5,1.])
test=np.array([.05,.10,.15,.3,2.,3.])
T=np.r_[train,test]
G=T**(2/3); H=T**3
q=np.pi**2*.75
K=(10.50/107.8682*Avogadro)*1e-9/(np.pi*hbar*1.03e47)*q/(q+np.log(T/.04)**2)
def save(name,header,rows):
    pd.DataFrame(rows,columns=header.split()).to_csv(out/(name+'.csv'),index=False,float_format='%.11g')
# Transfer without using fitted Au rates. A_theory from Pierre and Bauerle.
am=np.median([w.loc[s,'A_fit']/w.loc[s,'A_theory'] for s in silver])
bm=np.median(w.loc[silver,'B_fit'])
blind=[]
for tag,theory,measured in [('Pierre_Au6',.40,.67),('Bauerle_Au1',.41,.42)]:
    pred=am*theory
    blind.append([tag,theory,pred,measured,pred/measured-1,theory/measured-1])
print('silver-only A',blind,'B',bm,'vs .069')
save('external','target theory_A predicted_A fit_A error_relative theory_error_relative',blind)
def response(x):
    A,D,B,ppm=x
    tau=1/(A*G+B*H+ppm*K)
    return np.array([tau,np.sqrt(.1*D*tau)])
def loss(y,target):
    return np.log(y[:,:len(train)]/target[:,:len(train)]).ravel()
rng=np.random.default_rng(20261215)
fits=[];scores=[];family=[];predictions=[]
for src in silver:
    a0,d0,b0=w.loc[src,['A_fit','D_cm2_s','B_fit']].astype(float)
    for dst in w.index:
        if src==dst:continue
        a,d,b=w.loc[dst,['A_fit','D_cm2_s','B_fit']].astype(float)
        target=response([a,d,b,0])
        for mode,bmin,bmax in [('fixed',b0,b0),('silver_range',.044,.05),('free',.02,.10)]:
            bounds=([70,1500,0,bmin],[185,8000,.15,bmax])
            def unpack(v):
                D,S,c,B=np.array(bounds[0])+(np.array(bounds[1])-bounds[0])*v
                A=a0*(d0/D)**(1/3)*(areas[src]/S)**(2/3)
                return [A,D,B,c],S
            def objective(v):return loss(response(unpack(v)[0]),target)
            runs=[]
            for index in range(5):
                res=least_squares(objective,rng.random(4),bounds=(0,1),ftol=1e-12,xtol=1e-12,gtol=1e-13,max_nfev=800)
                assert res.success
                params,S=unpack(res.x)
                cost=np.linalg.norm(res.fun)
                fits.append([src,dst,mode,index,cost,S,*params])
                runs.append((cost,params,S))
            cost,params,S=min(runs,key=lambda z:z[0])
            y=response(params)
            diff=abs(y/target-1)
            held=diff[:,len(train):]
            scores.append([src,dst,mode,S,*params,cost,held[0].max(),held[1].max(),held.max()<=.05])
            for j,t in enumerate(T):
                predictions.append([src,dst,mode,t,'train' if j<4 else 'test',*target[:,j],*y[:,j]])
            if mode=='free':
                assert held.max()<1e-4
                for thickness in [30,35,40,45,50,55,60]:
                    width=S/thickness
                    if 40<=width<=150:
                        family.append([src,dst,thickness,width,S,*params,held.max()])
            if src=='Ag6c' and dst=='Au6':print('focus',scores[-1])
save('runs','source target mode start train_norm area_nm2 A D B ppm',fits)
save('scores','source target mode area_nm2 A D B ppm train_norm test_max_time_error test_max_length_error pass_5pct',scores)
save('family','source target thickness_nm width_nm area_nm2 A D B ppm test_max_error',family)
save('curves','source target mode T_K split target_ns target_um model_ns model_um',predictions)
for mode in ['fixed','silver_range','free']:
    sel=[row for row in scores if row[2]==mode]
    print(mode,'pass all, gold',sum(r[-1] for r in sel),sum(r[-1] for r in sel if r[1]=='Au6'))
print('geometry variants',len(family))
# Structural check: three independent rate basis functions plus D.
assert np.linalg.matrix_rank(np.c_[G,H,K][:4])==3
# Alternative extreme: all information comes from one temperature.
# Pick nonzero added spin scattering and B, solve for A. No optimization.
one=[]
for B in [.044,.047,.05,.069]:
    for ppm in [0,.005,.01,.025,.04]:
        i=5
        A=(.67*G[i]+(.069-B)*H[i]-ppm*K[i])/G[i]
        if A<=0:continue
        ratio=response([A,135,B,ppm])/response([.67,135,.069,0])
        assert np.allclose(ratio[:,i],1)
        one.append([B,ppm,A,ratio[0,-1]-1])
save('one_point','B ppm A relative_time_error_at_3K',one)

# Necessary bound across any two held-out temperatures. After division by T^(2/3)
# the added spin term is decreasing, so only B can raise the normalized rate.
bounds=[]
for lo in test:
    for hi in test[test>lo]:
        p=lo**(7/3); qh=hi**(7/3)
        low=.67+.069*p; high=.67+.069*qh
        def need(err):return (high/(1+err)-low/(1-err))/(qh-p)
        from scipy.optimize import brentq
        floor=brentq(lambda err:need(err)-.05,0,.99)
        bounds.append([lo,hi,need(.05),floor])
save('necessary_bounds','low_K high_K min_B_at_5pct min_worst_time_error_at_B_cap',bounds)
print('strongest bounds',max(bounds,key=lambda r:r[2]),max(bounds,key=lambda r:r[3]))
