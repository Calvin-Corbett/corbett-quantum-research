"""
AD-1' (randomized-adaptive extension) -- exact verification with a
coin-reading control. Answers Grok R5 task 1 / question 8: extend
adaptive_reduction.py from deterministic to randomized adaptive strategies
and make the A0 independence calculation load-bearing.

Setup: prep psi0; E1 = spectral-jump, half-dephasing; M1 = Z -> k1;
experimenter coin c ~ mu (mu(1)=0.3), drawn independently of theory noise
(this independence IS A0); M2 basis = g(k1,c); E2 = rule(c); M3 = X.
g: (0,0)->X, (0,1)->pi/4, (1,0)->pi/4, (1,1)->Z.

Checks (exact tree enumeration unless noted):
  E1  reduction identity, legitimate c-blind rules (dephasing E2; then
      depolarizing E2): P_rand(h) == sum_c mu(c) * P_hardcoded[g(k1(h),c)](h).
      Expect 0 exactly. (Composes deterministic AD-1 with mu-mixing.)
  E2  DELETED (December 2026 sourcing pass). It compared joint[c][h]/MU[c]
      against enum_det(...), but enum_rand DEFINES joint[c] = MU[c] *
      enum_det(...) -- so the comparison returned 0 by construction and
      could never fail. A tautology, not a check. Only E1 and E3 carry
      content (E4 is a Monte Carlo validation, not an exact check).
  E3  COIN-READING CONTROL: rule(c) = dephasing if c=0 else depolarizing
      (theory kernel reads the experimenter's coin: an A0 violation).
      P_viol(h | c=1) vs the c-blind dephasing account P_det[S_1](h):
      gap must be > 0.
  E4  MC validation: randomized-adaptive trajectory simulation (legitimate
      rule, coin drawn per run) vs exact marginal, TVD ~ 1/sqrt(N).
Seed-fixed. NumPy only.
"""
import numpy as np
from collections import defaultdict

rng = np.random.default_rng(20260821)
I2 = np.eye(2, dtype=complex)
Xm = np.array([[0, 1], [1, 0]], dtype=complex)
Ym = np.array([[0, -1j], [1j, 0]], dtype=complex)
Zm = np.array([[1, 0], [0, -1]], dtype=complex)
q = 0.5
K_deph = [np.sqrt(1 - q) * I2, np.sqrt(q) * Zm]
K_depo = [np.sqrt(1 - 3 * q / 4) * I2] + [np.sqrt(q / 4) * P for P in (Xm, Ym, Zm)]
TOL = 1e-12
ZB, T4, XB = 0.0, np.pi / 4, np.pi / 2
G = {(0, 0): XB, (0, 1): T4, (1, 0): T4, (1, 1): ZB}
MU = {0: 0.7, 1: 0.3}
HIST = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]


def herm(m): return (m + m.conj().T) / 2
def chan(rho, Ks): return sum(K @ rho @ K.conj().T for K in Ks)


def eig_branches(rho, Ks):
    w, V = np.linalg.eigh(herm(chan(rho, Ks)))
    return [(max(w[i].real, 0.0), np.outer(V[:, i], V[:, i].conj()))
            for i in range(len(w)) if w[i].real > TOL]


def proj(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    U = np.array([[c, -s], [s, c]], dtype=complex)
    return [U @ np.diag([1.0, 0.0]).astype(complex) @ U.conj().T,
            U @ np.diag([0.0, 1.0]).astype(complex) @ U.conj().T]


c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
PSI0 = np.array([c8, s8], dtype=complex)
RHO0 = np.outer(PSI0, PSI0.conj())


def enum_det(Ks2, strat):
    """Deterministic adaptive protocol: M2 basis = strat[k1], E2 Kraus = Ks2."""
    dist = defaultdict(float)
    for p1, r1 in eig_branches(RHO0, K_deph):
        for k1 in (0, 1):
            P = proj(ZB)[k1]
            q1 = np.real(np.trace(P @ r1))
            if q1 < TOL:
                continue
            ra = P @ r1 @ P / q1
            for k2 in (0, 1):
                P2 = proj(strat[k1])[k2]
                q2 = np.real(np.trace(P2 @ ra))
                if q2 < TOL:
                    continue
                rb = P2 @ ra @ P2 / q2
                for p3, r3 in eig_branches(rb, Ks2):
                    for k3 in (0, 1):
                        q3 = np.real(np.trace(proj(XB)[k3] @ r3))
                        dist[(k1, k2, k3)] += p1 * q1 * q2 * p3 * q3
    return dist


def enum_rand(rule):
    """Randomized adaptive: joint P(c, h); rule(c) -> E2 Kraus."""
    joint = {}
    for c in (0, 1):
        d = enum_det(rule(c), {0: G[(0, c)], 1: G[(1, c)]})
        joint[c] = {h: MU[c] * d[h] for h in HIST}
    return joint


legit_deph = lambda c: K_deph
legit_depo = lambda c: K_depo
coin_reading = lambda c: K_deph if c == 0 else K_depo   # A0-violating control

# E1: reduction identity for two c-blind rules
for name, rule, Ks in (("dephasing", legit_deph, K_deph),
                       ("depolarizing", legit_depo, K_depo)):
    joint = enum_rand(rule)
    marg = {h: joint[0][h] + joint[1][h] for h in HIST}
    worst = 0.0
    for h in HIST:
        k1 = h[0]
        mix = sum(MU[c] * enum_det(Ks, {0: G[(k1, c)], 1: G[(k1, c)]})[h] for c in (0, 1))
        worst = max(worst, abs(marg[h] - mix))
    print(f"E1  reduction identity, {name:>12} E2, max |diff|: {worst:.6f}")

# E2: DELETED (December 2026 sourcing pass). It compared joint[c][h]/MU[c]
# against enum_det(...), but enum_rand defines joint[c] = MU[c]*enum_det(...),
# so the comparison returned 0 by construction and could never fail.
# A tautology, not a check. Only E1 and E3 carry content.

# E3: coin-reading control
joint_v = enum_rand(coin_reading)
det1 = enum_det(K_deph, {0: G[(0, 1)], 1: G[(1, 1)]})   # c-blind dephasing account of S_1
gap = max(abs(joint_v[1][h] / MU[1] - det1[h]) for h in HIST)
print(f"E3  coin-reading rule, P_viol(h|c=1) vs c-blind account, gap: {gap:.6f}  (must be > 0)")

# E4: MC validation (legitimate rule)
def jump(rho, Ks):
    brs = eig_branches(rho, Ks)
    ps = np.array([b[0] for b in brs]); ps = ps / ps.sum()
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
    c = int(rng.random() < MU[1])
    r = jump(RHO0, K_deph)
    k1, r = born(r, proj(ZB))
    k2, r = born(r, proj(G[(k1, c)]))
    r = jump(r, K_deph)
    k3, _ = born(r, proj(XB))
    counts[(k1, k2, k3)] += 1
joint = enum_rand(legit_deph)
marg = {h: joint[0][h] + joint[1][h] for h in HIST}
tvd = 0.5 * sum(abs(counts[h] / N - marg[h]) for h in HIST)
print(f"E4  MC (N=2e5, coin drawn per run) vs exact marginal, TVD: {tvd:.4f}")
