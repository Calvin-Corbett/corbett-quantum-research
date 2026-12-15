"""Cross-material counterfactuals using published coefficients, no new measurements."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.constants import hbar,h,k,Avogadro,e,g,atomic_mass

out=Path('results');out.mkdir(exist_ok=True)
def save(name,cols,rows):
    pd.DataFrame(rows,columns=cols.split()).to_csv(out/(name+'.csv'),index=False,float_format='%.10g')
w=pd.read_csv('../2026-12-solids/results/wire_inputs.csv').set_index('sample')
# Pierre et al., Tables I-II and section II, including implanted devices
ids='Ag6a Ag6b Ag6c Ag6d Ag5a Ag5b Ag5cMn Ag5dMn Au6 Cu6a Cu6b Cu6c Cu6d Cu5a Cu5b'.split()
sites='S S S M S S S S M M M M M S S'.split()
wire=[135,270,400,285,135,270,135,270,175,285,285,285,285,270,270]
thick=[45,45,55,35,65,65,65,65,45,45,20,35,20,45,45]
width=[65,100,105,90,108,90,110,95,90,155,70,75,80,110,100]
res=[1.44,3.30,1.44,1.99,.68,1.31,.47,1.22,1.08,.70,7.98,4.37,8.50,1.68,.95]
D=[115,70,185,165,105,135,150,135,135,145,60,65,50,70,160]
so=[.65,.35,1,.82,.65,.75,None,None,.085,.67,.4,.35,.33,.52,.67]
ww=[57,85,90,75,108,82,None,None,85,155,70,75,80,110,100]
rows=[]
for j,(s,site) in enumerate(zip(ids,sites)):
    if s in w.index: assert w.loc[s,'D_cm2_s']==D[j] and wire[j]==w.loc[s,'wire_um']
    low,high=(.2,.5) if site=='M' else ((.2,.2) if s.startswith('Ag') else (1,1))
    rows.append([s,site,s[2]+'N',wire[j],thick[j],width[j],res[j],D[j],so[j],ww[j],low,high,1e-6,
        {'Ag5b':0,'Ag5cMn':.3,'Ag5dMn':1}.get(s),w.loc[s,'tau_ns_near_40mK'] if s in w.index else None,
        k*.04/e*1e6, (k*.04/e)**2/(res[j]*1000)*1e15,None,None,None])
save('wires','sample site purity length_um thickness_nm width_nm resistance_kohm D_cm2_s Lso_um fitted_width_nm deposition_min_nm_s deposition_max_nm_s deposition_approx_mbar nominal_Mn_implant_ppm tau_near40mK_ns kBT_at40mK_ueV illustrative_Vthermal_squared_over_R_fW local_g_m_s2 residual_field_T operating_pressure_Pa',rows)
# Additive rate model, per ns. Nagaoka-Suhl expression above TK.
density=10.50/107.8682*Avogadro*1e6
def sf(t):
    a=np.pi**2*.75
    return density*1e-6/(np.pi*hbar*1.03e47)*1e-9*a/(a+np.log(t/.04)**2)
def rate(t,name):
    row=w.loc[name]
    return row.A_fit*t**(2/3)+row.B_fit*t**3
def tau(t,ppm): return 1/(rate(t,'Ag6c')+ppm*sf(t))
# Fit one parameter at 100 mK. Evaluate on the other temperatures without refitting.
t=.1
match=(rate(t,'Au6')-rate(t,'Ag6c'))/sf(t)
assert 0<match<.13
print('effective ppm matched',match)
rows=[]
for t in [.05,.08,.1,.15,.2,.3,.5,1.,2.,3.]:
    target=1/rate(t,'Au6')
    for name,ppm in [('clean_reference',0),('undosed_fit',.13),('low_fit',.39),('high_fit',.96),('gold_match',match)]:
        v=tau(t,ppm)
        rows.append([name,ppm,t,v,target,v/target-1,np.sqrt(.1*185*v),np.sqrt(.1*135*target),rate(t,'Ag6c'),ppm*sf(t)])
    print(t,'undosed, high, ratio, target, matched, error%',*[round(x,4) for x in (tau(t,.13),tau(t,.96),tau(t,.13)/tau(t,.96),target,tau(t,match),100*(tau(t,match)/target-1))])
save('transfer','case effective_ppm T_K tau_Ag_ns target_Au_ns fractional_error Ag6c_L_um Au6_L_um base_per_ns spin_per_ns',rows)
assert np.isclose(tau(.1,match),1/rate(.1,'Au6'))
# Solve required nonnegative spin scattering coefficient for each pair of Table III wires.
# Entirely counterfactual: Ag-like extra rate added only to silver starting wires.
rows=[]
for source in ['Ag6a','Ag6b','Ag6c','Ag6d']:
    for dest in ['Ag6a','Ag6b','Ag6c','Ag6d','Au6']:
        if source==dest:continue
        required=(rate(.1,dest)-rate(.1,source))/sf(.1)
        ts=np.array([.05,.08,.15,.2,.3,.5,1.,2.,3.])
        if required>=0:
            delta=rate(ts,dest)/(rate(ts,source)+required*sf(ts))-1
            rows.append([source,dest,required,True,max(abs(delta)),np.mean(abs(delta)),np.sqrt(w.loc[source,'D_cm2_s']/w.loc[dest,'D_cm2_s'])])
        else:rows.append([source,dest,required,False,None,None,None])
save('pairs','source target required_ppm additive_feasible max_abs_error mean_abs_error length_ratio_at_time_match',rows)
print('pairs feasible, within 5% at every other temperature',sum(x[3] for x in rows),sum(x[3] and x[4]<=.05 for x in rows))
# Gravity across nine lattice periods, Cs. Approximate standard g for scale only.
mass=132.90545196*atomic_mass
dz=9*866e-9/2
energy=mass*g*dz
print('Cs delta_U J, frequency Hz',energy,energy/h)
rows=[]
for sep in [1,9,10]:
    for a in [0,.5,1]:
        for t in np.linspace(0,20,201):
            U=energy*sep/9*a
            rows.append([sep,a,t,U,U/h,U*t/hbar,.5*np.exp(-t/8.4) if sep==9 else None])
save('gravity','sites g_fraction hold_s delta_U_J frequency_Hz phase_rad fixed_fit_contrast_9sites_only',rows)
assert abs(energy/h/12700-1)<.01
# Fe pressure windows: endpoint-only status, no invented interior measurements.
rows=[]
for tenth in range(100,225):
    p=tenth/10
    def reg(a,b):return 'below' if p<a else 'inside_or_edge' if p<=b else 'above'
    rows.append([p,reg(13.5,15.7),reg(13.8,16.2)])
save('iron_intervals','grid_GPa magnetic_window structural_window',rows)

# Eq.3 with Einstein relation: A scales as D^(-1/3) S^(-2/3) at fixed density of states.
# Preserve the reference Ag empirical normalization. No transplanted gold coefficients.
A0=.37; B0=.047; D0=185.; Dgoal=135.; S0=55*105
A1=A0*(D0/Dgoal)**(1/3)
ppm2=(rate(.1,'Au6')-A1*.1**(2/3)-B0*.1**3)/sf(.1)
A2=(rate(.1,'Au6')-B0*.1**3)/.1**(2/3)
Sgoal=S0*(A1/A2)**1.5
print('alternative settings',A1,ppm2,A2,Sgoal,Sgoal/55)
grid=np.array([.05,.08,.1,.15,.2,.3,.5,1.,2.,3.])
rows=[]
for name,d,S,ppm in [('spin_only',185,S0,match),('diffusion_spin',135,S0,ppm2),('diffusion_area',135,Sgoal,0)]:
    alpha=A0*(D0/d)**(1/3)*(S0/S)**(2/3)
    for t in grid:
        v=1/(alpha*t**(2/3)+B0*t**3+ppm*sf(t))
        tgt=1/rate(t,'Au6')
        rows.append([name,t,d,S,ppm,alpha,v,tgt,v/tgt-1,np.sqrt(d*v/(Dgoal*tgt))-1])
        if t==.1: assert abs(v/tgt-1)<1e-9
        if t in (.05,.1,1.,3.):print(name,t,v/tgt-1,rows[-1][-1])
save('dual','design T_K D_cm2_s area_nm2 spin_ppm A tau_ns target_ns time_relative_error length_relative_error',rows)
# Check the proposed geometry law between existing silver samples, using only Ag6c normalization.
rows=[]
for i in [0,1,3]:
    pred=A0*(D0/D[i])**(1/3)*(S0/(thick[i]*width[i]))**(2/3)
    actual=w.loc[ids[i],'A_fit']
    rows.append([ids[i],pred,actual,pred/actual-1])
print('Ag geometry check',rows)
save('geometry_check','sample predicted_A published_A relative_error',rows)
