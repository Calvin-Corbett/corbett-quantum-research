"""
Spark test: can the selector's outcome-selection events live in a universe with no
global time (Page-Wootters history states), using only local clocks?

Part 1  Global clock: local selection events at different clock ticks. Does the
        order of the ticks change the record statistics?  (Expect: no. Known:
        Giovannetti-Lloyd-Maccone 2015.)
Part 2  Local clocks only (one clock per party, no shared time). Check path
        independence of the history state, and search for the largest CHSH value
        local-clock selection events can produce.  (Expect: <= 2*sqrt(2), Tsirelson.)
Part 3  The Claim 2 witness (BGNP E_wedge / PR-box channel). Can it be assigned to
        local clocks?  Operator Schmidt rank across the A|B cut, and its CHSH value.
Controls: a deliberately non-commuting "local" schedule (Part 2c) must show path
dependence; a signaling gate (Part 3c) must break no-signaling.
"""
import numpy as np
from itertools import product
from scipy.optimize import minimize

rng = np.random.default_rng(20261202)

# ---------- small statevector toolkit ----------
def apply(state, gate, qubits, n):
    k = len(qubits)
    psi = state.reshape([2] * n)
    g = gate.reshape([2] * (2 * k))
    psi = np.tensordot(g, psi, axes=(list(range(k, 2 * k)), qubits))
    rest = [q for q in range(n) if q not in qubits]
    perm = np.argsort(list(qubits) + rest)
    return np.transpose(psi, perm).reshape(-1)

def basis_state(bits):
    v = np.zeros(2 ** len(bits), complex); v[int("".join(map(str, bits)), 2)] = 1; return v

X = np.array([[0, 1], [1, 0]], complex)
CNOT = np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]], complex)
TOFF = np.eye(8, dtype=complex); TOFF[[6, 7], :] = TOFF[[7, 6], :]
H = np.array([[1, 1], [1, -1]], complex) / np.sqrt(2)

def rand_u(d):
    z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z); return q * (np.diag(r) / abs(np.diag(r)))

def ry(t): return np.array([[np.cos(t/2), -np.sin(t/2)], [np.sin(t/2), np.cos(t/2)]], complex)

def probs_of(state, qubits, n):
    p = np.abs(state.reshape([2] * n)) ** 2
    others = tuple(q for q in range(n) if q not in qubits)
    return np.transpose(p.sum(axis=others), np.argsort(np.argsort(qubits))) if len(qubits) > 1 else p.sum(axis=others)

def history_state(psi0, schedule, n):
    """Discrete Page-Wootters history state: sum_t |t>_C (x) psi_t, psi_{t+1} = U_t psi_t.
    schedule: list (one entry per tick) of lists of (gate, qubits)."""
    states = [psi0]
    for tick in schedule:
        s = states[-1]
        for g, q in tick: s = apply(s, g, q, n)
        states.append(s)
    T = len(states)
    Psi = np.concatenate(states) / np.sqrt(T)          # clock register is the outer index
    return Psi, T

def conditional(Psi, T, t):
    d = Psi.size // T
    v = Psi[t * d:(t + 1) * d]; return v / np.linalg.norm(v)

def check_constraint(Psi, T, schedule, n):
    """Discrete Wheeler-DeWitt check: conditioning on tick t+1 must equal U_t applied to tick t."""
    err = 0
    for t, tick in enumerate(schedule):
        s = conditional(Psi, T, t)
        for g, q in tick: s = apply(s, g, q, n)
        err = max(err, np.abs(s - conditional(Psi, T, t + 1)).max())
    return err

out = []
def say(*a):
    line = " ".join(str(x) for x in a); print(line); out.append(line)

# ================= Part 1: global clock, order of local selection events =================
say("PART 1  Global clock. Qubits: A, B, record M_A, record M_B. Random entangled A,B;")
say("        random local measurement bases; selection = basis change + CNOT into the record.")
n = 4
worst_order, worst_wdw = 0.0, 0.0
for trial in range(200):
    psi0 = np.kron(rand_u(4) @ basis_state([0, 0]), basis_state([0, 0]))
    UA, UB = rand_u(2), rand_u(2)
    evA = [(UA, [0]), (CNOT, [0, 2])]
    evB = [(UB, [1]), (CNOT, [1, 3])]
    scheds = {"A then B": [evA, evB], "B then A": [evB, evA], "same tick": [evA + evB]}
    dists = {}
    for name, s in scheds.items():
        Psi, T = history_state(psi0, s, n)
        worst_wdw = max(worst_wdw, check_constraint(Psi, T, s, n))
        dists[name] = probs_of(conditional(Psi, T, T - 1), [2, 3], n)
    d = list(dists.values())
    worst_order = max(worst_order, max(np.abs(d[0] - x).max() for x in d[1:]))
say(f"  200 random trials: max difference in record statistics across orders = {worst_order:.2e}")
say(f"  history-state constraint residual (max) = {worst_wdw:.2e}")
say("  RESULT: order of local selection ticks is unobservable. KNOWN (Giovannetti-Lloyd-Maccone 2015).")

# ================= Part 2: local clocks only =================
say("")
say("PART 2  Local clocks only: history state sum_{tA,tB} |tA>|tB> U_A(tA) U_B(tB) psi0.")
say("        Consistency needs every path through the (tA,tB) grid to give the same state.")
def path_spread(psi0, gatesA, gatesB, n):
    """Apply A's and B's local event sequences in every interleaving; return max spread of final states."""
    finals = []
    m, k = len(gatesA), len(gatesB)
    for mask in product([0, 1], repeat=m + k):
        if sum(mask) != m: continue
        s, ia, ib = psi0, 0, 0
        for bit in mask:
            if bit: g, q = gatesA[ia]; ia += 1
            else:   g, q = gatesB[ib]; ib += 1
            s = apply(s, g, q, n)
        finals.append(s)
    return max(np.abs(finals[0] - f).max() for f in finals)

spread = 0
for trial in range(100):
    psi0 = np.kron(rand_u(4) @ basis_state([0, 0]), basis_state([0, 0]))
    gA = [(rand_u(2), [0]), (CNOT, [0, 2]), (rand_u(2), [0])]
    gB = [(rand_u(2), [1]), (CNOT, [1, 3]), (rand_u(2), [1])]
    spread = max(spread, path_spread(psi0, gA, gB, n))
say(f"  (a) local events, 100 trials, all interleavings: max path spread = {spread:.2e}  -> consistent")

# CHSH search: each side has a qubit + an extra entangled qubit (4 qubits shared, arbitrary state),
# each side measures with a setting-dependent local unitary on its 2 qubits, reads its first qubit.
def chsh_local(params):
    psi = params[:32].view(complex) if False else None
    v = params[:16] + 1j * params[16:32]; v = v / np.linalg.norm(v)
    def u_from(p):
        A = (p[:16] + 1j * p[16:32]).reshape(4, 4); Hm = A + A.conj().T
        w, V = np.linalg.eigh(Hm); return V @ np.diag(np.exp(1j * w)) @ V.conj().T
    off = 32; Us = []
    for _ in range(4): Us.append(u_from(params[off:off + 32])); off += 32
    S = 0
    for x, y in product([0, 1], repeat=2):
        s = apply(v, Us[x], [0, 1], 4); s = apply(s, Us[2 + y], [2, 3], 4)
        p = probs_of(s, [0, 2], 4)
        E = p[0, 0] + p[1, 1] - p[0, 1] - p[1, 0]
        S += (-1) ** (x * y) * E
    return S

best = 0
for restart in range(12):
    x0 = rng.normal(size=32 + 4 * 32)
    r = minimize(lambda p: -chsh_local(p), x0, method="L-BFGS-B", options={"maxiter": 3000})
    best = max(best, -r.fun)
say(f"  (b) CHSH from local-clock selection events, 12 optimized restarts (2 qubits/side):")
say(f"      best found = {best:.6f}   Tsirelson 2*sqrt(2) = {2*np.sqrt(2):.6f}   PR box = 4")

# control: a 'local' schedule whose two parties secretly share a qubit must show path dependence
psi0 = np.kron(rand_u(4) @ basis_state([0, 0]), basis_state([0, 0]))
ctrl = path_spread(psi0, [(rand_u(4), [0, 1])], [(rand_u(4), [1, 3])], n)
say(f"  (c) CONTROL: two 'local' events that both touch qubit B: path spread = {ctrl:.3f}  (must be > 0)")

# ================= Part 3: the Claim 2 witness =================
say("")
say("PART 3  Claim 2 witness: BGNP E_wedge = PR-box channel. Qubits: x(A), a(A), y(B), b(B).")
say("        Correlation table built with an entangled Phi+ on (a,b) and one Toffoli(x,y -> b); the channel itself is checked in (d).")
def opschmidt_rank(U, dA, dB):
    # U on A(x)B, A = first factor. reshape to (A_out A_in) x (B_out B_in)
    R = U.reshape(dA, dB, dA, dB).transpose(0, 2, 1, 3).reshape(dA * dA, dB * dB)
    s = np.linalg.svd(R, compute_uv=False); return int((s > 1e-10).sum()), s
# Toffoli on qubit order (x, y, b) -> reorder to (x | y, b): A = x, B = (y, b). Already in that order.
rk, sv = opschmidt_rank(TOFF, 2, 4)
say(f"  (a) operator Schmidt rank of Toffoli across the A|B cut = {rk}  (1 would mean a product of local ops)")

def ewedge_dist(gate_on=(0, 2, 3)):
    P = {}
    for x, y in product([0, 1], repeat=2):
        s = basis_state([x, 0, y, 0])                       # x, a, y, b
        s = apply(s, H, [1], 4); s = apply(s, CNOT, [1, 3], 4)  # shared random bit in a and b
        s = apply(s, TOFF, list(gate_on), 4)               # single global tick
        P[x, y] = probs_of(s, [1, 3], 4)
    return P
P = ewedge_dist()
S = sum((-1) ** (x * y) * (P[x, y][0, 0] + P[x, y][1, 1] - P[x, y][0, 1] - P[x, y][1, 0])
        for x, y in product([0, 1], repeat=2))
ns = max(abs(P[x, 0].sum(1) - P[x, 1].sum(1)).max() for x in [0, 1])
ns2 = max(abs(P[0, y].sum(0) - P[1, y].sum(0)).max() for y in [0, 1])
say(f"  (b) CHSH of E_wedge on one global tick = {S:.6f}")
say(f"      no-signaling: A's marginal vs B's input max diff = {ns:.1e}; B's vs A's input = {ns2:.1e}")
# control: a gate that copies x into b is signaling and must show it
def sig_dist():
    P = {}
    for x, y in product([0, 1], repeat=2):
        s = basis_state([x, 0, y, 0]); s = apply(s, CNOT, [0, 3], 4); P[x, y] = probs_of(s, [1, 3], 4)
    return P
Q = sig_dist()
sig = max(abs(Q[0, y].sum(0) - Q[1, y].sum(0)).max() for y in [0, 1])
say(f"  (c) CONTROL: signaling gate (copy x into b): B's marginal shifts by {sig:.1f}  (must be > 0)")

# (d) Channel identity, not just the correlation table (fix after Codex review on PR #10).
# The circuit above uses an entangled Phi+ as "shared randomness", which leaves a,b COHERENT for
# x=y=0; E_wedge in pr_event_witness.py is measure-and-prepare with a CLASSICAL mixture. Z-basis
# probabilities cannot tell these apart, so compare the channels (x,y) -> (a,b) by Choi matrix.
import importlib.util, os
_spec = importlib.util.spec_from_file_location("prw", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pr_event_witness.py"))
def _box_kraus():
    # read box_kraus / P_PR from the repo's witness file without running its experiments
    src = open(_spec.origin).read()
    ns = {}
    exec(src[:src.index("def apply_k")], ns)
    return ns["box_kraus"](ns["P_PR"])
KS = _box_kraus()
def dm(v): return np.outer(v, v.conj())
def dephase(rho, qs, n):
    for q in qs:
        P0q = op_n(np.diag([1., 0]).astype(complex), q, n); P1q = op_n(np.diag([0., 1]).astype(complex), q, n)
        rho = P0q @ rho @ P0q + P1q @ rho @ P1q
    return rho
def op_n(single, q, n):
    m = np.array([[1]], complex)
    for i in range(n): m = np.kron(m, single if i == q else np.eye(2))
    return m
def ptrace_keep(rho, keep, n):
    t = rho.reshape([2] * (2 * n)); drop = [q for q in range(n) if q not in keep]
    for k, q in enumerate(sorted(drop, reverse=True)):
        m = n - k
        t = np.trace(t, axis1=q, axis2=q + m)
    d = 2 ** len(keep); return t.reshape(d, d)
def U_full():
    # Toffoli on (x, y -> b) in qubit order (x, a, y, b) as a 16x16 permutation
    U = np.zeros((16, 16))
    for s in range(16):
        x, a, y, b = [(s >> (3 - i)) & 1 for i in range(4)]
        t = (x << 3) | (a << 2) | (y << 1) | (b ^ (x & y)); U[t, s] = 1
    return U
U = U_full()
def circuit_channel(rho_xy, shared, deph):
    # rho_xy on (x,y); shared: 'phi' (entangled Phi+) or 'mix' (classical (|00><00|+|11><11|)/2) on (a,b)
    ab = dm((basis_state([0, 0]) + basis_state([1, 1])) / np.sqrt(2)) if shared == 'phi' else \
         0.5 * (dm(basis_state([0, 0])) + dm(basis_state([1, 1])))
    # assemble on order (x,a,y,b): rho_xy (x,y) (x) ab (a,b), then permute to x,a,y,b
    big = np.kron(rho_xy, ab).reshape([2] * 8).transpose(0, 2, 1, 3, 4, 6, 5, 7).reshape(16, 16)
    if deph: big = dephase(big, [0, 2], 4)          # E_wedge measures its inputs
    big = U @ big @ U.T
    if deph: big = dephase(big, [1, 3], 4)          # and prepares classical outputs
    return ptrace_keep(big, [1, 3], 4)
def choi(chan):
    C = np.zeros((16, 16), complex)
    for i in range(4):
        for j in range(4):
            Eij = np.zeros((4, 4), complex); Eij[i, j] = 1
            C += np.kron(Eij, chan(Eij))
    return C
C_box = choi(lambda r: sum(K @ r @ K.conj().T for K in KS))
C_fix = choi(lambda r: circuit_channel(r, 'mix', True))
C_old = choi(lambda r: circuit_channel(r, 'phi', False))
say(f"  (d) Channel check vs pr_event_witness.py E_wedge (Choi matrices, all inputs):")
say(f"      dephased inputs/outputs + classical shared bit: max |Choi diff| = {np.abs(C_fix - C_box).max():.1e}  (identical)")
say(f"      original coherent circuit (Phi+ shared, no dephasing): max |Choi diff| = {np.abs(C_old - C_box).max():.3f}  (NOT E_wedge;")
say(f"      same Z-basis correlation table, different channel - parts (b),(c) certify only the table)")

say("")
say("SUMMARY")
say("  Local selection events: order-free under a global clock, and consistent with local clocks only.")
say("  Local-clock-only universe: CHSH capped at Tsirelson (numerical search agrees).")
say("  Claim 2 witness: needs one tick shared by both parties (Schmidt rank 2, CHSH 4); E_wedge itself needs dephasing, see (d).")
say("  => With no global time and only local clocks, the Claim 2 event cannot happen.")

pass  # output goes to stdout; run_all.sh saves it
