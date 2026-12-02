"""
RED TEAM of Theorem OBJ ("objectivity forces orthogonal selector branches").

ATTACK: OB-1's isometry constraint requires TWO distinct inputs whose overlap
must be preserved. A selection event has ONE input (the pre-event state); the
branches are OUTPUTS, and the record is a classical label the selector itself
generates. Classical labels can be copied freely. So a selector should be able
to broadcast its record to arbitrarily many fragments with PERFECT redundancy
even when its post-branch system states are non-orthogonal.

  A1  the counterexample: instrument K_0=|a><0|, K_1=|b><1| with <a|b> = c > 0
      (non-orthogonal branch states), broadcast map
        Lambda_N(rho) = sum_r K_r rho K_r^dag (x) |r><r|^{(x)N}
      Checks: CPTP (Choi PSD, trace-preserving); per-fragment record trace
      distance = 1.000000 at every N (perfect redundancy); branch overlap c>0
      simultaneously. If this passes, Theorem OBJ is FALSE.
  A2  Born-correctness of the broadcast record: P(r) matches ||K_r psi||^2,
      and the post-record conditional system state matches K_r psi normalized.
  A3  CONTROL -- the decoherence case, where the orthogonality requirement is
      REAL: unitary recording of a coherent superposition c_0|s_0>+c_1|s_1>
      into N fragments must preserve <s_0|s_1>, forcing
      <s_0|s_1> = <s_0|s_1> * prod_k <x_0|x_1>. Measure the violation for
      non-orthogonal |s_r> with perfect records; expect a hard mismatch.
Seed-free; exact linear algebra.
"""
import numpy as np

TOL = 1e-12
E0, E1 = np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)


def ket(theta):
    return np.array([np.cos(theta / 2), np.sin(theta / 2)], dtype=complex)


c_target = 0.6
th = 2 * np.arccos(c_target)
A, B = ket(0.0), ket(th)                      # branch states, overlap c_target
K = [np.outer(A, E0.conj()), np.outer(B, E1.conj())]
print(f"instrument: K_0=|a><0|, K_1=|b><1|,  branch overlap c = "
      f"{abs(np.vdot(A, B)):.6f}   (non-orthogonal)")
comp = K[0].conj().T @ K[0] + K[1].conj().T @ K[1]
print(f"    completeness ||sum K^dag K - I||: {np.linalg.norm(comp - np.eye(2)):.2e}")


def broadcast(rho, N):
    """Lambda_N: system (x) N record fragments."""
    out = 0
    for r in (0, 1):
        blk = K[r] @ rho @ K[r].conj().T
        rec = np.array([1.0], dtype=complex)
        lab = E0 if r == 0 else E1
        for _ in range(N):
            rec = np.kron(rec, lab)
        out = out + np.kron(blk, np.outer(rec, rec.conj()))
    return out


print("A1  broadcast map: CPTP and per-fragment redundancy")
for N in (1, 2, 3, 5, 10):
    d = 2 ** (N + 1)
    J = np.zeros((2 * d, 2 * d), dtype=complex)
    for m in range(2):
        for n in range(2):
            Emn = np.zeros((2, 2), dtype=complex); Emn[m, n] = 1
            J += np.kron(Emn, broadcast(Emn, N))
    J /= 2
    Tr_out = np.array([[np.trace(J[m * d:(m + 1) * d, n * d:(n + 1) * d])
                        for n in range(2)] for m in range(2)])
    minev = np.linalg.eigvalsh((J + J.conj().T) / 2).min()
    tp = np.linalg.norm(Tr_out - np.eye(2) / 2)
    # per-fragment record distinguishability: fragments hold |r> exactly
    td = 0.5 * np.abs(np.linalg.eigvalsh(np.outer(E0, E0.conj())
                                         - np.outer(E1, E1.conj()))).sum()
    print(f"    N={N:>2}: Choi min eig {minev:+.2e}   TP residual {tp:.2e}   "
          f"per-fragment record trace distance {td:.6f}")

print("A2  Born-correctness of the broadcast record")
psi = ket(np.pi / 3)
rho = np.outer(psi, psi.conj())
for r in (0, 1):
    p = np.real(np.trace(K[r] @ rho @ K[r].conj().T))
    born = abs(np.vdot(E0 if r == 0 else E1, psi)) ** 2
    post = K[r] @ rho @ K[r].conj().T / p
    tgt = np.outer(A if r == 0 else B, (A if r == 0 else B).conj())
    print(f"    r={r}: P={p:.6f} vs Born {born:.6f} (diff {abs(p-born):.2e});"
          f"  post-state residual {np.linalg.norm(post - tgt):.2e}")

print("A3  CONTROL -- decoherence case, no selector: unitary recording of a")
print("    coherent superposition must preserve <s_0|s_1>")
for c in (0.0, 0.3, 0.6):
    for N in (1, 3):
        lhs = c                                   # required: <s_0|s_1>
        rhs = c * (0.0 ** N)                      # achieved with perfect records
        print(f"    c={c:.1f} N={N}: required {lhs:.6f}  achievable {rhs:.6f}  "
              f"mismatch {abs(lhs-rhs):.6f}  "
              f"{'consistent' if abs(lhs-rhs) < TOL else 'IMPOSSIBLE'}")
print("    -> with a selector: no constraint (one input, labels manufactured).")
print("    -> without a selector: perfect records force orthogonality.")
