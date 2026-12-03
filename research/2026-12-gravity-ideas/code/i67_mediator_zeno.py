"""
I67 follow-up: does fast, complete monitoring of a mediator G stop it entangling A and B
when the A-G and B-G couplings act SIMULTANEOUSLY (continuum, not a circuit)?

Model (qubits A, G, B):  H = g (Z_A Z_G + Y_G Z_B),  input |+>|+>|+>,  g = 1.
G is continuously dephased at rate gamma in basis X, Y or Z (complete records in that basis
in the strong-monitoring limit).  Entanglement: negativity of rho_AB.

Exact algebra (sympy): [Z_A Z_G, Y_G Z_B] = -2i Z_A X_G Z_B.  Its G-part X_G is diagonal in the
X record basis (survives the Zeno projection) and off-diagonal in the Y and Z bases.

FLOAT checks (regression evidence, not proof), each must hold or the script exits non-zero:
  C1  gamma = 0: max negativity 1/2                                  [coupling entangles]
  C2  X-basis records: max negativity at gamma = 64 and 256 equals the Zeno-limit value from
      second-order adiabatic elimination (~0.1036) within 0.005      [does NOT vanish]
  C3  Y- and Z-basis records, gamma = 256: max negativity < 1e-6     [control: vanishes]
  C4  commuting couplings H = g(Z_A Z_G + Z_G Z_B), X records, gamma in {0, 4, 64}:
      negativity < 1e-9                                              [control: Ganardi et al.'s
      "classical interaction" (commuting) never entangles]
  C5  G's coherence in the X record basis (norm of the off-diagonal block of rho_AGB,
      after the initial transient) times gamma is within [0.9, 1.2] at gamma = 64, 256:
      G is classical up to O(1/gamma)                                [G becomes classical]
Time windows scale with gamma (T = 4 gamma) because the surviving effect is second order,
rate ~ g^2/gamma.

Mechanism known: Zeno dynamics / strong-damping limits, Facchi & Pascazio PRL 89, 080401 (2002);
Burgarth, Facchi, Nakazato, Pascazio & Yuasa, Quantum 3, 152 (2019). Commuting couplings as
"classical interactions": Ganardi et al., PRX Quantum 5, 010318 (2024), arXiv:2303.12428.
No novelty claimed.
"""
import sys
import numpy as np
import sympy as sp
from scipy.linalg import expm, pinv

I = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0, -1.0]).astype(complex)


def k(a, g, b):
    return np.kron(np.kron(a, g), b)


def liou(H, Ls):
    d = H.shape[0]
    Id = np.eye(d)
    L = -1j * (np.kron(H, Id) - np.kron(Id, H.T))
    for C in Ls:
        CC = C.conj().T @ C
        L = L + np.kron(C, C.conj()) - 0.5 * np.kron(CC, Id) - 0.5 * np.kron(Id, CC.T)
    return L


def neg(rho8):
    r = rho8.reshape(2, 2, 2, 2, 2, 2)
    rab = np.einsum("agbcgd->abcd", r).reshape(4, 4)
    pt = rab.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    ev = np.linalg.eigvalsh((pt + pt.conj().T) / 2)
    return -ev[ev < 0].sum()


plus = np.array([1, 1]) / np.sqrt(2)
psi = np.kron(np.kron(plus, plus), plus)
rho0 = np.outer(psi, psi).astype(complex)
H = k(Z, Z, I) + k(I, Y, Z)
Hc = k(Z, Z, I) + k(I, Z, Z)
bases = {"X": X, "Y": Y, "Z": Z}


def run(Hm, B, gam, n=4000, track_coh=False):
    T = max(20.0, 4.0 * gam)
    L = liou(Hm, [np.sqrt(gam / 2) * k(I, B, I)])
    P = expm(L * T / n)
    v = rho0.reshape(-1)
    m, coh = 0.0, 0.0
    Hd = k(I, np.array([[1, 1], [1, -1]]) / np.sqrt(2), I)
    for i in range(n):
        v = P @ v
        m = max(m, neg(v.reshape(8, 8)))
        if track_coh and i > n // 100:
            r = (Hd @ v.reshape(8, 8) @ Hd).reshape(2, 2, 2, 2, 2, 2)
            coh = max(coh, np.linalg.norm(r[:, 0, :, :, 1, :]))
    return m, coh


ok = True
# exact algebra
sZ, sY, sX, sI = (sp.Matrix(M) for M in ([[1, 0], [0, -1]], [[0, -sp.I], [sp.I, 0]],
                                          [[0, 1], [1, 0]], [[1, 0], [0, 1]]))
kp = lambda a, g, b: sp.kronecker_product(sp.kronecker_product(a, g), b)
comm = kp(sZ, sZ, sI) * kp(sI, sY, sZ) - kp(sI, sY, sZ) * kp(sZ, sZ, sI)
alg = sp.simplify(comm + 2 * sp.I * kp(sZ, sX, sZ)) == sp.zeros(8, 8)
print("A0  [Z_A Z_G, Y_G Z_B] = -2i Z_A X_G Z_B:", alg)
ok &= alg

m0, _ = run(H, X, 0.0)
print("C1  gamma=0 max negativity: %.6f" % m0)
ok &= abs(m0 - 0.5) < 1e-6

# Zeno-limit value by second-order adiabatic elimination (X records)
L1 = liou(H, [])
L0 = liou(0 * H, [np.sqrt(0.5) * k(I, X, I)])
Pz = expm(L0 * 200.0)
Qz = np.eye(64) - Pz
Leff = -Pz @ L1 @ Qz @ pinv(Qz @ L0 @ Qz) @ Qz @ L1 @ Pz
U = expm(Leff * 0.01)
w = Pz @ rho0.reshape(-1)
mz = 0.0
for _ in range(2000):
    w = U @ w
    mz = max(mz, neg(w.reshape(8, 8)))
print("    Zeno-limit (effective generator) max negativity: %.4f" % mz)
for gam in (64.0, 256.0):
    m, coh = run(H, X, gam, track_coh=True)
    print("C2  X records gamma=%g: max neg %.4f ; C5 gamma*coherence %.3f" % (gam, m, gam * coh))
    ok &= abs(m - mz) < 0.005 and mz > 0.05
    ok &= 0.9 <= gam * coh <= 1.2
for b in ("Y", "Z"):
    m, _ = run(H, bases[b], 256.0)
    print("C3  %s records gamma=256: max neg %.2e" % (b, m))
    ok &= m < 1e-6
for gam in (0.0, 4.0, 64.0):
    m, _ = run(Hc, X, gam)
    print("C4  commuting couplings, X records, gamma=%g: max neg %.2e" % (gam, m))
    ok &= m < 1e-9

# C6  Structure of the Zeno-limit generator. On G-diagonal states it equals
#     P L1 P + (2/gamma) sum_{g != g'} D[K_{g'g} (x) |g'><g|],  K_{g'g} = (H in record basis)_{g'g}
#     = A_{g'g} + B_{g'g}. Checked for X, Y, Z records (relative residual < 1e-10).
def Dm(C):
    d = C.shape[0]
    Id = np.eye(d)
    CC = C.conj().T @ C
    return np.kron(C, C.conj()) - 0.5 * np.kron(CC, Id) - 0.5 * np.kron(Id, CC.T)


Sbas = {"X": np.array([[1, 1], [1, -1]]) / np.sqrt(2), "Z": np.eye(2),
        "Y": np.array([[1, 1], [1j, -1j]]) / np.sqrt(2)}
for bname, Bop in bases.items():
    L0b = liou(0 * H, [np.sqrt(0.5) * k(I, Bop, I)])
    Pb = expm(L0b * 200.0)
    Qb = np.eye(64) - Pb
    Lb = -Pb @ L1 @ Qb @ pinv(Qb @ L0b @ Qb) @ Qb @ L1 @ Pb + Pb @ L1 @ Pb
    V = k(I, Sbas[bname], I)
    Hr = (V.conj().T @ H @ V).reshape(2, 2, 2, 2, 2, 2)
    Lc = np.zeros_like(Lb)
    for g in range(2):
        for gp in range(2):
            if g == gp:
                continue
            Kf = np.zeros((8, 8), complex)
            for a in range(2):
                for b in range(2):
                    for a2 in range(2):
                        for b2 in range(2):
                            Kf[a * 4 + gp * 2 + b, a2 * 4 + g * 2 + b2] = Hr[a, gp, b, a2, g, b2]
            Lc = Lc + 2.0 * Pb @ Dm(V @ Kf @ V.conj().T) @ Pb
    Lc = Lc + Pb @ L1 @ Pb
    res = np.linalg.norm(Lb - Lc) / np.linalg.norm(Lb)
    print("C6  %s records: Zeno generator = P L1 P + 2 sum D[K_g'g], relative residual %.1e" % (bname, res))
    ok &= res < 1e-10

# C7  Sufficient condition "no shared transitions": qutrit G, NON-commuting couplings on
#     disjoint transitions (A drives 0<->1, B drives 1<->2), records in G's level basis.
#     Entangling when unmonitored; no entanglement once monitored.
I3 = np.eye(3)


def k3(a, g, b):
    return np.kron(np.kron(a, g), b)


def trans(i, j, ph):
    m = np.zeros((3, 3), complex)
    m[i, j] = np.exp(1j * ph)
    m[j, i] = np.exp(-1j * ph)
    return m


def neg3(rho):
    r = rho.reshape(2, 3, 2, 2, 3, 2)
    rab = np.einsum("agbcgd->abcd", r).reshape(4, 4)
    pt = rab.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    ev = np.linalg.eigvalsh((pt + pt.conj().T) / 2)
    return -ev[ev < 0].sum()


H3a, H3b = k3(Z, trans(0, 1, 0), I), k3(I, trans(1, 2, np.pi / 2), Z)
H3 = H3a + H3b
noncomm = np.linalg.norm(H3a @ H3b - H3b @ H3a)
psi3 = np.kron(np.kron(plus, np.ones(3) / np.sqrt(3)), plus)
rho3 = np.outer(psi3, psi3.conj())
m3 = {}
for gam in (0.0, 64.0, 256.0):
    Ls = [np.sqrt(gam) * k3(I, np.diag(v).astype(complex), I) for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1])]
    L3 = liou(H3, Ls)
    T = max(20.0, 4.0 * gam)
    P3 = expm(L3 * T / 3000)
    v = rho3.reshape(-1)
    m = 0.0
    for _ in range(3000):
        v = P3 @ v
        m = max(m, neg3(v.reshape(12, 12)))
    m3[gam] = m
print("C7  disjoint transitions, ||[H_AG,H_BG]|| = %.2f: max neg gamma=0 %.4f, 64 %.1e, 256 %.1e"
      % (noncomm, m3[0.0], m3[64.0], m3[256.0]))
ok &= noncomm > 1 and m3[0.0] > 0.05 and m3[64.0] < 1e-9 and m3[256.0] < 1e-9

# C8/C9  Finite monitoring rates are model-dependent (Proposition Z is a limit statement).
def minpt3(rho):
    r = rho.reshape(2, 3, 2, 2, 3, 2)
    rab = np.einsum("agbcgd->abcd", r).reshape(4, 4)
    pt = rab.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return np.linalg.eigvalsh((pt + pt.conj().T) / 2)[0]


def minpt2(r8):
    r = r8.reshape(2, 2, 2, 2, 2, 2)
    rab = np.einsum("agbcgd->abcd", r).reshape(4, 4)
    pt = rab.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return np.linalg.eigvalsh((pt + pt.conj().T) / 2)[0]


def worst(Lsup, v0, fn, dim, grids):
    v, w = v0.copy(), 1.0
    for T, n in grids:
        Pm = expm(Lsup * T / n)
        for _ in range(n):
            v = Pm @ v
            w = min(w, fn(v.reshape(dim, dim)))
    return w


# C8 qutrit disjoint transitions: entangled at gamma = 0.30, never (incl. early times) at 0.40
grids3 = [(0.5, 5000), (2.0, 4000), (120.0, 12000)]
w30 = worst(liou(H3, [np.sqrt(0.30) * k3(I, np.diag(v).astype(complex), I)
                      for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1])]), rho3.reshape(-1), minpt3, 12, grids3)
w40 = worst(liou(H3, [np.sqrt(0.40) * k3(I, np.diag(v).astype(complex), I)
                      for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1])]), rho3.reshape(-1), minpt3, 12, grids3)
print("C8  qutrit disjoint: min PT eigenvalue gamma=0.30: %.2e ; gamma=0.40: %.2e  (threshold ~0.380)"
      % (w30, w40))
ok &= w30 < -1e-3 and w40 > -1e-12
# C9 qubit, Z records (no shared transition; A's coupling diagonal): early-time transient
#    entanglement persists at gamma = 64, although the Zeno limit is separable (Prop. Z)
w64 = worst(liou(H, [np.sqrt(64.0 / 2) * k(I, Z, I)]), rho0.reshape(-1), minpt2, 8,
            [(2.0, 4000), (512.0, 20000)])
print("C9  qubit Z records gamma=64: min PT eigenvalue %.2e (< 0: transient entanglement)" % w64)
ok &= w64 < -1e-12

# C10 Monotonicity evidence (float, not proof): qutrit model, gamma on a grid in [0.38, 8],
#     fine early-time grid; min PT eigenvalue over t in (0, 60] must stay >= -1e-12 for all.
#     Control: gamma = 0.36 (below gamma_c) must go clearly negative with the same routine.
def scan_min(gam):
    Lg = liou(H3, [np.sqrt(gam) * k3(I, np.diag(v).astype(complex), I)
                   for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1])])
    return worst(Lg, rho3.reshape(-1), minpt3, 12, [(0.5, 1000), (2.0, 1000), (60.0, 3000)])


gscan = sorted(set([0.38, 0.385, 0.39, 0.4, 0.42, 0.45, 0.5, 0.6, 0.7, 0.8, 1.0, 1.2, 1.5,
                    2.0, 3.0, 4.0, 6.0, 8.0]))
mins = {g: scan_min(g) for g in gscan}
ctrl = scan_min(0.36)
worst_scan = min(mins.values())
print("C10 gamma scan [0.38, 8] (%d values): worst min PT eigenvalue %.2e ; control gamma=0.36: %.2e"
      % (len(gscan), worst_scan, ctrl))
ok &= worst_scan > -1e-12 and ctrl < -1e-4

# C11 committed bisection for gamma_c := sup{gamma : entangled at some t} (float).
lo_g, hi_g = 0.36, 0.38
for _ in range(14):
    mid_g = 0.5 * (lo_g + hi_g)
    if scan_min(mid_g) < -1e-12:
        lo_g = mid_g
    else:
        hi_g = mid_g
print("C11 bisection: gamma_c in [%.5f, %.5f]" % (lo_g, hi_g))
ok &= 0.379 < lo_g < hi_g < 0.381

print("i67_mediator_zeno:", "ALL PASS" if ok else "FAILURES")
sys.exit(0 if ok else 1)
