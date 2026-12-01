exec(open('e7.py').read().split('for model,h in')[0].replace('print(','(lambda *a,**k:None)('))
def run2(J,tau,h,k,iters=400,mix=0.3):
    pairs=allpairs(n); hist=[]
    for it in range(iters):
        H=build(n,J,'ising',h,B); psi=sla.expm_multiply(-1j*tau*H,psi0); I=MI(psi,n)
        Jn={p:k*I[p] for p in pairs}; d=max(abs(Jn[p]-J[p]) for p in pairs); hist.append(d)
        J={p:(1-mix)*J[p]+mix*Jn[p] for p in pairs}
        if d<1e-7: break
    return J,it+1,d
def classify(J):
    rv=[J[tuple(sorted((i,(i+1)%n)))] for i in range(n)]
    far=np.mean([J[p] for p in J if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))>=2]); m=np.mean(rv)
    ok= m>1e-3 and min(rv)>0.5*max(rv) and far<0.1*m
    return ok,m,min(rv),max(rv),far
print("ROBUSTNESS of the two survivors: 6 different random kicks each, sizes up to 50%, check it truly settles")
for h,tau,k in [(0.5,0.5,8),(0.5,1.0,4)]:
    for eps in [0.1,0.3,0.5]:
        res=[]
        for s in range(6):
            rng=np.random.default_rng(100+s)
            J0={p:(1+eps*rng.normal() if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else eps*rng.uniform()) for p in allpairs(n)}
            J,it,d=run2(J0,tau,h,k)
            ok,m,lo,hi,far=classify(J); res.append(('Y' if ok else 'n')+('' if d<1e-6 else '~'))
        print(f"h={h} tau={tau} k={k} kick={eps}: survive per seed = {' '.join(res)}   (~ = still moving, not settled)")
