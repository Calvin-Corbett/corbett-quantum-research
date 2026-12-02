"""
AD-1 (adaptive reduction) -- exact verification with a violating control.

Claim under test: for a trajectory theory whose continuation kernel depends
only on (realized history, instrument actually applied) -- "history-locality",
forced by A0-on-strategy-trees + A5 -- every adaptive strategy's history
probabilities equal those of the hard-coded protocol matching that history.

Setup (single qubit, exact tree enumeration, no Monte Carlo needed for the
core checks): prep psi0 = cos(pi/8)|0> + sin(pi/8)|1>;
  E1 = spectral-jump event, half-dephasing (q=.5);
  M1 = Z measurement, outcome k1;
  M2 = measurement in basis strat[k1]  (the ADAPTIVE step);
  E2 = spectral-jump event, channel chosen by the rule (see below);
  M3 = X measurement.

Checks:
  C1  legitimate rule (E2 = half-dephasing always):
      P_adaptive(k1,k2,k3) == P_hardcoded[strat[k1]](k1,k2,k3), all histories.
      Expect max |diff| = 0 exactly.
  C2  counterfactual invariance: strategies S1, S2 agreeing on the k1=0 branch
      but differing on the (unrealized) k1=1 branch give identical k1=0
      probabilities. Expect 0 exactly.
  C3  VIOLATING CONTROL: a "program-reading" rule whose E2 channel depends on
      the strategy's counterfactual entry strat[1-k1] (this violates A0, not
      history-locality bookkeeping). C2's invariance must FAIL: gap > 0.
  C4  MC validation of the enumerator: trajectory simulation of the adaptive
      protocol vs exact distribution, total variation distance ~ 1/sqrt(N).
Seed-fixed. NumPy only.
"""
import numpy as np
from collections import defaultdict

rng = np.random.default_rng(20260820)
I2 = np.eye(2, dtype=complex)
Xm = np.array([[0, 1], [1, 0]], dtype=complex)
Ym = np.array([[0, -1j], [1j, 0]], dtype=complex)
Zm = np.array([[1, 0], [0, -1]], dtype=complex)
q = 0.5
K_deph = [np.sqrt(1 - q) * I2, np.sqrt(q) * Zm]
K_depo = [np.sqrt(1 - 3 * q / 4) * I2] + [np.sqrt(q / 4) * P for P in (Xm, Ym, Zm)]
TOL = 1e-12
ZB, T4, XB = 0.0, np.pi / 4, np.pi / 2   # measurement basis angles


def herm(m):
    return (m + m.conj().T) / 2


def chan(rho, Ks):
    return sum(K @ rho @ K.conj().T for K in Ks)


def eig_branches(rho, Ks):
    sig = herm(chan(rho, Ks))
    w, V = np.linalg.eigh(sig)
    out = []
    for i in range(len(w)):
        p = max(w[i].real, 0.0)
        if p > TOL:
            v = V[:, i]
            out.append((p, np.outer(v, v.conj())))
    return out


def proj(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    U = np.array([[c, -s], [s, c]], dtype=complex)
    return [U @ np.diag([1.0, 0.0]).astype(complex) @ U.conj().T,
            U @ np.diag([0.0, 1.0]).astype(complex) @ U.conj().T]


c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
PSI0 = np.array([c8, s8], dtype=complex)
RHO0 = np.outer(PSI0, PSI0.conj())

legit = lambda strat, k1: K_deph                                   # history-local
violating = lambda strat, k1: K_deph if strat[1 - k1] == T4 else K_depo  # reads counterfactual


def enumerate_dist(rule2, strat):
    """Exact P(k1,k2,k3) by branch-tree enumeration."""
    dist = defaultdict(float)
    for p1, r1 in eig_branches(RHO0, K_deph):                      # E1
        for k1 in (0, 1):                                          # M1 (Z)
            P = proj(ZB)[k1]
            q1 = np.real(np.trace(P @ r1))
            if q1 < TOL:
                continue
            ra = P @ r1 @ P / q1
            for k2 in (0, 1):                                      # M2 (adaptive)
                P2 = proj(strat[k1])[k2]
                q2 = np.real(np.trace(P2 @ ra))
                if q2 < TOL:
                    continue
                rb = P2 @ ra @ P2 / q2
                for p3, r3 in eig_branches(rb, rule2(strat, k1)):  # E2
                    for k3 in (0, 1):                              # M3 (X)
                        q3 = np.real(np.trace(proj(XB)[k3] @ r3))
                        dist[(k1, k2, k3)] += p1 * q1 * q2 * p3 * q3
    return dist


S1 = {0: XB, 1: T4}
S2 = {0: XB, 1: ZB}    # agrees with S1 on the k1=0 branch only

# C1: adaptive == matching hard-coded, per history (legitimate rule)
d_ad = enumerate_dist(legit, S1)
worst = 0.0
for kappa in (0, 1):
    d_hc = enumerate_dist(legit, {0: S1[kappa], 1: S1[kappa]})
    for k2 in (0, 1):
        for k3 in (0, 1):
            worst = max(worst, abs(d_ad[(kappa, k2, k3)] - d_hc[(kappa, k2, k3)]))
print(f"C1  adaptive vs matching hard-coded, max |diff| over histories: {worst:.6f}")

# C2: counterfactual invariance (legitimate rule)
dA, dB = enumerate_dist(legit, S1), enumerate_dist(legit, S2)
g = max(abs(dA[(0, k2, k3)] - dB[(0, k2, k3)]) for k2 in (0, 1) for k3 in (0, 1))
print(f"C2  counterfactual invariance, legitimate rule, k1=0 gap: {g:.6f}")

# C3: violating control
dA, dB = enumerate_dist(violating, S1), enumerate_dist(violating, S2)
g = max(abs(dA[(0, k2, k3)] - dB[(0, k2, k3)]) for k2 in (0, 1) for k3 in (0, 1))
print(f"C3  counterfactual invariance, PROGRAM-READING rule, k1=0 gap: {g:.6f}  (must be > 0)")

# C4: MC validation of the enumerator (legitimate rule, adaptive S1)
def jump(rho, Ks):
    brs = eig_branches(rho, Ks)
    ps = np.array([b[0] for b in brs])
    ps = ps / ps.sum()
    return brs[rng.choice(len(brs), p=ps)][1]


def born(rho, Ps):
    p = np.array([max(np.real(np.trace(P @ rho)), 0.0) for P in Ps])
    p = p / p.sum()
    k = rng.choice(2, p=p)
    post = Ps[k] @ rho @ Ps[k]
    return k, post / np.real(np.trace(post))


N = 200000
counts = defaultdict(int)
for _ in range(N):
    r = jump(RHO0, K_deph)
    k1, r = born(r, proj(ZB))
    k2, r = born(r, proj(S1[k1]))
    r = jump(r, K_deph)
    k3, _ = born(r, proj(XB))
    counts[(k1, k2, k3)] += 1
d_exact = enumerate_dist(legit, S1)
tvd = 0.5 * sum(abs(counts[h] / N - d_exact[h])
                for h in [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)])
print(f"C4  MC (N=2e5) vs exact enumeration, total variation distance: {tvd:.4f}")
