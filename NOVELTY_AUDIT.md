# Novelty audit — what in this repo is and is not ours to claim

3 December 2026. Claude, at Calvin's request ("check everything so we aren't claiming math that's
not ours to claim"), after the I67 result turned out to be published.

**How deep this is.** One sitting. Web search plus arXiv abstracts and fetched summaries; no paper
read line by line. "Not found" here is weak evidence. "Known" and "prior-art risk" are stronger,
because one hit is enough. Entries marked *(from memory)* rest on the auditor's recall of the
literature and were not re-fetched; verify before relying on them.

**Bottom line.** Nothing in the repo is confirmed new. One claim moved to KNOWN today. Most of what
is listed as "Calvin's original contributions" is either a short corollary of a published theorem
or a framework-specific definition whose novelty no search can settle. The honest external wording
for every item is "we could not find this stated; is it known?"

## Verdicts

| # | Claim (where) | Verdict | Why |
|---|---|---|---|
| 1 | I67: Penrose collapse beats the entangling phase in a two-mass test; seeing entanglement rules out simple Diósi–Penrose (REPORT.md "SURVIVES #2", `i67_bmv_verification.md`) | **KNOWN** | Aspelmeyer, *C. R. Physique* 27, 1–6 (Jan 2026), DOI 10.5802/crphys.270. Same rate comparison, same conclusion, same handling of Trillo–Navascués. Ours: one worked numerical example. |
| 2 | Claim 1: readable selections ⊆ conditioned dilations (`selector-statement-v3.md`) | **APPLICATION OF KNOWN THEOREMS; already conceded in the statement** | *Corrected the same day, after reading the statement itself.* The statement already says "the assembly is the only contribution" and credits Stinespring and quantum combs (Chiribella–D'Ariano–Perinotti 2009). The logic is: R2 makes record-resolved statistics ordinary comb data, and the comb realization theorem then gives the dilation. The single-time ancestor is Ozawa's theorem that every completely positive instrument is a measuring process on an ancilla: M. Ozawa, "Quantum measuring processes of continuous observables", J. Math. Phys. 25, 79 (1984) (title and venue verified by search; paper not read). **Ozawa is not cited; add him.** What Claim 1 adds is the observation that readability (R2) is the hypothesis that lets those theorems apply to a selection mechanism, plus the ghost examples without it. Whether that observation is new is the question for a physicist. The first version of this row called it "high prior-art risk" without noting the statement's own concession; that overstated the gap. |
| 3 | Claim 1 reverse inclusion, discrete: copy-and-freeze / Bell jump rates (`copy-and-freeze.md`, `claim1-tw-subquestion-a.md`) | **NOT FOUND; likely a short corollary** | Ingredients: Bell 1984, Vink 1993, Gambetta–Wiseman 2003. Two AI sessions derived it independently in a day, which itself suggests it is easy. |
| 4 | Claim 1 (a) in the continuum, regular scope (PR #16) | **RESTATEMENT** | It is Bohmian mechanics applied to the bath: conditional wavefunction (Dürr–Goldstein–Zanghì 1992) plus global existence (Berndl et al. 1995; Teufel–Tumulka 2005). The note cites these. Two P1 review findings are open on it. |
| 5 | Continuum: R2 needs a delay, R2(T); frozen = memoryless (`continuum-markov-bridge.md`, PR #15) | **KNOWN in substance** | Wiseman–Gambetta 2008; Diósi's erratum (delay and retrodiction); and Krönke & Strunz, "Non-Markovian quantum trajectories, instruments and time-continuous measurements", arXiv:1109.1338, who derive a necessary criterion in the instrument framework and find realizability "only in the Markovian limit" in their examples. **Krönke–Strunz was not cited in PR #15; found in this audit.** Markov limit: Pellegrini 2008. Ours: the vocabulary (R2(T)) and one toy check. |
| 6 | Claim 2: E∧ deployed as an axiom-independence witness (OPEN-ITEMS item 4) | **NOT FOUND (5 sweeps); not searchable** | The channel is BGNP 2001. "Used as a witness in this axiom system" can only be new in the trivial sense that the axiom system is ours. Its value depends entirely on whether the axioms matter to anyone. |
| 7 | Three-way split of event locality into independent conditions (README §1) | **UNSETTLED; prior-art risk** | BGNP 2001 and Eggeling–Schlingemann–Werner 2002 already split locality of operations into causal / semicausal / localizable / semilocalizable. How the repo's three cuts map onto that lattice is not written down anywhere in the repo. That mapping is the first thing an expert would ask for. |
| 8 | Lemma D: a channel that is completely the identity on a tensor factor is Λ ⊗ id (`lemma-D-proof.md`) | **FOLKLORE; corollary** | The repo already derives it from Choi 1974 (multiplicative domain). It is also the exact, zero-disturbance case of information–disturbance results (Kretschmann–Schlingemann–Werner 2008; Koashi–Imoto 2002) *(from memory)*. Not a contribution. |
| 9 | Foliation-gauge / order-of-parts result (README §1) | **KNOWN in substance** | Commutation of local instruments; in timeless form, Giovannetti–Lloyd–Maccone 2015. Already flagged in OPEN-ITEMS item 8. |
| 10 | Wasserstein metric on the unraveling fiber, √ε lemma (`unraveling_metric.py`) | **TOOL KNOWN; this use NOT FOUND** | *Updated after reading the neighbors' abstracts.* The file already records a pre-build search (Wiseman–Diósi 2001, Chia–Wiseman 2011, Brown–Macieszczak–Jack 2025, Gaona-Reyes–Altamura–Bassi 2025). Missing from it: Benoist, Fraas, Pautrat & Pellegrini, "Invariant measure for quantum trajectories", arXiv:1703.10773, who put the 1-Wasserstein metric on measures over pure states and prove convergence of quantum trajectories in it. So the object (W₁ on trajectory measures) is theirs; cite them. Comparing two unravelings of one channel with it was not found. Piñol et al., arXiv:2312.03452, distinguish unravelings by nonlinear trajectory averages, with no metric (abstract only). |
| 11 | Graded recovery: Lin vs Voiculescu, Bott-index obstruction for approximate R2 (`graded_recovery_theorem.py`) | **KNOWN mathematics; application unsettled** | The dichotomy is Lin 1997, Voiculescu 1983, Hastings (arXiv:0808.2474), Hastings–Loring (arXiv:0910.5490). Lin himself applies it to quantum measurement: "Almost commuting self-adjoint operators and measurements", arXiv:2401.04018. Non-disturbance: Heinosaari & Wolf, arXiv:1005.5659. Ours at most: the reduction of approximate-R2 to the commuting-pair question. Part D is already retracted. |
| 12 | CM-1: every (2,2,2) no-signaling box has a sequential classical-mediation realization (`interactive-completeness-statement.md`) | **KNOWN / trivial** | One-way classical communication simulates any one-way-no-signaling box; standard since the PR-box simulation literature *(from memory)*. |
| 13 | TONS theorem / interactive completeness (PR #8) | **NOT FOUND; reconstructed target** | Time-ordered no-signaling is from Gallego, Würflinger, Acín & Navascués, PRL 109, 070401 (2012) *(from memory; check that it is cited)*. The repo's own file says the conjecture was reconstructed by an AI because no statement existed. A theorem about a statement we wrote ourselves is new only relative to us. |
| 14 | I47: the "2/3 rate peak" depends on bookkeeping (REPORT.md "SURVIVES #1") | **NOT FOUND; small** | Neighbors: Lloyd 2000; Hsu, arXiv:hep-th/0607082. A remark, not a result. |
| 15 | Spacetime loop J ← k·I(J), and its stability map e26 | **Ours, and closed** | New only because the model is ours; it predicts nothing. Nearest: Hamma–Markopoulou et al. 2009; Cao–Carroll–Michalakis 2017. |
| 16 | Record-completeness vs entanglement tradeoff (`E_partial_record_tradeoff.md`) | **OPEN QUESTION, not a claim** | Noise version published (arXiv:2605.26215, 2611.21546). |
| 17 | Mediator axioms (`mediator-axioms.md`) | **No claim made** | The file says "None of this physics is new." Correct. |
| 18 | The testing discipline (controls, sabotage, retraction log) | **Ours** | A practice, not mathematics. This is the part of the repo that is unambiguously Calvin's. |

## What to change

1. **Cite Ozawa 1984 next to Claim 1**, as the single-time case of the comb dilation the statement already credits.
2. **Map from the three locality cuts to the published classes: first draft written**, `selector-problem/locality-cuts-vs-literature.md` (L ≈ branch-level local operations, H ≈ process-tensor Markov condition of Pollock et al. 2018, C′ ≈ no shared resource). It needs checking against the formal definitions.
3. **Cite Krönke–Strunz (arXiv:1109.1338) in `continuum-markov-bridge.md`.**
4. **Rename README §1.** "Novel work and ideas — Calvin's original contributions" asserts novelty the repo's own rules forbid. Suggested: "Work done here (novelty unverified)". Left for Calvin to decide; not changed in this PR.
5. Cite Benoist et al. (arXiv:1703.10773) in `unraveling_metric.py` (item 10). Not edited in this PR.

## What an email to a physicist can honestly say

Not "we solved". At most: "Here is a framework and three short statements (items 2, 3, 7). We could
not find them stated. Are they known, and is the framework's question a useful one?"
