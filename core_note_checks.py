"""
Machine checks backing the core note (PR-event / A6-independence).
Implements Grok R5 hardening step 3: make prose claims explicit code.

  M1  Lambda_PR is CPTP: Choi matrix PSD (min eigenvalue) and trace-preserving
      (||Tr_out J - I/4||_F). Each instrument component E_ab is CP (component
      Choi min eigenvalue) and the components sum to Lambda_PR (residual).
  M2  Multi-time comb check with records: two PR events on AB with interleaved
      local interventions (A measured between events, B and external C after),
      RECORD-RESOLVED joint distribution over (a1,b1,m1,a2,b2,m2,m3) --
      128 cells -- exact tree enumeration vs trajectory MC. This is the
      "barycentre for a concrete multi-time sequence with the PR channel
      inserted" made maximal: it tests the instrument decomposition, not just
      the average.
Seed-fixed. NumPy only.
"""
import numpy as np
from collections import defaultdict

rng = np.random.default_rng(20260822)
I2 = np.eye(2, dtype=complex)
TOL = 1e-12


def ket(bits):
    v = np.array([1], dtype=complex)
    for b in bits:
        e = np.zeros(2, dtype=complex); e[b] = 1
        v = np.kron(v, e)
    return v


P_PR = lambda x, y, a, b: 0.5 if (a ^ b) == (x & y) else 0.0
# Kraus grouped by selection branch (a,b)
BR = {}
for a in (0, 1):
    for b in (0, 1):
        BR[(a, b)] = [np.sqrt(P_PR(x, y, a, b)) * np.outer(ket([a, b]), ket([x, y]).conj())
                      for x in (0, 1) for y in (0, 1) if P_PR(x, y, a, b) > 0]
ALLK = [K for Ks in BR.values() for K in Ks]


def apply_k(Ks, rho):
    return sum(K @ rho @ K.conj().T for K in Ks)


def herm(m):
    return (m + m.conj().T) / 2


def choi(Ks, d=4):
    J = np.zeros((d * d, d * d), dtype=complex)
    for m in range(d):
        for n in range(d):
            E = np.zeros((d, d), dtype=complex); E[m, n] = 1
            J += np.kron(E, apply_k(Ks, E))
    return J / d


def tr_out(J, d=4):
    T = np.zeros((d, d), dtype=complex)
    for m in range(d):
        for n in range(d):
            T[m, n] = np.trace(J[m * d:(m + 1) * d, n * d:(n + 1) * d])
    return T


# ---- M1 ----
J = choi(ALLK)
print("M1  Lambda_PR channel and instrument validity")
print(f"    Choi min eigenvalue:            {np.linalg.eigvalsh(herm(J)).min():+.2e}  (PSD)")
print(f"    ||Tr_out J - I/4||_F:           {np.linalg.norm(tr_out(J) - np.eye(4)/4):.2e}  (TP)")
comp_min = min(np.linalg.eigvalsh(herm(choi(Ks))).min() for Ks in BR.values())
print(f"    min component-Choi eigenvalue:  {comp_min:+.2e}  (each E_ab CP)")
resid = np.linalg.norm(sum(choi(Ks) for Ks in BR.values()) - J)
print(f"    ||sum_ab J(E_ab) - J(Lambda)||: {resid:.2e}  (completeness)")

# ---- M2 ----
BR3 = {ab: [np.kron(K, I2) for K in Ks] for ab, Ks in BR.items()}   # id on external C


def proj1(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    U = np.array([[c, -s], [s, c]], dtype=complex)
    return [U @ np.diag([1.0, 0.0]).astype(complex) @ U.conj().T,
            U @ np.diag([0.0, 1.0]).astype(complex) @ U.conj().T]


def lift(P, pos):   # pos 0=A,1=B,2=C on 3 qubits
    ops = [I2, I2, I2]; ops[pos] = P
    return np.kron(np.kron(ops[0], ops[1]), ops[2])


MA = [lift(P, 0) for P in proj1(np.pi / 4)]   # A measured between events, basis pi/4
MB = [lift(P, 1) for P in proj1(0.0)]         # B measured after, Z
MC = [lift(P, 2) for P in proj1(np.pi / 2)]   # C measured after, X

c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
psi = np.kron(np.kron(ket([0]) + ket([1]), np.array([1], dtype=complex)),
              np.array([1], dtype=complex))  # placeholder, build properly below
plus = (ket([0]) + ket([1])) / np.sqrt(2)
bc = c8 * ket([0, 0]) + s8 * ket([1, 1])      # B entangled with external C
v0 = np.kron(plus, bc)
RHO0 = np.outer(v0, v0.conj())

HKEYS = [(a1, b1, m1, a2, b2, m2, m3)
         for a1 in (0, 1) for b1 in (0, 1) for m1 in (0, 1)
         for a2 in (0, 1) for b2 in (0, 1) for m2 in (0, 1) for m3 in (0, 1)]


def exact_record_resolved():
    dist = defaultdict(float)
    for ab1, Ks1 in BR3.items():
        r1 = apply_k(Ks1, RHO0)
        p1 = np.real(np.trace(r1))
        if p1 < TOL:
            continue
        r1 = r1 / p1
        for m1 in (0, 1):
            q1 = np.real(np.trace(MA[m1] @ r1))
            if q1 < TOL:
                continue
            ra = MA[m1] @ r1 @ MA[m1] / q1
            for ab2, Ks2 in BR3.items():
                r2 = apply_k(Ks2, ra)
                p2 = np.real(np.trace(r2))
                if p2 < TOL:
                    continue
                r2 = r2 / p2
                for m2 in (0, 1):
                    q2 = np.real(np.trace(MB[m2] @ r2))
                    if q2 < TOL:
                        continue
                    rb = MB[m2] @ r2 @ MB[m2] / q2
                    for m3 in (0, 1):
                        q3 = np.real(np.trace(MC[m3] @ rb))
                        dist[ab1 + (m1,) + ab2 + (m2, m3)] += p1 * q1 * p2 * q2 * q3
    return dist


def sample_branch(rho, BRs):
    ps, labs, posts = [], [], []
    for ab, Ks in BRs.items():
        out = apply_k(Ks, rho)
        p = max(np.real(np.trace(out)), 0.0)
        ps.append(p); labs.append(ab); posts.append(out)
    ps = np.array(ps); ps = ps / ps.sum()
    i = rng.choice(len(ps), p=ps)
    return labs[i], posts[i] / np.real(np.trace(posts[i]))


def born(rho, Ps):
    p = np.array([max(np.real(np.trace(P @ rho)), 0.0) for P in Ps])
    p = p / p.sum()
    k = rng.choice(2, p=p)
    post = Ps[k] @ rho @ Ps[k]
    return k, post / np.real(np.trace(post))


d_exact = exact_record_resolved()
tot = sum(d_exact.values())
N = 200000
counts = defaultdict(int)
for _ in range(N):
    ab1, r = sample_branch(RHO0, BR3)
    m1, r = born(r, MA)
    ab2, r = sample_branch(r, BR3)
    m2, r = born(r, MB)
    m3, _ = born(r, MC)
    counts[ab1 + (m1,) + ab2 + (m2, m3)] += 1
tvd = 0.5 * sum(abs(counts[h] / N - d_exact[h]) for h in HKEYS)
print("M2  two PR events, interleaved interventions, record-resolved (128 cells)")
print(f"    exact distribution total:       {tot:.6f}  (normalization)")
print(f"    trajectory MC vs exact, TVD:    {tvd:.4f}  (N=2e5)")
