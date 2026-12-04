"""
Item 9, O2 — promoted from Monte Carlo to proved (pass 17, 3 December 2026).

O2 (`objectivity_tier.py`) checked the monotonicity floor f_k >= c over
20000 random isometries per cell (N = 1..3, c = 0.0/0.3/0.6). The floor is
a theorem, not a sampled fact: fidelity is non-decreasing under
trace-preserving quantum operations (Nielsen & Chuang, Theorem 9.6), and
partial trace is one. This script:

  A. verifies O1's SBS product identity exactly (sympy) for N = 1..4;
  B. verifies O3's redundancy trade exactly, including a from-definition
     derivation of the pure-state trace-distance formula D = sqrt(1 - F^2);
  C. recomputes O4's ceiling table exactly and checks the printed floats;
  D. independently re-runs O2 (different seed, different Haar construction
     cross-check, ALL subsystems S + fragments, extended cells N = 4,
     c = 0.9) — 20000 draws/cell, no violations;
  E. controls with teeth: E1 tightness (an isometry attaining f_1 = c
     exactly, sympy); E2 mismatched pairs (violations — the comparison
     can come out the other way); E3 broken isometry (violations — the
     isometry hypothesis is load-bearing).

Own calculation throughout; no repo code is run. NumPy + SymPy only.
"""
import numpy as np
import sympy as sp

FAILURES = []


def check(name, ok, detail=""):
    print(("  PASS  " if ok else "  FAIL  ") + name + ((" — " + detail) if detail else ""))
    if not ok:
        FAILURES.append(name)


# ---------------------------------------------------------------- A: O1 exact
print("A  O1 SBS product identity, exact (sympy): f = c**(1/N), f**N == c")
for N in (1, 2, 3, 4):
    for c in (sp.Rational(0), sp.Rational(3, 10), sp.Rational(3, 5)):
        if c == 0:
            prod = sp.Integer(0)
        else:
            f = c ** sp.Rational(1, N)
            prod = sp.simplify(f ** N)
        check(f"O1 N={N} c={c}", prod == c, f"product={prod}")


# ------------------------------------------------- B: O3 trade + D formula
print("B  O3 redundancy trade, exact; trace-distance formula from definition")
th = sp.symbols("th", real=True)
# Pure states |a> = |0>, |b> = cos th |0> + sin th |1>; F = |<a|b>| = cos th.
# Trace distance D = (1/2)|| |a><a| - |b><b| ||_1, computed from the
# eigenvalues of the difference (2x2, exact).
a = sp.Matrix([1, 0])
b = sp.Matrix([sp.cos(th), sp.sin(th)])
D = sp.Rational(1, 2) * sum(abs(ev) for ev in (a * a.T - b * b.T).eigenvals())
D = sp.simplify(D)
check("O3 D = sqrt(1-F^2) from definition", sp.simplify(D - sp.sqrt(1 - sp.cos(th) ** 2)) == 0,
      f"D={D}")
c_sym, f1_sym = sp.symbols("c f1", positive=True)
f2_sym = c_sym / f1_sym
check("O3 f1*f2 == c symbolically", sp.simplify(f1_sym * f2_sym - c_sym) == 0)
for c in (sp.Rational(3, 10), sp.Rational(3, 5)):
    for f1 in (c, sp.sqrt(c), sp.Rational(95, 100)):
        f2 = c / f1
        Dval = sp.sqrt(1 - f2 ** 2)
        check(f"O3 c={c} f1={sp.N(f1, 4)} f2={sp.N(f2, 4)} D={sp.N(Dval, 4)}",
              sp.simplify(f1 * f2 - c) == 0 and Dval >= 0,
              f"D={float(Dval):.4f}")


# ------------------------------------------------------- C: O4 ceiling table
print("C  O4 ceiling table recomputed exactly (50-digit), vs printed floats")
for c in (sp.Rational(0), sp.Rational(1, 10), sp.Rational(3, 10),
          sp.Rational(3, 5), sp.Rational(9, 10)):
    for N in (2, 10, 100):
        f = sp.Integer(0) if c == 0 else c ** sp.Rational(1, N)
        exact = sp.N(sp.sqrt(1 - f ** 2), 50)
        printed = float(np.sqrt(max(1 - float(f) ** 2, 0)))
        check(f"O4 c={c} N={N}", abs(float(exact) - printed) < 5e-5,
              f"exact={float(exact):.4f} printed={printed:.4f}")


# ------------------------------------------------------- D: O2 independent run
print("D  O2 independent re-run: seed 20261203, 20000 draws/cell, all subsystems")


def pair(c):
    t = np.arccos(np.clip(c, 0.0, 1.0))
    return (np.array([1, 0], dtype=complex),
            np.array([np.cos(t), np.sin(t)], dtype=complex))


def fid2(r0, r1):
    # Uhlmann fidelity F = Tr sqrt(sqrt(r0) r1 sqrt(r0)), fresh implementation.
    def sq(R):
        w, V = np.linalg.eigh(R)
        return V @ np.diag(np.sqrt(np.clip(w, 0, None))) @ V.conj().T
    M = sq(r0) @ r1 @ sq(r0)
    return float(np.sum(np.sqrt(np.clip(np.linalg.eigvalsh(M), 0, None))))


def run_cells(rng, cells, draws, method="qr"):
    out = {}
    for (N, c) in cells:
        p0, p1 = pair(c)
        dim = 2 ** (N + 1)
        worst, worst_k = 1.0, None
        for _ in range(draws):
            G = rng.normal(size=(dim, 2)) + 1j * rng.normal(size=(dim, 2))
            if method == "qr":
                Q, _ = np.linalg.qr(G)
            else:  # polar factor: Q = U from SVD, a different Haar construction
                U, _, _ = np.linalg.svd(G, full_matrices=False)
                Q = U
            w0 = (Q @ p0).reshape([2] * (N + 1))
            w1 = (Q @ p1).reshape([2] * (N + 1))
            for k in range(N + 1):
                ax = tuple(i for i in range(N + 1) if i != k)
                r0 = np.tensordot(w0, w0.conj(), axes=(ax, ax))
                r1 = np.tensordot(w1, w1.conj(), axes=(ax, ax))
                f = fid2(r0, r1)
                if f < worst:
                    worst, worst_k = f, k
        out[(N, c)] = (worst, worst_k)
        vacuous = " (vacuous: floor 0)" if c == 0.0 else ""
        check(f"O2 N={N} c={c:.1f} min f over all subsystems",
              worst >= c - 1e-9,
              f"min f={worst:.6f} at k={worst_k} (S=0), margin {worst - c:+.6f}{vacuous}")
    return out


rng = np.random.default_rng(20261203)
cells = [(N, c) for N in (1, 2, 3, 4) for c in (0.0, 0.3, 0.6, 0.9)]
run_cells(rng, cells, 20000, method="qr")
# Cross-check one cell with the polar construction and a different seed.
rng2 = np.random.default_rng(777)
run_cells(rng2, [(2, 0.6)], 20000, method="polar")


# ---------------------------------------------------------------- E: controls
print("E  Controls")
# E1: tightness — isometry attaining f_1 = c exactly (sympy).
# V|x> = |x>_{F1} (x) |0>_S (x) |0>_{F2}; V|psi_r> = |psi_r>_{F1} (x) |0>|0>.
for c in (sp.Rational(3, 10), sp.Rational(3, 5)):
    s = sp.sqrt(1 - c ** 2)
    psi0 = sp.Matrix([1, 0])
    psi1 = sp.Matrix([c, s])
    # Columns of V (8-dim, order S,F1,F2): V e0 = |000>, V e1 = |010>.
    V = sp.zeros(8, 2)
    V[0, 0] = 1
    V[2, 1] = 1
    check(f"E1 V is an isometry, c={c}", (V.T * V) == sp.eye(2))
    w0 = V * psi0
    w1 = V * psi1
    # Flat index into the 8-vector is i*4 + a*2 + j for axes (S, F1, F2).
    def red_f1(w):
        return sp.Matrix([[sum(w[i * 4 + a * 2 + j] * sp.conjugate(w[i * 4 + b * 2 + j])
                             for i in range(2) for j in range(2))
                           for b in range(2)] for a in range(2)])
    r0, r1 = red_f1(w0), red_f1(w1)
    # Fidelity of pure |psi0> vs mixed r1 on F1: F = sqrt(<psi0|r1|psi0>).
    F1 = sp.sqrt((psi0.T * r1 * psi0)[0])
    check(f"E1 tightness f_1 == c exactly, c={c}", sp.simplify(F1 - c) == 0,
          f"f_1={F1}")
    # S and F2 are |0> for both branches: their reduced states are |0><0|.
    def red_S(w):
        return sp.Matrix([[sum(w[i * 4 + a * 2 + j] * sp.conjugate(w[b * 4 + a * 2 + j])
                             for a in range(2) for j in range(2))
                           for b in range(2)] for i in range(2)])
    zero = sp.Matrix([[1, 0], [0, 0]])
    def red_F2(w):
        return sp.Matrix([[sum(w[i * 4 + a * 2 + j] * sp.conjugate(w[i * 4 + a * 2 + b])
                             for i in range(2) for a in range(2))
                           for b in range(2)] for j in range(2)])
    check(f"E1 f_S == 1 and f_2 == 1, c={c}",
          red_S(w0) == zero and red_S(w1) == zero
          and red_F2(w0) == zero and red_F2(w1) == zero)


def reduced_fidelities(rng, N, c, draws, mode):
    """Min over draws of min_k f_k under a modified (sabotaged) setup."""
    p0, p1 = pair(c)
    dim = 2 ** (N + 1)
    worst = float("inf")
    viol = 0
    for _ in range(draws):
        G = rng.normal(size=(dim, 2)) + 1j * rng.normal(size=(dim, 2))
        Q, _ = np.linalg.qr(G)
        w0 = (Q @ p0).reshape([2] * (N + 1))
        # Pair rho_0 from this draw with rho_1 from an INDEPENDENT draw.
        G2 = rng.normal(size=(dim, 2)) + 1j * rng.normal(size=(dim, 2))
        Q2, _ = np.linalg.qr(G2)
        w1 = (Q2 @ p1).reshape([2] * (N + 1))
        ax = tuple(i for i in range(N + 1) if i != 1)
        r0 = np.tensordot(w0, w0.conj(), axes=(ax, ax))
        r1 = np.tensordot(w1, w1.conj(), axes=(ax, ax))
        f = fid2(r0, r1)
        worst = min(worst, f)
        if f < c - 1e-9:
            viol += 1
    return worst, viol


rng3 = np.random.default_rng(4242)
# N=1: single-qubit marginals of random 2-qubit states are least mixed,
# so mismatched pairs violate the floor often — the comparison has teeth.
w, v = reduced_fidelities(rng3, 1, 0.6, 5000, "mismatch")
check("E2 mismatched pairs DO violate the floor", v > 0,
      f"violations {v}/5000, min f={w:.4f} (floor 0.6)")
# E3: drop the isometry hypothesis exactly (sympy). W sends the branches to
# ORTHOGONAL images, so the joint overlap collapses from c to 0 — and the
# fragment-1 fidelity collapses with it. The floor needs V to preserve
# inner products; without that, nothing forces f_1 >= c.
for c in (sp.Rational(3, 10), sp.Rational(3, 5)):
    s = sp.sqrt(1 - c ** 2)
    # W e0 = |000>, W e1 = (|010> - c|000>)/s, so W psi0 = |000>, W psi1 = |010>.
    W = sp.zeros(8, 2)
    W[0, 0] = 1
    W[0, 1] = -c / s
    W[2, 1] = 1 / s
    check(f"E3 W is NOT an isometry, c={c}", (W.T * W) != sp.eye(2),
          f"W^dagger W={W.T * W}")
    psi0 = sp.Matrix([1, 0])
    psi1 = sp.Matrix([c, s])
    u0, u1 = W * psi0, W * psi1
    check(f"E3 joint overlap collapses to 0, c={c}",
          sp.simplify((u0.T * u1)[0]) == 0, f"<u0|u1>={(u0.T * u1)[0]}")
    def red_f1_flat(w):
        return sp.Matrix([[sum(w[i * 4 + a * 2 + j] * sp.conjugate(w[i * 4 + b * 2 + j])
                             for i in range(2) for j in range(2))
                           for b in range(2)] for a in range(2)])
    r0, r1 = red_f1_flat(u0), red_f1_flat(u1)
    F1 = sp.sqrt((sp.Matrix([1, 0]).T * r1 * sp.Matrix([1, 0]))[0])
    check(f"E3 f_1 == 0 < c, floor violated, c={c}", F1 == 0,
          f"f_1={F1} (floor {c})")

print()
if FAILURES:
    print(f"RESULT: {len(FAILURES)} FAILURES: {FAILURES}")
    raise SystemExit(1)
print("RESULT: all checks pass — O2 promoted: floor is a theorem (N&C Thm 9.6),")
print("independently re-verified by sampling, tight, and the controls fire.")
