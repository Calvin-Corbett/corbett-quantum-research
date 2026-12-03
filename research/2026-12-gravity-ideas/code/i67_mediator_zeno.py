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

print("i67_mediator_zeno:", "ALL PASS" if ok else "FAILURES")
sys.exit(0 if ok else 1)
