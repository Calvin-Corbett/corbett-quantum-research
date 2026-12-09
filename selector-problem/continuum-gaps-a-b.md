# Item 1's remainder: (a)'s two gaps and (b) — pass 25, 8 December 2026

Item 1 (the continuum limit) had, after passes 23–24, exactly three
pieces left: (a)'s two gaps — (1) flow existence for general
interacting fields, (2) convergence of the discrete Bell-jump beable
processes as h → 0 — and (b), the obstruction. This note settles what
can be settled about each of the three. Nothing here is a new result
about nature: gap 2 splits in half (one half closes on prior art),
gap 1 stays open with its barrier named, and (b) is sharpened from an
example into an exact if-and-only-if criterion.

## Gap 1 — flow existence for general interacting fields: still open

The (a)-closure in the continuum run assumes the probability-current
flow exists. That is a theorem for Schrödinger operators (Berndl et
al. 1995; Teufel & Tumulka 2005) and for the Bell-type QFT models
Dürr et al. exhibit (2004, 2005). For a general interacting field
Hamiltonian it is open, and the literature search this pass
(December 2026) found nothing that moves it. The reason is visible in
the qualifier Dürr et al. themselves put on their construction: "for
more or less any *regularized* quantum field theory there is a
corresponding theory of particle motion" (Dürr, Goldstein, Tumulka &
Zanghì, *Phys. Rev. Lett.* 93, 090402 (2004), abstract). The
construction needs a regularized Hamiltonian with finite jump rates —
the finiteness condition is Dürr et al., "Quantum Hamiltonians and
stochastic jumps", *Commun. Math. Phys.* 254, 129–166 (2005), §4.1 —
and the global-existence question is left open there (§4.3) and in
"Bell-type quantum field theories", *J. Phys. A* 38, R1–R43 (2005),
§6.6.

Two facts pin the barrier down:

1. There is no Bohmian-flow result even for the interacting field
   theories that *have* been constructed rigorously. The rigorous
   interacting Hamiltonians live in superrenormalizable models
   (φ⁴₂, φ⁴₃, Yukawa₂ — Glimm–Jaffe constructive field theory), and
   no flow-existence theorem for any of them was found.
2. In four dimensions, whether an interacting φ⁴ theory exists at all
   is still open: Ragin, "Could four-dimensional φ⁴ theory exist
   beyond the usual triviality arguments?", arXiv:2610.12672 (Oct
   2026): "The interacting finite-N family remains open." There is no
   Hamiltonian to define a flow on.

What would close gap 1: a global-existence theorem for the current
flow of an interacting QFT Hamiltonian (not a regularized
approximant), or a proof that the regularized Bell-type flows converge
as the cutoff is removed. Failure looks like this: if the
cutoff-removed limit has no flow (jump rates diverging, no
equivariant process), then (a) stays open outside the regular scope
and the repo's (a)-closure is exactly the regularized case — which is
what it already claims to be.

## Gap 2 — convergence of the Bell-jump beable processes: split in half

Attal–Pautrat prove the *unitary* dynamics converges as h → 0. The
question was whether the *beable* processes converge too. The answer
splits: the state half and the record half are closed by prior art;
the beable half is still open, and is now stated precisely enough to
be attacked.

**Closed — the state half.** Clément Pellegrini proved that the
discrete quantum trajectories — the conditional-state Markov chains
produced by repeated interactions plus measurement — converge in
distribution to the Belavkin stochastic Schrödinger equations:
- the diffusive case, "Existence, uniqueness and approximation of a
  stochastic Schrödinger equation: the diffusive case", *Ann.
  Probab.* 36, 2332–2353 (2008), arXiv:0709.1703 (existence and
  uniqueness of the diffusive Belavkin equation, plus approximation by
  repeated quantum interaction models; the convergence uses
  Kurtz–Protter weak convergence of stochastic integrals);
- the jump (Poisson) case, "Existence, uniqueness and approximation
  for stochastic Schrödinger equation: the Poisson case",
  arXiv:0709.3713 (random-measure formulation; existence and
  uniqueness of weak solutions; the discrete trajectories converge to
  the jump Belavkin equation).

So the conditional-state process has its h → 0 limit as a theorem, in
both the diffusive and the jump regimes. The record half is closed
inside the same theorems: the driving noise of the discrete
trajectories converges to the Wiener / Poisson noise of the Belavkin
equations. Recent extension: Jacquier, Kardaras & Viot,
"Stochastic limits of Quantum repeated measurements",
arXiv:2512.11462 (Dec 2025) — repeated interactions converge to
Volterra stochastic differential equations, i.e. the memory case.

**Still open — the beable half.** No theorem was found that the
Bell-jump *beable* process — the configuration trajectory guided by
the conditional wavefunction — converges in law on path space to the
continuous guidance flow. It does not follow from Pellegrini, for
three reasons: (i) Pellegrini's object is the conditional-*state*
process, not the configuration process; (ii) the map from conditional
wavefunction to guidance flow is singular at nodes, so convergence of
the state process does not imply convergence of the beable process
driven by it; (iii) the limit object itself — the continuous flow —
is exactly gap 1's missing theorem. Gaps 1 and 2 interlock: gap 2's
beable limit needs gap 1's flow to exist as the limit object.

What would close gap 2: a weak-convergence theorem for the *joint*
process (conditional state, beable configuration) in the
repeated-interaction limit, in the regular scope where the flow
exists. Failure looks like this: if the beable process has no limit,
or a different limit object than the guidance flow (e.g. the jump
rates' scaling produces extra diffusion that the flow does not have),
then the discrete and continuous Tilloy–Wiseman formulations are not
the same theory in the limit, and (a)'s continuum closure would need
a separate beable-side argument. Check E in the continuum run
verified the scaling mechanism (diffusive drift, Wiener variance,
Poisson rate), not the theorem; that stands.

## (b) — the fiber-constancy criterion

Pass 7's obstruction was an example: for the record r = x² on one
bath oscillator, with ψ(x, t) = e^{−x²/2}(1 + x e^{−it}), ṙ takes
different values at the two preimages (at t = π/4, r = 1: ṙ = −0.4142
at x = +1 vs +2.4142 at x = −1), so no closed velocity guidance law
for r exists. The example is now a criterion.

**Lemma (fiber constancy).** Let x(t) follow the guidance law
ẋ = v_ψ(x, t) with v_ψ = j_ψ/ρ_ψ, and let r(t) = g(x(t)) for smooth
g. Then ṙ = ∇g(x)·v_ψ(x, t) by the chain rule. A closed guidance law
ṙ = F(r, t) exists **iff** ∇g·v_ψ is constant on each fiber g⁻¹(r)
(for all r in the range, all t). Proof: (⇒) if F exists, ṙ at any two
preimages of r both equal F(r, t); (⇐) define F(r, t) as the common
fiber value. (Existence as a function is what is claimed; smoothness
of F is a further regularity question.)

**Consequence: (b) is ψ-dependent, not g-dependent.** The same record
admits a closed law for some wavefunctions and not others:

- *Positive case (check B1).* For the symmetric wavefunction
  ψ_sym(x, t) = e^{−x²/2}(1 + x²e^{−it}) the velocity field is odd,
  so 2x·v(x, t) is even and hence constant on the fibers {±√r} of
  g(x) = x²: the diagnostic D(t) = ṙ(+1, t) − ṙ(−1, t) is
  identically 0, and at t = π/4 both preimages give
  ṙ = 2 − 2√2. The record x² *does* admit a closed guidance law
  here.
- *Negative case (check B2).* For pass 7's ψ the diagnostic is
  D = 2√2 ≠ 0 at t = π/4 (ṙ = 1 − √2 vs 1 + √2, the exact forms of
  −0.4142 and +2.4142). No closed law exists for that ψ.
- *Time-dependence control (check B3).* Pass 7's ψ is real at t = 0,
  so v ≡ 0 and D(0) = 0: the obstruction switches on with time; the
  diagnostic is genuine, not vacuous.
- *Injective records (check B4).* For g(x) = x³ the fibers are
  singletons, so fiber-constancy holds vacuously — any injective
  record admits a closed law (the fiber condition is empty).
- *Sabotage control (check B5).* Adding an odd perturbation
  ε·x·e^{−it} to the symmetric ψ makes D nonzero exactly in
  proportion to the asymmetry: D(0, t) ≡ 0, D(1, π/4) =
  (12 + 2√2)/17 ≠ 0.

Exact checks in `claim1_tw_b_exact.py`, B0–B5 ALL PASS (symbolic).
B0 proves the current formula used throughout: for
ψ = e^{−x²/2}(1 + q(x)e^{−it}), j = −e^{−x²} sin(t) q′(x) for
generic q.

The second half of (b) stands unchanged: a non-invertible record
gives mixed conditional states, while TW's invertible linear record
(TW §2, Fourier-type transform) gives pure ones. What changes is the
first half: the obstruction is no longer "r = x² has no closed law"
but "a record admits a closed law iff the current-projected velocity
is fiber-constant — which depends on ψ". The reverse inclusion still
fails in the continuum for exactly one reason, (b); now (b) itself
has an exact if-and-only-if form. A record that is injective always
admits a law; a non-injective record admits one exactly for the
wavefunctions whose velocity field respects its fibers.

## References (all verified this pass)

- C. Pellegrini, "Existence, uniqueness and approximation of a
  stochastic Schrödinger equation: the diffusive case", *Ann.
  Probab.* 36, 2332–2353 (2008), arXiv:0709.1703. Abstract read;
  theorem statement (existence, uniqueness, approximation by
  repeated quantum interactions) verified from the full text.
- C. Pellegrini, "Existence, uniqueness and approximation for
  stochastic Schrödinger equation: the Poisson case",
  arXiv:0709.3713. Abstract read (random-measure formulation;
  discrete trajectories converge to the jump Belavkin equation).
- A. Jacquier, K. Kardaras & A. Viot, "Stochastic limits of Quantum
  repeated measurements", arXiv:2512.11462 (submitted 12 Dec 2025).
  Abstract read (repeated interactions → Volterra SDEs).
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Bohmian mechanics
  and quantum field theory", *Phys. Rev. Lett.* 93, 090402 (2004),
  arXiv:quant-ph/0303156. "For more or less any regularized quantum
  field theory" — already cited in the repo; the *regularized*
  qualifier is the new point here.
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Quantum
  Hamiltonians and stochastic jumps", *Commun. Math. Phys.* 254,
  129–166 (2005), arXiv:quant-ph/0303056, §4.1 (finiteness
  condition) and §4.3 (global existence left open). Already cited in
  the repo.
- A. Ragin, "Could four-dimensional φ⁴ theory exist beyond the usual
  triviality arguments?", arXiv:2610.12672 (Oct 2026). Abstract read
  ("The interacting finite-N family remains open").
