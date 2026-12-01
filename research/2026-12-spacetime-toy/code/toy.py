import numpy as np, scipy.linalg as la, itertools, sys
np.set_printoptions(precision=3, suppress=True, linewidth=140)
n = 8; D = 2**n
X = np.array([[0,1],[1,0]],complex); Y = np.array([[0,-1j],[1j,0]]); Z = np.diag([1.,-1]).astype(complex); I2 = np.eye(2)
def op(o, i):
    m = np.array([[1]],complex)
    for k in range(n): m = np.kron(m, o if k == i else I2)
    return m
P = {(a,i): op(o,i) for a,o in zip('XYZ',(X,Y,Z)) for i in range(n)}
pairs = list(itertools.combinations(range(n),2))
HH = {p: sum(P[(a,p[0])]@P[(a,p[1])] for a in 'XYZ') for p in pairs}
HX = sum(P[('X',i)] for i in range(n))
def H(J, h): return sum(J[p]*HH[p] for p in pairs) + h*HX
def ent(rho):
    w = np.linalg.eigvalsh(rho); w = w[w>1e-12]; return -(w*np.log(w)).sum()
def rdm(psi, keep):
    t = psi.reshape([2]*n); other = [k for k in range(n) if k not in keep]
    t = np.transpose(t, list(keep)+other).reshape(2**len(keep), -1); return t@t.conj().T
def MI(psi):
    S1 = [ent(rdm(psi,[i])) for i in range(n)]
    return {p: max(S1[p[0]]+S1[p[1]]-ent(rdm(psi,list(p))),1e-12) for p in pairs}
def ground(J,h):
    w,v = la.eigh(H(J,h)); return v[:,0]

print("=== RUN 1: self-consistency loop  J_ij <- I(i:j)/I_max  (wave builds network, network sets couplings) ===")
for h in [0.0, 0.5, 1.0]:
    for seed in range(3):
        rng = np.random.default_rng(seed); J = {p: rng.uniform(0.1,1) for p in pairs}
        hist=[]
        for it in range(60):
            psi = ground(J,h); I = MI(psi); m = max(I.values())
            Jn = {p: I[p]/m for p in pairs}
            delta = max(abs(Jn[p]-J[p]) for p in pairs); hist.append(delta)
            J = {p: 0.5*J[p]+0.5*Jn[p] for p in pairs}
            if delta < 1e-6: break
        strong = [p for p in pairs if J[p] > 0.1]
        deg = np.bincount(np.array(strong).ravel(), minlength=n) if strong else np.zeros(n,int)
        print(f"h={h} seed={seed} iters={it+1} final_dJ={delta:.1e} edges(J>0.1)={len(strong)}/{len(pairs)} degrees={deg} edges={strong}")
