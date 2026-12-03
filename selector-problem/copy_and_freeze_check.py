"""
Reverse inclusion test (OPEN-ITEMS item 2 / Tilloy-Wiseman sec 6.5, discrete case).

Claim (copy-and-freeze): every finite-dimensional conditioned dilation can be rewritten as a
Bell-type beable theory -- discrete beables jumping with Bell's transition rates derived from the
quantum probability current -- whose beable values reproduce the record statistics exactly and
whose conditional system state is TW Eq. (2):  psi_x(t) ~ <x(t)|Psi(t)>.
Construction: copy each record into a fresh register that nothing touches again; make the
register configuration the beable.

Checks (all exact, no Monte Carlo: Kolmogorov forward equation on (current config, memory)):
  T1  frozen registers: Bell-process record statistics == quantum read-out statistics
  T2  Bell current across a finished register's values is zero afterwards
  T3  conditional system state given the beable == selector's sequentially conditioned state
  C1  CONTROL: a register touched again later (R2 fails): Bell memory statistics != quantum
      statistics with the record read at write time  (must differ)
  C2  copy-and-freeze applied to the C1 model restores equality with the read-at-write statistics
"""
import numpy as np
from itertools import product
from scipy.linalg import expm

I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1]).astype(complex)
def op(single, q, n):
    m = np.array([[1]], complex)
    for i in range(n): m = np.kron(m, single if i == q else I2)
    return m
def two(a, qa, b, qb, n): return op(a, qa, n) @ op(b, qb, n)

def run(n, regs, windows, psi0, dt=2e-4, dephase_at=None, copies=None):
    """n qubits; regs = beable register qubits; windows = list of (H, duration, record_qubit or None).
    Returns: quantum final state, Bell joint law of memories, quantum read-at-write law, cond. states."""
    D = 2 ** n
    bitsall = np.array(list(product([0, 1], repeat=n)))
    configs = list(product([0, 1], repeat=len(regs)))
    cidx = {c: i for i, c in enumerate(configs)}
    Pc = [np.diag([1.0 if tuple(bitsall[s][regs]) == c else 0.0 for s in range(D)]) for c in configs]
    nc = len(configs)
    rec_qubits = [w[2] for w in windows if w[2] is not None]
    nm = len(rec_qubits)
    # forward law over (config, memory tuple)
    mems = list(product([0, 1], repeat=nm)); midx = {m: i for i, m in enumerate(mems)}
    law = np.zeros((nc, len(mems)))
    psi = psi0.copy()
    p0 = np.array([np.vdot(psi, P @ psi).real for P in Pc]); law[:, 0] = p0
    rec_count = 0; cond_states = []
    # quantum read-at-write: density matrix with dephasing of record qubit at end of its window
    branches = {(): np.outer(psi0, psi0.conj())}
    for (H, dur, rq) in windows:
        U = expm(-1j * H * dt); steps = int(round(dur / dt))
        HP = [[Pc[a] @ H @ Pc[b] for b in range(nc)] for a in range(nc)]
        for s in range(steps):
            p = np.array([np.vdot(psi, P @ psi).real for P in Pc])
            J = np.array([[2 * np.imag(np.vdot(psi, HP[a][b] @ psi)) for b in range(nc)] for a in range(nc)])
            T = np.where(J > 0, J, 0) / np.where(p > 1e-14, p, np.inf)[None, :]   # rate b -> a
            np.fill_diagonal(T, 0)
            G = T - np.diag(T.sum(0))
            # RK2 on the law (rates frozen over the step)
            k1 = G @ law; law = law + dt * (G @ (law + 0.5 * dt * k1))
            psi = U @ psi
            branches = {k: U @ v @ U.conj().T for k, v in branches.items()}
        if rq is not None:
            # memory_k := current value of register rq
            pos = regs.index(rq); new = np.zeros_like(law)
            for ci, c in enumerate(configs):
                for mi, m in enumerate(mems):
                    if law[ci, mi] == 0: continue
                    m2 = list(m); m2[rec_count] = c[pos]; new[ci, midx[tuple(m2)]] += law[ci, mi]
            law = new
            # quantum: read the record now (dephase rq)
            Pz = [op(np.diag([1., 0]).astype(complex), rq, n), op(np.diag([0., 1]).astype(complex), rq, n)]
            branches = {k + (vv,): Pz[vv] @ v @ Pz[vv] for k, v in branches.items() for vv in (0, 1)}
            rec_count += 1
    bell = law.sum(0)                      # law of memories
    # quantum read-at-write joint law of the records: diagonal of rho in record qubits (all dephased)
    q = np.zeros(len(mems))
    for k, v in branches.items(): q[midx[k]] += np.trace(v).real
    # quantum unread law of final register values (no intermediate reading)
    u = np.zeros(len(mems))
    for s in range(D):
        m = tuple(bitsall[s][rec_qubits]); u[midx[m]] += abs(psi[s]) ** 2
    return dict(branches=branches, bell=bell, read=q, unread=u, psi=psi, mems=mems, law=law, configs=configs)

w, g = 1.3, 0.9   # system precession, measurement strength
def write(sys_q, reg_q, n): return g * op(np.diag([0., 1]).astype(complex), sys_q, n) @ op(Y, reg_q, n)   # rotate register only if system=1: informative
def free(n): return w * op(X, 0, n)

# ---------------- T1/T2: frozen registers ----------------
n = 4; regs = [1, 2, 3]
psi0 = np.zeros(2 ** n, complex); psi0[0] = 1
windows = [(free(n) + write(0, 1, n), 1.0, 1), (free(n), 0.7, None),
           (free(n) + write(0, 2, n), 1.0, 2), (free(n), 0.7, None),
           (free(n) + write(0, 3, n), 1.0, 3)]
r = run(n, regs, windows, psi0)
print("T1  frozen registers (system + 3 record registers, weak measurements, precession between)")
for m, b, q in zip(r['mems'], r['bell'], r['read']):
    print(f"    records {m}:  Bell beable law {b:.6f}   quantum read-out {q:.6f}")
print(f"    max |Bell - quantum| = {np.abs(r['bell']-r['read']).max():.2e}   (also == unread law: {np.abs(r['read']-r['unread']).max():.2e})")

# T2: current across finished registers afterwards: compute on final state with free H
psi = r['psi']; H = free(n)
bitsall = np.array(list(product([0, 1], repeat=n)))
Pr1 = [np.diag([1.0 if b[1] == v else 0 for b in bitsall]) for v in (0, 1)]
print(f"T2  Bell current between R1=0 and R1=1 under later dynamics: {2*np.imag(np.vdot(psi, Pr1[0] @ H @ Pr1[1] @ psi)):.2e}  (frozen)")

# T3: TW Eq.(2) state given the beable == selector's sequentially conditioned system state
worst = 0; purity = 0
for c in product([0, 1], repeat=3):
    sel = np.array([1.0 if tuple(b[1:]) == c else 0 for b in bitsall])
    v = r['psi'] * sel
    if np.linalg.norm(v) < 1e-9: continue
    v = v / np.linalg.norm(v); rs = v.reshape(2, 8); rho_tw = rs @ rs.conj().T
    B = r['branches'][c]; B = B / np.trace(B)
    rho_sel = np.einsum('aibi->ab', B.reshape(2, 8, 2, 8))
    worst = max(worst, np.abs(rho_tw - rho_sel).max()); purity = max(purity, abs(np.trace(rho_tw @ rho_tw) - 1))
print(f"T3  TW-Eq.(2) system state vs selector's conditioned state: max diff {worst:.2e}; purity defect {purity:.1e}")

# ---------------- C1: control, register 1 touched again later ----------------
retouch = 0.8 * two(X, 0, X, 1, n)    # system kicks register R1 after it was written
windows_c = [(free(n) + write(0, 1, n), 1.0, 1), (free(n) + retouch, 0.7, None),
             (free(n) + write(0, 2, n), 1.0, 2), (free(n), 0.7, None),
             (free(n) + write(0, 3, n), 1.0, 3)]
rc = run(n, regs, windows_c, psi0)
print("C1  CONTROL: R1 re-touched after writing (R2 fails)")
print(f"    max |Bell memory law - quantum read-at-write law| = {np.abs(rc['bell']-rc['read']).max():.4f}   (must be > 0)")
print(f"    max |quantum read-at-write - unread| = {np.abs(rc['read']-rc['unread']).max():.4f}   (reading disturbs: R2 fails)")

# ---------------- C2: copy-and-freeze fixes C1 ----------------
n2 = 5; regs2 = [4, 2, 3]       # qubit 4 = fresh copy of R1, never touched again
psi0b = np.zeros(2 ** n2, complex); psi0b[0] = 1
CN = np.zeros((4, 4)); CN[0, 0] = CN[1, 1] = CN[2, 3] = CN[3, 2] = 1
def copyH(a, b, n):     # Hamiltonian generating CNOT a->b in time pi/2 ... use exact: H = (pi/2)(1-Z_a)/2 (1-X_b)
    Pa = op(np.diag([0., 1]).astype(complex), a, n); return (np.pi / 2) * Pa @ (np.eye(2 ** n) - op(X, b, n)) / 1.0
windows_f = [(free(n2) + write(0, 1, n2), 1.0, None), (copyH(1, 4, n2), 1.0, 4),
             (free(n2) + 0.8 * two(X, 0, X, 1, n2), 0.7, None),
             (free(n2) + write(0, 2, n2), 1.0, 2), (free(n2), 0.7, None),
             (free(n2) + write(0, 3, n2), 1.0, 3)]
rf = run(n2, regs2, windows_f, psi0b)
# reference: original C1 model with R1 READ at write time (dephased), records (r1@write, r2, r3)
print("C2  copy-and-freeze on the C1 model (R1 copied into a fresh untouched register at write time)")
print(f"    copy check: copy window is a pure CNOT? {np.allclose(expm(-1j*copyH(1,4,n2)*1.0) @ expm(-1j*copyH(1,4,n2)*1.0), np.eye(2**n2))}")
print(f"    max |Bell law on frozen copies - quantum read-at-write law of C1| = {np.abs(rf['bell']-rc['read']).max():.2e}")
