"""
Nonlocal-average event witness -- kill-task for the unrestricted Fiber
Decomposition conjecture (L1, gamma-2 branch).

Construction: findings-v3 Sec.4.6 spectral-jump applied verbatim with the
"system" taken to be the spatially extended composite S = AB, over the
PR-box channel Lambda_PR (measure both inputs in the computational product
basis, prepare outputs a,b with P(ab|xy) = 1/2 if a XOR b = x AND y, else 0).
Lambda_PR is CPTP, entanglement-breaking, and two-way semicausal (both output
marginals are constant I/2). By Tsirelson, no localizable (local ops + shared
entanglement, LOSE) protocol reproduces its input-output behavior: CHSH = 4
> 2*sqrt(2).

Verified here:
  V1  event average = Lambda_PR (x) id_C on an input with A in |+> and B
      entangled with an external C  (MC jumps vs exact channel)
  V2  no-signaling / A1 exact checks:
      - rho_C is untouched by the event, for every Alice input choice
      - Bob's output marginal is I/2, independent of Alice's input choice
      - Alice's output marginal is I/2, independent of Bob's input choice
      (all computed exactly; expect 0.000000)
  V3  CHSH from ghost trajectories: inputs |x>|y>, jump, measure outputs in Z.
      PR event:                 S = 4.000000            (deterministic parity)
      REALIZABLE CONTROLS:
      classical channel a=b=0:  S = 2.000000            (LHV-realizable)
      localizable quantum:      S -> 2*sqrt(2) = 2.828427 (shared Phi+,
                                optimal angles, Born sampling)
Seed-fixed, NumPy only.
"""
import numpy as np

rng = np.random.default_rng(20260819)
I2 = np.eye(2, dtype=complex)
P0 = np.diag([1.0, 0.0]).astype(complex)
P1 = np.diag([0.0, 1.0]).astype(complex)


def ket(bits):
    v = np.array([1], dtype=complex)
    for b in bits:
        e = np.zeros(2, dtype=complex)
        e[b] = 1
        v = np.kron(v, e)
    return v


def box_kraus(P):
    """Kraus operators on AB (4-dim) for the measure-and-prepare box channel."""
    Ks = []
    for x in range(2):
        for y in range(2):
            for a in range(2):
                for b in range(2):
                    p = P(x, y, a, b)
                    if p > 0:
                        Ks.append(np.sqrt(p) * np.outer(ket([a, b]), ket([x, y]).conj()))
    return Ks


P_PR = lambda x, y, a, b: 0.5 if (a ^ b) == (x & y) else 0.0
P_CL = lambda x, y, a, b: 1.0 if (a, b) == (0, 0) else 0.0


def apply_k(Ks, rho):
    return sum(K @ rho @ K.conj().T for K in Ks)


def herm(m):
    return (m + m.conj().T) / 2


def jump(rho, Ks):
    sig = herm(apply_k(Ks, rho))
    w, V = np.linalg.eigh(sig)
    w = np.clip(w.real, 0, None)
    w = w / w.sum()
    j = rng.choice(len(w), p=w)
    v = V[:, j]
    return np.outer(v, v.conj())


def born(rho, Ps):
    p = np.array([max(np.real(np.trace(P @ rho)), 0.0) for P in Ps])
    p = p / p.sum()
    k = rng.choice(len(p), p=p)
    post = Ps[k] @ rho @ Ps[k]
    return k, post / np.real(np.trace(post))


def tdist(a, b):
    return 0.5 * np.abs(np.linalg.eigvalsh(herm(a - b))).sum()


def ptrace(rho, keep, dims):
    n = len(dims)
    t = rho.reshape(dims + dims)
    ktot = n
    for i in sorted([i for i in range(n) if i not in keep], reverse=True):
        t = np.trace(t, axis1=i, axis2=ktot + i)
        ktot -= 1
    d = int(np.prod([dims[i] for i in keep]))
    return t.reshape(d, d)


# ---------------- V1: event average with entangled external C ----------------
Ks_PR3 = [np.kron(K, I2) for K in box_kraus(P_PR)]   # Lambda_PR on AB, id on C
c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
plus = (ket([0]) + ket([1])) / np.sqrt(2)
bc = c8 * ket([0, 0]) + s8 * ket([1, 1])             # B entangled with C
psi = np.kron(plus, bc)
RHO_IN = np.outer(psi, psi.conj())

N = 20000
acc = np.zeros((8, 8), dtype=complex)
for _ in range(N):
    acc += jump(RHO_IN, Ks_PR3)
exact = apply_k(Ks_PR3, RHO_IN)
print("V1  event average vs Lambda_PR(x)id_C, entangled external C "
      f"(trace distance, N=2e4): {tdist(acc / N, exact):.4f}")

# ---------------- V2: exact no-signaling / A1 checks ----------------
# NOTE ON THE FORM OF THIS CHECK. An earlier version compared each
# marginal to I/2. That is UNIFORMITY, not setting-independence. It is
# sound here only because I/2 is a fixed target hit by every input, so
# equality for all inputs happens to imply independence -- it would not
# generalize to a box whose marginal is setting-independent without being
# uniform. A4 names setting-independence, so the strict PAIRWISE SPREAD
# across input choices is now the reported quantity. Uniformity is kept
# alongside as the weaker legacy number.
alice_inputs = {"|0>": ket([0]), "|1>": ket([1]), "|+>": plus}
dC, margB, margA = [], [], []
for _, va in alice_inputs.items():
    v = np.kron(va, bc)
    rin = np.outer(v, v.conj())
    rout = apply_k(Ks_PR3, rin)
    dC.append(tdist(ptrace(rout, [2], [2, 2, 2]), ptrace(rin, [2], [2, 2, 2])))
    margB.append(ptrace(rout, [1], [2, 2, 2]))
Ks_PR2 = box_kraus(P_PR)
for _, vb in alice_inputs.items():           # reuse same three states as Bob inputs
    v = np.kron(plus, vb)
    rout = apply_k(Ks_PR2, np.outer(v, v.conj()))
    margA.append(ptrace(rout, [0], [2, 2]))
spreadB = max(tdist(m, n) for m in margB for n in margB)
spreadA = max(tdist(m, n) for m in margA for n in margA)
unifB = max(tdist(m, I2 / 2) for m in margB)
unifA = max(tdist(m, I2 / 2) for m in margA)
print("V2  exact invariances (max over input choices):")
print(f"    rho_C untouched by event:                {max(dC):.6f}")
print(f"    Bob marginal SPREAD over Alice inputs:   {spreadB:.6f}   <- A4")
print(f"    Alice marginal SPREAD over Bob inputs:   {spreadA:.6f}   <- A4")
print(f"    (legacy uniformity, Bob vs I/2:          {unifB:.6f})")
print(f"    (legacy uniformity, Alice vs I/2:        {unifA:.6f})")

# ---------------- V3: CHSH from trajectories ----------------
ZA = [np.kron(P0, I2), np.kron(P1, I2)]
ZB = [np.kron(I2, P0), np.kron(I2, P1)]


def chsh_traj(P, N=20000):
    Ks = box_kraus(P)
    S = 0.0
    for x in range(2):
        for y in range(2):
            s = 0
            v = ket([x, y])
            r0 = np.outer(v, v.conj())
            for _ in range(N):
                r = jump(r0, Ks)
                a, r = born(r, ZA)
                b, _ = born(r, ZB)
                s += (-1) ** (a + b)
            E = s / N
            S += E if not (x and y) else -E
    return S


def projs1(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    U = np.array([[c, -s], [s, c]], dtype=complex)
    return [U @ P0 @ U.conj().T, U @ P1 @ U.conj().T]


def chsh_quantum(N=20000):
    """Localizable control: shared |Phi+>, optimal angles, Born sampling."""
    phip = (ket([0, 0]) + ket([1, 1])) / np.sqrt(2)
    r0 = np.outer(phip, phip.conj())
    A, B = [0.0, np.pi / 2], [np.pi / 4, -np.pi / 4]
    S = 0.0
    for x in range(2):
        for y in range(2):
            PA = [np.kron(p, I2) for p in projs1(A[x])]
            PB = [np.kron(I2, p) for p in projs1(B[y])]
            s = 0
            for _ in range(N):
                a, r = born(r0, PA)
                b, _ = born(r, PB)
                s += (-1) ** (a + b)
            E = s / N
            S += E if not (x and y) else -E
    return S


print("V3  CHSH (N=2e4 per setting)")
print(f"    PR-event trajectory theory:      S = {chsh_traj(P_PR):.6f}")
print(f"    classical-channel control:       S = {chsh_traj(P_CL):.6f}   (LHV-realizable)")
print(f"    localizable quantum control:     S = {chsh_quantum():.6f}   "
      f"(Tsirelson bound 2*sqrt(2) = {2*np.sqrt(2):.6f})")
print("    verdict: PR-event S exceeds the localizable ceiling "
      "=> event average is causal but NOT localizable (LOSE-impossible).")
