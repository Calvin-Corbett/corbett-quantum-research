"""Check of the h = 0 dilution closed form (CALVIN_IDEAS I40 / DILUTION_DERIVATION.md, proposed in PR #5).

Prediction: for H = sum J Z_i Z_j, initial |+>^n, one burst of time tau, the two-qubit state on an edge
carries a factor cos(theta (z_a - z'_a))^(d_a - 1) per endpoint (theta = tau J, d = degree), which at
theta = 1.16 gives neighbor MI 0.285 (degree 2) and 0.055 (degree 4).

This script evaluates that closed form and compares it with a full state-vector simulation (scaled.py, h = 0,
so the burst is exact).  The closed form assumes the two ends of an edge share no neighbor.  The 3x4 torus
used in e12/e15 has triangles (its length-3 direction wraps into 3-cycles), so it is shown separately; the
4x4 torus has none.
"""
import itertools
import numpy as np
import scaled as S


def closed_form(theta, da, db):
    zs = (1, -1)
    basis = [(a, b) for a in zs for b in zs]
    r = np.zeros((4, 4), complex)
    for i, (za, zb) in enumerate(basis):
        for j, (wa, wb) in enumerate(basis):
            r[i, j] = 0.25 * np.exp(-1j * theta * (za * zb - wa * wb)) \
                * np.cos(theta * (za - wa)) ** (da - 1) * np.cos(theta * (zb - wb)) ** (db - 1)

    def ent(m):
        w = np.linalg.eigvalsh(m)
        w = w[w > 1e-13]
        return float(-(w * np.log(w)).sum())

    t = r.reshape(2, 2, 2, 2)
    return ent(np.einsum("abcb->ac", t)) + ent(np.einsum("abac->bc", t)) - ent(r)


def simulate(n, edges, J):
    Jd = {p: (J if p in edges else 0.0) for p in itertools.combinations(range(n), 2)}
    I = S.MI(S.burst(S.jmatrix(Jd, n), 0.0, 1.0, n, 0.1), n)
    return float(np.mean([I[p] for p in edges]))


if __name__ == "__main__":
    print("h = 0, tau = 1: neighbor mutual information, closed form vs full simulation")
    for J in (0.7, 1.16, 2.0):
        rows = [
            ("ring n=12 (degree 2)", closed_form(J, 2, 2), simulate(12, S.ring_edges(12), J)),
            ("4x4 torus (degree 4, no triangles)", closed_form(J, 4, 4), simulate(16, S.torus_edges(4, 4), J)),
            ("3x4 torus (degree 4, HAS triangles)", closed_form(J, 4, 4), simulate(12, S.torus_edges(3, 4), J)),
        ]
        for name, cf, sim in rows:
            print(f"  J={J:<5} {name:<36} closed form {cf:.4f}  simulation {sim:.4f}  diff {sim - cf:+.4f}")
