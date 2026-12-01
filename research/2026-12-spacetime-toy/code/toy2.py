exec(open('toy.py').read().split('print("=== RUN 1')[0])
def MIrho(rho):
    t = rho.reshape([2]*(2*n))
    def red(keep):
        tr = [k for k in range(n) if k not in keep]
        r = t
        for k in sorted(tr, reverse=True):
            m = r.ndim//2; r = np.trace(r, axis1=k if False else list(range(m)).index(k), axis2=m+list(range(m)).index(k)) if False else r
        return r
    # simpler: build reduced via einsum on index lists
    S1=[];S2={}
    def rd(keep):
        letters='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
        a=list(letters[:n]); b=list(letters[n:2*n])
        for k in range(n):
            if k not in keep: b[k]=a[k]
        out=''.join(a[k] for k in keep)+''.join(b[k] for k in keep)
        r=np.einsum(''.join(a)+''.join(b)+'->'+out, t); d=2**len(keep); return r.reshape(d,d)
    S1=[ent(rd([i])) for i in range(n)]
    return {p:max(S1[p[0]]+S1[p[1]]-ent(rd(list(p))),1e-12) for p in pairs}
def connected(edges):
    adj={i:set() for i in range(n)}
    for a,b in edges: adj[a].add(b); adj[b].add(a)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v); st.append(v)
    return len(seen)==n
print("=== RUN 2: thermal state rho=exp(-H/T)/Z, map J <- (I/Imax)^alpha ===")
for T in [0.0,0.5,1.0,2.0]:
  for alpha in [1.0,0.5]:
    res=[]
    for seed in range(3):
        rng=np.random.default_rng(seed); J={p:rng.uniform(0.1,1) for p in pairs}
        for it in range(80):
            Hm=H(J,0.5); w,v=la.eigh(Hm)
            if T==0: I=MI(v[:,0])
            else:
                pw=np.exp(-(w-w[0])/T); pw/=pw.sum(); rho=(v*pw)@v.conj().T; I=MIrho(rho)
            m=max(I.values()); Jn={p:(I[p]/m)**alpha for p in pairs}
            d=max(abs(Jn[p]-J[p]) for p in pairs); J={p:0.5*J[p]+0.5*Jn[p] for p in pairs}
            if d<1e-6: break
        strong=[p for p in pairs if J[p]>0.3]
        deg=np.bincount(np.array(strong).ravel(),minlength=n) if strong else np.zeros(n,int)
        res.append((it+1,round(d,7),len(strong),connected(strong),deg.tolist()))
    print(f"T={T} alpha={alpha}: "+" | ".join(f"it={r[0]} dJ={r[1]:.0e} E={r[2]} conn={r[3]} deg={r[4]}" for r in res))
