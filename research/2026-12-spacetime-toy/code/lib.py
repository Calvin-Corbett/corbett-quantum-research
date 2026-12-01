import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, itertools
def bits(n):
    idx = np.arange(2**n); return ((idx[:,None] >> (n-1-np.arange(n))) & 1).astype(np.int8)
def build(n, J, model='heis', h=0.0, B=None):
    D=2**n; idx=np.arange(D); b=B if B is not None else bits(n)
    rows=[];cols=[];vals=[]; diag=np.zeros(D)
    for (i,j),c in J.items():
        if abs(c)<1e-14: continue
        s=1-2*b[:,i]; t=1-2*b[:,j]
        if model in('heis','xxz'):
            diag+=c*s*t
            m=b[:,i]!=b[:,j]; f=idx[m]^((1<<(n-1-i))|(1<<(n-1-j)))
            rows+=list(idx[m]); cols+=list(f); vals+=[2*c]*m.sum()
        elif model=='xy':
            m=b[:,i]!=b[:,j]; f=idx[m]^((1<<(n-1-i))|(1<<(n-1-j)))
            rows+=list(idx[m]); cols+=list(f); vals+=[2*c]*m.sum()
        elif model=='ising':
            diag+= -c*s*t
    if h:
        for i in range(n):
            rows+=list(idx); cols+=list(idx^(1<<(n-1-i))); vals+=[-h]*D
    H=sp.csr_matrix((vals,(rows,cols)),shape=(D,D))+sp.diags(diag)
    return H
def ground(H):
    if H.shape[0]<=256:
        w,v=np.linalg.eigh(H.toarray()); return v[:,0]
    w,v=sla.eigsh(H,k=1,which='SA',tol=1e-10); return v[:,0]
def ent(r):
    w=np.linalg.eigvalsh(r); w=w[w>1e-13]; return float(-(w*np.log(w)).sum())
def MI(psi,n):
    t=psi.reshape([2]*n); S1=[];R1=[]
    for i in range(n):
        m=np.moveaxis(t,i,0).reshape(2,-1); S1.append(ent(m@m.conj().T))
    I={}
    for i,j in itertools.combinations(range(n),2):
        m=np.moveaxis(t,(i,j),(0,1)).reshape(4,-1); I[(i,j)]=max(S1[i]+S1[j]-ent(m@m.conj().T),1e-14)
    return I
def adj(edges,n):
    A={i:set() for i in range(n)}
    for a,b in edges: A[a].add(b);A[b].add(a)
    return A
def ncomp(edges,n):
    A=adj(edges,n);seen=set();c=0
    for s in range(n):
        if s in seen: continue
        c+=1;st=[s];seen.add(s)
        while st:
            u=st.pop()
            for v in A[u]:
                if v not in seen: seen.add(v);st.append(v)
    return c
def ring(n,c=1.0): return {tuple(sorted((i,(i+1)%n))):c for i in range(n)}
def allpairs(n): return list(itertools.combinations(range(n),2))
def summarize(J,n,th=0.3):
    m=max(J.values()); E=[p for p in J if J[p]/m>th]
    deg=np.bincount(np.array(E).ravel(),minlength=n) if E else np.zeros(n,int)
    return E,deg,ncomp(E,n)
def loop(n,J,model,h,f,iters=150,mix=0.5,tol=1e-7):
    pairs=allpairs(n);B=bits(n)
    for it in range(iters):
        I=MI(ground(build(n,J,model,h,B)),n); Jn=f(I)
        Jn={p:Jn.get(p,0.0) for p in pairs}
        d=max(abs(Jn[p]-J.get(p,0)) for p in pairs)
        J={p:(1-mix)*J.get(p,0)+mix*Jn[p] for p in pairs}
        if d<tol: break
    return J,it+1,d
