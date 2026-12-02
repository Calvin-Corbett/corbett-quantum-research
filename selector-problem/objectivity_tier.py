"""
Lemma OB-1 (redundancy-overlap tradeoff) and Theorem OBJ (objectivity forces
orthogonal selector branches) -- exact verification with controls.

NOTE ON A CORRECTED FIRST DRAFT: an earlier version of this script compared
random (non-SBS) isometries against the SYMMETRIC bound f >= c^(1/N) and
reported violations. The violations were real and the bound was mis-applied:
a general isometry may concentrate distinguishability in one fragment. The
correct pair of statements, verified below, is (i) a monotonicity floor that
holds for EVERY isometry, and (ii) a product identity that holds inside SBS
branch form -- which is what objectivity requires (Korbicz-Horodecki-Horodecki).

Setup: a selection event yields branches r with pre-record states |psi_r>,
overlap c = |<psi_0|psi_1>|. Axiom R_obj (objectivity) demands the record be
independently readable from N disjoint environment fragments -- the Spectrum
Broadcast Structure condition. Recording is physical, hence an isometry V
into S (x) F_1 (x) ... (x) F_N.

OB-1(i)  MONOTONICITY FLOOR (every isometry): partial trace cannot decrease
         fidelity, so each fragment's record-state fidelity f_k >= c. No
         fragment distinguishes better than the branches themselves.
OB-1(ii) SBS PRODUCT IDENTITY: if V|psi_r> = |phi_r>_S (x) |x_r^1> (x) ...
         (x) |x_r^N>, isometry gives  f_S * prod_k f_k = c  exactly. Hence
         symmetric redundancy obeys f >= c^(1/N), and asymmetric redundancy
         TRADES: sharpening one fragment blunts another, product fixed at c.
THEOREM OBJ: perfect objectivity (some fragment reading the record exactly,
f_k = 0) forces c = 0. Non-orthogonal selector branches cannot be objective.

  O1  product identity, constructed SBS branches, N = 1..4          exact
  O2  monotonicity floor over 20000 random isometries per cell      no violations
  O3  the redundancy trade inside SBS form (f_1 sharp => f_2 blunt)
  O4  the ceiling on simultaneous per-fragment trace distance vs c and N
Seed-fixed. NumPy only.
"""
import numpy as np

rng = np.random.default_rng(20260825)


def pair(c):
    t = np.arccos(np.clip(c, 0.0, 1.0))
    return (np.array([1, 0], dtype=complex),
            np.array([np.cos(t), np.sin(t)], dtype=complex))


def fid2(r0, r1):
    def sq(R):
        w, V = np.linalg.eigh(R)
        return V @ np.diag(np.sqrt(np.clip(w, 0, None))) @ V.conj().T
    M = sq(r0) @ r1 @ sq(r0)
    return float(np.sum(np.sqrt(np.clip(np.linalg.eigvalsh(M), 0, None))))


print("O1  SBS product identity  f_S * prod_k f_k = c   (symmetric construction)")
for N in (1, 2, 3, 4):
    for c in (0.0, 0.3, 0.6):
        f = c ** (1.0 / N) if c > 0 else 0.0
        v0, v1 = np.array([1], dtype=complex), np.array([1], dtype=complex)
        for _ in range(N):
            a, b = pair(f)
            v0, v1 = np.kron(v0, a), np.kron(v1, b)
        got = abs(np.vdot(v0, v1))
        print(f"    N={N} c={c:.1f}: f={f:.6f}  product={got:.6f}  residual {abs(got-c):.2e}")

print("O2  monotonicity floor f_k >= c over random isometries (20000 draws/cell)")
for N in (1, 2, 3):
    for c in (0.0, 0.3, 0.6):
        p0, p1 = pair(c)
        dim, worst = 2 ** (N + 1), 1.0
        for _ in range(20000):
            M = rng.normal(size=(dim, 2)) + 1j * rng.normal(size=(dim, 2))
            Q, _ = np.linalg.qr(M)
            w0, w1 = (Q @ p0).reshape([2] * (N + 1)), (Q @ p1).reshape([2] * (N + 1))
            ax = tuple(i for i in range(N + 1) if i != 1)
            r0 = np.tensordot(w0, w0.conj(), axes=(ax, ax))
            r1 = np.tensordot(w1, w1.conj(), axes=(ax, ax))
            worst = min(worst, fid2(r0, r1))
        ok = "OK" if worst >= c - 1e-9 else "VIOLATION"
        print(f"    N={N} c={c:.1f}: floor {c:.6f}   min observed f_1 {worst:.6f}   {ok}")

print("O3  redundancy trade inside SBS form, N=2 (f_S=1, f_1*f_2=c)")
for c in (0.3, 0.6):
    for f1 in (c, np.sqrt(c), 0.95):
        f2 = c / f1
        print(f"    c={c:.1f}: f_1={f1:.4f} -> f_2={f2:.4f}"
              f"   (fragment-2 trace distance {np.sqrt(max(1-f2*f2,0)):.4f})")

print("O4  simultaneous per-fragment trace-distance ceiling")
for c in (0.0, 0.1, 0.3, 0.6, 0.9):
    row = []
    for N in (2, 10, 100):
        f = c ** (1.0 / N) if c > 0 else 0.0
        row.append(f"N={N}: {np.sqrt(max(1-f*f,0)):.4f}")
    print(f"    c={c:.1f}  " + "   ".join(row))
print("    c=0 (orthogonal branches) is the unique case with perfect redundancy")
print("    at every N: objectivity forces orthogonality. THEOREM OBJ.")
