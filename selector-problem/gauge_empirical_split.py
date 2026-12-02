"""
Theorem GP (gauge/empirical split) -- exact verification.

Under A0-A5+R+A6 a selector is a conditioned local dilation, so all its
statistics are the comb with its record-resolved instrument inserted. GP
partitions the selector's structure into three layers and this script
separates them by explicit computation on one fixed average channel:

  Phi = completely depolarizing qubit channel D(rho) = I/2.

Four selectors with EXACTLY the same Phi (layer-1 control):
  PAULI  : records = which Pauli fired,  K_P = P/2
  MP_Z   : records = Z-basis outcome j,  K_{ij} = |i><j|/sqrt(2)
  MP_X   : same, X basis (records = X-basis outcome)
  MP_Z'  : MP_Z with the two sub-Kraus of each record mixed by a fixed
           2x2 unitary V -- same instrument {E_j}, different sub-branches
           (this is the GAUGE twin)

Multi-time protocol (exact enumeration): event1 -> record r1; measure X
-> m1; event2 -> record r2; measure Z -> m2.

  L1  average-channel control: pairwise trace distance between the four
      selectors' Phi                                    expect 0.000000
  L2  EMPIRICAL layer: record-resolved distributions differ across
      PAULI / MP_Z / MP_X                               expect > 0
      (records make the Kraus decomposition -- the pointer basis --
       an observable, not a convention)
  L3  GAUGE layer: MP_Z vs MP_Z' record-resolved distributions
                                                        expect 0.000000
  L4  gauge orbit is nontrivial: MP_Z vs MP_Z' SUB-BRANCH distributions
      (below record granularity)                        expect > 0
Seed-free; exact linear algebra.
"""
import numpy as np
from collections import defaultdict

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
TOL = 1e-12


def basis_vecs(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return [np.array([c, s], dtype=complex), np.array([-s, c], dtype=complex)]


def mp_decomp(theta, V=None):
    """measure-and-prepare in the theta basis; records = outcome j.
       Returns {record: [Kraus]}. V mixes the sub-Kraus within each record."""
    e = basis_vecs(theta)
    out = {}
    for j in (0, 1):
        Ks = [np.outer(e[i], e[j].conj()) / np.sqrt(2) for i in (0, 1)]
        if V is not None:
            Ks = [sum(V[k, i] * Ks[i] for i in (0, 1)) for k in (0, 1)]
        out[j] = Ks
    return out


PAULI = {p: [P / 2] for p, P in zip("IXYZ", (I2, X, Y, Z))}
MP_Z = mp_decomp(0.0)
MP_X = mp_decomp(np.pi / 2)
th = np.pi / 3
V = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]], dtype=complex)
MP_Zp = mp_decomp(0.0, V)
SELECTORS = {"PAULI": PAULI, "MP_Z": MP_Z, "MP_X": MP_X, "MP_Z'": MP_Zp}


def channel(dec, rho):
    return sum(K @ rho @ K.conj().T for Ks in dec.values() for K in Ks)


def proj(theta):
    e = basis_vecs(theta)
    return [np.outer(v, v.conj()) for v in e]


c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
psi = np.array([c8, s8], dtype=complex)
RHO0 = np.outer(psi, psi.conj())
MX, MZ = proj(np.pi / 2), proj(0.0)


def multitime(dec, subbranch=False):
    """exact P(r1, m1, r2, m2); if subbranch, labels include the Kraus index."""
    dist = defaultdict(float)
    def branches(rho):
        for r, Ks in dec.items():
            for idx, K in enumerate(Ks):
                out = K @ rho @ K.conj().T
                p = np.real(np.trace(out))
                if p > TOL:
                    yield ((r, idx) if subbranch else r), p, out / p
    for r1, p1, s1 in branches(RHO0):
        for m1 in (0, 1):
            q1 = np.real(np.trace(MX[m1] @ s1))
            if q1 < TOL:
                continue
            sa = MX[m1] @ s1 @ MX[m1] / q1
            for r2, p2, s2 in branches(sa):
                for m2 in (0, 1):
                    q2 = np.real(np.trace(MZ[m2] @ s2))
                    if q2 > TOL:
                        dist[(r1, m1, r2, m2)] += p1 * q1 * p2 * q2
    return dist


def tvd(d1, d2):
    keys = set(d1) | set(d2)
    return 0.5 * sum(abs(d1.get(k, 0.0) - d2.get(k, 0.0)) for k in keys)


def tdist(a, b):
    return 0.5 * np.abs(np.linalg.eigvalsh((a - b + (a - b).conj().T) / 2)).sum()


print("L1  average-channel control (all four selectors share Phi):")
names = list(SELECTORS)
worst = max(tdist(channel(SELECTORS[a], RHO0), channel(SELECTORS[b], RHO0))
            for a in names for b in names)
print(f"    max pairwise trace distance of Phi(rho0): {worst:.6f}")

D = {n: multitime(d) for n, d in SELECTORS.items()}
print("L2  EMPIRICAL layer -- record-resolved statistics (TVD):")
for a, b in (("PAULI", "MP_Z"), ("PAULI", "MP_X"), ("MP_Z", "MP_X")):
    print(f"    {a:>6} vs {b:<6}: {tvd(D[a], D[b]):.6f}")
print("L3  GAUGE layer -- MP_Z vs its Kraus-frame twin, record-resolved:")
print(f"    MP_Z vs MP_Z' : {tvd(D['MP_Z'], D["MP_Z'"]):.6f}")
S1, S2 = multitime(MP_Z, subbranch=True), multitime(MP_Zp, subbranch=True)
print("L4  gauge orbit nontrivial -- same pair, SUB-BRANCH resolved:")
print(f"    MP_Z vs MP_Z' : {tvd(S1, S2):.6f}")
print("\nRecord marginals of the first event (input-dependence is the signature;")
print("MP_Z and MP_X coincide at THIS input by accident of geometry -- the")
print("multi-time record statistics separate them, see L2):")
for n in names:
    m = defaultdict(float)
    for (r1, _, _, _), p in D[n].items():
        m[r1] += p
    print(f"    {n:>6}: " + "  ".join(f"{k}:{v:.4f}" for k, v in sorted(m.items(), key=str)))
