# Brute-force search for an outcome selector — 16 December 2026

**Result: no new selector. Every rule the search could build falls into one of three known families: instant influence (Bohm), hidden values correlated with the settings (superdeterminism), or irreducible chance. All three reproduce the same lab statistics. The search rediscovered known results. It found nothing new.** Session run by Claude (Opus 5.5) at Calvin's direction. Simulations only. No lab data. Nothing here is peer reviewed and no novelty is claimed.

## What came before (ChatGPT's work, same day)

- [Receiver and timing derivation](../2026-12-discovery-tools/notes/Outcome_Selection.md): eliminates alternatives after a click. It is unambiguous state discrimination (van Enk, Eldar, Nair–Guha–Tan), not a mechanism for the click.
- [First-click correction](../2026-12-discovery-tools/notes/First_Click.md): ChatGPT's own retraction of that reading, plus the failure criterion used below. A proposed selector must name an observable on which it disagrees with a rival.
- [Frontier review](../2026-12-discovery-tools/notes/Frontier.md) and [first-port calibration audit](../2026-12-discovery-tools/port-audit/README.md): an ordinary rival matches the full first-click record. Do not keep fitting that observable.
- [Which current decides the click](../2026-12-outcome-selection/what-fixes-the-first-outcome.md): the Bell jump law leaves the winner underdetermined (50:50 vs ~65:35) with identical one-time occupations.

This session takes that conclusion as its starting point. It asks which *kinds* of rule could decide outcomes at all, using the frozen [discovery tool](../2026-12-discovery-tools/README.md) and new brute-force searches.

## 1. The frozen fit tool cannot see a selector in outcome data

`fit.py`, unchanged and with no training, was given the same 22 rational settings three ways ([make_fit_data.py](code/make_fit_data.py)).

| Data | Target | Tool output |
|---|---|---|
| A | Born probability of outcome 1 | `x/(x+y+z)`, exact on 22/22 ([fit_A](results/fit_A.txt)) |
| B | which outcome actually occurred in each run | no fit in all four modes ([fit_B](results/fit_B.txt)) |
| C | flip point of a hidden value in a deterministic world we built | `(x+y)/(x+y+z)`, exact on 22/22 ([fit_C](results/fit_C.txt)) |

A tool recovers a deciding rule only when the deciding variable is in its input. C is a constructed control: it shows the pipeline works and nothing about nature. Its rule is the Born-quantile map used by Bell's and Bohm's hidden-variable models.

**Checker fix.** `first_click/verify/proof.py` failed because `libz3.so.4` was missing. Installing `z3-solver` and symlinking its `libz3.so` to `libz3.so.4` makes both stored checks return `unsat`. This is an environment fix only. No code changed.

## 2. Ramp of what an outcome rule may see (singlet, CHSH)

Goal: quantum correlations −cos(a−b) at the 0/90/45/−45 settings, 50/50 marginals, no signalling, with settings chosen at random each run. Search: simulated annealing over rule tables, 64 hidden cells, 16,384 runs, 6 restarts. Scores are measured on **fresh runs** the search never saw ([ramp.c](code/ramp.c), [ramp.txt](results/ramp.txt)).

| Level | Rule sees | CHSH on fresh runs |
|---|---|---|
| 1 | own setting + hidden value | 2.031 |
| 2 | + its own previous setting | 2.033 |
| 3 | + the other side's previous setting (delayed signal) | 2.028 |
| 4 | + the other side's current setting (instant) | 2.801 |

Values near 2.03 are Bell's bound plus sampling noise. **Overfitting caught.** A first version scored only on its training runs reported 2.43–2.51 for levels 1–3 ([ramp_first_version_overfit.txt](results/ramp_first_version_overfit.txt)). Those numbers are memorized sample quirks. Future searches must report held-out scores.

A blind search did not find an exact level-4 rule ([local_vs_nonlocal_search.txt](results/local_vs_nonlocal_search.txt)). That reflects the search's weakness. A hand-built one-way rule ([nonlocal_rule.py](code/nonlocal_rule.py)) reproduces the singlet: CHSH 2.830 vs 2.828, 2×10⁶ runs, marginals 50/50. This is known prior art: B. F. Toner and D. Bacon, PRL 91, 187904 (2003), and Bohmian mechanics.

## 3. Superdeterminism ramp

Fully local deterministic plans (16 per pair). The cap on mutual information between plan and settings rises. SLSQP maximizes CHSH with exact zero marginals, 12 restarts per cap ([sd.py](code/sd.py), [results](results/superdeterminism_ramp.txt)).

0 bits → 2.001. 0.04 bits → 2.774. 0.06 bits → 2.934. The quantum value 2.828 is reached at roughly 0.05 bits. **Known.** M. J. W. Hall, PRL 105, 250404 (2010) ([arXiv:1007.5518](https://arxiv.org/abs/1007.5518)), models all singlet correlations locally by relaxing measurement independence. Hall's follow-up, "Relaxed Bell inequalities and Kochen-Specker theorems", puts the cost at 1/15 bit (≈0.067) of setting–variable correlation for the full singlet. Our ≈0.05 bits reproduces the CHSH value alone, and only the four CHSH settings need matching, so the lower figure is consistent. Barrett & Gisin (PRL 106, 100406, 2011) is still cited from memory. Empirical pressure: the cosmic Bell tests (Handsteiner et al. 2017, Rauch et al. 2018) and the BIG Bell Test (2018) push any such correlation back by billions of years or into human choices.

## 4. Palmer's Rational Quantum Mechanics (the testable branch of superdeterminism)

RaQM allows a measurement only if cos²(θ/2) and φ/2π are rational ([arXiv:2602.16382](https://arxiv.org/abs/2602.16382), eq. 1). Brute check on a ¼° grid, 2.99×10⁹ setting combos ([raqm.py](code/raqm.py), [results](results/raqm_niven.txt)):

- The 45° CHSH setting is forbidden (cos²22.5° is irrational). This matches Palmer's account of how the Bell argument fails.
- 272 combos have all four settings and all pairwise relative angles at Niven angles (0, 60, 90, 120, 180…). Quantum CHSH there is 2.5 > 2.
- **Closed (follow-up, same day).** A second pass on §4.5 of the paper, again through a fetched summary, confirms the mechanism. Experimenters set orientations only to nominal accuracy, so the exact angles differ from run to run, and Palmer places the measurement-independence violation on the exact settings, not the nominal ones (his eq. 42). §2 says Niven's exceptions are "very sparse" at L≈10^100. The 272 exact-Niven combos are therefore never realized by an apparatus. **This is not a test, and there is nothing to send Palmer.** The paper's §4.5 does not mention the exact-Niven case, which is a presentation gap at most.

RaQM's actual falsifiable claim is that quantum-algorithm advantage saturates near 1,000 perfect qubits ([arXiv:2510.02877](https://arxiv.org/abs/2510.02877)). Hardware will decide it.

## Verdict and next decision

- Retire brute-force rule search on Bell-type statistics. Every family it can reach is mapped and empirically equivalent to quantum mechanics.
- What survives: a selector proposal has to land in the "predicts a difference" bin (Leggett 2003, tested by Gröblacher 2007; Palmer's qubit ceiling) and name the apparatus first. This matches the [15 December priority](../../CLAUDE.md).
- Reproduce with [run_all.sh](run_all.sh). It needs the discovery tool's `first_click/pair/eval` built per [its README](../2026-12-discovery-tools/README.md). The sd.py run takes about 9 minutes and ramp about 4 minutes on 2 cores.

## 5. Next direction: experiments first, then the math (added same day)

Calvin's instruction: start from experiments that could prove something, then work back to the math. Only one family of outcome selectors predicts a lab difference from standard quantum mechanics: **objective collapse** (GRW/CSL, Diósi–Penrose). The selector there is a physical random noise field that localizes mass. The same noise must also shake everything slightly. That shaking is the observable.

**Claude's view, stated as a view:** if anything physical picks outcomes, it is a mass-dependent collapse process, possibly gravitational. The bet worth testing is CSL at its original GRW strength. Bohm and superdeterminism offer no comparable lab handle, apart from Palmer's qubit ceiling, which hardware will settle anyway.

**Working backwards ([csl_targets.py](code/csl_targets.py), [output](results/csl_targets.txt)).** CSL force noise on a silica sphere is S_F ≈ ħ²λ(m/m₀)²α(R/r_C)/r_C², with r_C = 100 nm. This is order of magnitude only, and conventions differ by about 2×.

| Sphere radius | GRW λ=1e-16/s | Adler λ=1e-8/s |
|---|---|---|
| 100 nm | 2e-51 N²/Hz | 2e-43 |
| 1 µm | 2e-48 | 2e-40 |
| 10 µm | 2e-46 | 2e-38 |

Measured floors cited in the literature are ~5e-44 N²/Hz (levitated nanoparticle) and ~1e-42 (cantilever). Adler's values at 100 nm lie above the measured floor, consistent with published exclusions of most of Adler's range. GRW lies 10⁷× below at 100 nm and only ~250× below at 10 µm, because the signal grows as mass squared. **Decisive target:** a ~10 µm levitated sphere at ~1e-46 N²/Hz with excess-heating controls. This matches the field's own roadmap (cryogenic Paul/magnetic traps, Vinante et al. arXiv:1903.08492). We claim no novelty. The parameter-free Diósi–Penrose model was reported excluded by the Gran Sasso X-ray experiment (Donadi et al., 2021, cited from memory).

**Next decision.** Next run: pull the current published CSL exclusion plot and check whether the 10 µm, 1e-46 target is already claimed or planned (LISA Pathfinder, MAQRO, levitated-magnet groups). If it is, the repo's contribution is to track it, not to redo it.

## 6. Published status check (added same day)

**Correction to §5.** The "~250× at 10 µm" figure compares a 10 µm sphere's signal with a nanoparticle's noise floor, and those come from different apparatus. The meaningful gap is in λ itself.

- Best bounds near r_C = 10⁻⁷ m are cold-atom heating, λ < 3.3×10⁻¹¹ s⁻¹, and Neptune's heat, λ < 6.6×10⁻¹¹ s⁻¹ (Carlesso & Donadi review, [arXiv:2508.18822](https://arxiv.org/abs/2508.18822)). LISA Pathfinder gives λ < 3.8×10⁻⁹ s⁻¹ there, per the QUB *Nature Physics* status review.
- GRW's λ = 10⁻¹⁶ s⁻¹ is therefore still open by about **5 orders of magnitude**. Adler's enhanced values are excluded, consistent with §5.
- The parameter-free Diósi–Penrose model was ruled out by Gran Sasso X-ray data (Donadi et al., *Nat. Phys.* 17, 74 (2021), now verified). A 2026 paper revisits whether that exclusion holds ([arXiv:2610.35608](https://arxiv.org/abs/2610.35608)). Not read yet.
- Levitated-sphere programs dedicated to closing the gap already exist (TEQ, the Vinante/Ulbricht cryogenic traps). The repo's job is to track their results, not to redo them.

**Next decision.** Read arXiv:2610.35608. If it shows parameter-free DP survives in some form, that is the sharpest live target, because it has no free knob to tune away a null result. Otherwise the remaining question is GRW-strength CSL, which is in experimentalists' hands.

**DP follow-up (read via fetched summary).** Curceanu, Bortolotti, Diósi, Manti & Piscicchia (arXiv:2610.35608, Oct 2026) concede that the parameter-free DP model is excluded. They argue the broader gravity-collapse idea survives: one-parameter DP with R₀ > 4.5×10⁻¹⁰ m (the XENONnT 95% bound), colored-noise versions that suppress MeV radiation, and Penrose's lifetime criterion without Diósi's dynamics, which predicts no radiation at all. They propose no new experiment and point to the Marshall–Simon–Penrose–Bouwmeester (2003) mirror-superposition test. **Verdict.** Gravity collapse lives on only through added knobs or unspecified dynamics. The cleanest decisive test remains a direct macroscopic superposition (MSPB-type or levitated cat state). That work is in experimentalists' hands; the repo's job is tracking.
