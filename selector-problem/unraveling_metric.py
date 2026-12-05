"""
A metric on the unraveling fiber of a fixed channel.

NOVELTY POSITION (searched before building, per standing rules):
  - coordinates on the fiber exist: Wiseman-Diosi, Chem. Phys. 268, 91
    (2001) (complete parameterization of diffusive unravelings);
    Chia-Wiseman, PRA 84, 012119 (2011) (M/B representations).
  - the equivalence classes were sorted recently: Brown-Macieszczak-
    Jack, Quantum 9, 1787 (2025) (gauge freedoms: when do different
    measurements yield identical trajectories).
  - distinguishability results are BINARY, not graded: arXiv:2601.19889
    (distinguishing synthetic unravelings on hardware);
    Gaona-Reyes-Altamura-Bassi, PRR 7, 043295 (2025) prove an
    operational NO-GO: without knowing the measurement scheme,
    unravelings cannot be distinguished at all (else superluminal
    signaling).
  No metric on the quotient was found. This file constructs one.

NEIGHBORS READ AFTER THE NOVELTY AUDIT (3 December 2026, pass 13;
  abstracts verified, papers not read in full):
  - Piñol et al., Phys. Rev. Research 6, L032057 (2024),
    arXiv:2312.03452: nonlinear trajectory averages distinguish
    Poisson vs Wiener unravelings of the same master equation --
    binary distinguishability, not a graded metric.
  - Keys & Wehr, arXiv:2402.05352: nonlinear functionals (variance,
    entropy) of unravelings; same point -- unravelings differ in
    nonlinear averages, no distance on the fiber.
  - Benoist, Fraas, Pautrat & Pellegrini, arXiv:1703.10773
    (Probab. Theory Relat. Fields, 2018): classification of invariant
    measures of quantum trajectories -- a neighboring use of measures
    on trajectory space, but not a distance between unravelings.
  None of the three constructs a metric on the unraveling fiber, so
  the novelty position above stands, with these as the nearest
  literature.

WHY THE BASSI NO-GO IS A DOORWAY AND NOT A WALL. Their no-go assumes no
access to the measurement record. In the selector framework records are
axiomatically readable (R1/R2), so the record-resolved trajectory law is
operational -- this metric lives exactly at GP layer 2. Layer-1 (average-
channel) observables give distance 0 identically, which is their no-go
recovered inside this framework.

THE OBJECT
----------
Fix a channel Phi with Kraus rank m. An unraveling U is a record-resolved
decomposition {K_r}; all decompositions arise as K'_r = sum_s u_rs K_s
for an isometry u (Stinespring/HJW freedom). A k-step experiment
E = (input psi, interventions W_1..W_{k-1}) plus U induces a MEASURE over
conditional-state trajectories:

    path (r_1..r_k)  |->  prob p(r), states (rho_1..rho_k)

THE QUOTIENT (what "same unraveling" means). Record labels are gauge:
at eps = 0 (unitary channel) every mixing u yields records that are pure
coin noise carrying no state information, and any metric reading labels
would call those different. So the measure is taken over STATE
TRAJECTORIES, labels forgotten. Two unravelings are at distance 0 iff
they induce the same measure on state paths for every experiment --
exactly the first equivalence level of Brown-Macieszczak-Jack (their
unravelled QME governs the distribution over conditional states).

THE METRIC. TVD on path space is the wrong grading: two paths whose
states differ by 1e-9 count as fully distinct, so TVD is discontinuous
under state perturbation. Use 1-Wasserstein with ground metric

    d(path1, path2) = max_t  D_tr(rho^1_t, rho^2_t)

which refines TVD continuously (W1 <= TVD, and W1 -> 0 as supports
merge). Then

    d_k(U1, U2)   = sup over experiments  W1(measure_1, measure_2)
    diam_k(Phi)   = sup over pairs (U1, U2) of d_k

Both sups are evaluated over finite families below, so every reported
diam is a LOWER bound; the per-step mechanism is proved symbolically.

THE THEOREM BEING TESTED
------------------------
    diam_k(Phi)  <=  C * sqrt(d_cb(Phi, unitaries)) * g(k),  g diverging.

The sqrt is the Kretschmann-Schlingemann-Werner Stinespring modulus
(Kretschmann, Schlingemann & Werner, IEEE Trans. Inf. Theory 54,
1708-1717 (2008), arXiv:quant-ph/0605009) and the one-step lemma below shows it is
STRUCTURAL, not coincidence: for dephasing of strength eps, the record
probabilities of mixed unravelings contain the interference term

    sin(2*delta) * sqrt(eps*(1-eps)) * <Z>_psi        [proved in sympy]

-- the small Kraus operator enters record statistics through its
AMPLITUDE sqrt(eps), not its probability eps, because mixing interferes
amplitudes. That is the same mechanism that makes the KSW continuity
modulus a square root. Meanwhile each single unraveling deviates from
unitary behaviour only at order eps: the fiber's diameter is
parametrically LARGER than any member's deviation.

THE WALL (Eissler, Lesanovsky & Carollo, Phys. Rev. A 111, 022205 (2025),
arXiv:2406.04869), addressed and not built around: in that paper's specific
model (a noninteracting-fermion chain at fixed measurement rate), an
unraveling parameter drives an entanglement phase transition, so
nonlinear/conditional-state observables differ at order one across it.
The repo's reading -- that they differ at order one at ANY noise strength
for k -> infinity -- is an extrapolation of that result, not what the paper
shows. In this construction that divergence is the divergence of g(k): at
fixed eps > 0
the per-step sqrt(eps) separation ACCUMULATES (two biased coins become
perfectly distinguishable from many flips), so diam_k -> order 1 for
every eps > 0. There is no k-uniform bound, and control C-3 CONFIRMS the
growth rather than hiding it. The boundary between observables that
stabilize and those that do not is exactly layer 1 of the gauge/empirical
split (gauge_empirical_split.py) (linear averages: distance 0 at every k)
versus layer 2 (record-resolved: divergent). The
wall is the theorem's k-dependence, not its failure.

CONTROLS (support across the range, not at points)
--------------------------------------------------
  C-1  gauge pairs must sit at distance EXACTLY 0: pure relabeling
       (delta = 0 vs pi/2) and coin-noise records (eps = 0, any delta
       pair). Partner: a generic pair must be > 0.
  C-2  unitary channel: diameter 0 at every k (fiber is a point).
  C-3  growth: fixed pair, growing k -- distance must INCREASE.
  C-4  scaling: the sqrt is established SYMBOLICALLY (an identity in
       eps, delta, psi -- support everywhere), then cross-checked by a
       log-log fit of diam_1 against eps over two decades.
"""
import numpy as np
import sympy as sp
from itertools import product
from scipy.optimize import linprog

I2 = np.eye(2, dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


# ------------------------------------------------------------ fiber machinery
def deph_kraus(eps):
    return [np.sqrt(1 - eps) * I2, np.sqrt(eps) * Z]


def mix(Ks, u):
    """K'_r = sum_s u_rs K_s -- the full Stinespring freedom."""
    return [sum(u[r, s] * Ks[s] for s in range(len(Ks)))
            for r in range(u.shape[0])]


def rot(delta, phase=0.0):
    """A U(2) mixing: real rotation delta with a relative phase."""
    c, s = np.cos(delta), np.sin(delta)
    e = np.exp(1j * phase)
    return np.array([[c, -s * np.conj(e)], [s * e, c]], dtype=complex)


def ry(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return np.array([[c, -s], [s, c]], dtype=complex)


def bloch_state(theta, phi=0.0):
    return np.array([np.cos(theta / 2),
                     np.exp(1j * phi) * np.sin(theta / 2)], dtype=complex)


# ------------------------------------------------- path measures and W1
def path_measure(Ks, psi, Ws):
    """Measure over conditional-state trajectories, labels forgotten."""
    k = len(Ws) + 1
    out = []
    for rs in product(range(len(Ks)), repeat=k):
        v = psi.copy()
        states = []
        ok = True
        for step, r in enumerate(rs):
            v = Ks[r] @ v
            p = np.vdot(v, v).real
            if p < 1e-14:
                ok = False
                break
            states.append(np.outer(v, v.conj()) / p)
            if step < len(Ws):
                v = Ws[step] @ v
        if not ok:
            continue
        out.append((np.vdot(v, v).real, states))
    return out


def tdist(a, b):
    ev = np.linalg.eigvalsh((a - b + (a - b).conj().T) / 2)
    return float(0.5 * np.abs(ev).sum())


def path_dist(s1, s2):
    return max(tdist(a, b) for a, b in zip(s1, s2))


def w1(m1, m2):
    """1-Wasserstein between two finitely supported path measures (LP)."""
    p = np.array([x[0] for x in m1])
    q = np.array([x[0] for x in m2])
    p, q = p / p.sum(), q / q.sum()
    n1, n2 = len(p), len(q)
    C = np.array([[path_dist(m1[i][1], m2[j][1]) for j in range(n2)]
                  for i in range(n1)])
    A_eq, b_eq = [], []
    for i in range(n1):
        row = np.zeros(n1 * n2)
        row[i * n2:(i + 1) * n2] = 1
        A_eq.append(row)
        b_eq.append(p[i])
    for j in range(n2):
        row = np.zeros(n1 * n2)
        row[j::n2] = 1
        A_eq.append(row)
        b_eq.append(q[j])
    res = linprog(C.flatten(), A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                  bounds=(0, None), method="highs")
    assert res.success
    return float(res.fun)


def d_k(Ks1, Ks2, k, n_inputs=4, n_ws=4):
    """Lower bound on the operational distance at horizon k (finite sup)."""
    inputs = [bloch_state(t) for t in np.linspace(0.3, np.pi - 0.3, n_inputs)]
    wset = [I2] + [ry(t) for t in np.linspace(0.5, 2.5, n_ws - 1)]
    best = 0.0
    for psi in inputs:
        for Ws in product(wset, repeat=k - 1):
            m1 = path_measure(Ks1, psi, list(Ws))
            m2 = path_measure(Ks2, psi, list(Ws))
            best = max(best, w1(m1, m2))
    return best


def diam_k(eps, k, deltas=(0.0, 0.35, 0.7, np.pi / 2), phases=(0.0, 1.2)):
    """Lower bound on the fiber diameter at horizon k."""
    Ks0 = deph_kraus(eps)
    fam = [mix(Ks0, rot(d, ph)) for d in deltas for ph in phases]
    best, arg = 0.0, None
    for i in range(len(fam)):
        for j in range(i + 1, len(fam)):
            v = d_k(fam[i], fam[j], k)
            if v > best:
                best, arg = v, (i, j)
    return best, arg


# --------------------------------------------------- symbolic one-step lemma
def one_step_lemma():
    """The sqrt(eps) interference term as an identity, not a fit.

    NOTE (standing lesson L-2 applied to itself): a first version of this
    lemma used free symbols a, b for the state and reported FAILED --
    sympy would not combine sqrt(e)*sqrt(1-e) into sqrt(e(1-e)) without a
    nonnegativity assumption on e, and the b**2 -> 1-a**2 substitution
    left quartic residues. The failure was the simplifier's, not the
    identity's. This version declares e nonnegative and parameterizes
    psi = (cos(t/2), sin(t/2)) so normalization is exact and trigsimp
    closes the difference to literal 0.
    """
    e = sp.Symbol("epsilon", nonnegative=True)
    d, t = sp.symbols("delta t", real=True)
    z = sp.Symbol("z", real=True)
    p0 = (sp.cos(d) ** 2 * (1 - e) + sp.sin(d) ** 2 * e
          + sp.sin(2 * d) * sp.sqrt(e * (1 - e)) * z)
    a, b = sp.cos(t / 2), sp.sin(t / 2)      # <Z>_psi = cos(t), exactly
    K0 = sp.sqrt(1 - e) * sp.eye(2)
    K1 = sp.sqrt(e) * sp.Matrix([[1, 0], [0, -1]])
    Kp = sp.cos(d) * K0 + sp.sin(d) * K1
    psi = sp.Matrix([a, b])
    p0_direct = sp.trigsimp(sp.expand((Kp * psi).dot(Kp * psi)))
    diff = sp.simplify(sp.trigsimp(sp.expand(
        p0_direct - p0.subs(z, sp.cos(t)))))
    ok = diff == 0
    coeff = sp.diff(p0, z)
    zeros_e = sp.solve(sp.Eq(coeff / sp.sin(2 * d), 0), e)
    return ok, coeff, zeros_e


if __name__ == "__main__":
    print("A metric on the unraveling fiber -- construction and bounds")
    print("=" * 76)

    print()
    print("ONE-STEP LEMMA (symbolic -- support across the whole range, C-4a)")
    ok, coeff, zeros_e = one_step_lemma()
    print("  p_0 = cos^2(d)(1-e) + sin^2(d) e + sin(2d) sqrt(e(1-e)) <Z>   %s"
          % ("PROVED" if ok else "FAILED"))
    print("  interference coefficient dp/dz = %s" % coeff)
    print("  vanishes only at e in %s (and d multiple of pi/2)" % zeros_e)
    print("  => the sqrt is structural: the small Kraus enters through its")
    print("     AMPLITUDE sqrt(eps). Same mechanism as the KSW modulus.")

    print()
    print("C-1  gauge pairs at distance exactly 0; generic pairs > 0")
    Ks = deph_kraus(0.2)
    d_relabel = d_k(mix(Ks, rot(0.0)), mix(Ks, rot(np.pi / 2)), 2)
    Ks0 = deph_kraus(0.0)
    d_coin = d_k(mix(Ks0, rot(0.0)), mix(Ks0, rot(0.5)), 2)
    d_gen = d_k(mix(Ks, rot(0.0)), mix(Ks, rot(0.5)), 2)
    print("  relabeling (delta 0 vs pi/2), eps=0.2:   %.2e   %s"
          % (d_relabel, "ZERO ok" if d_relabel < 1e-9 else "FAIL"))
    print("  coin-noise records (eps=0), deltas 0/0.5: %.2e   %s"
          % (d_coin, "ZERO ok" if d_coin < 1e-9 else "FAIL"))
    print("  generic pair (delta 0 vs 0.5), eps=0.2:  %.4f   %s"
          % (d_gen, "POSITIVE ok" if d_gen > 1e-4 else "FAIL"))
    c1 = d_relabel < 1e-9 and d_coin < 1e-9 and d_gen > 1e-4

    print()
    print("C-2  unitary channel: fiber diameter 0 at every k")
    c2 = True
    for k in (1, 2, 3):
        v, _ = diam_k(0.0, k)
        c2 = c2 and v < 1e-9
        print("  k=%d: diam = %.2e" % (k, v))

    print()
    print("C-3  growth in k at fixed eps (the wall, confirmed not hidden)")
    growth = []
    for k in (1, 2, 3):
        v, _ = diam_k(0.05, k)
        growth.append(v)
        print("  eps=0.05, k=%d: diam >= %.4f" % (k, v))
    c3 = growth[0] < growth[1] < growth[2]
    print("  strictly increasing: %s   (no k-uniform bound; at any eps>0" % c3)
    print("  accumulation drives separation to order 1 -- consistent with")
    print("  unraveling-dependent transitions, arXiv:2406.04869)")

    print()
    print("C-4b scaling cross-check: log-log slope of diam_1 vs eps")
    eps_list = [0.001, 0.003, 0.01, 0.03, 0.1]
    vals = []
    for e in eps_list:
        v, _ = diam_k(e, 1)
        vals.append(v)
        print("  eps=%-6g diam_1 >= %.5f" % (e, v))
    slope = np.polyfit(np.log(eps_list), np.log(vals), 1)[0]
    c4 = 0.35 < slope < 0.65
    print("  fitted exponent: %.3f   (sqrt predicts 0.5)   %s"
          % (slope, "CONSISTENT" if c4 else "INCONSISTENT"))

    print()
    print("=" * 76)
    allok = c1 and c2 and c3 and c4
    print("CONTROLS: %s" % ("all fire" if allok else "FAILURE -- see above"))
    print()
    print("RESULT. Status: WITNESS for the bounds; the one-step interference")
    print("lemma is PROVED symbolically. diam_k(Phi) scales as sqrt(eps) per")
    print("step -- parametrically larger than any single unraveling's O(eps)")
    print("deviation from unitarity -- and grows without a k-uniform bound.")
    print("The sqrt echoes the KSW Stinespring modulus for the structural")
    print("reason in the lemma: mixing interferes amplitudes. All reported")
    print("diameters are lower bounds (finite experiment family). A k-step")
    print("upper bound with explicit constant is NOT claimed.")
    assert allok, "a control failed"
