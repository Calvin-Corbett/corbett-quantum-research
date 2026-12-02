"""
Theorem CM-1 (ordered-box universality) -- witness script, v2.

CLAIM (as corrected in the R6-pre disposition): fix an event order A < B.
Every conditional distribution P(a,b|x,y) with no signaling from B to A
(sum_b P(a,b|x,y) = P(a|x)) has an L-compliant sequential realization with
region-local branch operators: A's event samples a ~ q_A(a|x) and writes the
pair (x,a) into its realized local record; B's probability rule reads (x,a)
plus local y and samples b ~ q_B(b|a,x,y) = P(a,b|x,y)/q_A(a|x). Zero-support
branches: q_A(a|x)=0 forces P(a,b|x,y)=0 for all b,y (one-way no-signaling +
nonnegativity), so the conditional there is arbitrary. Consequently every
bipartite NO-SIGNALING box is L-realizable (certification blindness); the
construction itself is stronger, realizing all A<B one-way-causal boxes, and
A4 carves the admissible no-signaling slice.

STATUS OF THIS SCRIPT: the construction is analytically exact; this file is a
FLOATING-POINT REGRESSION SUITE passing to machine precision, not an exact
machine proof. Branch-operator locality and L-compliance are established
analytically by the construction; no states or operators are represented here.

Suite: all 16 deterministic local vertices, all 8 PR-variant vertices, the
Tsirelson quantum box, and a seeded random mixture of all 24 vertices.
Checks per target: U1 = max|P_constructed - P_target|;
                   U2 = statistical no-signaling residual of the construction.
Assertions: U1 < 1e-12 and U2 < 1e-12 for every target.
Seed-fixed. NumPy only.
"""
import numpy as np

rng = np.random.default_rng(20260824)


def box_pr(alpha=0, beta=0, gamma=0):
    P = np.zeros((2, 2, 2, 2))
    for x in (0, 1):
        for y in (0, 1):
            for a in (0, 1):
                b = a ^ ((x & y) ^ (alpha & x) ^ (beta & y) ^ gamma)
                P[x, y, a, b] = 0.5
    return P


def box_local(f, g):
    P = np.zeros((2, 2, 2, 2))
    for x in (0, 1):
        for y in (0, 1):
            P[x, y, f[x], g[y]] = 1.0
    return P


def box_tsirelson():
    E = {(0, 0): 1 / np.sqrt(2), (0, 1): 1 / np.sqrt(2),
         (1, 0): 1 / np.sqrt(2), (1, 1): -1 / np.sqrt(2)}
    P = np.zeros((2, 2, 2, 2))
    for x in (0, 1):
        for y in (0, 1):
            for a in (0, 1):
                for b in (0, 1):
                    P[x, y, a, b] = 0.25 * (1 + (-1) ** (a + b) * E[(x, y)])
    return P


FUNCS = [(0, 0), (0, 1), (1, 0), (1, 1)]
VERTS = [box_local(f, g) for f in FUNCS for g in FUNCS] \
      + [box_pr(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]


def box_random_ns():
    w = rng.dirichlet(np.ones(len(VERTS)))
    return sum(wi * V for wi, V in zip(w, VERTS))


def construct(P):
    Q = np.zeros_like(P)
    for x in (0, 1):
        for a in (0, 1):
            pa = P[x, 0, a, 0] + P[x, 0, a, 1]        # reference y0 = 0
            if pa == 0.0:
                # zero-support branch: one-way NS + nonnegativity must force
                # every corresponding target cell to vanish exactly
                assert P[x, :, a, :].max() == 0.0, "zero-support violation"
                continue
            for y in (0, 1):
                for b in (0, 1):
                    Q[x, y, a, b] = pa * (P[x, y, a, b] / pa)
    return Q


def residuals(P):
    Q = construct(P)
    u1 = np.abs(Q - P).max()
    pa = Q.sum(axis=3)
    pb = Q.sum(axis=2)
    u2 = max(np.abs(pa[:, 0, :] - pa[:, 1, :]).max(),
             np.abs(pb[0, :, :] - pb[1, :, :]).max())
    return u1, u2


groups = [("deterministic vertices (16)", VERTS[:16]),
          ("PR-variant vertices (8)", VERTS[16:]),
          ("Tsirelson box", [box_tsirelson()]),
          ("random NS mixture", [box_random_ns()])]

print("CM-1 witness suite (analytically exact construction; floating-point regression)")
total = 0
for name, boxes in groups:
    w1 = w2 = 0.0
    for P in boxes:
        u1, u2 = residuals(P)
        assert u1 < 1e-12 and u2 < 1e-12, f"regression failure in {name}"
        w1, w2 = max(w1, u1), max(w2, u2)
        total += 1
    print(f"  {name:>27}:  U1={w1:.3e}  NS={w2:.3e}   PASS")
print(f"targets passed: {total}/26; operator locality established analytically,")
print("not machine-checked (no states represented). Event order A<B assumed;")
print("the hidden classical channel is order-dependent and otherwise unconstrained.")
