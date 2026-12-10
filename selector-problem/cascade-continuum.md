# The reconstruction cascade in continuous time — it is the Belavkin quantum filter

Analysis run, 7 December 2026 (Jett, pass 24).
Companion to [r1r2-continuum.md](r1r2-continuum.md) (R1/R2 translated,
pass 23), [claim1-tw-subquestion-a-continuum.md](claim1-tw-subquestion-a-continuum.md)
(the (a) closure in the regular scope), [claim1-tw-linearity.md](claim1-tw-linearity.md)
(the (b) obstruction), [continuum-markov-bridge.md](continuum-markov-bridge.md),
OPEN-ITEMS.md items 1 and 4, and selector-statement-v3.md §4 named gaps.

## The question

Item 1's comb half, as pass 23 left it: the comb machinery exists in
continuous form (the process tensor, Pollock et al. 2018; the fully
continuous process tensor, Wassner et al. 2026), but the repo's
specific use — record-resolved statistics as comb data feeding the
reconstruction cascade (R2 → comb data → dilation) — was still
untranslated. This file does that translation. It also records what
the translation costs: in continuous time the cascade is not a new
object. It is quantum filtering, which is prior art.

## 1. The discrete cascade, stated once

The reconstruction in Claim 1 runs in three steps:

1. **R2** makes the record-resolved multi-time statistics ordinary
   comb data: the joint law P(r_1, …, r_n) of the records is the comb
   contracted with the record instruments.
2. **The cascade** conditions on the record step by step: at event k
   the state is updated by the Lüders/Bayes rule for the record
   outcome r_k, producing the conditional state trajectory
   ρ(r_1), ρ(r_1, r_2), …, ρ(r_1, …, r_n).
3. **The comb realization theorem** (Ozawa's single-time dilation
   assembled multi-time) turns the comb data into a conditioned
   dilation.

Step 2 is the cascade. Everything in this file is about step 2 in
continuous time; steps 1 and 3 translate by the process tensor and
its realization, which are already in the literature (see §2).

## 2. The translation, object by object

| Discrete object (repo) | Continuous-time object (literature) |
|---|---|
| Comb (finite events) | Process tensor — Pollock et al. 2018; fully continuous form, Wassner et al. 2026 (discrete multi-partite Choi state becomes a vector in bosonic Fock space) |
| Record-resolved statistics P(r_1, …, r_n) | Process tensor contracted with the record instruments — the multi-time record law (pass 23, R2-2 closed form, is the two-step instance) |
| Cascade step: Lüders/Bayes update at event k | Quantum filter increment — the Belavkin stochastic master equation (SME) |
| Cascade output: conditional state trajectory | Stochastic Schrödinger equation solution — the quantum trajectory, conditioned on the continuous record |
| Cascade input identity: comb data reconstructs the trajectory | Process-tensor reconstruction from interventions: Milz, Pollock & Modi 2018 (reconstruction with limited control); Pollock & Modi 2018 (master equation reconstructed from process data) |

Two scope notes. First, the process tensor is a bosonic-field (Fock
space) construction; the repo's finite-dimensional discrete setting
maps onto it through the Attal–Pautrat limit, not directly (pass 23).
Second, Milz–Pollock–Modi's reconstruction with limited control
yields a "restricted" descriptor that surprisingly need not be
completely positive — that caveat is about what partial intervention
data can reconstruct, not about the cascade itself, which assumes the
full record-resolved statistics (complete control over the record
instruments). It is recorded so the reconstruction claim is not
overstated.

## 3. The cascade is the Belavkin filter — prior art, not a new result

The continuous-time form of step 2 is textbook quantum trajectory
theory, and the derivation runs the same way the repo's discrete
cascade does — repeated weak measurements, conditioned step by step,
taken to the diffusive limit:

- **Jacobs & Steck** derive the stochastic master equation for the
  continuous measurement of an observable from generalized
  measurements — exactly the discrete-cascade-to-filter passage
  (their §§III–IV; the linear stochastic Schrödinger equation is
  their Eq. (29), the normalized form Eq. (30), and the SME their
  Eq. (32): dρ = −k[X, [X, ρ]] dt + √(2k)(Xρ + ρX − 2⟨X⟩ρ) dW).
  They note the SME "was first derived by Belavkin".
- **Belavkin 1992** is the origin: the filtering equation, and the
  theorem that statistical predictability holds iff the output
  satisfies nondemolition (pass 23).
- **Bouten, van Handel & James 2007** give the textbook statement of
  the nondemolition condition and the filtering equations (pass 23).

Consequence, stated plainly: **the reconstruction cascade, translated
into continuous time, is the Belavkin quantum filter. That is prior
art, and the repo claims nothing about it.** What the repo owns is
the discrete assembly (Claim 1) and the selector framing — the
statement that readability is what makes the assembly run. In
continuous time the assembly's content is the filter, and the filter
is fifty years of measurement theory. This file therefore cites the
filter rather than re-deriving it, and the exact checks in §4 verify
only that the repo's own minimal model converges to it — they do not
re-prove filtering theory.

## 4. Exact checks — `cascade_continuum_exact.py`

Minimal model (same as pass 23): system qubit S in
|ψ⟩ = a|0⟩ + b|1⟩ (a, b real, a² + b² = 1), fresh pointer ancilla
A_k in |0⟩ each step, U = exp(−iθ σ_z^S ⊗ σ_y^{A_k}), pointer read
in the X basis, record r_k = ±1. m = ⟨σ_z⟩ = a² − b²,
u = sin 2θ, f = log((cos θ + sin θ)/(cos θ − sin θ)). All identities
are polynomials in (a, b, c, s) reduced modulo c² + s² = 1 and
a² + b² = 1 — exact, no floating point, no sampling. 7 checks,
ALL PASS.

- **C0 — Kraus operators from the interaction.** K_r =
  (c I + r s σ_z)/√2, verified against the physical interaction
  (I ⊗ ⟨x_r|) U (I ⊗ |0⟩) by explicit matrix computation.
- **C1 — cascade closed form.** The unnormalized conditional state
  after n steps is diag(a²∏(c + r_k s)², b²∏(c − r_k s)²)/2ⁿ with
  off-diagonal ab·(c² − s²)ⁿ/2ⁿ — verified by explicit matrix
  computation for n = 1, 2, 3, all record strings.
- **C2 — one-step Bayes update, log-odds form.** The conditional
  mean updates as m′ = (m + r u)/(1 + r m u), and tanh f = u
  exactly, so the log-odds does a random walk L′ = L + 2 f r: the
  unnormalized (Zakai) log-odds is linear in the record.
- **C3 — diffusive limit of the log-odds.** With θ = g√(t/n):
  E[2fS_n] → 8 m g²t and Var(2fS_n) → 16 g²t, where S_n = Σ r_k —
  the Zakai solution's moment structure, L_0 + 8 m g²t + 4 g W_t.
- **C4 — conditional-mean filter (Belavkin SME).** E[Δm | m] = 0
  exactly (martingale — the innovation) and
  Var(Δm | m) = (1 − m²)²u²/(1 − m²u²) exactly, so in the
  diffusive limit d m_t = 2 g (1 − m_t²) dW_t. This is Jacobs &
  Steck Eq. (32) with X = σ_z and k = g²/2: the dephasing rate
  −4k = −2g² (per-step ρ_01 → cos 2θ·ρ_01, limit checked) and
  the diffusion coefficient 2√(2k) = 2g both match. The cascade
  **is** the filter, in this model, exactly.
- **C5 — cascade/comb consistency.** Summing the unnormalized
  conditional states over all records returns the unconditional
  (average) evolution, and Tr[ρ̃(r_1, r_2)] reproduces the pass-23
  joint law ¼[1 + (r_1+r_2) m u + r_1 r_2 u²] — the cascade
  consumes exactly the process-tensor (comb) data.
- **C6 — failure mode, exhibited not hypothesized.** With a σ_x
  intervention between steps, the true post-intervention ⟨σ_z⟩ is
  0 exactly (X-dephasing), while the cascade that ignores the
  intervention outputs m′ = (m + r_2 u)/(1 + r_2 m u) ≠ 0
  (4/5 at m = u = 1/2, r_2 = +1). The record carries no
  information (P(r_2=+) = 1/2, pass 23 R2-3), so the cascade's
  update is spurious: with R2 broken there is no system-only
  reconstruction. The cascade's continuous limit exists only
  where R2-continuum (Belavkin nondemolition, pass 23) holds.

The script is registered in `verify_all_exact.py` as a PROVED
(symbolic) entry.

## 5. Filtering is not smoothing — and the cascade cannot be smoothed

The cascade conditions on the record up to time t — that is
filtering. **Quantum state smoothing** (Guevara & Wiseman 2015)
conditions on the record both before *and after* the estimation
time, and gives a better estimate than the filtered state: the
smoothed state is a convex average of the "true" pure states over a
smoothed distribution for a hypothetical unobserved record that
would complete the monitoring. The distinction matters here because
smoothing is now experimental, not just theoretical: Yokoyama et
al. (2026) demonstrated it with an optical parametric oscillator
and two homodyne detectors, improving state purification by
10.3% ± 1.6% and squeezing restoration by 7.6% ± 2.6% over
conventional filtering.

The cascade cannot be "improved" by smoothing without changing what
the reconstructed state is. The selector's realized state at time t
is conditioned on the record up to t; a smoothed state conditions on
future records, which A5 (no retrocausation) forbids for the
realized state. The smoothed state is an *estimate* of the state,
not the realized state — Guevara–Wiseman's construction is explicit
about this (the smoothed state averages over a hypothetical
unobserved record). So the cascade's direction is fixed by the
framework: filtering, not smoothing. The smoothing experiment is
recorded because it is the nearest laboratory result to the
cascade's neighborhood, and it confirms the filter/smoother split
is real physics, not a bookkeeping choice.

## 6. Survival verdicts for item 1

- **The comb half of item 1 is now closed.** The cascade translates:
  comb → process tensor, cascade step → Belavkin filter increment,
  cascade output → quantum trajectory, and the translation is
  verified exactly in the minimal model (C1–C5). The remaining
  qualification is the one pass 23 already recorded: the fully
  continuous process tensor is a bosonic-field construction, and
  the repo's finite-dimensional setting reaches it through the
  Attal–Pautrat limit.
- **Claim 1 — verdict unchanged.** The cascade's translation does not
  touch the iff: (b) still obstructs it in the continuum (pass 7),
  and (a)'s two gaps stand. What the translation adds is a
  precondition, already recorded in pass 23: R2-continuum
  (nondemolition) is necessary for the cascade to have a
  system-only continuous limit at all (C6).
- **Claim 2 — no continuous-time analog found; second search.**
  A targeted search this pass ("causal but not localizable" +
  continuous time / process tensor) returned only the process-tensor
  framework itself (Wassner et al. 2026) and the reconstruction
  literature (Milz et al. 2018) — no continuous-time
  causal-but-not-localizable example. Status stays "unknown",
  narrowed to the same precise question as pass 23.
- **Item 1 status after this pass.** R1/R2 translated (pass 23);
  the cascade translated (this pass). What is still open, exactly:
  (a) gap 1 (flow existence for general interacting fields),
  (a) gap 2 (convergence of the discrete Bell-jump beable processes
  as the step goes to zero), (b) (the obstruction), and Claim 2's
  continuous-time analog (unknown, searched twice).

## 7. Adjacent work noted, not adopted

- **Wiseman & Milburn**, *Quantum Measurement and Control*,
  Cambridge University Press, 2010 (first published 2009) — the
  comprehensive treatment of quantum measurement and
  measurement-based control; the filter/smoother and trajectory
  machinery of §§3–5 sits in it. Cited as the textbook, not read
  for this pass beyond the bibliographic record.

## References (all verified this run unless marked)

- K. Jacobs & D. A. Steck, "A straightforward introduction to
  continuous quantum measurement", *Contemp. Phys.* 47, 279–303
  (2006), DOI 10.1080/00107510601101934, arXiv:quant-ph/0611067.
  The SME is derived from generalized (repeated weak) measurements
  (§§III–IV); the linear SSE is Eq. (29), the normalized SSE Eq.
  (30), the SME Eq. (32), the record form Eq. (34). Full text read
  (arXiv PDF): the SME "was first derived by Belavkin".
- V. P. Belavkin, "Quantum stochastic calculus and quantum
  nonlinear filtering", *J. Multivariate Anal.* 42, 171–201 (1992),
  DOI 10.1016/0047-259X(92)90042-E, arXiv:math/0512362. (Verified
  pass 23; the filtering equation and the nondemolition theorem.)
- L. Bouten, R. van Handel & M. R. James, "An introduction to
  quantum filtering", *SIAM J. Control Optim.* 46, 2199–2241
  (2007), DOI 10.1137/060651239. (Verified pass 23; textbook
  statement of the nondemolition condition and filtering equations.)
- H. M. Wiseman & G. J. Milburn, *Quantum Measurement and Control*,
  Cambridge University Press, 2010, ISBN 9780521804424. (Title,
  authors, publisher, year verified by search; not read.)
- F. A. Pollock, C. Rodríguez-Rosario, T. Frauenheim, M. Paternostro
  & K. Modi, "Non-Markovian quantum processes: complete framework
  and efficient characterization", *Phys. Rev. A* 97, 012127
  (2018), DOI 10.1103/PhysRevA.97.012127, arXiv:1512.00589.
  (Verified pass 23; the process tensor.)
- C. Wassner, J. Fuksa, J. Eisert & G. A. L. White, "An operational
  continuum limit of quantum combs", arXiv:2601.16974 (v3, 1 Oct
  2026). (Verified pass 23; fully continuous process tensor.)
- S. Milz, F. A. Pollock & K. Modi, "Reconstructing non-Markovian
  quantum dynamics with limited control", *Phys. Rev. A* 98,
  012108 (2018), DOI 10.1103/PhysRevA.98.012108, arXiv:1610.02152.
  Abstract read this run: reconstruction with limited control;
  the resultant "restricted" descriptor "surprisingly, does not
  have the property of complete positivity".
- F. A. Pollock & K. Modi, "Tomographically reconstructed master
  equations for any open quantum dynamics", *Quantum* 2, 76 (2018),
  DOI 10.22331/q-2018-07-11-76, arXiv:1704.06204. Abstract read
  this run: a memory-kernel master equation "entirely expressed in
  terms of a family of completely positive dynamical maps",
  reconstructed through process tomography on the system alone.
- I. Guevara & H. M. Wiseman, "Quantum state smoothing",
  *Phys. Rev. Lett.* 115, 180407 (2015),
  DOI 10.1103/PhysRevLett.115.180407. Abstract read this run:
  the smoothed state is "conditioned on an all-time
  monitoring-derived record" and is "a better estimate of the
  underlying true quantum states than the usual quantum filtering
  approach" (filtered state "conditioned only on the past record").
- S. Yokoyama, K. T. Laverick, D. McManus, Q. Yu, A. Chantasri,
  W. Asavanant, D. Dong, H. M. Wiseman & H. Yonezawa, "Quantum
  state smoothing for tracking optical quantum dynamics and
  recovering purity and squeezing", *npj Quantum Inf.* (2026),
  DOI 10.1038/s41534-026-01390-0, published 21 October 2026.
  Abstract read this run: first experimental demonstration of
  quantum state smoothing (optical parametric oscillator, two
  homodyne detectors); purification improvement 10.3% ± 1.6%,
  squeezing restoration 7.6% ± 2.6% over conventional filtering.
- S. Attal & Y. Pautrat, *Ann. Henri Poincaré* 7, 59–104 (2006),
  DOI 10.1007/s00023-005-0242-8, arXiv:math-ph/0311002. (Verified
  pass 2 Dec 2026; the limit the repo's discrete setting reaches
  the continuum through.)
