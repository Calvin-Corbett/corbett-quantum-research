# The Selector Problem — Working Statement v3

**What this is.** A finite-dimensional mathematical result about quantum measurement, produced by one person directing an AI over roughly two weeks. It has had no human physicist review. This document exists to be attacked.

**Read section 2 before anything else.** It lists what this project has already retracted, including several claims retracted within a day of being made, and one retracted in this revision. The project's only real credential is that it kills its own results; nothing here should be read as settled.

**Changes from v2.** Claim 1 narrowed to what is actually proved. Readability split into two clauses, the second of which is load-bearing and was previously buried. Retraction 10 added — a consequence claimed in v2 is false. Prior art on the Claim 2 witness sharpened to the specific paper, section, and channel. The objectivity checks rebuilt in both directions. The centrepiece witness adversarially tested. The foliation question raised against Claim 2 answered.

---

## 1. What survives

Two claims. Everything else in this document is supporting apparatus, borrowed machinery, or wreckage.

### Claim 1 — the readability switch

Quantum theory predicts outcome probabilities but contains no mechanism selecting which outcome occurs. Call a candidate mechanism a **selector**. Tilloy–Wiseman (2021) (*Quantum* 5, 594 (2021), arXiv:2105.06115) proved all known non-Markovian collapse models are Bohmian-type theories — conditioning on hidden quantum variables — and posed as open whether that exhausts the possibilities.

**What is proved.** Under the operational axioms below plus **readability**, every selector is a *conditioned quantum dilation* — quantum mechanics with hidden quantum parts. Without readability, explicit non-dilational selectors exist beneath *every* non-unitary average dynamics. Beneath exactly unitary dynamics the trajectory law is unique.

**What is not proved.** v2 stated this as *"Tilloy–Wiseman exhaustiveness holds if and only if selections are readable."* That is stronger than the result. A conditioned dilation is a more general object than their Bohmian-variable representation; identifying the two requires an additional step. That step has now been carried out in the finite-dimensional, discrete-event scope (pass 10, *selector-problem/claim1-tw-subquestion-a.md*): every discrete conditioned dilation admits a Tilloy–Wiseman-class formulation via Bell jump rates, so within the proved scope Claim 1 *is* the iff v2 asserted. The collapse is now also carried out in the continuum in the *regular* scope (continuum run, *selector-problem/claim1-tw-subquestion-a-continuum.md*): every regular continuous conditioned dilation — bath with a configuration representation, Hamiltonian generating a well-defined probability-current flow — admits a Tilloy–Wiseman-class formulation via the current-derived guidance law, so within that scope Claim 1 *is* the iff v2 asserted. The fully general continuum statement stays open at two named points (flow existence for general interacting fields; convergence of the discrete Bell-jump processes as the step goes to zero), and the iff still fails in the continuum as a whole because sub-question (b) is a genuine obstruction there. The honest statement outside the regular scope is the one above: whether "conditioned dilation" collapses to the Tilloy–Wiseman class is an **open question** there, and anyone reading this as an iff outside the regular scope is reading more than was shown.

Status: PROVED as stated, modulo the named gaps (§4). The witness constructions are Diósi's, redeployed (§3).

The single-time ancestor of the reconstruction is Ozawa's measuring-process dilation: every completely positive instrument is realized by a measuring process on an ancilla (M. Ozawa, "Quantum measuring processes of continuous observables", *J. Math. Phys.* 25, 79–87 (1984), DOI 10.1063/1.526000). What Claim 1 adds is the multi-time assembly — R2 makes record-resolved statistics ordinary comb data, and the comb realization theorem then gives the dilation. The assembly is the contribution; the dilation step itself is known. (Abstract read and theorem confirmed, 4 December 2026: the paper establishes a one-to-one correspondence between completely positive instruments in the sense of Davies and Lewis and the state changes determined by measuring processes — the realizability theorem, which Ozawa's own summary states as: a measurement is physically realizable iff its statistics are a completely positive instrument, iff it is an interaction with a measuring apparatus (Ozawa 1984, 2004). Scope note: on arbitrary von Neumann algebras the correspondence needs the normal extension property — there are CP instruments without it — but every CP instrument on an atomic von Neumann algebra has it (Okamura & Ozawa, *J. Math. Phys.* 57, 015209 (2016), arXiv:1501.00239), which covers the finite-dimensional scope used here. The paper itself was not read beyond the abstract.)

### Claim 2 — the locality switch

**Result.** Event locality is not derivable from the stated operational axioms, even with readability. Witness: a selection event on a spatially extended pair whose average is the Popescu–Rohrlich box channel. It is no-signaling in every arrangement, its multi-time statistics are an ordinary quantum comb, its records are the output bits so it is readable and dilational — and it is not implementable by any local mechanism even with shared entanglement, since its CHSH value is 4 against the quantum ceiling of 2√2.

**The witness channel is not ours.** It is the channel Beckman, Gottesman, Nielsen and Preskill call **E_wedge**, constructed and analysed in **section VI.B of quant-ph/0102043** (PRA 64, 052309, 2001). That paper gives the exact channel, proves its non-localizability by the Tsirelson bound, and exhibits a one-way classical implementation closely resembling our CM-1 construction. This was verified directly against the paper. **We claim only the deployment** — using it as an axiom-independence witness inside a trajectory-theory axiomatization. Whether that deployment is itself new is the first question for a physicist (§6).

**Consequence, corrected.** v2 claimed *"no principle formulated at the level of measurement statistics and record statistics — no-signaling and readability included — forces selection events to act locally."* **That is false and is retracted (§2, item 10).** A Tsirelson-type bound on correlations is stated at exactly that level and would exclude the witness. The surviving statement is narrower and is the one to quote:

> **The stated axioms do not imply event locality.**

If selectors are local, that is not a consequence of A0–A5 + R. It may still be a consequence of some further principle at the statistical level; BGNP pose precisely this as an open question in their conclusion.

Status: PROVED in the declared finite scope. The code backing it has now been adversarially tested (§5).

### What the two together say

What makes outcome selection look like ordinary quantum measurement traces to assumptions rather than to derivations from this axiom set. With readability and locality, a selector is a conditioned local dilation and its entire empirical content is an average channel plus a record-resolved instrument. Drop either assumption and explicit alternatives exist within these axioms.

---

## 2. What has been retracted

Ten items. Several were killed within a day of being proposed; four were killed by us, the rest by external criticism or by an audit of our own code. Item 10 is new in this revision.

1. **"The flip law admits no complete extension"** — refuted by an explicit construction.
2. **"Ghosts exist only for entanglement-breaking dynamics"** — refuted within the same session.
3. **Unrestricted Fiber Decomposition** — refuted by the composite-event witness.
4. **L-restricted Fiber Decomposition** — refuted by two explicit constructions.
5. **Conjecture U** (event nonlocality has no behavioral signature) — refuted; entanglement genesis distinguishes.
6. **"We supply the missing realizability criterion for unravelings"** — the preferred ensemble fact is Wiseman–Vaccaro (PRL 87, 240402, 2001), twenty-five years old, with an active program behind it.
7. **"Identifying nature's preferred branch structure is an unclaimed experimental handle"** — quantum Darwinism has pursued exactly this for two decades.
8. **Theorem OBJ and the "three-switch" framing** — the claim that objectivity forces orthogonal branch structure is false. *Killed by an argument*, not by the numeric originally cited: the no-broadcasting constraint requires two distinct inputs whose overlap must be preserved; a selection event has one input, and the record is a classical label the selector manufactures, which copies freely. The numeric offered in support of this in v2 was one of the seven dead checks (§5). **It has since been rebuilt in both directions with controls that fire**, so the argument now has working evidence behind it. Corrected scope: objectivity forces orthogonality for the *recording of a pre-existing superposition*, and not for a selection event that manufactures its own record.
9. **The Minimal Selector Hypothesis** — a collapse principle proposed and killed the following message. It assumed trajectory freedom grows with departure from unitarity. Our own theorems say freedom is a *step function*: unique at exactly unitary, infinite everywhere else. Minimizing it cannot prefer one non-zero collapse rate over another.
10. **"No principle at the level of measurement and record statistics can force locality"** — **new in v3.** False as stated. A Tsirelson-type bound on correlations sits at exactly that level and would exclude the witness. BGNP raise this possibility explicitly in their conclusion. Surviving form: *the stated axioms do not imply event locality.* The error was of the standing kind — a consequence asserted at a broader level than the proof supports.

**Also trimmed, following external criticism (Gemini):**

- The **noise-correlation "discriminator"** was presented as following from our taxonomy. The Gaussian kernel in CSL and the Newtonian kernel in Diósi–Penrose have been in those models since they were written. The kernel difference is not ours; only the tier reading is, and that is a reframing, not a discovery.
- The claim that **large-separation correlation tests are an unexplored gap** was wrong in kind. Matter-wave interferometry and optomechanics are actively pursuing this. The obstacle is an unsolved engineering problem — isolating masses at distance without stray heat and photons destroying coherence — not a conceptual blind spot.
- The distinction between **different branch decompositions** is thinner than presented. Different Kraus decompositions correspond to different ways of monitoring an environment; this is standard in continuous quantum measurement. One real difference survives — for a collapse mechanism nobody chooses the monitoring, so "which decomposition" is a fact about nature rather than an experimental choice — but it is a narrow difference and was oversold.

**One useful negative result came out of retraction 9.** The step-function structure of trajectory freedom means this framework provably *cannot* fix a collapse rate. Not "has not yet" — cannot. Structure is blind to magnitude. Any collapse rate must therefore come from a coupling constant, not from structural argument. That is an argument for gravity-type models, where the rate is fixed by G, over CSL-type models, where it is free and has been retreating for twenty years.

---

## 3. What is borrowed

Nearly all machinery. Listing it explicitly because the assembly is the only contribution.

**Standard tools, none ours:** Kraus operators, Choi matrices, Stinespring dilation, CPTP maps, quantum combs (Chiribella, D'Ariano & Perinotti, *Phys. Rev. A* 80, 022339 (2009), arXiv:0904.4483), quantum trajectories and unravelings, no-signaling, CHSH, the Tsirelson bound. Instruments as measuring processes on an ancilla: Ozawa, *J. Math. Phys.* 25, 79–87 (1984), DOI 10.1063/1.526000 — the single-time case of the dilation Claim 1 assembles in multi-time form.

**The Claim 2 witness — theirs, not ours.** The channel is **E_wedge** of Beckman, Gottesman, Nielsen and Preskill, **section VI.B of quant-ph/0102043** (PRA 64, 052309, 2001). Theirs: the channel, the proof that it is causal but not localizable via the Tsirelson bound, and a one-way classical-communication implementation closely resembling our CM-1 construction. Ours: only its deployment as an axiom-independence witness in a trajectory-theory setting.

**The ghost witnesses:** the orthogonal-jump unraveling family — Diósi, Phys. Lett. A 112, 288–292 (1985), and modern rate-operator work (Settimo et al., *Phys. Rev. A* 109, 062201 (2024), arXiv:2402.12445). We deploy them; we did not build them.

**Further locality machinery:** semicausal = semilocalizable (Eggeling, Schlingemann & Werner, *EPL* 57, 782–788 (2002), DOI 10.1209/epl/i2002-00579-4, arXiv:quant-ph/0104027); the PR box (Popescu & Rohrlich, *Found. Phys.* 24, 379–385 (1994)); Tsirelson (Cirel'son, *Lett. Math. Phys.* 4, 93–100 (1980)). That no-signaling correlations are compatible with either causal order is proved in-file by the one-way decompositions (*order_gauge_check.py*); Oreshkov, Costa & Brukner, *Nat. Commun.* 3, 1092 (2012), arXiv:1105.4464, is cited only for indefinite causal order (process matrices), which is a different claim.

**Records and ensembles:** einselection and quantum Darwinism (Zurek, *Nat. Phys.* 5, 181–188 (2009), DOI 10.1038/nphys1202); spectrum broadcast structures (Korbicz, Horodecki & Horodecki, *Phys. Rev. Lett.* 112, 120402 (2014), DOI 10.1103/PhysRevLett.112.120402); physically realizable ensembles and the preferred ensemble fact (Wiseman & Vaccaro, *Phys. Lett. A* 250, 241–248 (1998), and *Phys. Rev. Lett.* 87, 240402 (2001), arXiv:quant-ph/0112115); no-broadcasting (Barnum, Caves, Fuchs, Jozsa & Schumacher, *Phys. Rev. Lett.* 76, 2818–2821 (1996), arXiv:quant-ph/9511010); the HJW steering theorem (Hughston, Jozsa & Wootters, *Phys. Lett. A* 183, 14–18 (1993), DOI 10.1016/0375-9601(93)90880-9).

**Collapse models:** GRW (Ghirardi, Rimini & Weber, *Phys. Rev. D* 34, 470–491 (1986)); CSL (Ghirardi, Pearle & Rimini, *Phys. Rev. D* 42, 78–89 (1990)); Diósi–Penrose (Diósi, *Phys. Lett. A* 120, 377–381 (1987); Penrose, *Gen. Relativ. Gravit.* 28, 581–600 (1996)); Tilloy–Diósi (Tilloy & Diósi, *Phys. Rev. D* 93, 024026 (2016), arXiv:1509.08705); Kafri–Taylor–Milburn (Kafri, Taylor & Milburn, *New J. Phys.* 16, 065020 (2014), arXiv:1401.0946). All prior art.

**What is ours:** the axiomatization (the specific decomposition of event locality into three independent cuts), the two independence proofs, the classification lemmas, and the deployment of known constructions as axiom-independence witnesses. Nothing else. The mathematics used throughout is finite-dimensional linear algebra.

---

## 4. The axioms, stated precisely

A **trajectory theory** assigns to each experimental situation a stochastic process of realized quantum states, punctuated by **selection events** (stochastic updates the theory supplies) and **interventions** (quantum instruments an experimenter applies). Finite-dimensional throughout. The world is partitioned into spacelike-separated regions; "local to R" means acting as (operator on R) ⊗ (identity elsewhere). A spatially extended composite is a licit system — this is load-bearing for Claim 2.

- **A0 Free choice.** Instrument choices — including entire adaptive strategy trees and their classical randomness, fixed before the run — are statistically independent of the theory's noise and initial conditions. *The strategy-tree clause is a substantive strengthening of realized-choice independence, established by an explicit separating construction.*
- **A1 Completeness.** Continuations are defined after any intervention, and when the system is entangled with arbitrary external systems.
- **A2 Born interface.** Probing the realized state yields Born statistics with standard post-outcome updates; merging outcome labels sums probabilities.
- **A4 No-signaling.** In every arrangement of interventions, each region's marginal statistics are independent of instrument choices elsewhere. *This is setting-independence, not uniformity of marginals; the two are different properties and only the first is A4.*
- **A5 No retrocausation.** The kernel does not depend on instruments not yet applied.

**R Readability — two clauses.** v2 stated these as one sentence, which buried the second. They are separated here because R2 does the work.

- **R1 (existence of a reader).** Instruments within the A2 class exist whose classical outcomes are correlated one-to-one with the theory's realized selections, at the granularity of the theory's own selection structure.
- **R2 (non-disturbance).** Inserting such a record-reading instrument does not alter the multi-time statistics — it behaves as an ordinarily inserted instrument.

**R2 is load-bearing, and is the reason Claim 1 is not definitional.** R1 alone says a record exists somewhere. R2 says you may read it without changing what the theory predicts, and it is R2 that lets record-resolved statistics be treated as ordinary comb data. Without R2 the reconstruction does not run. A reader who skims R as a single clause will conclude Claim 1 is true by definition; it is not, and R2 is where the content sits. **R2 is an assumption about nature, not a convention** — a selector could in principle leave records that cannot be read without disturbance, and such a selector falls outside Claim 1.

- **A6 Event locality**, decomposed into three independent cuts, each with a witness for its failure:
  - **L (branch-local action)** — every branch update acts by an operator local to the event's single assigned region. **This is not relativistic locality.** A branch-local theory reproducing Bell-violating correlations requires a foliation to define its mechanism. Work in this revision shows *which* foliation is unobservable — see §5 — so the frame choice sits in the unobservable layer rather than being a preferred frame as a physical fact.
  - **H (history-independence)** — each event's conditional-average channel is the same along every realized history.
  - **C′ (control triviality)** — no exogenous control, classical or quantum, correlates distinct events beyond the realized quantum state.

**Derived, not postulated:** the continuation kernel after any history depends only on that history and the instrument applied next. Forward dependence violates A5; dependence on unrealized strategy branches violates A0.

### Named gaps

- **The continuum limit — the largest, and partly addressed.** Every theorem here is finite-event and finite-dimensional. Every physically serious collapse model is a continuous-time stochastic differential equation in infinite dimensions, where the distinction between a selection event and average dynamics blurs. Triage: the independence result and the anarchy results appear continuum-robust; the comb machinery and the reconstruction cascade are the fragile parts. Update, 7 December 2026 (pass 23, *r1r2-continuum.md*): R1/R2 are now translated — R2 in continuous time is Belavkin nondemolition (self-commuting output + output commuting with future system observables), R1's granularity is the reader's integration time Δt with 1/(4g²m²) ≲ Δt ≪ τ_sys, and the comb machinery exists in continuous form (process tensor, Pollock et al. 2018; fully continuous process tensor, Wassner et al., arXiv:2601.16974). Update, 7 December 2026 (pass 24, *cascade-continuum.md*): the reconstruction cascade is now translated — it is the Belavkin quantum filter (Jacobs & Steck Eq. (32); exact checks C1–C6 in *cascade_continuum_exact.py*), which is prior art, so the repo claims nothing about the filter itself. What remains: the two gaps in the (a) closure, now precisely stated (pass 25, *continuum-gaps-a-b.md*) — gap 1, flow existence for general interacting fields, still open (Bell-type QFT is regularized-only; no flow result even for rigorous superrenormalizable models); gap 2, convergence of the discrete Bell-jump beable processes, split in half (the state half closed by Pellegrini 2008/2009, the beable half still open as a stated theorem) — and the Claim 2 *deployment* question, still unknown, though the channel analog is now found in QFT form (Mandrysch–Simmons–Navascués 2026 box channels, *claim2-analog-qft.md*). This is still the first thing a physicist should push on.
- **Conditioned dilation vs the Tilloy–Wiseman class** — the additional step needed to turn Claim 1 into an iff. Carried out in the finite-dimensional, discrete-event scope (pass 10, *claim1-tw-subquestion-a.md*: Bell jump rates + conditional wavefunction close the reverse inclusion there), and in the continuum in the regular scope (continuum run, *claim1-tw-subquestion-a-continuum.md*: current-derived guidance law + conditional wavefunction). Open outside the regular scope at two named points: flow existence for general interacting fields, and convergence of the discrete Bell-jump processes as the step goes to zero. The reverse inclusion as a whole still fails in the continuum because of sub-question (b) (pass 7), now in exact if-and-only-if form (pass 25, *continuum-gaps-a-b.md*, checks B0–B5): a record admits a closed guidance law iff the current-projected velocity is constant on its fibers — ψ-dependent, not g-dependent.
- **Granularity restatement** in R1 — closed 7 December 2026 (pass 23, *r1r2-continuum.md* §2): in continuous time the granularity is the reader's integration time Δt, bounded below by the noise floor (Δt ≳ 1/(4g²m²)) and above by the system's dynamical time (Δt ≪ τ_sys); Attal–Pautrat's three time scales are the microscopic reason a single event-time h is insufficient. Caveat: the toy exhibits only the lower bound (σ_z conserved, τ_sys = ∞).
- **Interactive completeness** of the classical-mediation characterization — an open conjecture, explicitly quarantined.
- **Lemma D** (a channel whose restriction to a tensor factor is completely the identity factorizes as Λ ⊗ id) — proved in eight lines, dimension-free, presumed folklore, **no citation found in three literature sweeps.** Either it is standard and we have failed to locate it, or it is worth stating. A reviewer who recognizes it should say so.

---

## 5. Evidence status — read this before trusting any number

Thirteen verification scripts were written. An independent audit of that code found **seven checks that could not fail.** The actual breakdown, replacing the summary categories given in v2:

| # | location | labelled as | what it actually computed |
|---|---|---|---|
| 1 | `ns_box_universality.py:85` | CM-1 realization error `U1` | `pa*(P/pa)`; the factor cancels, so it reported IEEE round-trip error. Returns 0 even on signaling boxes the theorem excludes |
| 2 | `task5_ladder.py:72` | no-signaling residual `ns_dev` | dead code — a term multiplied by zero, a loop variable leaked from the last iteration, never printed or asserted |
| 3 | `task5_ladder.py:76-79` | "B marginal deviation" | *Alice's* marginal, compared to 1/2 — uniformity, not the setting-independence A4 names |
| 4 | `objectivity_tier.py:54-63` | SBS product identity `O1` | `(c**(1/N))**N == c` — exponent arithmetic. No isometry is ever constructed |
| 5 | `objectivity_redteam.py:73-74` | "per-fragment redundancy at every N" | trace distance between two fixed basis vectors. A constant `1.0` that never touches the broadcast map |
| 6 | `objectivity_tier.py:81-94` | `O3`, `O4` | printed tables; no comparison, no assertion, nothing that can fail |
| 7 | `entanglement_genesis.py:54,78` | `G1 = 2√2`, `G3 = 4` | textbook constants recomputed from hardcoded states and angles |

Rows 1 and 4 supported claims we were making; rows 5 and 6 supported a claim we were *refuting*; the rest were mislabelled or inert. The damage ran in both directions.

The audit extracted a rule that held across all thirteen files without exception: **every check with a control was real; every check without one was not.** §6 records why that rule is necessary but not sufficient.

### Current status

| status | results |
|---|---|
| **Verified by deliberate sabotage** (break the physics, confirm the number moves) | adaptive reduction (deterministic and randomized); the gauge/empirical split; the access boundary; the correlated-control class |
| **Adversarially tested this revision** | the PR-event witness and its multi-time checks — Choi matrix, trace preservation, both marginal invariances, ρ_C invariance, CHSH against noise. The Monte Carlo sampler was **not** sabotage-tested in that file (its own text states sampler sabotage is a separate test, not covered there). An earlier version of this row claimed "13 targeted sabotages, 13 detected" with a sampler noise floor of 0.0039 and sabotage signal 0.60–1.00; those numbers appear nowhere in the project files and are withdrawn. |
| **Rebuilt and now stronger** | classical-mediation universality — from 26 sampled targets to a symbolic proof over the entire no-signaling polytope, with vertex enumeration (exactly 24) replacing an assumed vertex list; the genesis cap — now tests separability by exact PPT rather than using CHSH as a proxy, cross-checked against `toqito` |
| **Rebuilt this revision, both directions** | the objectivity checks. Direction A (two non-orthogonal inputs) confirms orthogonality *is* forced, by constructing the recording map and testing Gram preservation. Direction B (one input, manufactured label) confirms it is *not*, computing per-fragment distinguishability from the broadcast map by partial trace. Controls: a record written to one fragment only reads 1.000000 there and 0.000000 elsewhere; across branch overlap c ∈ {0, 0.3, 0.6, 0.9} the record distance stays pinned at 1 while the system overlap tracks c — a discriminating pair |
| **Answered this revision** | the foliation objection against Claim 2 (below) |
| **Still floating-point regression only** | the remaining originals. Monte Carlo checks validate an enumerator against sampling and are not exactness claims |

### The foliation question

**The objection.** The witness is a single instantaneous selection event on a spatially extended pair. Defining "when" it happens requires a simultaneity surface. If that surface is empirically detectable, the witness has a frame-dependent observable and Claim 2 fails.

**The formalization.** Relative to a local probe M at A, the relation *M vs A's own part* is timelike and frame-invariant; *M vs B's part* is spacelike and frame-dependent. So hold the first fixed and vary only the second:

- **Frame 1** (A first): A_part → M_A → B_part → M_B
- **Frame 2** (B first): B_part → M_B → A_part → M_A

The naive comparison — event-then-measure versus measure-then-event — is *wrong*, because those measure different observables (A's output versus A's input) and would disagree for any channel whatsoever.

**Result: the foliation is gauge, as a symbolic identity.** Every joint cell agrees identically in the probe angles θ, φ and instrument strength λ — for all probe bases and all instrument strengths, not at sampled angles. Verified with probes at both sites simultaneously, with an entangled external system, and with a non-projective ancilla-based instrument. Controls: a timelike reordering differs by −sin³(θ/2)·cos(θ/2)/4, and a genuinely signaling event distinguishes the frames by 1/8.

**Framing caveat, to be read as stated.** This tests **order-of-parts invariance as a proxy for foliation invariance**. It is the right proxy — the stipulation of which local part happens first is exactly what a simultaneity surface supplies — but **no Lorentz transformation appears anywhere in the verification**. It is not a covariance proof and must not be read as one.

A related result: event order is gauge on the no-signaling set and empirical off it, so the boundary is A4 itself. Not novel — Oreshkov–Costa–Brukner (2012) — but settled exactly inside this framework. (That citation is for indefinite causal order; the either-order result itself is proved in-file by the one-way decompositions — see §3.)

One substantive correction came out of the separability rebuild: using a real entanglement certificate rather than CHSH showed that a criticism we had made of our own criterion was understated by a factor of four in the relevant parameter.

---

## 6. Work order

### For a physicist

1. **Is the deployment of E_wedge as an axiom-independence witness new?** The channel is BGNP's (§VI.B, quant-ph/0102043) and we claim nothing about it. What we claim is the use — importing a known causal-but-not-localizable channel into a trajectory axiomatization to show A6 is independent of A0–A5+R. Someone who knows the quantum-information literature will know in minutes whether that move has been made.
2. **How badly does the continuum break this?** Our triage says the independence result survives and the classification machinery may not. We would rather be told this is fatal now than after more work.
3. **Does "conditioned dilation" collapse to the Tilloy–Wiseman class?** If yes, Claim 1 becomes the iff v2 wrongly asserted. If no, Claim 1 is strictly weaker than it sounds. Answered **yes** in the finite-dimensional, discrete-event scope (pass 10, *claim1-tw-subquestion-a.md*): Bell jump rates and the conditional wavefunction close the reverse inclusion there, so Claim 1 is the iff v2 asserted within that scope. The question is now answered **yes** in the continuum in the regular scope (continuum run, *claim1-tw-subquestion-a-continuum.md*): the current-derived guidance law and the conditional wavefunction close the reverse inclusion there. It remains open outside the regular scope, and the iff still fails in the continuum as a whole because of (b).
4. **Lemma D — is it in the literature?**

### Standing rules, learned the hard way

- **Every numeric gets a control** that is supposed to come out the other way. A check that can only produce one answer is decoration.
- **A control that fires at sampled points has not established that it fires where it matters.** New in v3, and the most expensive lesson here. The narrow foliation test used probe bases Z and X only. The symbolic form of the joint-cell difference its F-1 control reports is −sin³(θ/2)·cos(θ/2)/4, which vanishes at θ=0 and θ=π — both the Z basis, labels swapped at π — and is nonzero (≈ −0.0625) at X (θ=π/2). The narrow test's two sampled bases therefore did not establish that the control has support across the parameter range; a frame-dependence at intermediate angles would have passed undetected. This is the dead-check failure in a form that survives the rule above. Controls must be shown to have support across the parameter range, not at points. (The widened check, *foliation_gauge_wide.py*, closes this by proving the identity symbolically in θ, φ and λ.)
- **In symbolic work, zeros are trustworthy and non-zeros are not.** A reported agreement means an expression collapsed to zero and is sound. A reported disagreement may be simplifier failure. This revision produced exactly that error: a normalization check reported non-unit totals and flipped a verdict to "foliation is detectable — Claim 2 is in serious trouble." The totals were identically 1; `simplify` had left Pythagorean terms in multiple-angle form and `trigsimp` closed them. Note the direction — a buggy check manufactured a false *kill*, where every prior defect manufactured a false *pass*.
- **Every claim gets a status stamp.** PROVED / SKETCH / WITNESS / ASSUMED.
- **Novelty-check before claiming anything.** This project has retracted three novelty claims to established literature and sharpened a fourth to a specific section of a specific paper.
- **When importing a result from an adjacent field, name its premise explicitly and verify the premise transfers *before* stamping the conclusion.** Every conceptual error found here has been of exactly that kind — never an algebra error. Retraction 10 is the most recent instance.
