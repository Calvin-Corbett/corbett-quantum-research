"""Cross-system audit. Run with Python 3 and NumPy. Units in the synthetic scan are dimensionless."""
import numpy as np
from math import erfc, sqrt
print('numpy',np.__version__)
# Table I, arXiv:1712.07080, microseconds. Fit only the first four.
t=np.array([48.34,26.15,16.11,12.25,10.83,7.63,6.32,5.49])
se=np.array([1.56,1.67,.89,.62,.75,.36,.83,.38])
n=np.arange(1,9,dtype=float)
for power in [1,2,None]:
    b,a=np.polyfit(np.log(n[:4]),np.log(t[:4]),1)
    if power is not None:
        b=-power
        a=np.mean(np.log(t[:4])-b*np.log(n[:4]))
    pred=np.exp(a)*n**b
    print('T exponent',round(b,5),'predictions 5-8',pred[4:],'mean absolute percentage error',round(100*np.mean(abs(pred[4:]/t[4:]-1)),3))
    print('signed residual in units of tabulated uncertainty (ignores fit uncertainty)',(t[4:]-pred[4:])/se[4:])
# Equal branch weights. Site j contributes signed phase s_j times a random angle.
# Each build adds one site at a time. Exact phase averages, no sampling of shots.
N=512
ns=np.arange(1,N+1)
names=['independent','shared','blocks8','binary']
for seed in [1512,1513]:
    rng=np.random.default_rng(seed)
    m=2048
    sigma=np.exp(rng.uniform(np.log(.005),np.log(.7),(m,1)))
    s=rng.choice([-1,1],(m,N))
    s[::4]=1
    s[1::4]=(-1)**ns
    s[2::4]=(-1)**((ns-1)//8)
    z=s.cumsum(1)
    h=s.reshape(m,-1,8).cumsum(2).reshape(m,N)
    steps=2*h*s-1
    sums=[ns,z*z,steps.cumsum(1),z*z]
    print('seed',seed,'builds',m*4,'prefixes',m*N*4)
    for i,x in enumerate(sums):
        V=sigma**2*x
        if i==0:
            C=np.cumprod(np.broadcast_to(np.exp(-sigma**2/2),s.shape),axis=1)
            # fit coefficient on independent noise only
            k=-np.sum(V*np.log(C))/np.sum(V**2)
            print('training coefficient',k)
        elif i==2:
            C=np.exp(-.5*V)
        elif i==1:
            C=np.exp(-.5*(sigma*z)**2)
        else:
            C=abs(np.cos(sigma*z))
        p=np.exp(-k*V)
        baseline=np.exp(-k*ns*sigma**2)
        for threshold in [.9,.5,.1]:
            below=C<threshold
            hit=below.any(1)
            first=np.where(hit,below.argmax(1)+1,N+1)
            recovered=np.any((ns>first[:,None]) & ~below,axis=1)
            print(names[i],threshold,'crossed',hit.sum(),'median N among crossers',np.median(first[hit]),'recovered',recovered.sum())
        print('MAE variance, count+strength',np.mean(abs(C-p)),np.mean(abs(C-baseline)))
        assert np.all((C>=0)&(C<=1))
        if i<3: assert np.max(abs(C-p))<1e-10
        if i==1: assert np.all(C[1::4,1::2]==1)
        # Path populations unchanged. Optimal fixed guess in a phase-aligned
        # recombination measurement has success (1+C)/2.
        print('mean path and aligned guess success',.5,(1+C.mean())/2)
        # Spot-check variance against explicit covariance matrices.
        for j in range(16):
            a1=np.arange(37)
            cov=[np.eye(37),np.ones((37,37)),np.equal.outer(a1//8,a1//8),np.ones((37,37))][i]
            v=s[j,:37]
            assert np.isclose(V[j,36],sigma[j,0]**2*(v@cov@v))
# Same variance can give radically different interference.
print('RMS pi Gaussian vs binary',np.exp(-np.pi**2/2),abs(np.cos(np.pi)))
# Classical averaging control: dimensionless equal masses, Gaussian displacements,
# tolerance 0.1 single-site SD. Compare residual shared variance fractions.
for f in [0,.001,.01]:
    for size in [1,100,1000,10000,1000000]:
        sd=sqrt(f+(1-f)/size)
        print('shared fraction',f,'N',size,'P outside tolerance',erfc(.1/(sqrt(2)*sd)))

# C70, quant-ph/0307238 Table 1. Pressure unit 1e-7 mbar.
gas="H2 D2 He CH4 Ne N2 Air Ar CO2 Kr Xe SF6".split()
mass=np.array([2,4,4,16,20.2,28,28.8,39.9,44,83.8,131.3,146])
obs=np.array([4.6,8,10.7,8.1,13.2,11.5,10.5,10.8,8.9,12.9,10.6,11.3])
err=np.array([.7,1.2,1.6,1.2,2,1.7,1.6,1.6,1.3,1.9,1.6,1.7])
theory=np.array([7.3,9.2,13.8,7.9,16,11.3,11.3,11.8,np.nan,12.4,11.5,np.nan])
loo=[]
for i,name in enumerate(gas):
    mask=np.arange(12)!=i
    poly=np.polyfit(np.log(mass[mask]),np.log(obs[mask]),1)
    loo.append([np.exp(np.mean(np.log(obs[mask]))),np.exp(np.polyval(poly,np.log(mass[i]))),theory[i]])
    print(name,obs[i],err[i],'constant mass-power paper',np.round(loo[-1],3))
for mask in [np.isfinite(theory),mass>0]:
    print('cases',mask.sum(),'MAPE',np.mean(np.abs(np.array(loo)[mask]/obs[mask,None]-1),axis=0)*100)
# Table 2 approximate extrapolations in AIR for 1m, 10m/s, different apparatus.
# Stack identical units in a dilute independent-hit approximation as a rival.
objects=['C70','insulin','GFP','hemoglobin','ferritin','virus']
m=np.array([840,5730,27000,64000,480000,8000000])
press=np.array([3e-8,1e-8,6e-9,4e-9,2e-9,6e-10])
for name,M,P in zip(objects,m,press):
    print(name,'mass u',M,'half visibility pressure paper proxy vs additive',np.log(2)*P,np.log(2)*press[0]*840/M)
