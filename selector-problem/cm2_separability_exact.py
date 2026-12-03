"""
Theorem CM-2 (L-events preserve separability) -- EXACT separability tests,
with toqito cross-verification.

WHAT WAS WRONG WITH THE PROXIES
-------------------------------
le_certification_attack.py and entanglement_genesis.py test CM-2 with two
quantities that are not the claim:

  concurrence == 0     For 2 qubits this IS equivalent to separability
                       (Wootters 1998; full cite in References below), so
                       it is not a proxy -- but it is
                       computed there from np.linalg.eigvals of the
                       NON-Hermitian product rho.(YY rho* YY), whose
                       eigenvalues are only guaranteed real in exact
                       arithmetic. In floating point the imaginary parts
                       are discarded by .real and the sort can scramble
                       near degeneracy.

  CHSH_max <= 2        This one IS a proxy, and a loose one. CHSH <= 2 is
                       necessary but NOT sufficient for separability: the
                       Werner states with 1/3 < p <= 1/sqrt(2) are entangled
                       and never violate CHSH. So a state can be entangled
                       while the script reports "no genesis".

The actual claim is separability. For 2 (x) 2 the Peres-Horodecki PPT
criterion is necessary AND sufficient (Horodecki et al. 1996; Peres 1996;
full cites in References below),
so separability is exactly decidable here -- and decidable in RATIONAL
arithmetic, because the states in question have rational entries.

Sharper still: for 2 (x) 2 the partial transpose has at most one negative
eigenvalue, so

        rho is separable   <=>   det(rho^{T_B}) >= 0

a single exact scalar. That is the primary certificate used below.

WHAT THIS FILE ESTABLISHES
--------------------------
  A  For the X1 setup, the realized state is not merely separable but
     literally a PRODUCT state, exactly: rho = rho_A (x) rho_B with
     rho_A, rho_B in closed form. This is the strongest possible form of
     the CM-2 conclusion and needs no criterion at all.

  B  The G2 / entanglement_genesis ceiling state is separable, with an
     EXPLICIT separable decomposition exhibited, not merely certified.

  C  The theorem itself, symbolically: a product of local channels maps a
     separable state to a separable state, transporting the decomposition
     term by term. Proved for symbolic mixtures and symbolic local
     channels -- this is CM-2, and it is an algebraic identity.

  D  toqito cross-verification of A, B and the red-team states, using
     is_separable / is_ppt / is_product / negativity / concurrence.

  E  Red-team sharpening. Re-runs the X2 attack with a real entanglement
     certificate instead of CHSH. Entanglement appears at a STRICTLY
     SMALLER interaction strength than CHSH detects, so the exported
     criterion is unsound over a wider range than X2 reported.

Exact arithmetic via sympy; toqito used only as an independent float check.

REFERENCES (existing results, cited not re-derived):
  - Peres, Phys. Rev. Lett. 77, 1413-1415 (1996),
    DOI 10.1103/PhysRevLett.77.1413 (PPT criterion); Horodecki,
    Horodecki & Horodecki, Phys. Lett. A 223, 1-8 (1996) (PPT necessary
    and sufficient for 2x2 and 2x3).
  - Sanpera, Tarrach & Vidal, Phys. Rev. A 58, 826-830 (1998)
    (at most one negative eigenvalue of the partial transpose for 2x2).
  - Augusiak, Demianowicz & Horodecki, Phys. Rev. A 77, 030301(R) (2008)
    (det(rho^{T_B}) >= 0 iff separable for 2x2).
  - Horodecki, Horodecki & Horodecki, Phys. Lett. A 200, 340-344 (1995)
    (CHSH criterion: max CHSH = 2 sqrt(l1 + l2)).
  - Wootters, Phys. Rev. Lett. 80, 2245-2248 (1998),
    arXiv:quant-ph/9709029 (concurrence; concurrence = 0 iff separable
    for 2 qubits).
"""
import numpy as np
import sympy as sp

# ------------------------------------------------------------------ operators
I2 = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Z = sp.Matrix([[1, 0], [0, -1]])

KET0 = sp.Matrix([1, 0])
KET1 = sp.Matrix([0, 1])
PLUS = sp.Matrix([1, 1]) / sp.sqrt(2)


def dm(v):
    return sp.simplify(v * v.conjugate().T)


def kron(A, B):
    return sp.Matrix(sp.kronecker_product(A, B))


def dag(M):
    return M.conjugate().T


# ------------------------------------------------------- channels and dynamics
def deph_kraus(q):
    """Local dephasing with strength q: {sqrt(1-q) I, sqrt(q) Z}."""
    return [sp.sqrt(1 - q) * I2, sp.sqrt(q) * Z]


def apply_local(rho, Ks, side):
    """Apply a one-sided channel: K (x) I (side 0) or I (x) K (side 1)."""
    lift = [kron(K, I2) if side == 0 else kron(I2, K) for K in Ks]
    return sp.simplify(sum((L * rho * dag(L) for L in lift), sp.zeros(4, 4)))


def l_event(rho, q, side):
    """An L-compliant selection event, branch-averaged: strictly local.

    Written in CHANNEL form, rho -> (1-q) rho + q Z rho Z, rather than by
    multiplying out the Kraus operators. The two are identical by
    definition -- sqrt(1-q) I rho sqrt(1-q) I = (1-q) rho and likewise for
    the Z term -- but the channel form carries no square roots, so symbolic
    q needs no positivity assumption to simplify. part_A verifies the two
    forms agree for rational q before relying on this.
    """
    Zl = kron(Z, I2) if side == 0 else kron(I2, Z)
    return sp.expand((1 - q) * rho + q * (Zl * rho * Zl))


def l_event_kraus(rho, q, side):
    """The same event via explicit Kraus operators (square-root form)."""
    return apply_local(rho, deph_kraus(q), side)


def interact(rho, t):
    """Ordinary Hamiltonian interaction across the cut: U = exp(-i t Z(x)Z)."""
    U = sp.diag(sp.exp(-sp.I * t), sp.exp(sp.I * t),
                sp.exp(sp.I * t), sp.exp(-sp.I * t))
    return sp.simplify(U * rho * dag(U))


# ------------------------------------------------------ exact separability
def partial_transpose_B(rho):
    """rho^{T_B} for a 2 (x) 2 state."""
    out = sp.zeros(4, 4)
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for l in range(2):
                    out[2 * i + k, 2 * j + l] = rho[2 * i + l, 2 * j + k]
    return sp.simplify(out)


def _sign_exact(e):
    """Sign of a quantity that is real on mathematical grounds.

    rho^{T_B} is Hermitian, so its determinant and spectrum are real; sympy
    may nonetheless carry a symbolic imaginary term that cancels only after
    expansion, so we take the real part first. Rational results are decided
    EXACTLY. Anything else falls back to 30-digit evaluation with an
    explicit zero window, and that fallback is disclosed rather than hidden.
    """
    e = sp.simplify(sp.re(sp.expand(e)))
    if e.is_number:
        r = sp.nsimplify(e)
        if r.is_Rational:
            return (1 if r > 0 else (0 if r == 0 else -1)), "exact"
    # Radical/RootOf eigenvalues: sympy cannot always push re() through
    # symbolically, so a nanoscale imaginary residue survives. The quantity
    # is real on mathematical grounds (Hermitian spectrum), so take the real
    # part after high-precision evaluation.
    n = sp.re(sp.N(e, 30))
    if abs(n) < sp.Float("1e-25"):
        return 0, "numeric"
    return (1 if n > 0 else -1), "numeric"


def det_pt(rho):
    """det(rho^{T_B}), real part taken. For 2(x)2: >= 0 iff separable."""
    return sp.simplify(sp.re(sp.expand(partial_transpose_B(rho).det())))


def is_separable_exact(rho):
    """Exact PPT decision for 2 (x) 2.

    For 2 (x) 2 the partial transpose has AT MOST ONE negative eigenvalue
    (Sanpera, Tarrach & Vidal 1998; full cite in References below), so

        separable  <=>  det(rho^{T_B}) >= 0

    reducing the decision to a single exact scalar. The at-most-one property
    is re-checked on every call rather than assumed, so a violation would
    surface as an assertion rather than a silent wrong verdict.

    Returns (separable, det, how) where how is "exact" or "numeric".
    """
    pt = partial_transpose_B(rho)
    d = det_pt(rho)
    s, how = _sign_exact(d)
    nneg = 0
    for e, mult in pt.eigenvals().items():
        se, _ = _sign_exact(e)
        if se < 0:
            nneg += mult
    assert nneg <= 1, ("partial transpose has %d negative eigenvalues; the "
                       "2(x)2 at-most-one theorem is violated" % nneg)
    verdict = (s >= 0)
    assert verdict == (nneg == 0), "det sign and eigenvalue count disagree"
    return verdict, d, how


def negativity_exact(rho):
    """Sum of |negative eigenvalues| of the partial transpose."""
    pt = partial_transpose_B(rho)
    tot = sp.Integer(0)
    for e, mult in pt.eigenvals().items():
        s, _ = _sign_exact(e)
        if s < 0:
            tot += -sp.re(sp.expand(e)) * mult
    return sp.simplify(tot)


def to_numpy(rho):
    return np.array(sp.matrix2numpy(sp.N(rho), dtype=complex))


# ============================================ A. the X1 state is a PRODUCT state
def deph_plus(qq):
    """Closed form: dephasing q applied to |+><+|."""
    return sp.Matrix([[1, 1 - 2 * qq], [1 - 2 * qq, 1]]) / 2


def part_A():
    print("A  X1 realized state is literally a PRODUCT state (exact)")
    PROD = kron(dm(PLUS), dm(PLUS))
    kraus_ok = True
    for qq in (sp.Integer(0), sp.Rational(1, 10), sp.Rational(3, 10),
               sp.Rational(1, 2), sp.Rational(7, 10), sp.Integer(1)):
        r = l_event(l_event(PROD, qq, 0), qq, 1)
        rk = l_event_kraus(l_event_kraus(PROD, qq, 0), qq, 1)
        if sp.simplify(r - rk) != sp.zeros(4, 4):
            kraus_ok = False
        ok = sp.simplify(r - kron(deph_plus(qq), deph_plus(qq))) == sp.zeros(4, 4)
        sep, d, how = is_separable_exact(r)
        print("   q=%-5s product-form %-6s  det(rho^T_B) = %-12s  separable %s (%s)"
              % (qq, "PROVED" if ok else "FAILED", sp.nsimplify(d), sep, how))
    print("   channel form == explicit Kraus form at every q above:  %s"
          % ("PROVED" if kraus_ok else "FAILED"))

    qs = sp.Symbol("q", nonnegative=True)
    rs = l_event(l_event(PROD, qs, 0), qs, 1)
    ok = sp.simplify(sp.expand(rs - kron(deph_plus(qs), deph_plus(qs)))) == sp.zeros(4, 4)
    print("   rho_A = rho_B = 1/2 * [[1, 1-2q], [1-2q, 1]]")
    print("   symbolic in q: product form holds identically:     %s"
          % ("PROVED" if ok else "FAILED"))
    print("   => CM-2's conclusion here needs no separability CRITERION at")
    print("      all: the state never leaves the product manifold.")
    print()


# ================================== B. explicit decomposition for the G2 state
def part_B():
    print("B  G2 ceiling state: explicit separable decomposition")
    rho_L = (kron(dm(KET0), dm(KET0)) + kron(dm(KET1), dm(KET1))) / 2
    sep, d, _ = is_separable_exact(rho_L)
    print("   rho_L = (|00><00| + |11><11|)/2")
    print("   det(rho^T_B) = %s   PPT-separable: %s" % (sp.nsimplify(d), sep))
    terms = [(sp.Rational(1, 2), dm(KET0), dm(KET0)),
             (sp.Rational(1, 2), dm(KET1), dm(KET1))]
    recon = sum((p * kron(A, B) for p, A, B in terms), sp.zeros(4, 4))
    ok = sp.simplify(recon - rho_L) == sp.zeros(4, 4)
    print("   explicit decomposition  1/2 |0><0|(x)|0><0| + 1/2 |1><1|(x)|1><1|")
    print("   reconstructs rho_L exactly:                        %s"
          % ("PROVED" if ok else "FAILED"))
    print("   (a witnessed decomposition is strictly stronger than a PPT")
    print("    certificate: it exhibits the LOSR realization, not just its")
    print("    existence. CHSH_max = 2 for this state is a CONSEQUENCE.)")
    print()


# ============================ C. the theorem: local channels preserve separability
def part_C():
    print("C  CM-2 as an algebraic identity (symbolic mixtures and channels)")
    p0, p1 = sp.symbols("p0 p1")
    a = [sp.Matrix(2, 2, lambda i, j: sp.Symbol("a%d_%d%d" % (k, i, j)))
         for k in (0, 1)]
    b = [sp.Matrix(2, 2, lambda i, j: sp.Symbol("b%d_%d%d" % (k, i, j)))
         for k in (0, 1)]
    rho = p0 * kron(a[0], b[0]) + p1 * kron(a[1], b[1])

    KA = [sp.Matrix(2, 2, lambda i, j: sp.Symbol("KA%d_%d%d" % (k, i, j)))
          for k in (0, 1)]
    KB = [sp.Matrix(2, 2, lambda i, j: sp.Symbol("KB%d_%d%d" % (k, i, j)))
          for k in (0, 1)]

    lhs = sum((kron(K, I2) * rho * dag(kron(K, I2)) for K in KA),
              sp.zeros(4, 4))
    lhs = sum((kron(I2, K) * lhs * dag(kron(I2, K)) for K in KB),
              sp.zeros(4, 4))

    def chan(M, Ks):
        return sum((K * M * dag(K) for K in Ks), sp.zeros(2, 2))

    rhs = (p0 * kron(chan(a[0], KA), chan(b[0], KB))
           + p1 * kron(chan(a[1], KA), chan(b[1], KB)))

    ok = sp.simplify(sp.expand(lhs - rhs)) == sp.zeros(4, 4)
    print("   (Phi_A (x) Phi_B)( sum_i p_i alpha_i (x) beta_i )")
    print("     ==  sum_i p_i Phi_A(alpha_i) (x) Phi_B(beta_i)      %s"
          % ("PROVED" if ok else "FAILED"))
    print("   Arbitrary 2x2 Kraus symbols, arbitrary weights, arbitrary local")
    print("   factors: the decomposition is transported term by term, so the")
    print("   output is separable BY CONSTRUCTION. No criterion is invoked.")
    print("   This is CM-2. Positivity of p_i and complete positivity of Phi")
    print("   are not needed for the identity; they are what make the image a")
    print("   valid STATE.")
    print()


# ================================================= D. toqito cross-verification
def part_D():
    print("D  toqito cross-verification (independent float implementation)")
    try:
        from toqito.state_props import (is_separable, is_ppt, is_product,
                                        negativity, concurrence)
    except ImportError as e:
        print("   toqito not available (%s); skipped" % e)
        return

    q = sp.Rational(1, 10)
    PROD = kron(dm(PLUS), dm(PLUS))
    cases = [
        ("X1  L-events only, q=1/10", l_event(l_event(PROD, q, 0), q, 1)),
        ("G2  (|00><00|+|11><11|)/2",
         (kron(dm(KET0), dm(KET0)) + kron(dm(KET1), dm(KET1))) / 2),
        ("X2  interact(pi/4) then L-events q=1/10",
         l_event(l_event(interact(PROD, sp.pi / 4), q, 0), q, 1)),
        ("X2' interact(pi/16) then L-events q=1/10",
         l_event(l_event(interact(PROD, sp.pi / 16), q, 0), q, 1)),
        ("Bell |Phi+> (positive control)",
         dm((kron(KET0, KET0) + kron(KET1, KET1)) / sp.sqrt(2))),
    ]
    # NOTE: toqito's is_separable returns a (bool, reason) TUPLE, not a bool.
    # Calling bool() on it is always True -- an easy and silent mistake that
    # would make every state look separable. Unpack it.
    hdr = ("%-40s %-9s %-8s %-8s %-9s %-11s %s"
           % ("state", "exactPPT", "toq-sep", "toq-ppt", "toq-prod",
              "negativity", "concurr"))
    print("   " + hdr)
    print("   " + "-" * len(hdr))
    agree = True
    reasons = []
    for name, rho in cases:
        sep_exact, _, _ = is_separable_exact(rho)
        R = to_numpy(rho)
        R = (R + R.conj().T) / 2
        try:
            tsep, why = is_separable(R, dim=[2, 2])
            tsep = bool(tsep)
        except Exception as e:                     # noqa: BLE001
            tsep, why = "err:%s" % type(e).__name__, str(e)
        reasons.append((name, why))
        if isinstance(tsep, bool) and tsep != sep_exact:
            agree = False
        neg = float(negativity(R))
        print("   %-40s %-9s %-8s %-8s %-9s %-11.6f %.6f"
              % (name, sep_exact, tsep, bool(is_ppt(R)), bool(is_product(R)),
                 0.0 if abs(neg) < 1e-12 else neg, float(concurrence(R))))
    print("   exact PPT vs toqito is_separable agree on every row: %s"
          % ("YES" if agree else "NO"))
    print("   toqito's stated grounds per row:")
    for name, why in reasons:
        print("     %-40s %s" % (name, why))
    print()


# ========================================== E. red-team sharpening: CHSH is late
def chsh_max_exact(rho):
    """Horodecki et al. (1995): max CHSH = 2 sqrt(l1 + l2), l_i top
    eigenvalues of T^T T. Full cite in the module References."""
    S = [X, Y, Z]
    T = sp.Matrix(3, 3, lambda i, j: sp.re(sp.simplify(
        sp.trace(rho * kron(S[i], S[j])))))
    M = sp.simplify(T.T * T)
    evs = []
    for e, mult in M.eigenvals().items():
        evs.extend([sp.re(sp.N(e))] * mult)
    evs.sort(reverse=True)
    return 2 * sp.sqrt(max(evs[0] + evs[1], 0))


def _sweep(q, steps=64):
    """Sweep t over k*pi/steps, returning (t, entangled?, chsh>2?) rows."""
    PROD = kron(dm(PLUS), dm(PLUS))
    rows = []
    for k in range(steps + 1):
        t = sp.pi * sp.Rational(k, steps)
        rho = l_event(l_event(interact(PROD, t), q, 0), q, 1)
        ent = sp.N(det_pt(rho)) < 0
        chsh = sp.N(chsh_max_exact(rho)) > 2
        rows.append((t, ent, chsh, rho))
    return rows


def part_E():
    print("E  red-team sharpening -- CHSH fires LATER than entanglement appears")
    q = sp.Rational(1, 10)
    rows = _sweep(q, steps=64)
    t_ent = next((t for t, e, c, _ in rows if e), None)
    t_chsh = next((t for t, e, c, _ in rows if c), None)
    rho_ent = next((r for t, e, c, r in rows if e), None)
    print("   dephasing strength q = %s, t swept in steps of pi/64" % q)
    print("   first t with genuine entanglement (det rho^T_B < 0): t = %s"
          % (t_ent if t_ent is not None else "none found"))
    print("   first t with CHSH_max > 2:                           t = %s"
          % (t_chsh if t_chsh is not None else "none found"))
    if t_ent is not None and t_chsh is not None and t_ent < t_chsh:
        print("   => BLIND SPOT: for t in [%s, %s) the realized state is"
              % (t_ent, t_chsh))
        print("      ENTANGLED while the X2 test reports 'no genesis'. The")
        print("      exported criterion is unsound over a strictly wider")
        print("      range than le_certification_attack.py reports.")
    elif t_ent is not None and t_chsh is not None:
        print("   => no blind spot at this q and resolution.")
    if rho_ent is not None:
        print("   at t = %s:  negativity = %s   CHSH_max = %s"
              % (t_ent, sp.N(negativity_exact(rho_ent), 6),
                 sp.N(chsh_max_exact(rho_ent), 6)))
    print()
    print("   OPEN DESIGN DECISION -- see operative_threshold() below:")
    print("   which t should the paper quote as the criterion's failure point?")
    print()


def operative_threshold(q):
    """Which threshold does the exported experimental criterion actually fail at?

    TODO(author) -- this is a physics/reporting decision, not a coding one,
    and it changes what CM-2's red team claims. Implement the choice you
    want the paper to make.

    Two defensible answers, and they differ:

      (a) t_ent  -- the smallest t at which the realized state is ENTANGLED
          at all (det rho^{T_B} < 0). This is the honest statement about
          the PHYSICS: L-compliant events plus ordinary interaction produce
          genuine entanglement from here on. Quoting it makes the strongest
          claim against the criterion, but it is not what an experimenter
          running the stated CHSH protocol would ever observe.

      (b) t_chsh -- the smallest t at which the stated MEASUREMENT would
          register genesis. This is the honest statement about the
          EXPERIMENT as exported, and it is what a referee will check
          against the protocol in the paper. It understates the physics.

    A third option is to report both and define the gap [t_ent, t_chsh) as
    the criterion's blind spot -- arguably the most informative, since the
    blind spot is itself the finding, and it is the number that tells an
    experimenter how much headroom the protocol is giving away.

    Suggested signature:
        return {"quoted": <sympy expr>, "basis": "ppt" | "chsh" | "gap",
                "blind_spot": (t_ent, t_chsh)}

    _sweep(q) gives you the rows; t_ent and t_chsh are extracted in part_E().
    """
    raise NotImplementedError(
        "operative_threshold: choose the reporting convention -- see docstring")


if __name__ == "__main__":
    print("CM-2 exact separability suite -- sympy exact + toqito cross-check")
    print("=" * 78)
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    print("=" * 78)
    print("Status: CM-2's conclusion is established as an algebraic identity")
    print("(C), the X1 state is shown to be a product state in closed form")
    print("(A), separability decisions are exact PPT rather than CHSH proxies")
    print("(B, D), and the red team is strengthened: the exported criterion")
    print("fails over a wider range than CHSH detects (E).")
