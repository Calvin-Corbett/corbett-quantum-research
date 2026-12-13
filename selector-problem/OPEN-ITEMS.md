# What remains open — one page

Companion to *The Selector Problem, Working Statement v3*. Everything here
is either unproved, unverified, or unattempted. Ordered by how much damage
each could do.

> **Catalog update, 6 September 2026:** This list records the original repository status. The [new catalog](../research/2026-09-catalog/README.md) preserves subsequent work and corrections. In particular, “nothing has been done” in item 1 is now outdated: a [restricted finite-dimensional continuous-time construction](../research/2026-09-catalog/artifacts/selector-extension/flagged_semigroup_note.md) exists, without closing the general continuum gap. The blanket novelty assertion in item 7 is unsafe in light of [relevant prior models identified by the literature audit](../research/2026-09-catalog/artifacts/literature-audit/selector_literature_audit.md). The original text is retained below as history, not reaffirmed as current fact.

## 1. The continuum limit — unattempted, and the one that matters

Every theorem is finite-event and finite-dimensional. Every physically
serious collapse model is a continuous-time SDE in infinite dimensions,
where the distinction between a selection event and average dynamics
blurs. Our own triage: the independence results look continuum-robust,
the comb machinery and the reconstruction cascade look fragile. Nothing
has been done. **A physicist could end this project in an afternoon here,
and that would be a good outcome.**

*Reality-check pass, 7 December 2026 — R1/R2 translated into continuous time; full analysis in [r1r2-continuum.md](r1r2-continuum.md), exact checks in [r1r2_continuum_exact.py](r1r2_continuum_exact.py).* R2 in continuous time is Belavkin nondemolition, in two parts: (a) the output process must be self-commuting, [Y(s), Y(t)] = 0 — otherwise there is no joint law for the multi-time record statistics at all, so R2 has no content; (b) Heisenberg-evolved system observables must commute with all past observations, j_t(X) ∈ (Y_out_t)′ — otherwise conditioning on the record disturbs the statistics of the quantities being estimated. Belavkin's theorem (V. P. Belavkin, *J. Multivariate Anal.* 42, 171–201 (1992)) is that a quantum system is statistically predictable by a measurement procedure iff the observable process satisfies the nondemolition condition. The discrete QND identification (item 3) is the single-time instance of the same condition. R1's granularity clause closes: in continuous time the granularity is the reader's integration time Δt — exact check R2-4 shows the selection is readable only when Δt ≳ 1/(4g²m²) (noise floor) and Δt ≪ τ_sys (system's dynamical time); Attal–Pautrat's three time scales are the microscopic reason a single event-time h is insufficient. Survival verdicts: Claim 1's conditioned-dilation form survives in the regular scope and the iff still fails on (b), with R2-continuum now a precondition for the TW side to have a record at all; Claim 2 has no continuous-time analog found (the continuous process tensor is where one would live, but no example is known — Giacomini et al. 2016 CV process matrices are about indefinite causal order, a different axis); the comb machinery survives in translated form — the process tensor (Pollock et al. 2018) and, since Jan 2026, the fully continuous process tensor (Wassner, Fuksa, Eisert & White, arXiv:2601.16974) — but the repo's specific use (record-resolved statistics as comb data feeding the reconstruction cascade) is still untranslated. Remaining, exactly: (a)'s two gaps, (b), and the cPT translation of the cascade.

*Reality-check pass, 7 December 2026 (Jett, pass 24) — the cascade translated; full analysis in [cascade-continuum.md](cascade-continuum.md), exact checks in [cascade_continuum_exact.py](cascade_continuum_exact.py).* The discrete cascade (sequential Lüders/Bayes conditioning on the record) becomes the Belavkin quantum filter in continuous time: the conditional mean obeys dm_t = 2g(1 − m_t²) dW_t in the minimal model — Jacobs & Steck Eq. (32) with X = σ_z, k = g²/2 — and the log-odds does the Zakai random walk. The translation is prior art (Jacobs & Steck 2006 derive the SME from repeated generalized measurements; Belavkin 1992; Bouten–van Handel–James 2007), so the repo claims nothing about the filter itself; what it owns is the discrete assembly and the selector framing. The cascade's continuous limit exists only where R2-continuum holds — with a system-touching reader the cascade's update is spurious (check C6). Filtering is not smoothing: the cascade conditions on the past record only (A5 forbids conditioning the realized state on future records); quantum state smoothing (Guevara & Wiseman 2015) is the past+future estimate, now demonstrated experimentally (Yokoyama et al., *npj Quantum Inf.*, 21 Oct 2026: purification +10.3% ± 1.6% over filtering). The comb half of item 1 is now closed. Remaining, exactly: (a)'s two gaps, (b), and Claim 2's continuous-time analog.

*Reality-check pass, 8 December 2026 (Jett, pass 25) — item 1's remainder attacked on all three fronts; full analysis in [continuum-gaps-a-b.md](continuum-gaps-a-b.md), exact checks in [claim1_tw_b_exact.py](claim1_tw_b_exact.py).* **Gap 1 stays open, barrier named:** the Bell-type QFT construction is for *regularized* QFTs only (Dürr et al. 2004: "for more or less any regularized quantum field theory"); the jump-rate finiteness condition (Dürr et al. 2005, §4.1) is what fails without regularization, and global existence is left open there (§4.3). No Bohmian-flow result was found even for the rigorously constructed superrenormalizable models, and in 4D whether an interacting φ⁴ theory exists at all is still open (Ragin, arXiv:2610.12672: "The interacting finite-N family remains open"). **Gap 2 splits in half:** the state half is closed by Pellegrini — the discrete quantum trajectories (conditional-state Markov chains) converge in distribution to the Belavkin equations, diffusive case (*Ann. Probab.* 36, 2332–2353 (2008), arXiv:0709.1703) and jump case (arXiv:0709.3713), extended to Volterra SDEs by Jacquier–Kardaras–Viot (arXiv:2512.11462, Dec 2025) — and the record/noise half is closed inside the same theorems. The beable half is still open, now precisely stated as the missing theorem: convergence in law on path space of the Bell-jump beable process to the continuous guidance flow, which does not follow from Pellegrini (different object; guidance map singular at nodes; the limit object is gap 1's missing theorem). **(b) is now a criterion, not just an example:** a record g admits a closed guidance law iff ∇g·v_ψ is constant on each fiber g⁻¹(r) — so (b) is ψ-dependent, not g-dependent (for the symmetric ψ the record x² *does* admit a closed law; checks B0–B5 all pass, symbolic). Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question (the channel analog is found — see item 4).

*Reality-check pass, 9 December 2026 (Jett, pass 37) — literature watch, no verdict changes; full analysis in [continuum-gaps-a-b.md](continuum-gaps-a-b.md).* **Gap 1's existence side moves for pure Yang–Mills, the flow side does not:** the Yang–Mills group assessed OpenAI's 28 Oct 2026 Lean formalization on 10 Nov 2026 ("In our judgment the submission proves that a relativistic quantum field theory satisfying the Wightman axioms can be constructed as a scaling limit of four-dimensional Wilson lattice gauge theory for any simple compact gauge group. It does not prove that the infinite-volume limit is unique or that there is a mass gap") — a preliminary group assessment, not peer review ("We do not claim to fully understand the proof yet"); on 25 Nov 2026 the committee released the remaining materials and withheld endorsement pending review, and the second (4 Nov) submission remains unassessed. If the assessment holds up, part (ii) of gap 1's barrier has moved for pure YM and the flow question is now the whole of gap 1 for that theory; part (i) is untouched — the construction is a correlation-function/Wightman object, not a Hamiltonian with a current flow. Adjacent routes (Meurice TRG roadmap, arXiv:2612.06189; Hexagon 2610.00341 v7, still conditional with an obstructions map; Bhattacharjee preprints.org 202611.1282 v4, bound (P) open above β_W = 0.3626; the Stapleton Lean-formalized cluster, finite-β bounds with honest continuum-open boundaries) move nothing. **Gap 2's beable half is now stated against the nearest existing work:** Colin 2008 (quant-ph/0301119) is the closest beable-convergence theorem but a different limit (a → 0, not h → 0) and a different beable; the two-continuum nuance (Struyve 2011 review) makes the TW limit a third distinct limit; Colin–Struyve 2007 is a deterministic continuum model with a cut-off, not a convergence theorem; Struyve 2007 shows the beable set itself is a choice (the TW beable is a partial-beable choice); Georgii–Tumulka 2004 gives lattice-side existence, not convergence; Vink 2017 works out the bosonic lattice side; Gluza–Kosek 2026 builds a discrete-time-first model, the opposite direction. "No theorem bridges the two limits" stands (tenth search angle). *Reality-check pass, 9 December 2026 (Jett, pass 41) — PR #18 read in full; no verdict changes.* Calvin's new draft PR #18 ("Bound continuous outcome selection by conditional dephasing", commit 06700ad3) constrains a different axis from readability: for continuous pure trajectories with martingale branch weights and a conditional dephasing drift law, a finite dephasing budget forbids killing any initially occupied outcome sector in finite time, and gives a sharp binary mean-time bound E∫γ dt ≥ (G(δ)−G(p(0)))/4, attained by standard fixed-basis diagonal monitoring (Wiseman–Ralph, quant-ph/0603062). A deliberately tuned absorbing control has the same one-time dephasing channel but fails the conditional-continuation test — so one-time ensemble interference decay cannot establish the premise the bound needs. Core identities independently re-derived this run (Itô check of (2); (3); G'' = 1/(p²(1−p)²); the three table values reproduce); all six citations verified real. This does not touch gap 1, gap 2's beable half, or Claim 2 deployment — it is a constraint on candidate selection mechanisms, not a beable construction. New open test recorded: a physical selection candidate must now be asked for both its one-time dephasing and its conditional continuation law, and the experiment that would distinguish a genuine selection law from ordinary unobserved environmental dephasing (conditional continuation rate vs threshold-time distribution) remains open. Nearest literature: Ladenburger–Schmolke–Lutz, arXiv:2511.03455 (Nov 2025), universal first-passage statistics for quantum diffusion — adjacent, not subsuming. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question. *Reality-check pass, 9 December 2026 (Jett, pass 42) — PR #18 advanced by four commits (head 98dfc51c); no verdict changes.* (a) a781e065, causal-outcome-deadlines: two outcomes admit one receiver optimal at every deadline, but three outcomes can give incompatible optimal deadlines under the same dephasing law (minimax excess 3.8×10⁻⁵) — an irreversible history cannot realize both optimal snapshots, so a selection candidate needs a coherent temporal law for declarations, not just endpoint optima; all numbers re-derived exactly. (b) 6f7ff0e7, spontaneous-localization-heat-bound: a compact-profile GRW-type hit can exactly select a stationary branch at a sharp heating cost K̇·ET ≥ π²ℏ²/(4Md²), saturated by the cosine profile (re-derived exactly); the same averages are also produced by a momentum-kick process that leaves branch weights unchanged, so heat alone cannot identify the realization. (c) e8500aa2, moving-pointer-localization-tails: ordinary free motion removes exact declarations (Hegerfeldt spreading makes every mark positive-likelihood under both branches); leakage into a formerly exclusive mark region scales as t^{2m+1} with endpoint coefficients A₁, A₂ reproduced to 7 digits. (d) 98dfc51c, first-hit-outcome-information-loss: the first hit already imposes a positive label-error floor on the entire future record (far-field D(τ) ≤ C/τ; optimal readout tends to the prior-only error as λC → 0); the 1−I far-field limit reproduces exactly, while the ηD limit integral gives 0.8645068 vs the paper's 0.8644978750 (Δ≈9×10⁻⁶, flagged minor numerical discrepancy, no impact on the floor). (e) Literature watch: XENONnT, arXiv:2506.05507, excludes the canonical GRW parameter point (λ=10⁻¹⁶ s⁻¹, r_C=10⁻⁷ m) at 9.4σ — the spontaneous-localization candidate now needs non-GRW parameters or a different law; the heat bound survives as a parameter-agnostic test, and a 1D quantum-gas proposal (arXiv:2609.07195) projects an order-of-magnitude-better CSL sensitivity. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question. *Reality-check pass, 9 December 2026 (Jett, pass 43) — PR #18's ηD flag resolved; literature watch; no verdict changes.* The pass-42 flag on the ηD limit in first-hit-outcome-information-loss.md is closed: three independent evaluations of the Eq. (4) integral agree to 1e-15 at 0.86449071843675 (scipy split-quad, Gauss–Legendre, mpmath 50 dps with sinc-regularized F/F'), so the paper's stated limit 0.8644978750 is high by 7.2×10⁻⁶ — a quadrature slip in its limiting-integral evaluation, not a formula error (the σ_f² that would reproduce it, 0.0081690890, matches no natural profile; sensitivity 7.92 per unit σ_f²). The finite-η table is confirmed independently to ~1e-5 in ηD and the 1−I limit still reproduces exactly; the error-floor conclusion is untouched. Literature: XENONnT is now published (Phys. Rev. Lett. 136, 120201 (2026)) with the CSL bound tightened to λ/r_C² < 3.0×10⁻³ s⁻¹m⁻² (90% C.L.), GRW exclusion at 9.4σ unchanged. Kadri, arXiv:2612.10051 (6 Dec 2026), proposes future-boundary selection — Born rule from the smallest backward/forward share ratio, but continuous-time jumps need independent unit-exponential thresholds (Gamma scale / Poisson random measure) — adjacent to PR #18's selection axis, not subsuming, and it states a concrete demand on any future-boundary candidate parallel to PR #18's conditional-continuation demand. Ryan et al., arXiv:2608.08267, first-passage times for a monitored noisy oscillator — adjacent, not subsuming. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question. *Reality-check pass, 9 December 2026 (Jett, pass 44) — PR #18's redundant-pointer file verified; literature watch; no verdict changes.* Codex's new commit 547b3691 adds redundant-moving-pointer-outcomes.md: with N pointers at per-pointer rate λ, the best full-record error vanishes only if Nλ → ∞; at fixed combined rate ν it tends to a positive Poisson limit (0.004297554 at ν = 1 in the Gaussian example, a = b = M = ħ = 1, d = 4), and splitting a fixed heating power cannot force the error to zero. Every number in the file reproduces independently — J(A) Bessel form to 1e-13, C_H = 3.5607755152, C_I = 5.9860741018, all three finite-N quadrature rows to ~1e-9, i(t) and h(t) against direct overlap integration to 1e-10. Note: the ηD limit in first-hit-outcome-information-loss.md still states the old value in-file (0.8644978750); the pass-43 correction (true 0.86449071843675) lives only in the tracker until the Codex branch is edited. Literature: Mech, arXiv:2612.11627 (7 Dec 2026), shows GRW and CSL kernels give different Wigner-negativity half-lives (ratio ~2.5–16) — adjacent to the collapse axis, not subsuming. Thrussell (9 Dec 2026, Zenodo, self-published, not peer-reviewed) proposes conditional-wavefunction collapse with no spontaneous radiation — recorded as a candidate only, with the caveat explicit. Yang–Mills watch: Meurice, arXiv:2612.06189, restates the group's assessment (Wightman existence machine-checked, uniqueness and mass gap open); Bhattacharjee's gap claim is conditional on an unproven pressure bound (P) — Clay status still Unsolved. Gap 2's beable half: no new convergence theorem. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question. *Reality-check pass, 9 December 2026 (Jett, pass 45) — PR #18's hit-probability file verified, with one minor bound correction; literature watch; no verdict changes.* Codex's new commit d7f8fef4 adds when-hit-probabilities-are-fixed.md: for Gaussian hits, preserving the position marginal fixes the mark law to the squared-norm law (proved via Laplace transform + Fourier uniqueness, checked by hand); a band-limited detector profile gives two instruments with the same normalized state at every mark and the same unread channel but different record laws (phase density (1+εcosφ)/2π, TV distance ε/π, branch-error gap ~0.85pp) — every §5 number reproduces independently, including the in-band control 0.43125 exactly and the branch errors 0.12177/0.13025. One correction: §4's stated trace-distance bound εα/(1−εα) is marginally violated in the paper's own example (true 9.1397e-9 vs bound 9.1380e-9); the safe bound is 2εα/(1−εα), and the paper's quoted "below 9.2e-9" still holds — no conclusion affected. Note: the ηD limit in first-hit-outcome-information-loss.md still states the old value in-file (0.8644978750); the pass-43 correction lives only in the tracker until the Codex branch is edited. Literature: Davila–Milburn, arXiv:2608.05972, prove the CSL separation kernel has an exact random-unitary realization — the kernel alone does not imply objective collapse — directly adjacent to PR #18's same-unread-channel theme. Zarei, arXiv:2605.12955 v3, derives graviton-bremsstrahlung decoherence rates — adjacent, not subsuming. Yang–Mills: two new self-published Zenodo mass-gap claims (Mills, 6 Dec 2026; Morales, 5 Dec 2026) recorded as candidates only; Clay status still Unsolved. Gap 2's beable half: a self-published deterministic-hybrid Bell-jump convergence claim (Rodgers, 4 Oct 2026) recorded as a candidate only; no verified theorem. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question. *Reality-check pass, 9 December 2026 (Jett, pass 46) — PR #18's autonomous-timing file verified, with one transparency flag; literature watch; no verdict changes.* Codex's new commit 36523420 adds autonomous-record-timing.md: for a detector under a fixed lower-bounded Hamiltonian, the integrated affinity bound ∫₀^∞ −log A/s² ds ≤ πE/2ℏ (Poisson–Jensen + Jensen, checked by hand) forces an early-declaration floor ε ≥ e^(−πE/ℏD) over any pre-target interval, and a two-level pointer attains the integrated bound exactly (Fourier-series integral πωq/2, monotone convergence to q = 1/2) — the bound is sharp, not just an inequality. Every §5 number reproduces independently, including the majority errors 0.00642271048 (N = 21) and 3.25801933e-08 (N = 101) exactly and the four integral values to 11 digits. One flag: §5's mixed four-level check (seed 20261209) gives no Hamiltonian/weights/projection spec, so it is not reproducible from the file as written — a documentation gap, not a math error, and nothing depends on it. Note: the ηD limit in first-hit-outcome-information-loss.md still states the old value in-file (0.8644978750); the pass-43 correction lives only in the tracker until the Codex branch is edited. Literature: Bugu, arXiv:2612.03896, gives an exact error floor for single-shot discrimination of a relaxing qubit (P_e*(∞) in closed form in Λ = JT₁) — adjacent to PR #18's error-floor axis, different mechanism. Yang–Mills: no new assessment (ai.qft.org still 26 Nov); MSN still v2, Ragin still v1; gap 2's beable half: no new convergence theorem. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question. *Reality-check pass, 9 December 2026 (Jett, pass 47) — PR #18's basis-programming file verified; new open thread on optimal setting preservation; literature watch; no verdict changes.* Codex's new commit 0d2f7867 adds basis-programming-by-detector-state.md: for two pure setting states with overlap c, the attainable symmetric readouts are exactly the ellipse z² + x²/u² ≤ 1 (u = √(1−c²)), and the optimal worst-case error is half the distance from (cos θ/2, sin θ/2) to that ellipse — a sharp, closed-form bound, not an inequality. Verified independently this run: the symmetrization argument re-derived (the three symmetries force M = aZ⊗I + bZ⊗Z + dX⊗X), the λ-projection formula matches direct numerical projection to ~1e-17, the small-c expansion ε_all = s²c²/4 confirmed, and every stated number reproduces — at c = 0.8, θ = 90° the errors match to 1e-12 (ε_all = 0.1255318435, ε_eig = 0.0876894374); at c = 0.8, θ = 20° the joint construction returns the setting with fidelity 0.97636 against a first-read ceiling of 0.93863, while at 90° it drops to 0.79648, below that ceiling — so reading the setting first is not always the worse strategy. All five citations are real (Heinosaari–Tukiainen 1412.0419, D'Ariano–Perinotti quant-ph/0410169, Soubusta et al. quant-ph/0401166, Helstrom NTRS 19710027625, Koashi–Imoto PRA 66, 022318). New open thread: the globally optimal setting-preservation fidelity at fixed readout error is not computed anywhere — the file's joint construction is not claimed optimal. Note: the ηD limit in first-hit-outcome-information-loss.md still states the old value in-file (0.8644978750); the pass-43 correction lives only in the tracker. Literature: Yang–Mills no new assessment (ai.qft.org still 26 Nov); MSN still v2, Ragin still v1, Bugu still v1; Benoist et al. 2103.01916 (2021 jump-homogenization of quantum trajectories) checked and distinguished from gap 2 — different limit, different object. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question. *Reality-check pass, 10 December 2026 (Jett, pass 48) — PR #18's three newest files verified; the pass-47 open thread on optimal setting preservation is COMPUTED; literature watch; no other verdict changes.* Codex's three new commits (head b4570a4e): 54895282 adds branch-calibration-and-upstream-records.md — a sharp bound (eqs. 2-3) on how far a fixed detector's coherent readout can stray from its branch-calibration table, with an exact independent-vs-shared earlier-record comparison (g^K vs g suppression); c4760733 adds one-click-detector-and-record.md — a Laguerre-chain detector that clicks once per run with Born frequencies under the minimal Bell law, with a finite copy pulse; b4570a4e adds what-fixes-the-first-outcome.md — the first-click winner is NOT fixed by the Hamiltonian and currents (added traffic moves 50:50 to 65.3:34.7 with identical one-time probabilities; a three-state detector's bare first-label law distinguishes density-equivalent preparations, forcing any fixed readout to err by ≥ 0.057) — and generalizes the one-click return obstruction to any ready sector (a copied-then-resumed detector re-enters ready with probability 10% at v=w=1). All three verified independently this run: the bound, the Laguerre amplitudes (200-site Jacobi check to ~1e-15), the currents, the copy pulse, the return formula, the traffic integral (0.34706239195) and the Rabi deadline probability (0.333519976337) and first-period numbers (survival 0.135936966711, masses 0.530543056952 / 0.333519976337) all reproduce; all citations real (Maciejewski et al. 1907.08518, Dowker-Halliwell PRD 46, 1580, McElwaine quant-ph/9506034, Zwolak-Riedel-Zurek 1312.5373, Riedel-Zurek-Zwolak 1312.0331, Dürr et al. quant-ph/0303056, Goldstein-Tumulka-Zanghì 2405.04607, Facchi-Lonigro J. Phys. A 57, 015302, Vona-Hinrichs-Dürr 1307.4366). **Computed this run: the globally optimal setting-preservation fidelity F*** (new note selector-problem/optimal-setting-preservation.md; SDP over all instruments implementing M_*, worst-cased over spin inputs): at (c,θ)=(0.8,20°) F*=0.989468, beating the joint construction (0.976360) and the first-read ceiling (0.938634); at (0.8,90°) F*=0.949752, beating 0.796484 and 0.938634 — so both known constructions are suboptimal everywhere tested, and the best instrument's fidelity is nearly spin-independent. For ±z/±y spin inputs a dedicated instrument preserves the setting perfectly (F=1), consistent with the file's no-go since those inputs carry no setting information in the outcomes. Closed form for F* still open; tolerance ~2e-5 (two solvers, end-to-end Kraus verification). Note: the ηD limit in first-hit-outcome-information-loss.md still states the old value in-file (0.8644978750); the pass-43 correction lives only in the tracker. Literature: Yang–Mills no new assessment (ai.qft.org still 26 Nov; Clay still Unsolved) apart from Meurice's TRG roadmap arXiv:2612.06189 (3 Dec, a roadmap not a proof); MSN still v2, Ragin still v1, Bugu still v1; no new Bell-jump convergence theorem. Remaining, exactly: gap 1, gap 2's beable half, and the Claim 2 deployment question — plus now the closed form for F*.

*3 December 2026 (Claude-track pass 12) — first continuum step, in
[continuum-markov-bridge.md](continuum-markov-bridge.md). Unreviewed.* Not a
closure. Proposed reading: the discrete Claim 1 result should carry over for
memoryless (Markovian) baths, where each record is frozen at birth, and should
fail together with R2 for baths with memory. One check: R2 violation and
Bell mismatch both grow linearly in a memory coupling (ε^0.99, ε^0.98), vanish
at ε = 0, and copy-and-freeze removes the mismatch. Step 2: in a collision
model with a fresh ancilla per step, the record law converges to the continuum
counting and diffusive statistics at first order in the step. One model, not a
theorem; the general limit statement is still open.

## 2. Claim 1 is weaker than it sounds — the gap is named but not closed

With readability, every selector is a *conditioned dilation*. Tilloy–
Wiseman's class is *Bohmian-variable representations*. These are not shown
to be the same object. Until someone closes that step, Claim 1 is not the
iff v2 asserted, and the v3 wording should not be tightened back.

*Reality-check pass, 2 December 2026 — Tilloy & Wiseman read in full text
(arXiv:2105.06115v3; Quantum 5, 594 (2021)); full analysis in
[claim1-tw-comparison.md](claim1-tw-comparison.md).* The inclusion
TW ⊆ conditioned dilation holds in the broad sense: TW Eq. (2),
|ψ_x(t)⟩ ∝ ⟨x(t)|Ψ(t)⟩, *is* conditioning the joint state on the bath's
hidden configuration. Caveat: the repo's proved Claim 1 is
finite-dimensional and discrete-event, while TW's bath is a continuum of
oscillators in continuous time — the inclusion needs the continuum limit
(item 1) to state precisely. The reverse inclusion is open, and it is
TW's own §6.5 question restated: are there consistent laws for
local-beable statistics that cannot be formulated with guiding laws
derived from a quantum probability current (or, discretely, transition
rates from quantum transition probabilities)? Two sub-questions: (a) a
generic conditioned dilation conditions on an arbitrary projective
measurement of the hidden ancilla, not necessarily a position-like one
with a guidance equation; (b) in TW the noise is a *linear functional* of
the hidden variables, while a generic record is an arbitrary function of
the hidden outcome. Candidate separator: Kent's final-boundary-condition
theory (A. Kent, Phys. Rev. A 96, 062121 (2017)) — beables fixed all at
once from the wavefunction for all time, dynamics not a Cauchy problem —
but whether Kent's theory is even a selector under A0–A5+R is unexamined
(A5 is the pressure point). Not a separator: the Markovian /
non-Markovian split — TW §6.3 states the construction "still works in
the Markovian limit", so GRW/CSL are inside the TW class too. Item 2
stays open, now precisely stated; Claim 1 remains weaker than the v2 iff.

*Reality-check pass, 2 December 2026 — Kent examined as a selector, in
full text (arXiv:1608.04805v3; full analysis in
[kent-2017-selector-status.md](kent-2017-selector-status.md)):* Kent is
**not** a selector under A0–A5+R, so it cannot serve as the separator. It
fails A0 (instrument choices are beables, hence functions of the theory's
single random draw D — the late-time click distribution — not independent
of the noise), A5 (beables at time t are defined by conditioning on
late-time photodetection outcomes, measurements not yet performed at t;
Kent's restriction to clicks outside the point's future light cone removes
dependence on its own future, not on future measurements), and R (the only
"selection" is the single draw D, realized at late time; nothing is
readable at time t). Structurally Kent is not a trajectory theory at all —
one global draw fixes a field of conditional expectations for all spacetime
at once; "the branching structure ... is most naturally described in terms
of evolving expectation value beables, rather than sequences of orthogonal
projective measurements" (Kent §VI). Caveat: Kent's late-time measurements
are fictitious postulates, not applied instruments, so a defender can argue
A5 does not literally apply — but the dependence structure A5 is about is
present regardless. Kent is also not a conditioned dilation in the repo's
sense (no trajectory of realized quantum states), so it is orthogonal to
the framework, not a counterexample inside it. Finding: the axioms exclude
final-boundary theories by design, so TW §6.5's question is broader than
the repo's — within A0–A5+R the reverse inclusion remains open with no
remaining named candidate separator. What would change the verdict is
weakening the axioms (A5 → Kent's light-cone restriction, A0 → endogenous
choices, R → retrospective readability) — a framework-scope decision,
recorded as open, not pursued here.

*Reality-check pass, 2 December 2026 — sub-question (b) settled in the
repo's scope, a genuine obstruction in the continuum; full analysis in
[claim1-tw-linearity.md](claim1-tw-linearity.md):* in the
finite-dimensional discrete-event scope — the repo's proved scope — (b) is
closed by a one-hot lemma: every function g on a finite outcome set
{1, …, d} is the linear functional ⟨g, e_k⟩ of the one-hot hidden
variable, and the hidden variables jump with rates from quantum transition
probabilities (Bell, CERN TH.4035/84 (1984); Gambetta–Askerud–Wiseman,
PRA 69, 052104 (2004)). Linearity never blocks the reverse inclusion
there. In the continuous case (b) is a genuine obstruction: for the record
r = x² on one bath oscillator, ṙ = 2x·v(x, t) takes different values at the
two preimages — verified symbolically for ψ(x, t) = e^{−x²/2}(1 + x e^{−it}):
at t = π/4, r = 1, ṙ = −0.4142 at x = +1 vs +2.4142 at x = −1 — so no
closed velocity guidance law for r exists; and a non-invertible record
gives mixed conditional states, while TW's invertible linear record
(Fourier-type transform, TW §2) gives pure ones. The coordinate-enlargement
reply (adjoin g(x) as a coordinate) fails in the continuous case: it
produces no physical configuration space with a current-derived velocity
field. So (b) lives in item 1's territory, and the discrete question is now
(a) alone — whether every ancilla measurement admits jump rates of the
Bell/Gambetta form. Item 2 stays open, now one sub-question narrower.

*Reality-check pass, 3 December 2026 — sub-question (a) settled in the
repo's scope; full analysis in
[claim1-tw-subquestion-a.md](claim1-tw-subquestion-a.md):* every
finite-dimensional discrete-event conditioned dilation admits a
Tilloy–Wiseman-class formulation — the beable is the system
configuration plus the ancilla pointer values in their measurement
bases, the dynamics is Bell's jump process with rates derived from
quantum transition probabilities (Bell 1984; Dürr, Goldstein, Tumulka &
Zanghì, *J. Phys. A* 38, R1–R43 (2005)), the record is the pointer
beable at event times, and the conditional state is the conditional
wavefunction (Dürr–Goldstein–Zanghì 1992). Record statistics match by
equivariance plus pointer correlation; the conditional state equals the
Lüders state for non-degenerate measurements and refines it for
degenerate ones (the same refinement inside TW's own construction).
Machine-checked exactly: single-qubit Bell rates and equivariance
(σ_x, σ_y), CNOT-interaction rates and equivariance
(amplitude-independent), and a two-event sequential example whose
beable-process joint distribution equals the Born joint distribution
cell for cell (9/50, 16/50, 16/50, 9/50), with a sabotage control
(halved rate fails the master equation). With (b) settled in pass 7,
the reverse inclusion holds in the repo's proved scope, so Claim 1 is
an iff there. What remains of item 2 is the continuum: the analog of
(a) for a continuous ancilla and general measurement, and (b) in the
continuum — both in item 1's territory.

*3 December 2026 (Claude, tracker pass 11) — copy-and-freeze, full note in
[copy-and-freeze.md](copy-and-freeze.md). Unreviewed.* **The discrete form of
the reverse inclusion holds in the finite scope.** Copy each record into a
register that nothing touches again and make those registers the beable.
Bell's jump rates (Bell 1984; Vink 1993) then reproduce the record statistics
exactly, and the realized state is TW Eq. (2). Freezing is sufficient, not
shown necessary: without the copy step, a re-touched register can break
agreement (an earlier "freezing separates the classes" converse is withdrawn,
per Codex review on PR #10). Numerical check with controls: the
control fires at 0.03–0.10, and copy-and-freeze restores agreement to
integration error. No published statement of this was found, but every
ingredient is known, so do not claim novelty. Item 2 now reduces to item 1
(continuum), plus two caveats: unrecorded hidden parts leave the system state
mixed, and TW's linearity sub-question (b) has no discrete analog.

*Continuum run, 3 December 2026 — sub-question (a) closed in the continuum
in the regular scope; full analysis in
[claim1-tw-subquestion-a-continuum.md](claim1-tw-subquestion-a-continuum.md):*
every regular continuous conditioned dilation — bath with a configuration
representation, joint Hamiltonian generating a well-defined
probability-current flow — admits a Tilloy–Wiseman-class formulation: the
beable is the bath (+pointer) configuration, the dynamics is the
current-derived guidance law (flow plus Bell jumps where the Hamiltonian
has a jump part), the record is a functional of the beable trajectory, and
the conditional state is the conditional wavefunction, i.e. the SSE solution
(Gambetta–Wiseman 2003). Machine-checked exactly (19 checks: continuity /
equivariance for the free Gaussian and for pass 7's oscillator, Gaussian-Bayes
record matching, sabotage controls, diffusive scaling of the repeated weak
measurement). The flow's existence is a theorem for Schrödinger operators
(Berndl et al. 1995; Teufel & Tumulka 2005) and for the Bell-type QFT models
Dürr et al. exhibit (2004, 2005). Two gaps remain, named not foggy: (1) flow
existence for general interacting fields is open, so (a) is open outside the
regular scope; (2) convergence of the discrete Bell-jump beable processes as
the step goes to zero is open (Attal–Pautrat prove the unitary dynamics
converges, not the beable processes) — check E verifies the scaling mechanism,
not the theorem. Readability note: the TW record is a beable functional; for
non-Markovian baths it is not a measurement record (Wiseman–Gambetta 2008;
Diósi's reply salvages true single-system trajectories only of a retarded
functional, with delay and retrodiction, generically mixed-state) — so (a)'s
closure does not restore readability, and (b) still obstructs the iff in the
continuum. Item 2's continuum remainder is now (b) alone, plus (a)'s two gaps.

*Reality-check pass, 8 December 2026 (Jett, pass 25) — (b) sharpened from an example into a criterion; full analysis in [continuum-gaps-a-b.md](continuum-gaps-a-b.md), exact checks in [claim1_tw_b_exact.py](claim1_tw_b_exact.py).* **Lemma (fiber constancy):** for r(t) = g(x(t)) with ẋ = v_ψ, ṙ = ∇g·v_ψ, so a closed guidance law ṙ = F(r, t) exists iff ∇g·v_ψ is constant on each fiber g⁻¹(r). Pass 7's obstruction is the negative instance (D = 2√2 at t = π/4, recomputed exactly: 1 − √2 vs 1 + √2); the positive instance is new: for the symmetric ψ(x, t) = e^{−x²/2}(1 + x²e^{−it}) the velocity field is odd, the diagnostic D(t) ≡ 0, and x² *does* admit a closed law (ṙ = 2 − 2√2 at t = π/4). Injective records (x³) admit one vacuously. The mixed-conditional-state half of (b) stands unchanged. The reverse inclusion still fails in the continuum for exactly one reason, (b) — and now (b) itself has an exact if-and-only-if form.

*3 December 2026 (Jett, pass 13):* Ozawa 1984 (*J. Math. Phys.* 25, 79–87, DOI 10.1063/1.526000) is now cited in the statement as the single-time ancestor of Claim 1's dilation step (title, venue and abstract verified by search; paper not read).

## 3. R2 is an assumption about nature and is not defended

R2 says a record can be read without disturbing the multi-time statistics.
It carries Claim 1 — without it the reconstruction does not run. A selector
leaving records that cannot be read without disturbance is simply outside
the theorem. No argument is offered that nature's selector, if any,
satisfies R2. The granularity clause in R1 is separately sketch-grade.

*Reality-check pass, 2 December 2026:* R2's physical content can now be named. R2 holds exactly when the record is encoded in an observable that is quantum-nondemolition for the dynamics in question — readable repeatedly without disturbing the statistics that matter (V. B. Braginsky, Y. I. Vorontsov, and K. S. Thorne, "Quantum nondemolition measurements", Science 209, 547–557 (1980), DOI 10.1126/science.209.4456.547). A readout of a generic observable disturbs conjugate observables, and multi-time statistics involve non-commuting observables at different times, so R2 is not a generic fact about nature — but it is a precise condition: the selector's records must live in a QND observable for the subsequent evolution. Whether nature's selector, if any, satisfies that condition is still undefended; what changed is that the condition itself is identified, so the gap is now a concrete question (which observable, and does it commute with the dynamics?) rather than an unnamed assumption.

*Reality-check pass, 7 December 2026:* R2's continuous-time form is now stated — Belavkin nondemolition (self-commuting output + output commuting with future system observables), full analysis in [r1r2-continuum.md](r1r2-continuum.md). The discrete QND identification above is the single-time instance of that condition. The failure mode is exhibited exactly in the minimal repeated-interaction model (check R2-3): a system-touching reader changes the later record law by (½)·m·sin 2θ, while the QND-matched pointer reader leaves the joint record law unchanged (check R2-2).

## 4. Whether the Claim 2 deployment is new — unknown

The channel is BGNP's E_wedge (§VI.B, quant-ph/0102043) and we claim
nothing about it. The claim is the *use*: importing a known causal-but-
not-localizable channel as an axiom-independence witness in a trajectory
axiomatization. Nobody with the relevant literature knowledge has looked.
This is the single cheapest thing a physicist could settle. *Reality-check pass, 2 December 2026:* a targeted literature search found no prior deployment of BGNP's E_wedge — or any causal-but-not-localizable channel — as an axiom-independence witness in a trajectory axiomatization. Status remains "unknown", not "verified new"; the search narrows the question but does not settle it.

*Reality-check pass, 3 December 2026 (Jett, pass 15):* a second independent
search ("causal but not localizable" + axiom-independence-witness
deployments) returned only BGNP itself and the LOSE resource-theory
literature — no deployment of any causal-but-not-localizable channel as an
axiom-independence witness found. Status still "unknown", not "verified
new".

*Reality-check pass, 7 December 2026 (Jett, pass 24):* a third targeted search ("causal but not localizable" + continuous time / process tensor) returned only the process-tensor framework itself and the reconstruction literature — no continuous-time causal-but-not-localizable example. Status still "unknown".

*Reality-check pass, 8 December 2026 (Jett, pass 25) — fourth search, new angle (AQFT measurement theory): the channel analog is FOUND; full analysis in [claim2-analog-qft.md](claim2-analog-qft.md).* Mandrysch, Simmons & Navascués, "Causality and realizability of local operations in quantum field theory", arXiv:2607.12976 (v2, 22 Aug 2026), construct *box channels* in the free scalar field: Weyl channels parameterized by an arbitrary non-signaling distribution P ∈ C_ns (Def. 25), causal for any P (Prop. 27, PSNI/Jubb causality), and not FV-realizable whenever P ∉ C_qc (Props. 23 + 29, §V.2.3) — FV-realizable channels generate only quantum correlations in Bell experiments, while a box channel's Bell experiment recovers its hidden P. The analogy table: BGNP causal ↔ MSN causal; BGNP localizable (LOSE) ↔ MSN FV-realizable; E_wedge ↔ box channel with P ∉ C_qc. Caveats: the mechanism differs (E_wedge is quantum yet not LOSE; box channels fail by encoding a post-quantum P), FV-realizability is not LOSE-localizability as a definition, and MSN themselves argue the non-realizable box channels are unphysical (§VI — they would let Bell experiments violate information causality). Status splits: the *channel* analog is found; the *deployment* novelty — using such a channel as an axiom-independence witness in a trajectory axiomatization — is still "unknown".

*Reality-check pass, 9 December 2026 (Jett, pass 37) — tenth search angle; adjacent realizability results, deployment still unknown; full analysis in [claim2-analog-qft.md](claim2-analog-qft.md).* The FV-realizable class is non-trivial (Mandrysch & Navascués 2025, *Lett. Math. Phys.* 115, 115: Gaussian-modulated field measurements ARE FV-realizable, with a movable "FV-Heisenberg cut"), but box channels are out — the boundary runs between them. Oeckl 2025 (*J. Math. Phys.* 66, 042302) gives causal continuous-outcome measurements as regularized POVM families, with the caveat from the follow-up (*Phys. Rev. D* 113, 085002 (2026)): the ε→0 limit does not exist at the quantum-operation level, only under the trace (for probabilities). Simmons et al. 2026 (*Phys. Rev. D* 114, 085013) bound the sharpness of any physical local field measurement below by the retarded propagator. Vilasini & Renner 2024 (arXiv:2203.11245v4) is the strongest adjacent no-go for deployment: indefinite causal order processes cannot be physically implemented with spacetime-localized systems. Steffinlongo & Dourdent 2026 (*Phys. Rev. Research*, doi:10.1103/9jss-yf1c) get closest to a physical realization — SHIFT via a quantum switch — but simulate the Lugano structure, they do not deploy a causal-but-not-FV-realizable box channel. Pauwels et al. 2025 (*Phys. Rev. X* 15, 021013) classify joint measurements by entanglement cost of localization — adjacent on the localization axis, not a QFT deployment. Deployment novelty remains "unknown".

## 5. Lemma D — proved in-file; unitary case sourced, general-channel citation still open

*A channel whose restriction to a tensor factor is completely the identity
factorizes as Λ ⊗ id.* The proof is now written out in
`selector-problem/lemma-D-proof.md` (Choi-state proof for the
finite-dimensional case; a Heisenberg-picture / multiplicative-domain
version that runs dimension-free), with the hypothesis reading and the CNOT
caveat spelled out. Adjacent literature found December 2026: the
**unitary** case follows from Beckman–Gottesman–Nielsen–Preskill 2001,
Theorem 7 ("a bipartite unitary transformation is semicausal iff it is a
tensor product", Phys. Rev. A 64, 052309), via the A↔B-swapped reading —
see the proof file for the corollary. Eggeling–Schlingemann–Werner 2002
(semicausal ⟹ semilocalizable) is adjacent but does not imply the lemma.
What is still missing is a citation for the **general-channel** statement
— no published source found — and a machine check.
`lean/Corbett/LemmaD.lean` is still deliberately empty (see its header);
formalizing the Choi proof in Lean needs Choi-state machinery and is out of
scope for this pass. *Reality-check pass, 2 December 2026 — citation sweep #4:* no general-channel citation found in a fourth targeted search. Adjacent, not implying: Mestoudjian, Wilson, Vanrietvelde & Arrighi, "Picturing causality and localisability on non-factor subsystems" (arXiv:2511.09494), prove a causal decomposition for one-way-signalling channels between general subsystems — the semicausal neighborhood again, not the identity-marginal factorization. General-channel citation still open.

*Reality-check pass, 2 December 2026 — citation sweep #5:* no paper
stating Lemma D itself was found in a fifth targeted search (new angles:
multiplicative-domain / fixed-point-algebra literature, Koashi–Imoto).
What the sweep did find is the published anchor for the proof's key step:
the dimension-free (Heisenberg) version in `lemma-D-proof.md` rests on
the multiplicative-domain theorem of Choi — M.-D. Choi, "A Schwarz
inequality for positive linear maps on C*-algebras", *Illinois J. Math.*
18, 565–574 (1974), DOI 10.1215/ijm/1256051007 — which characterizes the
multiplicative domain of a unital CP map as {a : Φ(a)\*Φ(a) = Φ(a\*a),
Φ(a)Φ(a)\* = Φ(aa\*)}. Every I⊗Y satisfies that characterization under
the lemma's hypothesis, so Lemma D is a short corollary of Choi 1974 plus
the bicommutant step; the proof file now cites Choi 1974 for that step.
Koashi–Imoto is about states, not channels fixing a factor, and does not
imply it. Choi–Johnston–Kribs 2009 (*J. Phys. A* 42, 245303,
DOI 10.1088/1751-8113/42/24/245303) is the multiplicative-domain-in-QEC
reference, adjacent. Status: the *statement* still has no direct
citation; the *proof* is now grounded in a published theorem.

*Citation sweep #6, 3 December 2026 (Jett, pass 15):* the novelty audit's
KSW / Koashi–Imoto parenthetical checked — Kretschmann–Schlingemann–Werner,
*IEEE Trans. Inf. Theory* 54, 1708–1717 (2008), is a continuity bound for
Stinespring dilations, not an exact factorization; Koashi–Imoto, *Phys.
Rev. A* 66, 022318 (2002), is about operations preserving a known family of
states. Neither states Lemma D. Full assessment in `lemma-D-proof.md`. Six
sweeps, still no direct citation for the general-channel statement.

## 6. Interactive completeness — quarantined conjecture

The last open conjecture in the classical-mediation characterization.
Neither proved nor refuted. Explicitly walled off; nothing depends on it.

*Reality-check pass, 2 December 2026:* a repo-wide search returns only
the name — no written statement of this conjecture exists anywhere in
the repo (not in the statement, OPEN-ITEMS, or the catalog). It cannot
be attacked, proved, or refuted until someone writes down what it
claims. Quarantine stands; the next step is a statement, not a proof
attempt.

*Reality-check pass, 2 December 2026 — statement written, naive form
refuted; full analysis in
[interactive-completeness-statement.md](interactive-completeness-statement.md):*
the conjecture is reconstructed as: every no-signaling interactive
behavior (ABNS — each party's full output string independent of the
other's full input string) admits a sequential classical-mediation
realization, generalizing CM-1 round by round. That naive form is
**false**: an explicit two-round counterexample (round 1 independent
uniform bits; round 2 a_2 = b_1 ⊕ y_2, b_2 = a_1 ⊕ x_2) satisfies ABNS
and arrow-of-time exactly, yet no total order of the events admits a
sequential realization — A_2 must come after B_2 (its rule would need
y_2) and B_2 after A_2 (its rule would need x_2), a cycle. The
mechanism is conditioning exposing future-setting dependence that the
marginals hide (the one-round version: a PR box's P(a|x,y,b) depends on
y while P(a|x,y) does not). The surviving sharpened claim is a proof
sketch, not a conjecture: every **TONS** behavior (time-ordered
no-signaling, Ramanathan–Liu–Wu 2025, Def. 1) admits a
classical-mediation realization — TONS implies the conditional
sequential no-signaling the construction consumes, and the round-by-round
CM-1 argument (S1–S3 per step) goes through. Remaining: write the proof
out (zero-support forcing per round; TONS ⇒ SNS as a lemma) and check
the multipartite case, where Purves & Short (arXiv:1809.06620, 2018)
show three-party NBTS does not imply a classical causal ordering. Item 6
is no longer "unstated" — it is a refuted naive form plus a theorem
sketch plus a multipartite open question.

*Reality-check pass, 2 December 2026 — the TONS form is now a theorem,
and the multipartite version splits; full proof in
[tons-realization-lemma.md](tons-realization-lemma.md):* Lemma 1
(TONS ⇒ SNS, with the Ramanathan et al. Eq. (2) citations pinned to
exact lines) and Lemma 2 (zero-support forcing: Σ M^A_t = M^0_t, so a
zero denominator forces every continuation cell to zero) close the
statement file's §4 open steps. The theorem: every TONS behavior admits
a classical-mediation realization in round order A_1, B_1, A_2, B_2, …,
by induction on the events with the chain rule telescoping to the
target — machine-checked exactly (Fractions) on a 2-round PR-box
example with round dependence. Multipartite: no canonical multipartite
TONS exists in the literature (Ramanathan et al. and Bourdoncle et al.
are bipartite), so two definitions are stated and the verdict splits.
Under **rectangular** TONS (prefix marginals depend only on input
prefixes) the theorem lifts to any number of parties in round-robin
order (machine-checked on a 3-party GHZ-parity example). Under the
**direct RLW generalization** it is **false** already at n = 1: the
Purves–Short behavior (a uniform, b = a ⊕ y ⊕ z, c = a ⊕ x ⊕ y) is
(D)-TONS yet admits no classical-mediation realization in any order or
mixture of orders — the second event in every order needs the third
party's setting. The bipartite case of item 6 is closed; the remaining
multipartite question is terminological (which definition is "the"
multipartite TONS), not mathematical.

## 7. Unbuilt model space — never attempted

The old blanket assertion that every existing collapse model has classical
shared control is unsafe: the September catalog literature audit (R03)
identifies relevant prior models with correlated-signal / shared-control
structure — Tilloy & Diósi (2016), Appendix A.3, and their 2017 paper,
Eqs. 6–9. The framework permits a class with *quantum* shared control;
whether that class is already covered by those models needs precise
translation into this project's resource and event definitions. Either answer is a result. Needs no laboratory and no physicist.

*Reality-check pass, 2 December 2026 — translation done, in full text:* Tilloy & Diósi (2016), App. A.3, and Tilloy & Diósi (2017), Eqs. 6–9, translated into this project's definitions:

- **Realized system:** the matter plus the classical Newtonian field Φ — the shared control.
- **Auxiliary resource:** the hidden detectors/probes, initially entangled across spacetime points (non-diagonal monitoring kernel γ⁻¹; 2016 App. A.3: "initially entangled probes in the repeated interaction picture"; 2017: "the deviation of the kernel from a Dirac delta encodes the entanglement of the fictitious detectors").
- **Accessible records:** the classical signal field ϱ_t(x) = ⟨ϱ̂(x)⟩_t + δϱ_t(x) (2017 Eq. 6) — a c-number stochastic field. The record is classical.
- **Verdict: Tilloy & Diósi do NOT construct the framework's quantum-shared-control class.** The shared control (Φ, sourced by the classical signal) is classical by construction — that is the point of semiclassical gravity. The quantum entanglement lives in the auxiliary probes, which are measured (consumed) to produce the classical signal, and the probes are explicitly "fictitious" representation devices. So the old blanket claim ("nobody has constructed anything in this direction") is doubly dead, but the specific open question survives in sharpened form: is there a model where the mediator *stays* quantum — probes not measured, their quantum state carrying the correlation, records read only later or never? No such model was found in this pass. The test that would distinguish it from Tilloy–Diósi's class is the audit's §2 point: a record-resolved instrument whose conditional dynamics cannot be reproduced by any classically-correlated-signal model. These are Newtonian models; the relativistic/spacelike conditions of the selector framework are untouched by them.

*Reality-check pass, 2 December 2026 — the mediator-stays-quantum
question, answered in half:* the sharpened question above (a model where
the mediator stays quantum) has a realized answer in the literature —
but not as a collapse model. Bose et al., "A Spin Entanglement Witness
for Quantum Gravity", *Phys. Rev. Lett.* 119, 240401 (2017),
DOI 10.1103/PhysRevLett.119.240401, arXiv:1707.06050, and Marletto &
Vedral, "Gravitationally Induced Entanglement between Two Massive
Particles is Sufficient Evidence of Quantum Effects in Gravity", *Phys.
Rev. Lett.* 119, 240402 (2017), DOI 10.1103/PhysRevLett.119.240402,
arXiv:1707.06036, propose witnessing quantum gravity by entangling two
masses through gravity alone. Marletto & Vedral prove the general
theorem the framework needs: any system capable of mediating
entanglement between two quantum systems must itself be quantum — "general
and does not rely on any specific dynamics". Translated into this
project's definitions: realized system = two masses + the gravitational
field (the mediator); auxiliary resource = none — the field is the
mediator itself, not an auxiliary; accessible records = the final
entanglement witness (spin correlations), read once at the end. Verdict:
the mediator-stays-quantum half is realized — a quantum mediator
correlating spacelike-separated systems, with the LOCC argument (a
classical mediator cannot entangle) as the test. But BMV is not a
collapse model and not the framework's quantum-shared-control class:
there are no continuous records, no stochastic selection events, no
collapse dynamics — the "record" is a single final witness measurement.
Both papers are proposals, not performed experiments ("we introduce an
idea for such a test", Bose et al. abstract). The foil is Oppenheim's
postquantum classical gravity (J. Oppenheim, "A Postquantum Theory of
Classical Gravity?", *Phys. Rev. X* 13, 041040 (2023),
DOI 10.1103/PhysRevX.13.041040, arXiv:1811.03116): classical spacetime
coupled to quantum matter, CPTP and linear in the density matrix —
shared control classical by construction, the Tilloy–Diósi side of the
same question. So the quantum-vs-classical mediator question is now a
live experimental program (BMV vs Oppenheim), and the framework's
remaining unbuilt piece is specifically a *collapse model* with a quantum
mediator and continuous records — not the mediator-stays-quantum idea in
general.

*Definitions pass, 2 December 2026 (I67):* the selector's versions of a classical go-between (C′ classical control, CM-1, CM-2, R1/R2, A6-L) are compared line by line with Bose et al., Marletto–Vedral, Galley–Giacomini–Selby, Kent–Pitalúa-García, Trillo–Navascués and the 2025 replies in [research/2026-12-gravity-ideas/REPORT.md](../research/2026-12-gravity-ideas/REPORT.md#i67--point-the-selector-work-at-the-gravity-test--open-with-results). Summary: same on the LOCC core; weaker on mediation (the framework has no mediator-as-system); sharper only in separating shared noise, records and feedback. Name clash recorded: the framework's "event locality" (A6-L) is Martín-Martínez–Perche's *system* locality.

*3 December 2026 (Jett, pass 13):* the BMV/DP rate-comparison calculation inside I67 is KNOWN — Aspelmeyer, *C. R. Physique* 27, 1–6 (2026), DOI 10.5802/crphys.270 (verified by reading the paper in full). REPORT.md moved it out of SURVIVES. This does not close item 7: the remaining piece is still a collapse model with a quantum mediator and continuous records.

*Mediator pass, 3 December 2026:* the mediation premise is now stated inside the framework in [mediator-axioms.md](mediator-axioms.md). G is a third system with its own selection events. Mediation (M) is a circuit of AG and BG steps, which is GGS Condition 2 and circuit locality. Results:
- **REFUTED:** R1 + R2 on G's events plus M do *not* keep a product input separable. Records that are readable and non-disturbing but coarse leave a quantum block that still mediates entanglement (witness M5, det −1/16).
- **PROVED, prior art:** with complete (rank-one) records after every interaction step and a product start, A and B stay separable, record-conditioned states included. This is the quantum case of GGS 2022 Thm 1. Krisnanda et al., PRL 119, 120402 (2017), proved it in a stronger discord form.
- **R2 vs GGS:** with a reader acting on G alone, R1 ⇒ orthogonal ranges ⇒ a block-diagonal (reducible) G. Adding rank-one updates gives a commutative, simplex G, which matches GGS Def. 1 restricted to quantum theory. R2 alone is strictly weaker. *(Corrected after an independent review: the earlier wording said "⇔", and the converse is false.)*

Each premise has a control that fires: `mediator_axioms_exact.py`, 10 exact checks, in `verify_all_exact.py`. Still open: the continuum (simultaneous coupling) form of mediation.

*Follow-up, same day:* the Trillo–Navascués (Diósi–Penrose) step is placed in the circuit language in [mediator-axioms.md §4a](mediator-axioms.md#4a-where-the-trillonavascués-step-sits-in-the-circuit-pass-of-3-december-2026-follow-up). The feedback (classical Φ, local back-reaction) is a legitimate M-C step. The correlated-kernel monitoring is not: its record-resolved Kraus is entangling iff the A–B cross-kernel is nonzero (N1, symbolic). Any circuit must therefore break I and M-C, with Tilloy–Diósi's entangled detectors as part of G, or break M, with the monitoring as one joint A–B instrument. A discrete model (N2–N5) reproduces the audit's pattern: entangled with feedback, separable without it, separable with classical probes, separable once I is restored. This is TN's own diagnosis ("instruments ... assumed correlated") in this vocabulary. No novelty.

*Second follow-up, same day:* the placement survives continuous time in a two-qubit Wiseman–Milburn feedback model ([mediator-axioms.md §4b](mediator-axioms.md#4b-the-same-split-in-continuous-time-pass-of-3-december-2026-second-follow-up), checks W1–W5, exact). With a joint record of Z_A+Z_B plus feedback, A and B entangle for every nonzero feedback strength (the t⁴ coefficient is negative, symbolically). With local records plus cross feedback, the Kafri–Taylor–Milburn structure, they never entangle (closed form at the boundary point; Trotter argument plus KTM in general). Known physics: Thomsen–Mancini–Wiseman 2002 feedback spin squeezing; KTM 2014. The general continuum limit stays open.
Further refinement (W6–W7, exact): correlated records are necessary but not sufficient. When both records read the summed mass but each steers only one side, the model never entangles (closed form, all t). Entanglement needs a joint record fed back to *both* masses, which is the DP structure. Related: Ganardi et al., PRX Quantum 5, 010318 (2024), quantify "non-decomposability" of mediated interactions; read at abstract level only.
Closest prior art for §4a/§4b, found afterwards: Miki, Li, Ma, Liu & Chen, arXiv:2611.17642 (2026). In linear monitoring-feedback models of gravity, local sensing is LOCC and cannot entangle; cross-object ancilla correlations can. Now cited in the note.
Continuum, simultaneous coupling ([mediator-axioms.md §4c](mediator-axioms.md#4c-simultaneous-coupling-fast-monitoring-of-g-is-not-enough-pass-of-3-december-2026), WITNESS, float with controls): fast complete monitoring of G does **not** recover separability when the A–G and B–G couplings do not commute and the commutator's G-part is diagonal in the record basis. Entanglement stays at 0.1036 as γ → ∞ while G's coherence falls as 1/γ. Commuting couplings, or records that remove the commutator term, are sufficient in this model. Whether either is necessary in general is open. *Same day:* Proposition Z gives a sufficient condition for the strong-monitoring limit generator when P L₁ P = 0: no G-transition driven by both A and B. The step from limit generator to dynamics is cited or sketched, not proved here; the invariant set was corrected after the second review. Checked on a qutrit with non-commuting couplings (C7). A necessary-and-sufficient condition is still open. Threshold of the qutrit model: proved entangled at γ = 0.379653 (so γ_c := sup{γ : entangled at some t} > 0.379653; control at 0.379654 not certified) and proved separable for all time at γ = 0.381 and 0.385 (computer-assisted, mediator_threshold_upper.py) and for all time and *every* γ ∈ [0.3797, 1] (computer-assisted γ-range certificate, mediator_threshold_range.py: det-series stage uniform in γ, γ-grid with a CPTP Lipschitz bound 2t|Δγ|, residue decay; controls: a range containing γ_c fails, a truncated series fails). So within γ ≤ 1 the threshold is bracketed in (0.379653, 0.3797) (range [0.3797, 0.381] certified in a separate 230-min run). Not covered: γ > 1 (float scan only) and monotonicity in γ. γ_c = 0.3796530067282056… is the tangency point of det ρ_AB^{T_B} = 0 = ∂_t det, from explicit closed forms (all 16 sectors share one characteristic polynomial), at 40-digit precision; not interval-verified (i67_threshold_tangency.py). An interval-Newton enclosure would make it rigorous. Float evidence for monotonicity: C10 finds no entanglement at 18 values of γ in [0.38, 8]. A monotonicity proof is open. Candidate route: Benatti, Floreanini & Piani, PRL 91, 070402 (2003), arXiv:quant-ph/0307052, give the known criterion for when a two-qubit Lindblad generator creates entanglement from product states. The Zeno-limit generator carries G's classical label, so the criterion applies only after that label is eliminated (exactly, in the commuting case). Not attempted.

*Pass of 4 December 2026 (Jett, pass 20):* three follow-ups to §4b land,
full analysis in [mediator-axioms.md](mediator-axioms.md). (1) Ganardi et
al. read in full text (not abstract-only any more); their
non-decomposability measure does not separate the joint and cross-talk
models beyond W1–W7 — it fires on the joint model only via entanglement
gain against a classical mediator, and does not exclude a
quantum-mediator decomposable dilation of the joint map at small t
(0.18 ebits vs the 1-ebit capacity of a qubit mediator). (2) The DP ↔
feedback-squeezing link is now properly searched: Miki et al.,
arXiv:2611.17642 (Nov 2026), unify KTM, DP and linearized quantum gravity
in one monitoring-feedback framework — their Regime II determinant bound
is the field version of W2/W6, Regime III the field version of W1, and the
"quantumness" in Regime III sits in the correlated ancilla input state.
(3) The W6 circle ε²+g²=1 is settled at leading exact order:
det = (1024/3)(1−ε²)t⁶ + O(t⁷) > 0 for small t (`w6_circle_exact.py`,
W8); no entanglement seen numerically on the circle to t = 1.
*Pass of 4 December 2026 (Jett, pass 21):* the circle is now settled
for all t, not just leading order: the determinant has the closed form
256 det = (1-e^{-8t})^4 - 16e^{-16t}[sinh^2(4 eps t) + sin^2(4 g t)]^2,
which is strictly positive for every t > 0 (eps^2 < 1) by the elementary
bound sinh^2(4 eps t) + sin^2(4 g t) < sinh^2(4 t), so rho(t) is separable
on the circle for all t (`w6_circle_allt_exact.py`, W9; Sanpera et al. 1998
plus Peres-Horodecki). The W6 cross-talk analysis is complete. The remaining unbuilt piece is
unchanged: a collapse model with a quantum mediator and continuous
records — and the continuum (simultaneous-coupling) form of mediation,
for which Miki et al. are the literature's version, not the repo's.

## 8. Scope limits on what was verified this revision

- **Foliation result**: two regions, one event, probes one per site. The
  split into local parts is CM-1's sequential realization — the L-compliant
  one, but *a* decomposition. It tests order-of-parts invariance as a
  **proxy** for foliation invariance; no Lorentz transformation appears
  anywhere in it. **Not a covariance proof.** *Prior-art risk (tracker pass 11):*
  order-independence of local instruments at different sites is the standard
  commutation of local operations, and it is reproduced in a timeless
  (Page–Wootters) setting by Giovannetti, Lloyd & Maccone, PRD 92, 045033
  (2015), arXiv:1504.04215 (verified 3 December 2026, pass 15: title,
  authors, venue — the Page–Wootters-based "Quantum Time"). Cite these
  before presenting the result as the repo's own. Check
  in [copy-and-freeze.md](copy-and-freeze.md), side check.
- **Adversarial test of the witness**: shows the checks detect broken
  physics. It does not re-derive the theorem and cannot tell you the
  axioms are the right axioms.
- **Objectivity rebuild**: two branches, qubit fragments, N ≤ 4.
- The exact-arithmetic runner covers 8 scripts; the remaining originals
  are floating-point regression evidence only, never sabotage-tested. (An
  earlier version of this item said "six of the thirteen"; that count is
  not reconcilable with the STATUS_DELTA.md ledger and is withdrawn — the
  ledger there is authoritative.)

## 9. Standing methodological debt

The audit rule — every numeric gets a control — was shown this revision to
be **necessary but not sufficient**. A control can fire at the sampled
points and still be blind where it matters: the narrow foliation control
was checked only at probe bases Z and X, and the symbolic form of the
joint-cell difference it reports, −sin³(θ/2)·cos(θ/2)/4, vanishes at θ=0
and θ=π — both the Z basis, labels swapped at π — and is nonzero at X
(θ=π/2). Every check in this codebase that was validated only at sampled
parameter values inherits that doubt. None have been re-examined under the
stronger standard.

*Reality-check pass, 2 December 2026 — the named instance closed, the
general audit still open:* the F-1 control's symbolic form
f(θ) = −sin³(θ/2)·cos(θ/2)/4 was verified independently (sympy, this
pass): f(π/2) = −1/16 = −0.0625, matching the statement; zeros only at
θ = 0, π, 2π on [0, 2π]; |f| is maximal 3√3/64 ≈ 0.0812 at θ = 2π/3 and
4π/3 (opposite signs) — so the control has support across the whole
parameter range, not just at sampled bases. Further, the F-2 signaling
control (frame difference 1/8 = 0.125) exceeds the F-1 maximum (0.0812),
so the two controls separate in magnitude: a 1/8 frame difference cannot
be mimicked by timelike reordering. The foliation control now meets the
stronger standard. The general audit is untouched: per STATUS_DELTA.md,
the Monte Carlo checks (C4, E4, M2, V1, V2, O2) and the remaining
float-regression originals were validated only at sampled parameter
values and inherit the doubt — none have been re-examined under the
stronger standard.

*Reality-check pass, 3 December 2026 — C4 and E4 promoted to exact,
the general audit's first two entries closed; full analysis in
[item9-c4-e4-audit.md](item9-c4-e4-audit.md), checks in
[item9_c4_e4_exact.py](item9_c4_e4_exact.py):* the AD-1/AD-1' joint
distribution now has a closed form in (prep angle α, dephasing q,
M2 angles θ₀, θ₁) — P(k₁,k₂,k₃) = P_Z(k₁)·P_θ(k₂|k₁)·P₃(k₃|k₁,k₂) with
P₃ = 1/2 + (−1)^{k₂+k₃}(1−2q)·sin θ_{k₁}/2 — proved symbolically
against the direct Kraus/Lüders computation (no diagonalization), and
an exact reimplementation of the spectral-jump enumerator equals it on
an exact grid spanning the range (α ∈ {π/8, π/6, π/4},
q ∈ {0, 1/4, 1/2, 3/4, 1}, θ₀, θ₁ ∈ {0, π/4, π/2}),
including the degenerate endpoints q = 0, 1 and θ = 0; the randomized
case (E4) likewise over (α, q, μ). Sabotage controls have support
across the range: dropping the small E2 branch fires on (0,1); E2
using q/2 fires on (0,1]; and the q ↔ 1−q swap in E2 — the blind spot
exhibited, not hypothesized — is *exactly invisible* at the repo's
sampled point q = 1/2 (the two channels coincide there) and fires
everywhere else with TVD |2q−1|·Σ P_Z|sin θ|. The shipped C4/E4 could
never have seen that sabotage. C4 and E4 are promoted; the Monte Carlo
lines in the original scripts stay as float regression evidence, but
are no longer what the enumerator stands on. Still open: M2
(`core_note_checks.py`, MC-vs-exact comb), V1/V2
(`correlated_control.py`, MC vs exact), O2 (`objectivity_tier.py`,
20000 sampled isometries), and the remaining float-regression
originals. Naming note: item 9's "V2" is `correlated_control.py`'s V2;
`pr_event_witness.py`'s V2 is already exact per STATUS_DELTA.md.

*Reality-check pass, 3 December 2026 — M2 and M1 promoted to exact,
the general audit's third entry closed; full analysis in
[item9-m2-audit.md](item9-m2-audit.md), checks in
[item9_m2_exact.py](item9_m2_exact.py):* the two-PR-event comb now
has a closed form — P(a1,b1,m1,a2,b2,m2,m3) =
p1(a1,b1)·q1(m1|a1)·p2(a2,b2|b1,m1)·[m2=b2]·(1/2), with
p1 = (6+√2)/16 or (2−√2)/16 by parity, q1 = (2+√2)/4 or (2−√2)/4,
and p2 = 1/2 on a2⊕b2 = 0 when b1 = 0 — proved against the direct
Kraus/Lüders computation (no factorization, no normalization) on all
128 cells, and an exact reimplementation of the tree enumerator
equals it on all 128 cells (48 nonzero); the shipped float
enumerator agrees to 2.8·10⁻¹⁷. M1 is exact too: the Choi matrices
are diagonal with entries {0, 1/8}, Tr_out J = I/4, components PSD,
Kraus completeness exact. Sabotage controls: the OR-table swap fires
(TVD 35/64 + 5√2/128 ≈ 0.602), the Z-basis m1 fires ((9−4√2)/16 ≈
0.209), A X-dephased before event 2 fires (√2/8 ≈ 0.177), dropped
small branches fire ((2−√2)/8 ≈ 0.073), the flipped B input fires
(1/2) — and the blind spot exhibited, not hypothesized: replacing C's
post-event-1 conditional state by the maximally mixed state, by the
swapped weights, or by |0⟩⟨0| all have TVD *exactly zero*, because m3
is uniform for every Z-diagonal C state; only a coherence error in C
(|+⟩⟨+|) fires (1/2). M2 cannot see C's conditional Z-populations at
any parameter point. M2 and M1 are promoted; the Monte Carlo line in
the original script stays as float regression evidence, but is no
longer what the enumerator stands on.

*Reality-check pass, 3 December 2026 — V1, V2, V2b and V3 promoted to exact,
the general audit's fourth and fifth entries closed; full analysis in
[item9-v1-v2-audit.md](item9-v1-v2-audit.md), checks in
[item9_v1_v2_exact.py](item9_v1_v2_exact.py):* the four per-fiber
channel outputs are computed exactly — dephasing fibers diag(c², 0, 0, s²)
with spectrum {(2±√2)/4, 0, 0}, depolarizing fibers with spectrum
{3/8 ± √26/16, (2±√2)/16} — and the spectral-jump average identity
Σ_j w_j |v_j⟩⟨v_j| = σ is verified exactly for all four, so the V1
average is the spectral theorem checked instance by instance. Bob's
Z-marginal is 1/2 + 3√2/16 exactly, flat across Alice's Z/X/skip —
and flat fiber by fiber (λ=0: 1/2 + √2/8; λ=1: 1/2 + √2/4). The
two-step jump average equals the exact mixture channel
diag(3/8 + 3√2/16, 1/8, 1/8, 3/8 − 3√2/16), with the linearity step
itself checked exactly against the spectral projectors. The Choi gap
is ||J(corr) − J(prod)||²_F = 9/4096 exactly (gap 3/64); the
independent-control control is 0 exactly. Sabotage controls: the
wrong-channel swap fires (||Δ||²_F = 5/32), the A0 violation fires
(Bob's marginal would move by √2/8), the joint average differs from
the indep/prod maps by 1/512 at ρ₀ — and the blind spot exhibited,
not hypothesized: V1 validates the average, not the jump distribution,
so in the dephasing fibers' two-dimensional 0-eigenspace the check
cannot see which 0-eigenvector is drawn (irrelevant to the average
claim; the depolarizing fibers have no degeneracy, so their jump
distributions are pinned by their averages). V1, V2, V2b and V3 are
promoted; the Monte Carlo lines in the original script stay as float
regression evidence, but are no longer what the enumerator stands on.
Still open: O2 (`objectivity_tier.py`, 20000 sampled isometries),
and the remaining float-regression originals.

*Reality-check pass, 3 December 2026 — O2 promoted to proved, the general audit's last named entry closed; full analysis in [item9-o2-audit.md](item9-o2-audit.md), checks in [item9_o2_exact.py](item9_o2_exact.py):* the monotonicity floor f_k >= c is a theorem, not a sampled fact — fidelity is non-decreasing under trace-preserving quantum operations (Nielsen & Chuang, Theorem 9.6, via Uhlmann's theorem), and partial trace is one, so the floor holds for every isometry, every N, every c, every subsystem; the tightness isometry attains f_1 = c exactly, so the bound is sharp. Independently re-verified by sampling (different seed, 20000 draws/cell, extended cells N = 1..4, c = 0.0/0.3/0.6/0.9, all subsystems, no violations; one cell cross-checked with a second Haar construction). Controls fire: mismatched pairs violate the floor in 408/5000 cases, and a non-isometric branch map collapses f_1 to 0 exactly. O1/O3/O4 are now asserted exactly (product identity in sympy; trace-distance formula derived from the definition; ceiling table recomputed at 50 digits). The Monte Carlo lines in the original script stay as float regression evidence, but are no longer what the floor stands on. **Still open: only the remaining float-regression originals** — every named entry of the general audit (C4, E4, M2, M1, V1, V2, V2b, V3, O2) is now backed by something exact.

---

**Nothing above is a plan.** Work stopped here by decision, not because
these closed.


