"""Quantum links (Hamma, Markopoulou et al. 2009 style), smallest honest version.
4 points, all 6 possible links. Each link is a qubit: |1> = link on, |0> = off.  One matter particle.
Total 4 (matter position, one-hot via a 4-dim register) x 2^6 (links) = 256 states.
H = -t * sum_ij n_ij (|i><j| + |j><i|)     matter can only hop along links that are ON
    + U * sum_ij n_ij                        each link costs energy
    - g * sum_ij X_ij                        links can quantum-flicker on/off
    + V * |0><0|                             a dip that holds the particle near point 0 (V<0)
Question: in the lowest-energy state, are links that touch the particle more 'on' than links
far from it? (Matter making space around itself.) Also: matter-geometry entanglement."""
import numpy as np, itertools
P=4; edges=list(itertools.combinations(range(P),2)); E=len(edges)
D=P*2**E
def idx(site,links): return site*2**E+links
def H(t,U,g,V):
    M=np.zeros((D,D))
    for s in range(P):
        for L in range(2**E):
            a=idx(s,L); on=[(L>>e)&1 for e in range(E)]
            M[a,a]+=U*sum(on)+(V if s==0 else 0)
            for e,(i,j) in enumerate(edges):
                M[a,idx(s,L^(1<<e))]+=-g
                if on[e] and s in (i,j):
                    o=j if s==i else i; M[a,idx(o,L)]+=-t
    return M
def analyze(psi):
    pr=np.abs(psi)**2
    pos=np.array([pr[s*2**E:(s+1)*2**E].sum() for s in range(P)])
    on=np.zeros(E)
    for s in range(P):
        for L in range(2**E):
            for e in range(E): on[e]+= pr[idx(s,L)]*((L>>e)&1)
    M=psi.reshape(P,2**E); r=M@M.conj().T; w=np.linalg.eigvalsh(r); w=w[w>1e-12]; S=float(-(w*np.log(w)).sum())
    return pos,on,S
print("t=1 (hopping), g=0.3 (link flicker), V=-2 (particle held near point 0)")
print("U(link cost) | where particle is (p0..p3) | links touching point 0 ON | other links ON | matter-geometry entanglement")
for U in [0.0,0.5,1.0,2.0,4.0]:
    w,v=np.linalg.eigh(H(1.0,U,0.3,-2.0)); pos,on,S=analyze(v[:,0])
    near=np.mean([on[e] for e,(i,j) in enumerate(edges) if 0 in (i,j)]); far=np.mean([on[e] for e,(i,j) in enumerate(edges) if 0 not in (i,j)])
    print(f"U={U:<4}| {np.round(pos,2)} | {near:.3f} | {far:.3f} | {S:.3f}")
print("\ncontrol: no particle-holding dip (V=0), U=1")
w,v=np.linalg.eigh(H(1.0,1.0,0.3,0.0)); pos,on,S=analyze(v[:,0]); print(np.round(pos,2), np.round(on,3), round(S,3))
print("control: no hopping (t=0), V=-2, U=1  (matter can't use links)")
w,v=np.linalg.eigh(H(0.0,1.0,0.3,-2.0)); pos,on,S=analyze(v[:,0]); print(np.round(pos,2), np.round(on,3), round(S,3))
