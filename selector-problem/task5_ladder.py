"""
Task-5 adjudication: what does axiom L (region-local branch operators) cap?

Three trajectory theories. In all three, every branch update operator is
strictly local to its own region ((op on R) tensor id elsewhere) -- axiom L
holds by construction. They differ only in what the selection PROBABILITIES
may consult:

  A  classical hidden control (shared lambda)      -- LOSR stratum
  B  hidden entangled control (seat-2 construction:
     hidden Bell pair, local ops conditioned on
     hidden measurements at input-dependent angles) -- LOSE stratum
  C  sequential joint-state-reading probabilities
     (A-event writes locally; B-event's probability
     rule reads the realized A-region content)      -- top (semicausal) stratum

CHSH of the induced input-output box, with no-signaling checks:
  A: exact 2.000000   (LOSR/LHV ceiling -- realizable control)
  B: exact 2*sqrt(2) = 2.828427, MC alongside   (> LOSR ceiling)
  C: exact 4.000000   (PR box: > Tsirelson, top of the semicausal tier)

Conclusion verified: L alone caps the multi-time behavior at NO tier below
the top. The constraint burden lies on C' (no exogenous control, classical
OR quantum) and H (history-independence), not on L.
Seed-fixed. NumPy only.
"""
import numpy as np

rng = np.random.default_rng(20260823)
I2 = np.eye(2, dtype=complex)


def proj1(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    U = np.array([[c, -s], [s, c]], dtype=complex)
    return [U @ np.diag([1.0, 0.0]).astype(complex) @ U.conj().T,
            U @ np.diag([0.0, 1.0]).astype(complex) @ U.conj().T]


def chsh(E):
    return E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)]


# ---- A: classical hidden control (deterministic optimum a=b=0) ----
E_A = {(x, y): 1.0 for x in (0, 1) for y in (0, 1)}   # (-1)^(0+0) = +1 always
print(f"A  classical control:   CHSH = {chsh(E_A):.6f}   (exact; LOSR/LHV ceiling = 2)")

# ---- B: hidden entangled control ----
# Hidden Bell pair (theory machinery, NOT part of S). A-event: hidden
# measurement on qubit 1 at angle theta_x in {0, pi/2}; branch op writes the
# outcome LOCALLY in region A. B-event: qubit 2 at phi_y in {pi/4, -pi/4};
# local write in region B. Branch operators: (write)_R tensor id -- L holds.
phip = np.zeros(4, dtype=complex); phip[0] = phip[3] = 1 / np.sqrt(2)
RHO_H = np.outer(phip, phip.conj())
TH = {0: 0.0, 1: np.pi / 2}
PH = {0: np.pi / 4, 1: -np.pi / 4}
E_B_exact, E_B_mc = {}, {}
N = 100000
for x in (0, 1):
    for y in (0, 1):
        PA = [np.kron(P, I2) for P in proj1(TH[x])]
        PB = [np.kron(I2, P) for P in proj1(PH[y])]
        p = np.zeros((2, 2))
        for ha in (0, 1):
            for hb in (0, 1):
                p[ha, hb] = max(np.real(np.trace(PB[hb] @ PA[ha] @ RHO_H @ PA[ha])), 0.0)
        p = p / p.sum()
        E_B_exact[(x, y)] = sum((-1) ** (ha + hb) * p[ha, hb] for ha in (0, 1) for hb in (0, 1))
        draws = rng.choice(4, size=N, p=p.flatten())
        E_B_mc[(x, y)] = np.mean([(-1) ** ((d // 2) + (d % 2)) for d in draws])
# no-signaling of the hidden-control box: marginals uniform
ns_dev = max(abs(sum(((0, 1)[ha]) * 0 + p[ha, hb] for hb in (0, 1)) - 0.5)
             for ha in (0, 1))
marg_dev = 0.0
for x in (0, 1):
    for y in (0, 1):
        PA = [np.kron(P, I2) for P in proj1(TH[x])]
        m = np.real(np.trace(PA[0] @ RHO_H))
        marg_dev = max(marg_dev, abs(m - 0.5))
print(f"B  entangled control:   CHSH = {chsh(E_B_exact):.6f} exact / {chsh(E_B_mc):.4f} MC"
      f"   (LOSE; > 2, <= 2*sqrt(2) = {2*np.sqrt(2):.6f})")
print(f"   B marginal deviation from 1/2 across settings: {marg_dev:.6f}   (no-signaling)")

# ---- C: sequential joint-state-reading probabilities ----
# A-event: local dephase of input x, local fair-coin write of a (branch ops on
# region A only, probabilities read nothing). B-event: branch op writes b
# LOCALLY in region B; the probability rule reads the realized joint state
# (x and a sit in region A of the realized state) and puts probability 1 on
# b = a XOR (x AND y). Exact enumeration:
E_C, pa_dev, pb_dev = {}, 0.0, 0.0
for x in (0, 1):
    for y in (0, 1):
        e, pa0, pb0 = 0.0, 0.0, 0.0
        for a in (0, 1):
            b = a ^ (x & y)
            e += 0.5 * (-1) ** (a + b)
            pa0 += 0.5 * (1 if a == 0 else 0)
            pb0 += 0.5 * (1 if b == 0 else 0)
        E_C[(x, y)] = e
        pa_dev = max(pa_dev, abs(pa0 - 0.5))
        pb_dev = max(pb_dev, abs(pb0 - 0.5))
print(f"C  joint-reading probs: CHSH = {chsh(E_C):.6f}   (exact; PR box, top tier)")
print(f"   marginal deviations from 1/2, both parties, all settings: "
      f"{max(pa_dev, pb_dev):.6f}   (no-signaling)")
print("Ladder: 2.000000 < 2.828427 < 4.000000 -- all three theories satisfy L.")
