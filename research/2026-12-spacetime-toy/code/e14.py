from lib import *
import scipy.sparse.linalg as sla
n=12; B=bits(n); psi0=np.ones(2**n,complex)/np.sqrt(2**n)
ring={p:(1.0 if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else 0.0) for p in allpairs(n)}
def selfring(h,tau,k):
    J=dict(ring);pairs=allpairs(n)
    for it in range(200):
        psi=sla.expm_multiply(-1j*tau*build(n,J,'ising',h,B),psi0); I=MI(psi,n)
        Jn={p:k*I[p] for p in pairs}; d=max(abs(Jn[p]-J[p]) for p in pairs); J={p:0.7*J[p]+0.3*Jn[p] for p in pairs}
        if d<1e-7: break
    rv=[J[tuple(sorted((i,(i+1)%n)))] for i in range(n)]; off=max(J[p] for p in pairs if not ring[p])
    return J,np.mean(rv),off,d
def speed(J,h):
    # signal test: compare evolution with/without flipping spin 0; when does site r notice?
    H=build(n,J,'ising',h,B); flip=psi0.copy()
    X0=np.arange(2**n)^(1<<(n-1)); phi=psi0*np.where(B[:,0]==0,1,-1)   # rotate spin 0 (x-up -> x-down)
    S=1-2*B.astype(float)
    ts=np.linspace(0,6,121); arr={}
    a=psi0.copy(); b=phi.copy(); dt=ts[1]
    for t in ts[1:]:
        a=sla.expm_multiply(-1j*dt*H,a); b=sla.expm_multiply(-1j*dt*H,b)
        for r in range(1,n//2+1):
            if r in arr: continue
            # local x-magnetization difference at site r
            ar=a.reshape([2]*n); br=b.reshape([2]*n)
            def mx(v):
                vv=np.moveaxis(v,r,0); return 2*np.real(np.vdot(vv[0],vv[1]))
            if abs(mx(ar)-mx(br))>0.02: arr[r]=t
    rs=sorted(arr); 
    if len(rs)<3: return None,arr
    v=np.polyfit([arr[r] for r in rs],rs,1)[0]; return v,arr
print("LIGHT SPEED on the self-made 1D spaces: does the signal speed lock to the update tick (tau)?")
print("tau | settled | link J | signal speed v (links per time) | v*tau (links per tick)")
for h,tau,k in [(0.5,1.0,4),(0.5,0.6,4),(0.5,0.6,2),(0.5,1.0,2),(1.0,1.0,2),(0.5,0.3,4),(1.0,0.3,4)]:
    J,m,off,d=selfring(h,tau,k)
    if m<1e-3 or off>0.3*m: print(f"h={h} tau={tau} k={k}: no clean ring (J={m:.3f}, off={off:.3f})"); continue
    v,arr=speed(J,h)
    print(f"h={h} tau={tau} k={k}: settled={d<1e-6} J={m:.3f} v={v if v is None else round(v,3)} v*tau={None if v is None else round(v*tau,3)}  arrival times={ {r:round(t,2) for r,t in arr.items()} }")
