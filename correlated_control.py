"""
Correlated-control counterexample class for axiom A6 -- in-house verification.
Round-4 (Gemini, Grok) promoted A6 on reviewer-constructed counterexample
averages; no in-house numeric was logged in findings-v3 Sec.5. This script
builds an explicit member of the class and verifies:

  V1  per-fiber spectral-jump event averages equal their channels (MC vs exact)
  V2  multi-time statistics = classical mixture of fiber combs (MC vs exact);
      Bob's marginal flat across Alice's intermediate intervention
      (Z-measure / X-measure / skip) -- statistics-level no-signaling
  V2b joint two-event trajectory average matches the exact mixture channel
  V3  the joint two-event average is a fixed bipartite channel that does NOT
      factorize: ||J(corr) - J(prod of marginals)||_F > 0.
      REALIZABLE CONTROL: independent-control theory (lambda_A, lambda_B
      drawn independently) must give ||J(indep) - J(prod)||_F = 0 exactly.

Fibers: lam=0 -> (dephasing q=.5 on A, depolarizing q=.5 on B)
        lam=1 -> (depolarizing q=.5 on A, dephasing q=.5 on B)
Shared lam ~ Bernoulli(1/2), drawn once per run, independent of settings (A0).
Seed-fixed, NumPy only.
"""
import numpy as np

rng = np.random.default_rng(20260818)

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
q = 0.5
K_deph = [np.sqrt(1 - q) * I2, np.sqrt(q) * Z]
K_depo = [np.sqrt(1 - 3 * q / 4) * I2] + [np.sqrt(q / 4) * P for P in (X, Y, Z)]
FIBER = {0: (K_deph, K_depo), 1: (K_depo, K_deph)}   # (A-channel, B-channel)


def lift(Ks, side):
    return [np.kron(K, I2) if side == 0 else np.kron(I2, K) for K in Ks]


def chan(rho, Ks, side):
    return sum(K @ rho @ K.conj().T for K in lift(Ks, side))


def herm(m):
    return (m + m.conj().T) / 2


def spectral_jump(rho, Ks, side):
    sigma = herm(chan(rho, Ks, side))
    w, V = np.linalg.eigh(sigma)
    w = np.clip(w.real, 0, None)
    w = w / w.sum()
    j = rng.choice(len(w), p=w)
    v = V[:, j]
    return np.outer(v, v.conj())


def projs(theta, side):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    U = np.array([[c, -s], [s, c]], dtype=complex)
    P0 = U @ np.diag([1.0, 0.0]).astype(complex) @ U.conj().T
    P1 = U @ np.diag([0.0, 1.0]).astype(complex) @ U.conj().T
    return [np.kron(P, I2) if side == 0 else np.kron(I2, P) for P in (P0, P1)]


def born_measure(rho, Ps):
    p = np.array([max(np.real(np.trace(P @ rho)), 0.0) for P in Ps])
    p = p / p.sum()
    k = rng.choice(len(p), p=p)
    post = Ps[k] @ rho @ Ps[k]
    return k, post / np.real(np.trace(post))


c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
phi = c8 * np.kron([1, 0], [1, 0]) + s8 * np.kron([0, 1], [0, 1])
RHO0 = np.outer(phi, phi).astype(complex)   # partially entangled: Bob marginal nontrivial
BOB = projs(0.0, 1)                  # Bob measures Z on B
ALICE = {"Z": 0.0, "X": np.pi / 2}   # intermediate intervention options


def tracedist(a, b):
    ev = np.linalg.eigvalsh(herm(a - b))
    return 0.5 * np.abs(ev).sum()


# ---------- V1: per-fiber event averages ----------
print("V1  per-fiber spectral-jump average vs channel (trace distance, N=20000)")
for lam in (0, 1):
    for side in (0, 1):
        Ks = FIBER[lam][side]
        acc = np.zeros((4, 4), dtype=complex)
        N = 20000
        for _ in range(N):
            acc += spectral_jump(RHO0, Ks, side)
        print(f"    lam={lam} side={'A' if side == 0 else 'B'}: "
              f"{tracedist(acc / N, chan(RHO0, Ks, side)):.4f}")

# ---------- V2: multi-time statistics, mixture comb, no-signaling ----------
def exact_bob(cond):
    out = np.zeros(2)
    for lam in (0, 1):
        KA, KB = FIBER[lam]
        rho = chan(RHO0, KA, 0)
        if cond != "skip":
            Ps = projs(ALICE[cond], 0)
            rho = sum(P @ rho @ P for P in Ps)
        rho = chan(rho, KB, 1)
        out += 0.5 * np.array([np.real(np.trace(P @ rho)) for P in BOB])
    return out


def mc_bob(cond, N=100000):
    hits = np.zeros(2)
    for _ in range(N):
        lam = int(rng.integers(2))
        KA, KB = FIBER[lam]
        rho = spectral_jump(RHO0, KA, 0)
        if cond != "skip":
            _, rho = born_measure(rho, projs(ALICE[cond], 0))
        rho = spectral_jump(rho, KB, 1)
        b, _ = born_measure(rho, BOB)
        hits[b] += 1
    return hits / N


print("V2  Bob Z-marginal P(0): exact mixture comb vs ghost-trajectory MC (N=1e5)")
for cond in ("Z", "X", "skip"):
    print(f"    Alice={cond:>4}: exact {exact_bob(cond)[0]:.6f}   MC {mc_bob(cond)[0]:.6f}")

# V2b: joint two-event average via trajectories (no interventions)
acc = np.zeros((4, 4), dtype=complex)
N = 20000
for _ in range(N):
    lam = int(rng.integers(2))
    KA, KB = FIBER[lam]
    acc += spectral_jump(spectral_jump(RHO0, KA, 0), KB, 1)
corr_exact = 0.5 * sum(chan(chan(RHO0, FIBER[l][0], 0), FIBER[l][1], 1) for l in (0, 1))
print(f"V2b joint two-event MC average vs exact mixture channel: "
      f"{tracedist(acc / N, corr_exact):.4f}")

# ---------- V3: A6 violation with realizable control ----------
def corr_map(rho):
    return 0.5 * sum(chan(chan(rho, FIBER[l][0], 0), FIBER[l][1], 1) for l in (0, 1))


def prod_map(rho):
    rho = 0.5 * (chan(rho, K_deph, 0) + chan(rho, K_depo, 0))
    return 0.5 * (chan(rho, K_deph, 1) + chan(rho, K_depo, 1))


def indep_map(rho):   # independent lambda_A, lambda_B: the CONTROL theory
    return 0.25 * sum(chan(chan(rho, FIBER[a][0], 0), FIBER[b][1], 1)
                      for a in (0, 1) for b in (0, 1))


def choi(f):
    J = np.zeros((16, 16), dtype=complex)
    for m in range(4):
        for n in range(4):
            E = np.zeros((4, 4), dtype=complex)
            E[m, n] = 1
            J += np.kron(E, f(E))
    return J / 4


gap = np.linalg.norm(choi(corr_map) - choi(prod_map))
ctrl = np.linalg.norm(choi(indep_map) - choi(prod_map))
print("V3  joint-average factorization test (Frobenius norm on Choi matrices)")
print(f"    correlated control  ||J_corr  - J_prod|| = {gap:.6f}   (A6 violated)")
print(f"    independent control ||J_indep - J_prod|| = {ctrl:.6f}   (realizable control)")
