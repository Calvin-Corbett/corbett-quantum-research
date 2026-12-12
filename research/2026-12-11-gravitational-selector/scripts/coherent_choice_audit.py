"""Coherent choice of two instruments, Bell-reference test and scalar controls.
Standalone synthetic audit. Python with NumPy, SciPy and mpmath.
"""
import sys
import numpy as np
import scipy
from scipy.linalg import null_space
from scipy.optimize import linprog
import mpmath as mp

if not __debug__:
    raise RuntimeError("Assertions required")
I = np.eye(2)
X, Y, Z = I[::-1], np.array([[0,-1j],[1j,0]]), np.diag([1,-1])
P = np.array([X,Y,Z])
z = np.array([0.,0.,1.])
sign = (-1,1)
rng = np.random.default_rng(20261211)


def close(x, y, tol=3e-12):
    assert np.max(np.abs(np.subtract(x,y))) < tol, (x,y)


def dagger(A):
    return A.conj().T


def effect(v):
    return (I+np.einsum("i,ijk->jk",v,P))/2


def bra(v):
    # S analyzer is transposed relative to marker convention.
    return np.linalg.eigh(effect(v).T)[1][:,-1].conj()


def design(a,b):
    h = 25/27
    L,M = np.hypot(a,h+b),np.hypot(a,h-b)
    mu = ((h+b)/L+(h-b)/M)/2
    c,delta = (L-M)/2,(L+M)/2-1
    phi = np.arange(3)*2*np.pi/3 if b else np.zeros(3)
    m = np.array([[a*np.cos(p),a*np.sin(p),b] for p in phi])
    axes = np.array([(h*z+u*v)/np.linalg.norm(h*z+u*v) for v in m for u in sign])
    def f(n):
        g = m@n
        lo,hi = max(max(-1-c-g),max(-1+c+g)),min(min(1+c-g),min(1-c+g))
        assert lo <= hi+1e-13
        return np.clip(h*n[2],lo,hi)
    close(f(z),h)
    close(axes.mean(axis=0),mu*z)
    F = np.array([f(n) for n in axes])
    close(mu*h-F.mean(),delta)
    g = b*mu
    for j in sign:
        w = (mu*h-delta/2+j*c)/(1+j*g)
        t = delta/(2*(1+j*g))
        for H,s in [(H,s) for H in sign for s in sign]:
            e,r = H*s,j*s
            probs = (1+e*r*c+H*F+j*(axes@m.T).T)/8
            assert probs.min() > -1e-13
            close(probs.mean(axis=1),(1+j*g)*(1+H*(w-t))/8)
            pB = mu*(1+e*r*c+H*h+j*b)/8+(1-mu)*(1+e*r*c)/8
            close(pB,(1+j*g)*(1+H*(w+t))/8)
    return mu,axes,m,delta,c


def open_flags(mu,axes,marker,delta,c):
    # Literal flag rows with all r, s and E. Compare with marker operations.
    h = 25/27
    for m in marker:
        for r in sign:
            R = effect(r*m)
            for s in sign:
                Hs = np.array(sign)
                g = marker@axes.T
                lo = np.maximum((-1-c-g).max(axis=0),(-1+c+g).max(axis=0))
                hi = np.minimum((1+c-g).min(axis=0),(1-c+g).min(axis=0))
                f = np.clip(h*axes[:,2],lo,hi)
                A = np.stack([bra(s*n) for n in axes])/np.sqrt(6)
                B = np.vstack([np.sqrt(mu)*bra(s*z),np.sqrt((1-mu)/2)*I])
                # The non-reported true Z in the random branch still exists.
                def table(e):
                    PA = (1+e*r*c+e*s*f+r*s*(axes@m))/48
                    PB = np.array([(1+e*r*c+e*u*h+r*u*m[2])/8 for u in (s,1,-1)])
                    return PA,PB*np.array([mu,(1-mu)/2,(1-mu)/2])
                for idx,W in enumerate([A,B]):
                    rows = np.stack([table(H*s)[idx] for H in Hs])
                    assert rows.min() >= -1e-13
                    actual = np.einsum('fi,ij,fj->f',W.conj(),R,W)/2
                    close(rows.sum(axis=0),actual)
                    j = s*r
                    for H,row in zip(Hs,rows):
                        close(row.sum(),(1+j*mu*m[2]+H*(j*c+mu*h-(1-idx)*delta))/8)
    print("all open fine-path probabilities matched")


def dilation(mu,axes,marker):
    # Retain the fine paths: rows label the environment. Columns are S inputs.
    blocks = []
    worst = 0.
    for s in sign:
        A = np.stack([bra(s*n) for n in axes])/np.sqrt(6)
        B = np.zeros_like(A)
        B[0] = np.sqrt(mu)*bra(s*z)
        B[1:3] = np.sqrt((1-mu)/2)*I
        D = np.diag(np.sqrt((1+s*mu*np.array([1,-1]))/2))
        def align(K):
            Q = K@np.linalg.inv(D)
            U = dagger(np.column_stack((Q,null_space(dagger(Q)))))
            close(U@dagger(U),np.eye(6))
            close(dagger(K)@K,D@D)
            return U@K
        UA,UB = align(A),align(B)
        worst = max(worst,np.max(abs(UA-UB)))
        close(UA,UB)
        blocks.append([A,B,UA,UB])
    A,B,UA,UB = map(np.vstack,zip(*blocks))
    for W in [A,B,UA,UB]:
        close(dagger(W)@W,I)
    # Full marked |+> input and explicit arbitrary entangled inputs.
    # Label B=+ (index 0), A=-. Tags either overlap or retain arm information.
    for trial in range(25):
        if trial == 0:
            psi = I/np.sqrt(2)
        else:
            psi = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
            psi /= np.linalg.norm(psi)
        for v in [0.,.83,.999999,1.]:
            tags = np.array([[1.,0.],[v,np.sqrt(1-v*v)]])
            amps = np.stack([(UB@psi).reshape(2,6,2),(UA@psi).reshape(2,6,2)])
            joint = np.einsum("usfm,uk->usfmk",amps,tags)/np.sqrt(2)
            # Trace out path, M and tag. U is C alone, or the logical |00>,|11> of C,R.
            reduced = np.einsum("usfmk,vsfmk->uv",joint,joint.conj())
            close(reduced,(I+v*X)/2)
            # Every s, r herald must retain the same control state.
            for j,s in enumerate(sign):
                for r in sign:
                    R = effect(r*marker[0])
                    state = np.einsum("ufmk,vfnk,nm->uv",joint[:,j],joint[:,j].conj(),R)
                    close(state,np.trace(state)*reduced)
                    if trial==0:
                        close(np.trace(state),(1+r*s*mu*marker[0,2])/4)
    # Direct check of tracing a private arm copy and coherent uncopy.
    bell = np.eye(2).reshape(4)/np.sqrt(2)
    tag = np.kron(bell,I[:,0])
    copier = np.eye(8)[[0,1,2,3,5,4,7,6]]
    written = copier@tag
    reduced = written.reshape(4,2)@written.reshape(4,2).T
    close(reduced,np.diag([.5,0,0,.5]))
    close(copier@written,tag)
    print("aligned dilation max discrepancy",worst,"input/tag checks",25*4)
    # Different unitaries on fine flags can change interference without changing effects.
    raw = np.trace(dagger(A)@B)/2
    assert abs(raw) < .99
    print("example unaligned visibility",abs(raw))


def cycle(N,v):
    # Even N, closure through minus the first outcome, unbiased visible marginals.
    theta = np.arange(N+1)*np.pi/N
    edges = np.cos(theta[:-1])*np.cos(theta[1:])+v*np.sin(theta[:-1])*np.sin(theta[1:])
    cost = np.sum(1-edges)/2
    close(cost,N*np.sin(np.pi/(2*N))**2+(1-v)*N*np.cos(np.pi/N)/4)
    return cost


def ladder(v,k):
    # 2k+1 interior points including the midpoint, giving 2k+2 edges.
    D = np.sqrt(1-v*v)
    u = np.arange(k,-k-1,-1)*np.arctanh(D)
    x,y = np.r_[1.,np.tanh(u),-1.],np.r_[0.,1/np.cosh(u),0.]
    cost = np.sum(1-x[:-1]*x[1:]-v*y[:-1]*y[1:])/2
    close(cost,D+(1-D)*(1-np.tanh(k*np.arctanh(D))),2e-10)
    return cost


def ns_control(w,t,v,n=5000):
    # Conditional on r,s, mix two possibly post-quantum boxes H=+,-.
    # A reflected Y convention includes all 3D projective axes.
    a,b = rng.normal(size=(2,n,3))
    a /= np.linalg.norm(a,axis=1)[:,None]
    b /= np.linalg.norm(b,axis=1)[:,None]
    a[:3],b[:3] = [z,z,-z],[z,-z,z]
    a[3],b[3] = [1,0,0],[v,0,-np.sqrt(1-v*v)]
    K = a[:,2]*b[:,2]+v*np.sum(a[:,:2]*b[:,:2],axis=1)
    pr = np.array([(1-w)/2,(1+w)/2])[:,None]
    q = np.array([-t,t])[:,None]/(2*pr)
    U,V = q*a[:,2],q*b[:,2]
    lo,hi = abs(U+V)-1,1-abs(U-V)
    low,high = (pr*lo).sum(axis=0),(pr*hi).sum(axis=0)
    assert min(np.min(K-low),np.min(high-K)) > -1e-12
    alpha = np.divide(K-low,high-low,out=np.zeros_like(K),where=high-low>1e-14)
    cond = lo+np.clip(alpha,0,1)*(hi-lo)
    for i in sign:
        for j in sign:
            table = (1+i*U+j*V+i*j*cond)/4
            assert table.min() > -2e-12
            close((pr*table).sum(axis=0),(1+i*j*K)/4)
    close((pr*U).sum(axis=0),0)
    close((pr*V).sum(axis=0),0)
    close((pr*q*np.array([[-1],[1]])).sum(),t)


def lp_bias(N,v,w):
    # Optimize conditional Z bias from all cross pairs, free H-conditional correlations.
    # Variables: unnormalized means E[1_{H=+} A_i], then Y_{ij}=E[1_{H=+} A_i B_j].
    # Negative group follows by subtraction from observed tables.
    from scipy.sparse import lil_matrix
    x = np.arange(N)*np.pi/N
    pairs = [(i,j) for i in range(0,N,2) for j in range(1,N,2)]
    G = lil_matrix((8*len(pairs),N+len(pairs)))
    rhs = []
    p = (1+w)/2
    for k,(i,j) in enumerate(pairs):
        K = np.cos(x[i])*np.cos(x[j])+v*np.sin(x[i])*np.sin(x[j])
        for l in sign:
            for r in sign:
                for group in sign:
                    row = len(rhs)
                    G[row,i],G[row,j],G[row,N+k] = -group*l,-group*r,-group*l*r
                    rhs.append(p if group==1 else 1-p+l*r*K)
    obj = np.zeros(G.shape[1])
    obj[0] = -2
    res = linprog(obj,A_ub=G.tocsr(),b_ub=rhs,bounds=(None,None),method="highs")
    assert res.success, res.message
    return -res.fun


def single_control(w,t):
    axes = rng.normal(size=(1000,3))
    axes /= np.linalg.norm(axes,axis=1)[:,None]
    axes[:3] = np.eye(3)
    for v in [0.,.7,1.]:
        x = v*axes[:,0]
        avg = np.zeros_like(x)
        for H in sign:
            q = H*t/(1+H*w)
            mean = x+q*axes[:,2]*(1-abs(x))
            assert max(abs(mean)) <= 1+1e-13
            close(mean[2],q)
            avg += (1+H*w)*mean/2
        close(avg,x)


def leakage(N,v,t):
    cost = cycle(N,v)
    # Late analyzers independently replace a missing bit with a fair bit.
    # The reference bias and the edge correlations are attenuated differently.
    root = N/(t+np.sqrt(t*t+N*(N-2*cost)))
    def margin(p):
        return p*t-(p*p*cost+(1-p*p)*N/2)
    close(margin(root),0)
    assert margin(1)>0>margin(root-.00001)
    print("N",N,"V",v,"margin",margin(1),"late efficiency needed >",root)
    # Compute the same mismatch cost from two-qubit operators and an explicit tag.
    tag = np.array([[1.,0.],[v,np.sqrt(1-v*v)]])
    psi = np.zeros((2,2,2))
    psi[0,0],psi[1,1] = tag/np.sqrt(2)
    rho = psi.reshape(4,2)@psi.reshape(4,2).T
    angles = np.arange(N+1)*np.pi/N
    obs = np.cos(angles)[:,None,None]*Z+np.sin(angles)[:,None,None]*X
    corr = np.einsum('ijkl,nki,nlj->n',rho.reshape(2,2,2,2),obs[:-1],obs[1:])
    close(np.sum(1-corr)/2,cost)
    assert margin((1+root)/2)>0


def certify(a,b):
    # High precision cross-check including strict inequalities near boundary.
    mp.mp.dps = 70
    A,B,h = mp.mpf(a),mp.mpf(b),mp.mpf(25)/27
    L,M = mp.sqrt(A*A+(h+B)**2),mp.sqrt(A*A+(h-B)**2)
    d = (L+M)/2-1
    g = B*((h+B)/L+(h-B)/M)/2
    bias = d/(2*(1-g))
    n = 4
    while n*mp.sin(mp.pi/(2*n))**2 >= bias:
        n += 2
    print("target bias",mp.nstr(bias,16),"limiting V",mp.nstr(mp.sqrt(1-bias**2),16))
    print("equal steps first even N",n,"previous and current",
          *[mp.nstr(k*mp.sin(mp.pi/(2*k))**2,16) for k in [n-2,n]])
    return n,float(bias)


print("Python",sys.version.split()[0],"NumPy",np.__version__,"SciPy",scipy.__version__,
      "mpmath",mp.__version__,"seed 20261211")
for name,a,b in [("original",1/3,.5),("X variant",1.,0.)]:
    print(name)
    mu,axes,marker,delta,c = design(a,b)
    print("mu",mu,"delta",delta,"c",c)
    open_flags(mu,axes,marker,delta,c)
    dilation(mu,axes,marker)
    N,target = certify(mp.mpf(1)/3 if b else 1,mp.mpf(b))
    assert cycle(N-2,1) >= target > cycle(N,1)
    leakage(2*N,1. if b else .99,target)
    for j in sign:
        w = (mu*25/27-delta/2+j*c)/(1+j*b*mu)
        t = delta/(2*(1+j*b*mu))
        assert t <= 1-abs(w)
        vmax = np.sqrt(1-t*t)
        vq = sum(np.sqrt((1+H*w)**2-t*t) for H in sign)/2
        print("rs",j,"w",w,"t",t,"V quantum",vq,"V nonsignaling",vmax)
        single_control(w,t)
        for v in [0.,.5,vmax-.0001,vmax]:
            ns_control(w,t,v)
        if j == -1:
            close(t,target)
            for v in ([.999998,.999999] if b else [.985,.99]):
                k = int(np.ceil(6/np.arctanh(np.sqrt(1-v*v))))
                cost = ladder(v,k)
                print("ladder V",v,"edges",2*k+2,"cost",cost)
                assert cost < target
            for v in [1.,.99,.9]:
                val = lp_bias(14,v,w)
                assert val <= min(cycle(14,v),1-w)+1e-8
                assert val >= min(np.sqrt(1-v*v),1-w)-1e-8
                if v == 1:
                    close(val,cycle(14,v),1e-8)
                print("7x7 setting LP V",v,"maximum bias",val)
    if not b:
        print("X variant 28 edges cost at V=.99",cycle(28,.99))
        assert cycle(28,.99)<target
print("all checks passed")

