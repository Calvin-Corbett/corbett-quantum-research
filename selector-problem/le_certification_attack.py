"""
RED TEAM of LE / CM-2 AS AN EXPERIMENTAL CRITERION.

CM-2 (theorem) says: in an L-theory, realized states starting separable stay
separable, so trusted post-genesis measurement finding entanglement certifies
not-L. The theorem is about the SELECTOR's events. The exported CRITERION
silently assumes the selector's events are the only cross-region dynamics.
Real experiments have ordinary Hamiltonian interaction across the cut -- in
the gravity application the mediator IS that interaction.

ATTACK: interleave an ordinary entangling unitary with strictly L-compliant
local branch events, starting from a PRODUCT state. If entanglement appears,
genesis does not certify not-L, and the criterion as exported is unsound.

  X1  L-events only (local dephasing branch updates, q swept): CHSH of the
      realized/average state -- expect <= 2 always (CM-2 as a theorem holds)
  X2  same L-events PLUS ordinary interaction U(t) = exp(-i t Z(x)Z):
      CHSH from a product input -- expect > 2 (criterion broken)
  X3  concurrence of the realized state in X2, confirming genuine genesis
CHSH computed exactly by the Horodecki criterion: max = 2*sqrt(l1 + l2),
l1 >= l2 the two largest eigenvalues of T^T T with T_ij = tr(rho sigma_i (x) sigma_j).
Seed-fixed. NumPy only.
"""
import numpy as np

rng = np.random.default_rng(20260826)
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
S = [X, Y, Z]


def chsh_max(rho):
    T = np.array([[np.real(np.trace(rho @ np.kron(a, b))) for b in S] for a in S])
    ev = np.sort(np.linalg.eigvalsh(T.T @ T))[::-1]
    return 2 * np.sqrt(max(ev[0] + ev[1], 0))


def concurrence(rho):
    YY = np.kron(Y, Y)
    R = rho @ YY @ rho.conj() @ YY
    ev = np.sqrt(np.clip(np.sort(np.linalg.eigvals(R).real)[::-1], 0, None))
    return max(0.0, ev[0] - ev[1] - ev[2] - ev[3])


plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
PROD = np.outer(np.kron(plus, plus), np.kron(plus, plus).conj())   # product input


def l_event(rho, q, side):
    """L-compliant: local dephasing branch updates, K (x) id. Average over
       branches (what an experimenter without record access sees)."""
    Ks = [np.sqrt(1 - q) * I2, np.sqrt(q) * Z]
    lift = [np.kron(K, I2) if side == 0 else np.kron(I2, K) for K in Ks]
    return sum(K @ rho @ K.conj().T for K in lift)


def interact(rho, t):
    """ordinary Hamiltonian interaction across the cut (NOT a selection event)"""
    U = np.diag(np.exp(-1j * t * np.array([1, -1, -1, 1], dtype=complex)))
    return U @ rho @ U.conj().T


print("X1  L-events only, product input (CM-2 as a theorem)")
for q in (0.0, 0.1, 0.3, 0.5):
    r = l_event(l_event(PROD, q, 0), q, 1)
    print(f"    q={q:.1f}: CHSH_max = {chsh_max(r):.6f}   concurrence = {concurrence(r):.6f}")

print("X2  L-events PLUS ordinary interaction U = exp(-i t Z(x)Z), product input")
for t in (0.0, np.pi / 8, np.pi / 4):
    for q in (0.0, 0.1, 0.3):
        r = interact(PROD, t)
        r = l_event(l_event(r, q, 0), q, 1)
        flag = "GENESIS" if chsh_max(r) > 2 + 1e-9 else "no genesis"
        print(f"    t={t:.4f} q={q:.1f}: CHSH_max = {chsh_max(r):.6f}   "
              f"concurrence = {concurrence(r):.6f}   {flag}")

print("X3  verdict")
r = l_event(l_event(interact(PROD, np.pi / 4), 0.1, 0), 0.1, 1)
print(f"    strictly L-compliant events + ordinary interaction, product input:")
print(f"    CHSH_max = {chsh_max(r):.6f} > 2, concurrence = {concurrence(r):.6f} > 0")
print("    => entanglement genesis WITHOUT any non-L event. The exported")
print("    criterion is unsound unless cross-region interaction is excluded")
print("    or independently accounted for. CM-2 as a THEOREM is untouched (X1).")
