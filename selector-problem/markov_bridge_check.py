# Continuum bridge check (OPEN-ITEMS item 1): is "frozen records" the same thing as a memoryless bath?
# Model: system qubit writes a record into register R1; afterwards a bath-memory coupling
# eps * X_S X_R1 lets the system touch the record again (eps = 0: memoryless / Markov-like).
# For each eps: (i) R2 violation = the SAME final-time observable (R1,R2,R3 values at the end) with vs
# without reading each record at its write time (fixed after Codex review on PR #15: the first version
# compared the write-time R1 outcome with the final-time R1 value, which mixes in ordinary record evolution), (ii) Bell-beable mismatch
# = |Bell record law - read-at-write law| with NO copy step, (iii) the same after copy-and-freeze.
# Control: eps = 0 must give zero for (i) and (ii) up to integration error; dt halving shown.
import os, numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'copy_and_freeze_check.py')).read()
exec(src[:src.index('# ---------------- T1/T2')])
n = 4; regs = [1, 2, 3]; psi0 = np.zeros(16, complex); psi0[0] = 1
n2 = 5; p0 = np.zeros(32, complex); p0[0] = 1
Pa = op(np.diag([0., 1]).astype(complex), 1, n2); Hc = (np.pi / 2) * Pa @ (np.eye(32) - op(X, 4, n2))
def trial(eps, dt):
    W = [(free(n) + write(0, 1, n), 1.0, 1), (free(n) + eps * two(X, 0, X, 1, n), 0.7, None),
         (free(n) + write(0, 2, n), 1.0, 2), (free(n), 0.7, None), (free(n) + write(0, 3, n), 1.0, 3)]
    r = run(n, regs, W, psi0, dt=dt)
    W2 = [(free(n2) + write(0, 1, n2), 1.0, None), (Hc, 1.0, 4), (free(n2) + eps * two(X, 0, X, 1, n2), 0.7, None),
          (free(n2) + write(0, 2, n2), 1.0, 2), (free(n2), 0.7, None), (free(n2) + write(0, 3, n2), 1.0, 3)]
    f = run(n2, [4, 2, 3], W2, p0, dt=dt)
    rho = sum(r['branches'].values()); D = 2 ** n
    bitsall = np.array(list(product([0, 1], repeat=n))); fin = np.zeros(8)
    for st in range(D): fin[int("".join(map(str, bitsall[st][regs])), 2)] += rho[st, st].real
    return (np.abs(fin - r['unread']).max(), np.abs(r['bell'] - r['read']).max(), np.abs(f['bell'] - r['read']).max())
print("eps (memory) | R2 violation | Bell mismatch, no copy | Bell mismatch, copy-and-freeze")
rows = []
for eps in [0.0, 0.05, 0.1, 0.2, 0.4, 0.8]:
    a, b, c = trial(eps, 5e-4); rows.append((eps, a, b, c))
    print(f"  {eps:4.2f}       | {a:.5f}      | {b:.5f}                | {c:.1e}")
e = np.array([r[0] for r in rows[1:]]); 
for name, col in (("R2 violation", 1), ("Bell mismatch", 2)):
    y = np.array([r[col] for r in rows[1:4]]); s = np.polyfit(np.log(e[:3]), np.log(y), 1)[0]
    print(f"small-eps scaling of {name}: ~ eps^{s:.2f}")
print("dt check at eps=0 (must shrink with dt):", ", ".join(f"dt={d:.0e}: {trial(0.0, d)[1]:.1e}" for d in (1e-3, 5e-4)))

# ---------- Part 2: delayed reading (after Diosi's erratum, arXiv:0710.5489) ----------
# Same model, but R1's record is taken AFTER the memory window ends instead of at write time.
# Prediction: once nothing touches R1 any more, reading it is non-disturbing and the uncopied Bell
# representation works, at every eps. Control: the write-time rows above, which fail for eps > 0.
def trial_delayed(eps, dt):
    W = [(free(n) + write(0, 1, n), 1.0, None), (free(n) + eps * two(X, 0, X, 1, n), 0.7, 1),
         (free(n) + write(0, 2, n), 1.0, 2), (free(n), 0.7, None), (free(n) + write(0, 3, n), 1.0, 3)]
    r = run(n, regs, W, psi0, dt=dt)
    rho = sum(r['branches'].values()); bitsall = np.array(list(product([0, 1], repeat=n))); fin = np.zeros(8)
    for st in range(2 ** n): fin[int("".join(map(str, bitsall[st][regs])), 2)] += rho[st, st].real
    return np.abs(fin - r['unread']).max(), np.abs(r['bell'] - r['read']).max()
print("\nDelayed reading: R1 read after the memory window (no copy step)")
print("eps (memory) | R2 violation | Bell mismatch, no copy")
for eps in [0.0, 0.2, 0.8]:
    a, b = trial_delayed(eps, 5e-4); print(f"  {eps:4.2f}       | {a:.1e}      | {b:.1e}")

# ---------- Part 3: pure vs mixed during the memory time ----------
# Midway through the memory window R1 is not yet readable (R2(T)), so the selector-side conditioned
# state uses only readable records and R1 is traced out. The TW-type single-time state conditions
# on R1's current pointer value. Purity Tr(rho^2) of the system qubit for each.
# Note: the mixedness is just entanglement with the unread record. At eps = 0 the record is readable
# at once (T = 0), so the selector-side state is the conditioned (pure) one; that row is the control.
from scipy.linalg import expm as _expm
print("\nMid-memory system state: purity with readable records only vs conditioned on R1's pointer")
print("eps (memory) | purity, readable records only | purity, conditioned on pointer (each value)")
for eps in [0.0, 0.2, 0.8]:
    v = _expm(-1j * (free(2) + write(0, 1, 2)) * 1.0) @ np.array([1, 0, 0, 0], complex)
    v = _expm(-1j * (free(2) + eps * two(X, 0, X, 1, 2)) * 0.35) @ v
    m = v.reshape(2, 2); rho = m @ m.conj().T; pur = np.trace(rho @ rho).real
    cond = []
    for k in (0, 1):
        u = m[:, k] / np.linalg.norm(m[:, k]); r = np.outer(u, u.conj()); cond.append(np.trace(r @ r).real)
    ro = "1.0000 (R1 readable, T=0)" if eps == 0 else f"{pur:.4f} (R1 not yet readable)"
    print(f"  {eps:4.2f}       | {ro:28s} | {cond[0]:.4f}, {cond[1]:.4f}")
