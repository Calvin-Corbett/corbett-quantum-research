"""
e26 (LITERATURE_OPEN Q2): stability map of the loop J -> k*I(J) at symmetric fixed points.
Stability of the spacetime loop at SYMMETRIC fixed points.
Each update is projected onto the lattice's symmetry (averaged over pair classes) to find the
symmetric fixed point; then the FULL (unsymmetrized) Jacobian there gives which symmetry-breaking
modes grow. Geometries: ring (n), torus LxW.
Usage: python3 e26.py <geom: ring12 | torus3x4 | torus4x4> h tau k [start_scale]
"""
import sys, time, numpy as np, scipy.sparse.linalg as sla
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from lib import bits, build, MI, allpairs

geom, h, tau, k = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
if geom.startswith('ring'):
    n = int(geom[4:]); L, W = 1, n
else:
    L, W = map(int, geom[5:].split('x')); n = L * W
B = bits(n); psi0 = np.ones(2**n, complex) / np.sqrt(2**n); pairs = allpairs(n); P = len(pairs)
pos = [divmod(i, W) for i in range(n)]

def disp(i, j):
    (r1, c1), (r2, c2) = pos[i], pos[j]
    dr = min(abs(r1 - r2), L - abs(r1 - r2)); dc = min(abs(c1 - c2), W - abs(c1 - c2))
    return (dr, dc)
def cls(i, j):
    dr, dc = disp(i, j)
    return tuple(sorted((dr, dc))) if L == W else (dr, dc)
classes = {}
for a, (i, j) in enumerate(pairs): classes.setdefault(cls(i, j), []).append(a)
link = np.array([1.0 if sum(disp(i, j)) == 1 else 0.0 for (i, j) in pairs])

def F(J):
    Jd = dict(zip(pairs, J))
    psi = sla.expm_multiply(-1j * tau * build(n, Jd, 'ising', h, B), psi0)
    I = MI(psi, n); return k * np.array([I[p] for p in pairs])
def sym(J):
    out = J.copy()
    for idx in classes.values(): out[idx] = J[idx].mean()
    return out

t0 = time.time()
J = link.copy() * (float(sys.argv[5]) if len(sys.argv) > 5 else 1.0)
for it in range(500):
    Jn = sym(F(J)); d = np.abs(Jn - J).max(); J = 0.7 * J + 0.3 * Jn
    if d < 1e-10: break
print(f"{geom} h={h} tau={tau} k={k}: symmetric fixed point, residual {d:.1e} after {it+1} iters ({time.time()-t0:.0f}s)")
for c, idx in sorted(classes.items()):
    print(f"  pair class (dr,dc)={c}: J = {J[idx[0]]:.5f}  ({len(idx)} pairs)")
if J[link == 1].max() < 1e-6:
    print("  -> symmetric state is vacuum (all links zero)."); sys.exit()
# check it is a fixed point of the UNsymmetrized map too
print(f"  unsymmetrized map residual at this point: {np.abs(F(J) - J).max():.1e}")

eps = 1e-5; DF = np.zeros((P, P)); t0 = time.time()
for a in range(P):
    e = np.zeros(P); e[a] = eps; DF[:, a] = (F(J + e) - F(J - e)) / (2 * eps)
print(f"  Jacobian {P}x{P} computed ({time.time()-t0:.0f}s)")
w, V = np.linalg.eig(DF)
lamG = 0.7 + 0.3 * w
o = np.argsort(-np.abs(lamG))
print(f"  damped-map |eigenvalues| top 6: {np.round(np.abs(lamG[o[:6]]), 4)}")
print(f"  DF eigenvalues (real part) top 6: {np.round(w[o[:6]].real, 4)}")
nu = int((np.abs(lamG) > 1 + 1e-6).sum())
print(f"  UNSTABLE modes: {nu} of {P}   (DF eigenvalue > 1 <=> mode grows)")
# leading mode as a picture on the nearest-neighbour links
v = V[:, o[0]].real; v = v / np.abs(v).max()
on = [(pairs[a], round(float(v[a]), 3)) for a in range(P) if link[a]]
print(f"  leading mode on nearest-neighbour links: {on}")
print(f"  leading mode largest weight off the links: {np.abs(v[link == 0]).max():.3f}")
if L > 1:
    hz = [v[a] for a, (i, j) in enumerate(pairs) if link[a] and disp(i, j) == (0, 1)]
    vt = [v[a] for a, (i, j) in enumerate(pairs) if link[a] and disp(i, j) == (1, 0)]
    print(f"  mode mean on row-direction links {np.mean(hz):+.3f}, column-direction links {np.mean(vt):+.3f}")
# (Jacobians not saved; rerun to regenerate)
