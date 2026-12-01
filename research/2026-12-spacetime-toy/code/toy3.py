exec(open('toy.py').read().split('print("=== RUN 1')[0])
exec(open('toy2.py').read().split('def connected')[1].join(['def connected','']).split('print("=== RUN 2')[0]) if False else None
def connected(edges):
    adj={i:set() for i in range(n)}
    for a,b in edges: adj[a].add(b); adj[b].add(a)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v); st.append(v)
    return len(seen)==n
print("=== RUN 3: same loop, but each node must keep k strongest links (degree floor) ===")
for k in [2,3]:
  for seed in range(4):
    rng=np.random.default_rng(seed); J={p:rng.uniform(0.1,1) for p in pairs}; prev=None; converged=False
    for it in range(100):
        I=MI(ground(J,0.5))
        keep=set()
        for i in range(n):
            nb=sorted([(I[tuple(sorted((i,j)))],j) for j in range(n) if j!=i],reverse=True)[:k]
            for _,j in nb: keep.add(tuple(sorted((i,j))))
        Jn={p:(1.0 if p in keep else 0.0) for p in pairs}
        key=tuple(sorted(keep))
        if key==prev: converged=True; break
        prev=key; J=Jn
    deg=np.bincount(np.array(list(keep)).ravel(),minlength=n)
    print(f"k={k} seed={seed} steps={it+1} fixed_point={converged} edges={len(keep)} connected={connected(keep)} degrees={deg.tolist()}")
    print("   graph:",sorted(keep))

print("\n=== RUN 4: Bell jump process restricted to entanglement-near hops: does it keep the quantum odds? ===")
rng=np.random.default_rng(7)
J={p:rng.uniform(0,1)*np.exp(-3*abs(p[0]-p[1])) for p in pairs}   # couplings fall off with ring index
Hm=H(J,0.5)
psi0=np.zeros(D,complex); psi0[int('10110010',2)]=1
psi=la.expm(-1j*Hm*1.3)@psi0
rho=np.abs(psi)**2
Jflow=2*np.imag(np.conj(psi)[:,None]*Hm*psi[None,:])   # J_ba
dist={}
I=MI(psi); m=max(I.values())
d={p:-np.log(I[p]/m) for p in pairs}
for cut in [np.inf,4.0,2.0,1.0,0.5]:
    allowed={p for p in pairs if d[p]<=cut}
    mask=np.zeros((D,D),bool)
    for a in range(D):
        for b in range(D):
            if a==b or Hm[b,a]==0: continue
            diff=[i for i in range(n) if ((a>>(n-1-i))&1)!=((b>>(n-1-i))&1)]
            if len(diff)==2 and tuple(diff) in allowed: mask[b,a]=True
            if len(diff)==1: mask[b,a]=True
    Jm=np.where(mask,Jflow,0)
    drho_true=Jflow.sum(1)           # exact d|psi|^2/dt
    drho_toy=Jm.sum(1)
    err=np.abs(drho_toy-drho_true).sum()/np.abs(drho_true).sum()
    print(f"hop cutoff d<= {cut}: allowed pairs={len(allowed)}/28  relative error in d(rho)/dt = {err:.3e}")

print("\n=== RUN 5: tabletop gravity-entanglement number (Bose-Marletto-Vedral style) ===")
G=6.674e-11; hbar=1.0546e-34
for m_,d_,dx,t in [(1e-14,200e-6,250e-6,2.5),(1e-14,450e-6,250e-6,2.5),(1e-15,200e-6,250e-6,2.5)]:
    phi=lambda r: G*m_*m_*t/(hbar*r)
    dphi=phi(d_)-phi(np.hypot(d_,dx)) ; dphi2=phi(d_)-phi(d_+dx)
    print(f"m={m_:.0e} kg d={d_*1e6:.0f}um dx={dx*1e6:.0f}um t={t}s : phase(parallel)={dphi:.3f} rad  phase(linear)={dphi2:.3f} rad")
