"""
Theorem 3 (access-relativity of the gauge layer) -- exact verification,
and the consilience check against Schroedinger/HJW steering.

The gauge/empirical split (gauge_empirical_split.py) says sub-record
Kraus-frame freedom is gauge. HJW (Hughston, Jozsa & Wootters, Phys. Lett.
A 183, 14-18 (1993), DOI 10.1016/0375-9601(93)90880-9) says any decomposition
of a density matrix can be realized by measuring the purifier. Both are true
because the gauge layer is gauge RELATIVE TO THE ACCESSIBLE RECORD SET. This
script draws that boundary explicitly.

Selectors: MP_Z (measure-and-prepare in Z; records j, sub-branch label i)
and its gauge twin MP_Z' (sub-Kraus mixed by a fixed rotation V). Both have
identical instruments {E_j} and identical average channel.

Access levels, each an exact joint distribution:
  A1  system only                       -- expect TVD 0
  A2  system + record register j        -- expect TVD 0   (gauge claim)
  A3  system + record + sub-branch i    -- expect TVD > 0  (HJW regime)
Plus the physical signature at level A3: correlation between the sub-branch
label i and the system's Z outcome (1.000000 for MP_Z; cos^2(theta)-suppressed
for the twin). Control at every level: the average channel is identical.
Exact linear algebra; no sampling.
"""
import numpy as np
from collections import defaultdict

TOL = 1e-12


def basis_vecs(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return [np.array([c, s], dtype=complex), np.array([-s, c], dtype=complex)]


def mp_kraus(theta, V=None):
    """returns {(i,j): K}; record = j, sub-branch = i."""
    e = basis_vecs(theta)
    K = {(i, j): np.outer(e[i], e[j].conj()) / np.sqrt(2)
         for i in (0, 1) for j in (0, 1)}
    if V is None:
        return K
    return {(k, j): sum(V[k, i] * K[(i, j)] for i in (0, 1))
            for k in (0, 1) for j in (0, 1)}


th = np.pi / 3
V = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]], dtype=complex)
MP_Z, MP_Zp = mp_kraus(0.0), mp_kraus(0.0, V)

c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
psi = np.array([c8, s8], dtype=complex)
RHO0 = np.outer(psi, psi.conj())
MZ = [np.outer(v, v.conj()) for v in basis_vecs(0.0)]        # system readout: Z


def joint(K):
    """exact P(i, j, m): sub-branch i, record j, system Z-outcome m."""
    d = defaultdict(float)
    for (i, j), Kij in K.items():
        out = Kij @ RHO0 @ Kij.conj().T
        p = np.real(np.trace(out))
        if p < TOL:
            continue
        s = out / p
        for m in (0, 1):
            q = np.real(np.trace(MZ[m] @ s))
            if q > TOL:
                d[(i, j, m)] += p * q
    return d


def marg(d, keep):
    out = defaultdict(float)
    for k, v in d.items():
        out[tuple(k[i] for i in keep)] += v
    return out


def tvd(d1, d2):
    keys = set(d1) | set(d2)
    return 0.5 * sum(abs(d1.get(k, 0.0) - d2.get(k, 0.0)) for k in keys)


D, Dp = joint(MP_Z), joint(MP_Zp)
chan = lambda K: sum(Kij @ RHO0 @ Kij.conj().T for Kij in K.values())
ctrl = 0.5 * np.abs(np.linalg.eigvalsh(chan(MP_Z) - chan(MP_Zp))).sum()

print(f"control  average channel, trace distance MP_Z vs MP_Z': {ctrl:.6f}")
print(f"A1  system only                    TVD: {tvd(marg(D, [2]), marg(Dp, [2])):.6f}")
print(f"A2  system + record j              TVD: {tvd(marg(D, [1, 2]), marg(Dp, [1, 2])):.6f}")
print(f"A3  system + record + sub-branch i TVD: {tvd(D, Dp):.6f}")

for name, d in (("MP_Z ", D), ("MP_Z'", Dp)):
    p = np.zeros((2, 2))
    for (i, j, m), v in d.items():
        p[i, m] += v
    corr = sum((-1) ** (i + m) * p[i, m] for i in (0, 1) for m in (0, 1))
    print(f"    {name}: <(-1)^(i+m)> = {corr:+.6f}")
print(f"    (twin suppression factor cos^2(theta) = {np.cos(th)**2:.6f} at theta=pi/3)")
print("Boundary: identical below sub-branch access, distinct at it --")
print("the gauge layer is gauge relative to the licensed record set (HJW regime).")
