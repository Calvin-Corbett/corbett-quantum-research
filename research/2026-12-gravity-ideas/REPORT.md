# Calvin's gravity ideas, 2 December 2026 (I44–I71): every one run

**Nothing here is peer reviewed.** Literature checks were done by AI with Semantic Scholar, arXiv, Crossref and publisher pages. How each source was checked is recorded in the section that uses it ("abstract" = abstract or record only; "full text" = the cited passage was read). Every number below comes from a script in `code/` whose printout is in `results/` (`code/run_all.sh` regenerates them all on a CPU in under a minute). Strongest novelty wording allowed: "no published version found in this search."

Verdicts: **KILLED** (contradicted by experiment or math), **KNOWN** (in the literature), **RESTATEMENT** (true, but standard physics in other words), **OPEN** (not settled), **SURVIVES (so far)** (passed every check run, no published version found), **NOT PHYSICS**.

## Summary

| # | Idea, in one line | Verdict | Why, in one line |
|---|---|---|---|
| I62 | Quantum waviness is matter fighting gravity | **KILLED** | Gravity between electrons is 4.2×10⁴² times weaker than their electric force, and atoms in orbit (free fall) interfere just as on the ground |
| I50 | A photon lives "in just space", with no time | **KILLED** (as stated) | A light path is a spacetime object with zero interval; it is not a path in space. The closest real framework (Penrose's conformal cycles) concludes scale is lost, not time |
| I64 | The early universe was tidy because it had only two ingredients | **KILLED** | Mixing two species adds 0.28 k per particle; the photons carry ~10⁹ k per baryon. Tidiness was gravitational smoothness (ΔT/T ≈ 10⁻⁵) |
| I45 (literal) | Processes slow where local energy is dense | **KILLED** | Clocks 1 mm apart in the same atom cloud see the gravitational shift although the local energy density is the same; the shift follows the potential, not local density |
| I59 (Calvin's rule) | Vacuum energy doesn't gravitate because nothing "happens" in it | **KILLED** in its direct form | The same rule says ground-state atoms don't gravitate; they do (MICROSCOPE, 10⁻¹⁵). The repaired form is unimodular gravity's known move |
| I67 | Point the selector work at the two-mass gravity test | **OPEN**, with results | Selector definitions match the field's on the core (LOCC), are weaker on "mediation", and are sharper on one point: they separate shared noise, records and feedback, which locates where Diósi–Penrose entanglement comes from. (The BMV/DP rate comparison inside this idea is KNOWN — Aspelmeyer 2026; the selector-translation work is what stays OPEN.) |
| I52 | No gravitons; gravity is spacetime, not a particle | **OPEN** | Live research programme (Oppenheim 2023). Untested: no two-mass entanglement experiment has been done |
| I68 | Make the spacetime toy's links fully quantum | **OPEN**, don't build | A mutual-information feedback rule cannot act linearly on quantum links; a fully quantum version is either the published Hamma model or must pick a known-risky route |
| I47 | Energy is both gas pedal and brake | **KNOWN** (Lloyd 2000) + one result below | Numbers confirmed; the "about 10" is exactly π²; the "peak at 2/3" depends on how energy is counted |
| I44 | Time doesn't exist, only processes | **RESTATEMENT** | Relational time (Barbour, Rovelli, Page–Wootters). One observable exists: different clocks would drift if gravity slowed different processes differently. They don't, to ~10⁻⁸ in the coupling (Lange 2021) |
| I45 | Things fall toward where processes run slower | **RESTATEMENT** | The weak-field limit of general relativity; GPS +45.7 / −7.2 µs/day recomputed |
| I46 | Arrow of time | **KNOWN** | "Processes only" still needs the low-entropy start (past hypothesis) |
| I48 | Energy from nothing (zero-energy universe) | **KNOWN** (contested) | Tryon 1973; whether "total energy" means anything in GR depends on definitions |
| I49 | Anything with energy makes gravity, light included | **RESTATEMENT**; kugelblitz **OPEN** | Stress-energy tensor. Whether light alone can form a black hole is disputed (PRL 2024 vs PRL 2025) |
| I51 | Nothing grabs light; the road is curved | **RESTATEMENT** | Geodesics |
| I53 | Calvin's six facts about gravity | **RESTATEMENT** (all six verified, one with a caveat) | One rule (equivalence principle + geometry) gives all six; no simpler working rule found |
| I54 | Two people drift together in 2–3 hours | **KNOWN**, number corrected | 3.0 h to meet as points; real bodies touch at 2.4–2.8 h |
| I55 | A person slows processes by 6 parts in 10²⁶ | **KNOWN**, numbers confirmed | Clocks are now ~10⁻¹⁹, still ~2 million times short; averaging would take 10⁹–10¹² years |
| I56 | Gravity's new physics sits at 10¹⁹ GeV | **KNOWN** | Standard power counting; Planck/W = 1.5×10¹⁷ |
| I57 | The Planck mass is a dust speck; the two sides are closing in | **KNOWN** + chart | Gap now 16.4 orders of magnitude; straight lines meet around 2160–2175 **(a guess)** |
| I58 | Penrose collapse time | **KNOWN**; simplest version **KILLED** by experiment, others **OPEN** | Underground detectors exclude the parameter-free white-noise version; colored-noise and Penrose's criterion survive |
| I60 | Gravity is bookkeeping for information | **KNOWN** | Jacobson 1995 and successors; Verlinde's 2017 formula is excluded by planetary orbits (off by 10⁷) |
| I61 | Gravity appears twice: player and stage | **RESTATEMENT** | Background independence; the source of the "problem of time" |
| I63 | Fusion reveals what gravity "is" | **RESTATEMENT** | The only place G enters is the virial relation for a star; reactors add nothing about G |
| I65 | Everything reacts to the next thing | **KNOWN** | True as local causation and no-signalling; Bell tests show correlations that no local chain explains |
| I66 | The selector work merges with the spacetime work | **KNOWN**, no merge | The one link is the textbook LOCC theorem, run one way: selector → gravity test |
| I69 | Tonight's magic numbers | **NOT PHYSICS** | No relation found; random numbers give a "hit" 31% of the time; the small ones are each derived |
| I70 | 3 October 1999 | **NOT PHYSICS** | No physics event found that day |
| I71 | Outsider plus AI | not tested (not a claim) | Pattern noted at the end |

### SURVIVES (so far)

One calculation passed every check run here and no published version was found in this search. It is small. It is not a claim about nature. (A second calculation, I67, used to sit here; it moved to KNOWN on 3 December 2026 — the conclusion is published, Aspelmeyer, *C. R. Physique* 27, 1–6 (2026).)

1. **I47: the "rate peak at r_s/R = 2/3" depends on bookkeeping.** Checked in `i47_rate.py`:
   - With the conversation's counting (all energy slowed by the surface clock rate), the peak is exactly 2/3 (analytic, plus a numeric control).
   - Counting each piece of a uniform-density star at its own clock rate (interior Schwarzschild solution), the peak moves to 0.671.
   - Counting energy as seen from outside (the mass M itself, which already includes the redshift), there is no peak.
   - Controls: no-gravity limit → 1; conversation's rule reproduced on the same grid.
   - Nearest prior art: Hsu (2006), which combines the same speed limit with gravity but not with the redshift.
~~2. **I67: in a BMV-type experiment, the simplest Penrose collapse beats the entangling phase.**~~ **MOVED TO KNOWN, 3 December 2026 — see the note at the end of this item.** Checked in `i67_bmv_dp.py`, setup 10⁻¹⁴ kg, 250 µm split, 200 µm closest approach:
   - The gravitational entangling phase takes 8.0 s to reach 1 radian.
   - Diósi–Penrose self-collapse takes 0.012 s.
   - Collapse loses unless its smoothing length exceeds about 0.2 mm. Experiments already require it to exceed 5×10⁻¹⁰ m (XENONnT 2026: R₀ > 4.9×10⁻¹⁰ m at 90% CL; Donadi et al. 2021: R₀ > 0.54×10⁻¹⁰ m), and the threshold is far larger still, so a positive BMV result at these parameters would rule the simple model out.
   - Controls: the collapse-energy formula matches a Monte Carlo integral to 1.5%; the threshold search reproduces the direct table. Independently verified 3 December 2026 (`i67_bmv_verification.md`): every number reproduces from scratch, the E_G formula is exact by quadrature, and the Trillo–Navascués caveat does not apply at this geometry.
   - Search: one targeted search; close relatives exist (Trillo & Navascués 2025 show Diósi–Penrose itself makes some entanglement at short range). Weakest possible "survives".
   - **Prior art found (novelty audit, 3 December 2026; verified by reading the paper in full, pass 13):** M. Aspelmeyer, "Quantum entanglement by gravity as tests of gravitational collapse models à la Diósi and Penrose", *Comptes Rendus. Physique* 27, 1–6 (online 13 January 2026), DOI 10.5802/crphys.270, compares the same two rates and draws the same conclusion ("Any observation of entanglement will therefore exclude a decoherence model"), with the same handling of Trillo–Navascués. What is left here is a worked numerical example of a published argument, not a result. Do not present it as one.

---

## A. Time and processes

### I44 — "There's no such thing as time. It's just the process." — RESTATEMENT

**Literature.** This is relational time.
- Page & Wootters (PRD 27, 2885 (1983)): time is a correlation with a clock subsystem. Moreva et al. (PRA 89, 052122 (2014), arXiv:1310.4691) illustrated it with photons.
- The Wheeler–DeWitt equation has no time variable (DeWitt, Phys. Rev. 160, 1113 (1967)).
- Barbour defines time from change itself (CQG 11, 2853 and 2875 (1994); *The End of Time*, 1999).
- Connes & Rovelli's thermal time ties the flow to the statistical state (CQG 11, 2899 (1994), arXiv:gr-qc/9406019); see also Rovelli, "Forget time" (Found. Phys. 41, 1475 (2011), arXiv:0903.3832).
- Checked at record/abstract level.

**Where Calvin's version differs.** It is a special case. The published versions accept any monotonic variable as a clock. "Counting repeated processes" needs periodic ones, so it cannot describe radioactive decay or cosmic expansion used as clocks. The brain part ("the flow is added for survival") is philosophy of mind; no physics paper tests it. NOT PHYSICS for that half.

**The hard question.** What does "counting processes" predict that Einstein's time doesn't?
- **If gravity slows every process equally:** nothing. That is GR's local position invariance, and the two are the same theory in different words.
- **If gravity slowed different processes differently** ("energy throttles processes", I45, read process by process): clocks of different kinds would drift against each other as the Sun's potential at Earth changes through the year. Measured: Lange et al. (PRL 126, 011102 (2021), arXiv:2010.06620; abstract and search summary) compare two Yb⁺ transitions and caesium and bound such couplings at (c²/α)dα/dΦ = 14(11)×10⁻⁹. The "different processes, different slowdown" version is excluded to that level.
- **Closest live work** on operational time: Castro-Ruiz, Giacomini & Brukner (PNAS 114, E2303 (2017), arXiv:1507.01955) show clocks become entangled through time dilation; Smith & Ahmadi (Nat. Commun. 11, 5360 (2020)) predict a quantum correction to time dilation. Those test quantum clocks, not "processes vs time".

### I45 — "Things fall toward where processes run slower" — RESTATEMENT (potential reading) / KILLED (local-density reading)

**Literature.** In the weak-field limit, the time-time part of the metric is g₀₀ ≈ −(1 + 2Φ/c²), and the geodesic equation for slow bodies gives a = −∇Φ. So free fall points toward lower Φ, which is where clocks run slow. Textbook: Carroll, arXiv:gr-qc/9712019, Newtonian-limit chapter. Okun, Selivanov & Telegdi (Am. J. Phys. 68, 115 (2000), arXiv:physics/9907017) defend the "clocks run at different rates" reading of the redshift.

**Numbers** (`i45_clocks.py`):

| Quantity | Value |
|---|---|
| GPS, gravity | +45.72 µs/day |
| GPS, speed | −7.21 µs/day |
| GPS, net | +38.51 µs/day (standard quoted ≈ 38.6; Ashby, Living Rev. Relativ. 6, 1 (2003); the decimals were computed here, not read from Ashby) |
| Height sensitivity | 1.09×10⁻¹⁶ per metre, so a 10⁻¹⁹ clock resolves about 1 mm |

**A different rule, tested.** Read literally, "energy nearby slows processes" could mean the energy density *at* the clock rather than the potential. Bothwell et al. (Nature 602, 420 (2022), arXiv:2109.12238) resolved the gravitational shift across one millimetre-scale cloud of atoms, at a fractional uncertainty of 7.6×10⁻²¹. Both ends sit in the same vacuum at the same density. The local-density rule predicts zero shift; GR predicts 1.09×10⁻¹⁹ per mm, which matches the measured gradient. **The local-density rule is dead.** The potential reading is GR.

### I46 — Why processes run one way — KNOWN

"Processes only" does not explain the arrow. Something must still explain why processes run from low to high entropy, which is the past hypothesis (Albert, *Time and Chance*, 2000). Rival accounts:
- Carroll & Chen's baby universes (arXiv:hep-th/0410270).
- Penrose's Weyl curvature hypothesis.
- Connes–Rovelli thermal time, the closest a "processes" view gets.

The processes view adds nothing to these.

## B. Energy as gas pedal and brake

### I47 — Same energy speeds processes up and slows them down — KNOWN, plus one calculation

**Numbers recomputed** (`i47_rate.py`):

| Quantity | Conversation | Recomputed |
|---|---|---|
| Max ops/s per kg, 2E/πħ (Margolus–Levitin) | 5.4×10⁵⁰ | 5.426×10⁵⁰ |
| Peak of M√(1 − r_s/R) at fixed R | r_s/R = 2/3 | 2/3, analytic; numeric control 0.666667 |
| Peak mass for R = 1 m, Rc²/3G | "a bit under Saturn" | 4.49×10²⁶ kg = 0.79 Saturn |
| Ops/s at that peak | ~10⁷⁷ | 1.41×10⁷⁷ |
| Ops in one light-crossing of the black-hole radius | ~1.3 M² (Planck units) | (4/π) M² = 1.2732 M² |
| Bekenstein–Hawking entropy | 4π M² | 4π M² |
| Ratio of the two | "about 10" | **exactly π²** = 9.87: the π from Margolus–Levitin times the 4π from the horizon area. No extra physics |

**Attribution.** Margolus & Levitin (Physica D 120, 188 (1998), arXiv:quant-ph/9710043) give the speed limit. Lloyd ("Ultimate physical limits to computation", Nature 406, 1047 (2000), arXiv:quant-ph/9908043; full text) computes the 5.4258×10⁵⁰ ops/s for 1 kg and the black-hole computer. For a black hole he shows that operations per light-crossing time match the number of bits, which saturates the Bekenstein bound. **All of that is Lloyd's: KNOWN.**

**One rule instead of two?** What exists:
- Lloyd's computational quantum gravity (arXiv:quant-ph/0501135).
- Jacobson's Einstein equations from thermodynamics (PRL 75, 1260 (1995)).
- Verlinde (JHEP 04 (2011) 029; SciPost Phys. 2, 016 (2017)).
- Padmanabhan (Rep. Prog. Phys. 73, 046901 (2010)).
- Ng's clock/computer bounds on spacetime foam (Entropy 10, 441 (2008)).
- Pikovski et al.'s decoherence from time dilation (Nat. Phys. 11, 668 (2015)), the most direct published link between internal process rates and gravity.
- Hsu (Phys. Lett. B 641, 99 (2006)), the nearest prior art to Calvin's combination: Margolus–Levitin plus the hoop conjecture bounds a region's processing rate.

What is missing is a derivation of the slowdown from the speed limit. Here is why that is hard. Apply Margolus–Levitin with the energy measured from far away (the conserved "Killing" energy) and the redshift appears automatically, because Tolman's relation makes far-away energy equal local energy times the clock rate. That is consistency, not derivation: the clock rate comes from the metric, and the speed limit says nothing about how matter sets the metric. No paper found closes that gap. **OPEN.**

**Is the 2/3 peak meaningful?**
- Buchdahl (Phys. Rev. 116, 1027 (1959)) caps static stars at r_s/R ≤ 8/9, so 2/3 is allowed and Buchdahl does not decide it.
- The peak comes from applying the surface clock rate to *all* the energy. Counting each piece at its own clock rate inside a uniform-density star (the exact interior solution), the peak moves to **0.671** (the table in `results/i47_rate.txt` gives the clock rates at centre and surface).
- Counting the mass seen from outside, which already includes the redshift, **there is no peak**: the rate grows to the Buchdahl limit.
- So the 2/3 is a feature of mixing a surface redshift with a speed limit, not a property of stars. See "SURVIVES (so far)" above for what was checked.

### I48 — Energy from nothing (zero-energy universe) — KNOWN, contested

Tryon (Nature 246, 396 (1973)) and Vilenkin (Phys. Lett. B 117, 25 (1982)) proposed it. Faraoni & Cooperstock (ApJ 587, 483 (2003)) find E = 0 for open FRW universes using a Hamiltonian; they support the idea rather than criticize it. The standing objection is that general relativity has no general global energy without special conditions (asymptotic flatness or a time symmetry), so "total energy zero" depends on the definition chosen. No specific peer-reviewed critique was sourced in this pass (could not source).

## C. Gravity and light

### I49 — Anything with energy makes gravity — RESTATEMENT; kugelblitz OPEN

The stress-energy tensor sources curvature; light counts. **A kugelblitz** (`i49_kugelblitz.py`):
- Energy E inside radius R forms a horizon when R = 2GE/c⁴. For R = 1 m that is 6.05×10⁴³ J, equal to 6.7×10²⁶ kg.
- A crude check: the average field needed exceeds the Schwinger pair-production field (1.32×10¹⁸ V/m) for every radius below about 10⁹ m.
- Álvarez-Domínguez, Garay, Martín-Martínez & Polo-Gómez ("No black holes from light", PRL 133, 041401 (2024), arXiv:2405.02389; full text) find that Schwinger pair production alone prevents kugelblitzes with radii from 10⁻²⁹ to 10⁸ m. Their upper end is consistent with the crude estimate here.
- **Not settled.** Loeb commented (arXiv:2408.06714) and the authors replied (arXiv:2408.11097). Page ("Light black holes from light", PRL 135, 261402 (2025), arXiv:2505.16202) agrees formation is unlikely in our universe but argues idealized colliding light pulses could form one. No rebuttal of Page found.

### I50 — A photon lives in "just space", with no time — KILLED as stated

What the math says: a light path has zero interval (ds² = 0), so no proper time, no rest frame, and the Lorentz factor diverges. It is labelled by an "affine parameter", which is not a time. It is not a path in space; it lies on the light cone in spacetime, and its spatial projection depends on who is looking.

The conversation's pushback ("distance also goes to zero, and there is no rest frame") is correct. Its "there's no answer" was not: the answer is the null-geodesic description above. Calvin was right that physics has one.

Frameworks that give light primacy:
- Twistor theory (Penrose, J. Math. Phys. 8, 345 (1967)) takes light rays as basic.
- Causal sets (Bombelli, Lee, Meyer & Sorkin, PRL 59, 521 (1987)) take causal order plus counting as basic.
- Penrose's conformal cyclic cosmology says a massless era has no clock.

All three keep light in *spacetime*. Penrose's conclusion is that scale is lost, not time order. None matches "light lives in space only."

### I51 — Nothing grabs light; the road is curved — RESTATEMENT

Geodesic motion. Logged.

### I52 — No gravitons — OPEN

**Where the position stands.**
- **Classical-gravity theories.** Oppenheim's postquantum classical gravity (PRX 13, 041040 (2023), arXiv:1811.03116) predicts a trade-off: the less matter decoheres, the more spacetime must jitter (Oppenheim, Sparaciari, Šoda & Weller-Davies, Nat. Commun. 14, 7910 (2023), arXiv:2203.01982). Janse et al. (PRR 6, 033076 (2024), arXiv:2403.08912) push the upper bound on that jitter down by at least 15 orders of magnitude, without yet excluding the theory. Grudka et al. (arXiv:2402.17844) argue it is renormalisable.
- **Collapse models.** Penrose (GRG 28, 581 (1996)) and Diósi (PLA 120, 377 (1987)): see I58.
- **The two-mass entanglement (BMV) proposals.** Bose et al. (PRL 119, 240401 (2017)) and Marletto & Vedral (PRL 119, 240402 (2017)) propose entangling two masses through gravity alone. Whether that would prove gravity is quantum is argued in I67. **No BMV experiment has been performed.**

**What would kill Calvin's position.** Gravitational entanglement observed, with mediation established (I67 lists what that requires). Under the theorems, a classical mediator cannot entangle.

**What would support it.**
- Oppenheim's predicted spacetime jitter seen at the predicted level.
- A clean BMV run that shows **no** entanglement where quantum gravity predicts it.

**An interim point** from this job's calculation (I67): the simplest Penrose collapse would itself erase the superpositions before entanglement forms. A null BMV result would therefore not single out "classical spacetime" unless collapse is excluded separately.

## D. Gravity's basic facts

### I53 — Calvin's six facts — RESTATEMENT (all six hold; fact 6 has a caveat)

1. **Weakens with distance.** Inverse square, tested from millimetres to planetary orbits. ✔
2. **Everything makes gravity, no minimum size.** The smallest measured source is now **7.6 mg** silicon wafers (An et al., Nat. Commun. 17, 11425 (2026); journal page), down from 90 mg gold (Westphal et al., Nature 591, 225 (2021)). A preprint uses 87 mg (arXiv:2611.08619). No minimum seen. ✔
3. **Light makes gravity too.** Stress-energy; see I49. ✔
4. **Everything falls the same way.** MICROSCOPE: η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)]×10⁻¹⁵ (Touboul et al., PRL 129, 121102 (2022)). Eöt-Wash torsion balance: (0.3 ± 1.8)×10⁻¹³ (Schlamminger et al., PRL 100, 041101 (2008)). ✔
5. **"Mass counteracts gravity as much as it makes it".** Gravitational mass = inertial mass, the same tests as fact 4. ✔
6. **Only adds up, never cancels.** True for ordinary matter and light. **Caveat:** in GR the source of attraction is energy density plus three times the pressure. Dark energy has a strongly negative pressure, so at cosmic scales gravity *repels*: the expansion is accelerating. It is still not cancellation by an opposite charge, but "only pulls" is false on the largest scales.

**One rule for all six.** Facts 4 and 5 force gravity to be a property of spacetime (the equivalence principle). A spacetime curved by energy gives facts 1, 3 and 6, with fact 6's caveat as a prediction. Fact 2 follows because everything carries energy.

| Candidate rule | Status |
|---|---|
| GR's geometry | Fits all six |
| Thermodynamic gravity (Jacobson) | Derives the same Einstein equations, so it predicts the same things |
| Verlinde's 2017 version | Differs, and is excluded by planetary perihelia, off by seven orders of magnitude (Hees, Famaey & Bertone, PRD 95, 064019 (2017)) |

No candidate is simpler than GR and still alive with different predictions.

### I54 — Two people in a vacuum — KNOWN; number corrected (`i54_drift.py`)

Two 80 kg people, centres 1 m apart, start at rest. The exact two-body fall time is checked against direct numerical integration (they agree to the second).

| Case | Time |
|---|---|
| As points, to zero separation | 2.99 h |
| As water-density spheres, touching | 2.38 h |
| Facing each other, centres 0.25–0.35 m apart at contact | 2.69–2.81 h |

They touch at 0.14 mm/s. The conversation's "two to three hours" stands.

### I55 — A person slows nearby processes — KNOWN; numbers confirmed, updated

| Case | Fractional slowdown |
|---|---|
| 80 kg person at 1 m | 5.94×10⁻²⁶ (conversation: 6×10⁻²⁶ ✔) |
| Earth's surface | 6.96×10⁻¹⁰ (conversation: 7×10⁻¹⁰ ✔) |

Clocks have improved: Lu⁺ references are accurate to about 10⁻¹⁹ (Arnold et al., Nature 658, 60 (2026); journal page). That leaves them **1.7 million times short**, not ten million. At that clock's measured instability (4.8×10⁻¹⁶ per √s) the averaging time would be 2×10¹² years. Even the best multiplexed Sr instability (9.7×10⁻¹⁸ per √s; Zheng et al., Nature 602, 425 (2022)) needs 8×10⁸ years.

No proposal to detect a laboratory mass's time dilation with an optical clock was found. The nearest experiments measure a lab mass's *potential* with atom interferometers:
- Overstreet et al.'s gravitational Aharonov–Bohm effect, 1.25 kg tungsten (Science 375, 226 (2022)).
- Hohensee et al.'s proposal (PRL 108, 230404 (2012)), which notes optical clocks would need kilometre-scale source masses.

## E. Where gravity hides

### I56 — Planck scale by power counting — KNOWN (`i56_scales.py`)

- Fermi's constant: 1/√G_F = 292.8 GeV (Higgs vev 246.2 GeV).
- Newton's constant in the same units: 1/√G = 1.22×10¹⁹ GeV.
- Planck / weak scale: 4.2×10¹⁶ (vs 1/√G_F), 5.0×10¹⁶ (vs vev), 1.5×10¹⁷ (vs W mass). The conversation's 10¹⁷ is right for the W mass.

This is the standard argument; a coupling with inverse-mass-squared units signals new physics at the corresponding energy.

### I57 — The Planck mass is a dust speck — KNOWN + chart

**The crossing point.** √(ħc/G) = 21.76 µg. Setting quantum size equal to black-hole size (ħ/mc = 2Gm/c²) gives 15.39 µg.

**Records** (`i57_chart.py`, `results/i57_chart.png`):

| Side | Record | Orders from the Planck mass |
|---|---|---|
| Heaviest spatial interference | >170,000 Da sodium clusters (Pedalino et al., Nature 649, 866 (2026), arXiv:2507.21211) | 13.9 below |
| Lightest gravity source | 7.6 mg (An et al. 2026) | 2.5 above |

The total gap is **16.4 orders of magnitude**; with the conversation's figures (25,000 Da, 90 mg) it was 18.3. The 16 µg mechanical "cat" (Bild et al., Science 2023, arXiv:2211.00449) is a different kind of superposition, a displacement of 2×10⁻¹⁸ m, and is plotted separately.

**Straight lines, a guess only.**
- Interference mass grows tenfold every 11.7 years.
- The lines meet around **2158–2174**, near 10⁻¹¹–10⁻⁹ kg, depending on whether the 1798 Cavendish point is used.
- Interference alone reaches the Planck mass around 2189.
- Four or five points per line and changing technologies make this a picture, not a forecast.

### I58 — Penrose collapse time — KNOWN; simplest version KILLED by experiment; others OPEN (`i58_penrose.py`)

τ = ħ/E_G, with E_G the gravitational self-energy of the difference between the two mass distributions. The uniform-sphere formula is checked against Monte Carlo to 1.5%.

| Case | τ |
|---|---|
| 25 kDa molecule | 5×10⁴ yr |
| 172 kDa cluster | 2×10³ yr |
| 10⁻¹⁷ kg sphere split by its diameter | 39 min |
| 10⁻¹⁵ kg sphere split by its diameter | 1.1 s |
| BMV-type 10⁻¹⁴ kg diamond split 250 µm | 12 ms |
| 16 µg phonon cat | 8×10⁷ yr |

So no superposition done so far tests it. Masses near 10⁻¹⁵–10⁻¹⁴ kg held for about a second would.

**Experimental status.**
- Donadi et al. (Nat. Phys. 17, 74 (2021); full text) put the smoothing length at R₀ > 0.54×10⁻¹⁰ m. That rules out Penrose's own prescription (0.05×10⁻¹⁰ m for germanium) in the white-noise form.
- Majorana Demonstrator (PRL 129, 080401 (2022)) improved this.
- XENONnT (PRL 136, 120201 (2026)) improved it again, to R₀ > ~4.5–4.9×10⁻¹⁰ m as quoted by Curceanu et al. (arXiv:2610.35608).

**Survives:** colored-noise, dissipative and otherwise modified versions, and Penrose's τ ≈ ħ/E_G as a criterion separate from Diósi's dynamics. Curceanu et al. 2026 argue exactly this.

## F. The vacuum energy seam

### I59 — The 10¹²⁰ problem — KNOWN; Calvin's rule tested

**The honest range.** The mismatch between predicted and observed vacuum energy depends on where the calculation is cut off (literature note C):

| Cutoff | Mismatch |
|---|---|
| Planck scale | 10¹²³ (10¹²⁰ with the reduced Planck mass) |
| 1 TeV, the broken-supersymmetry case | 10⁵⁹ |
| Electroweak | 10⁵⁵ (Martin, C. R. Physique 13, 566 (2012), arXiv:1205.3365, full text: "something like 54 orders of magnitude" after proper renormalization) |
| QCD | 10⁴³–10⁴⁵ |

So "10¹²⁰" is the Planck-cutoff figure, not a measured mismatch.

**Fixes, and how they touch I44–I47.**

| Fix | Reference | Connection to Calvin's ideas |
|---|---|---|
| Supersymmetry | Zumino, NPB 89, 535 (1975) | None; broken SUSY leaves 10⁵⁹ |
| Anthropic / landscape | Weinberg, PRL 59, 2607 (1987); Bousso & Polchinski, JHEP 06 (2000) 006 | None |
| Unimodular gravity | Henneaux & Teitelboim, PLB 222, 195 (1989); Ellis et al., CQG 28, 225007 (2011) | Vacuum energy does not gravitate; Λ becomes a free constant. This is where Calvin's rule lands (below) |
| Sequestering | Kaloper & Padilla, PRL 112, 091304 (2014) | None directly |
| Holographic dark energy | Cohen, Kaplan & Nelson, PRL 82, 4971 (1999); Li, PLB 603, 1 (2004) | Information bounds; close to I60 |
| Causal-set "everpresent Λ" | Ahmed, Dodelson, Greene & Sorkin, PRD 69, 103523 (2004) | Λ ~ 1/√(number of spacetime elements) ≈ 10⁻¹²⁰: literally a *counting* argument, the closest match to "processes" |
| Padmanabhan's CosMIn | IJMPD 22, 1342001 (2013) | Information-based |

Status of the last two: everpresent Λ fits some supernova data but still fits the CMB much worse than ΛCDM (Das, Nasiri & Yazdi, arXiv:2307.13743, abstract).

**Calvin's idea as an equation.** Margolus–Levitin counts energy *above the ground state*: the time to reach an orthogonal state is at least πħ/2(⟨E⟩ − E₀). If gravity coupled to "how fast processes run", the vacuum (⟨E⟩ = E₀) would not gravitate. That is the instinct, written down.

The check: an atom or nucleus in its ground state also has ⟨E⟩ − E₀ = 0 by the same formula, yet ordinary ground-state matter gravitates, and its binding energies gravitate equally to 10⁻¹⁵ (MICROSCOPE). **The direct rule is KILLED.** The repaired rule ("subtract only the vacuum of the whole universe") is what unimodular gravity already does. It leaves the observed Λ unexplained. So it is a restatement, not a solution.

## G. Gravity as information

### I60 — Gravity is bookkeeping for information — KNOWN

The programme is established:
- Bekenstein (PRD 7, 2333 (1973)) and Hawking (CMP 43, 199 (1975)).
- Jacobson's Einstein equation from thermodynamics (1995).
- Verlinde (2011, 2017).
- Ryu–Takayanagi (PRL 96, 181602 (2006)), Van Raamsdonk (GRG 42, 2323 (2010)), Maldacena–Susskind (Fortschr. Phys. 61, 781 (2013)).

The Jacobson / entanglement line is mainstream and alive.

**Strongest criticisms of Verlinde.**
- Kobakhidze's neutron argument (PRD 83, 021502 (2011)); reply by Chaichian, Oksanen & Tureanu (PLB 702, 419 (2011)).
- Visser on conservative entropic forces (JHEP 10 (2011) 140).
- Galaxy clusters fit with the wrong shape (Ettori et al., MNRAS 470, L29 (2017)) or worse than GR+dark matter (Tamosiunas et al., JCAP 05 (2019) 053).
- The radial acceleration relation needs odd mass-to-light ratios (Lelli, McGaugh & Schombert, MNRAS 468, L68 (2017)).
- KiDS-1000 lensing shows a ≥6σ early/late-type split that a baryon-only rule cannot produce (Brouwer et al., A&A 650, A113 (2021)).
- **Decisively**, Solar System perihelia are off by seven orders of magnitude (Hees et al. 2017).

As of 2026: the 2017 weak-field formula is excluded; no definitive review found.

**Calvin's route.** Process counting (I44, I47) leads to Lloyd's computation bounds and Hsu's bound, which are the inputs to the holographic / Jacobson line. It does not give a different route; it arrives at the same place by the same road.

### I61 — Gravity appears twice: player and stage — RESTATEMENT

In the action, the metric appears in the Einstein–Hilbert term (√−g R) and in the volume element √−g that multiplies every matter term. Varying the matter part with respect to the metric gives the stress-energy tensor. "Player and stage" is a fair plain reading of background independence (Smolin, arXiv:hep-th/0507235; Rovelli, *Quantum Gravity*, 2004). The same double role causes the problem of time in quantum gravity (Isham, arXiv:gr-qc/9210011; Kuchař, IJMPD 20, 3 (2011 reprint)). The one-line "core theory" name is Wilczek's (Physics Today 69(4), 32 (2016), arXiv:1503.07735).

## H. Ideas already shot down, run anyway

### I62 — Quantum waves are matter resisting gravity — KILLED

**Both kill numbers verified** (`i56_scales.py`):
- Electric/gravitational force between two electrons: 4.166×10⁴² (proton–electron: 2.27×10³⁹).
- Free fall: Bose–Einstein condensates on the ISS expand freely for over a second (Aveline et al., Nature 582, 193 (2020)). Atom interferometry runs in orbit (Williams et al., Nat. Commun. 15, 6414 (2024)) and on a sounding rocket (Becker et al., Nature 562, 391 (2018)). Quantum behaviour is unchanged where gravity's pull is cancelled.

**Nearest living relatives.** Calogero ("Cosmic origin of quantization", PLA 228, 335 (1997)) proposed that ħ comes from each particle's chaotic tug from all other particles' gravity. That is the closest published version of Calvin's idea; follow-ups exist but were not read. Gravitational-decoherence models (Bassi, Großardt & Ulbricht, CQG 34, 193002 (2017)) make gravity *destroy* quantum behaviour, the opposite direction.

**Verdict.** Calvin's "waves from fighting gravity" fails the free-fall test. Calogero's version is not killed by that test (free fall does not remove the tug of distant masses), but it has no accepted derivation and no test; it is untested speculation, not support.

### I63 — Fusion shows what gravity "is" — RESTATEMENT (`i63_fusion.py`)

**Star vs reactors** (representative values; the tokamak record is 7.9×10²⁰ keV s m⁻³, TFTR 1995):

| | Core temperature | Pressure | Confinement time |
|---|---|---|---|
| Sun | 1.35 keV (15.7 MK) | 3.1×10¹⁶ Pa | ~10⁷ yr |
| Tokamak | ~13 keV | 4×10⁵ Pa | seconds |
| Laser fusion (NIF) | 5 keV | 1.7×10¹⁶ Pa | 10⁻¹⁰ s |

- Solar core values: standard solar model, Tc 15.6–15.8 MK and ρc 150–155 g/cm³ (Yang & Tian, ApJ 2024, arXiv:2405.10472).
- NIF reached target gain 1.5 (PRL 132, 065102 (2024)).
- Lawson criterion: Lawson, Proc. Phys. Soc. B 70, 6 (1957).

**The strongest version of Calvin's idea.** A star's core temperature is set by gravity through the virial relation, kT ~ GMμm_p/R = 1.4×10⁷ K for the Sun. So a star's (M, R, T) does encode G. But that is Eddington's stellar-structure physics. A reactor replaces gravity's pressure with fields or inertia and contains no G at all. Comparing them tells you about confinement, not about gravity. The conversation's pushback was right.

### I64 — The early universe was tidy because there were only two things — KILLED (`i64_entropy.py`)

**Penrose's number recomputed.** 10⁸⁰ baryons in one black hole have entropy 7.4×10¹²² k, so the odds are about 1 in 10^(10^122.5). This matches Penrose's 10^(10^123) (*The Emperor's New Mind*, 1989; page not sourced).

**Today's entropy.** CMB photons carry about 5×10⁸⁹ k (computed), about 10³³ below the black-hole maximum.

**CMB smoothness.** COBE: 30 ± 5 µK rms (Smoot et al., ApJ 396, L1 (1992)) on T₀ = 2.72548 K (Fixsen, ApJ 707, 916 (2009)), so ΔT/T ≈ 1.1×10⁻⁵. Verified.

**The two-ingredient version.** Mixing hydrogen and helium adds 0.28 k per particle; the photons carry ~10⁹ k per baryon. Ingredient count is irrelevant. Tidiness is gravitational smoothness, which with gravity is the *low*-entropy state. Nothing of the two-ingredient version survives.

### I65 — Everything is a chain reaction — KNOWN

Local causation is standard physics: fields interact locally, and in quantum field theory operators at spacelike separation commute. No-signalling holds: Ghirardi, Rimini & Weber (Lett. Nuovo Cim. 27, 293 (1980)).

But loophole-free Bell tests (Hensen et al., Nature 526, 682 (2015); Giustina et al. and Shalm et al., PRL 115, 250401/250402 (2015)) show correlations that no chain of local causes with local hidden variables can produce (Bell, *Physics* 1, 195 (1964); Bell, "La nouvelle cuisine", 1990). So "everything reacts to the next thing" is true for *signals and influences you can use*, and false for *correlations*.

### I66 — The selector work merges with the spacetime work — KNOWN; no merge

Checked against `selector-problem/`. The selector's Theorem CM-2 (`cm2_separability_exact.py`) says branch-local selection events, even with shared classical control, keep separable states separable. Applied to any spacetime or gravity model, this means: if gravity's only influence between two regions were such events, gravity could not entangle two masses. That is the LOCC theorem used by Bose et al. 2017, in this framework's language.

So there is one real constraint, it runs one way (selector → gravity test), and it is textbook. The spacetime toy (closed, `research/2026-12-spacetime-toy/`) has no selection events and receives nothing. The conversation's claim stands.

## I. The one Calvin's repo points at next

### I67 — Point the selector work at the gravity test — OPEN, with results

**Status update, 3 December 2026 (novelty audit; verified by reading the paper in full, pass 13):** the BMV/DP rate-comparison calculation inside this idea — the simplest Penrose collapse erasing the superpositions in 0.012 s while the entangling phase needs 8 s — is **KNOWN**: M. Aspelmeyer, "Quantum entanglement by gravity as tests of gravitational collapse models à la Diósi and Penrose", *Comptes Rendus. Physique* 27, 1–6 (online 13 January 2026), DOI 10.5802/crphys.270, makes the same comparison and draws the same conclusion. The numbers in `i67_bmv_verification.md` hold; the conclusion is not ours. What stays OPEN here is the selector-translation work below (the line-by-line definition comparison), not the calculation.

Pass 5 (`TRACKER.md`; `selector-problem/OPEN-ITEMS.md` item 7) already translated BMV and Oppenheim into the selector's terms. This pass compares definitions line by line.

**Sources.** 21 papers read in full text (arXiv PDFs; literature note D), quoted with page numbers in the notes, plus the selector files: `selector-statement-v3.md` §4, `cm2_separability_exact.py`, `ns_box_universality_exact.py`, `correlated_control.py`, `entanglement_genesis.py`, `le_certification_attack.py`, and the September catalog audits (`research/2026-09-catalog/artifacts/literature-audit/selector_literature_audit.md` §3–4, `gravity-feedback-audit/`).

**The selector's versions of a "classical go-between".**
- **C′ violated by classical control.** A shared classical variable λ is drawn once, independent of settings, and the joint channel is a mixture of product channels (`correlated_control.py`). In quantum-information terms this is local operations plus shared randomness.
- **CM-1.** A one-way classical record: B's rule reads A's realized outcome. This is one-way classical communication.
- **CM-2 / Theorem LE.** Branch-local (L) events preserve separability.
- **R1/R2.** The selector's records exist and can be read without disturbing the statistics.
- **A6-L, "event locality".** Each update acts as an operator on one region times identity elsewhere.

**Line-by-line table.**

| Definition | Who uses it | What the two-mass test proves under it | Selector's version: sharper / same / weaker |
|---|---|---|---|
| "Classical" = can only supply local operations and classical communication (LOCC) | Bose et al. 2017 (p. 2); Lami, Pedernales & Plenio, PRX 14, 021022 (2024) (stipulated "a matter of choice"); Döner & Großardt, Found. Phys. 52, 101 (2022) | Entanglement ⇒ the dynamics is not LOCC ⇒ the field is quantum, *given mediation* | **Same.** CM-2 plus classical control is local operations plus shared randomness, and CM-1 is one-way communication. Both are subsets of LOCC, and the conclusion is the textbook LOCC theorem |
| "Classical" = only one observable / one information variable (constructor theory) | Marletto & Vedral 2017 (p. 2), 2020 (PRD 102, 086012, Thm 1) | Mediator must have a second, complementary observable: non-classical, **not necessarily quantum** | **Same idea, different object.** Selector records are "a classical label the selector manufactures, which copies freely" (statement §2, item 8): an information variable in MV's sense. It is applied to the *selection records*, not to a field |
| "Classical" = simplex state space with non-disturbing measurements (generalized probabilistic theories) | Galley, Giacomini & Selby, Quantum 6, 779 (2022) (Def. 1, Thm 1) | Entanglement + mediation + classical G are incompatible; G non-classical, not necessarily quantum | **Same core property, narrower scope.** R2 ("reading the record does not alter the multi-time statistics") is exactly GGS's non-disturbing-measurement property. But the selector assumes quantum theory throughout (A2, the Born interface), so it has none of GGS's beyond-quantum generality: **weaker in scope** |
| The mediation premise: A and B interact only through G | GGS Condition 2; MV "locality"; Bose et al. "not a direct interaction-at-a-distance"; circuit locality (Di Biagio et al., arXiv:2305.05645, accepted in Quantum 2026) | All theorems need it; most critiques attack it | **Weaker.** The selector has no notion of a mediator as a system. Ordinary interactions crossing the cut sit outside its axioms, and its own red-team file shows the entanglement criterion fails as soon as one is present ("in the gravity application the mediator IS that interaction", `le_certification_attack.py`). **Name clash to fix:** the selector's "event locality" (A6-L) is what Martín-Martínez & Perche (PRD 108, L101702 (2023)) call **system** locality. Their "event locality" is relativistic causality, a different thing |
| "Classical" = a local hidden-variable model reproducing the correlations | Kent & Pitalúa-García, PRD 104, 126030 (2021), arXiv:2109.02616 | The BMV witness alone doesn't exclude such models; a Bell test with spacelike-separated settings would | **Same content.** CM-1 shows a one-way classical record reproduces *any* no-signalling box, even the PR box (CHSH = 4), when settings exist before the event. Only the "genesis" protocol (product input, settings chosen after, A5) caps branch-local theories at the separable bound (`entanglement_genesis.py` G2 vs G3). Exact in this repo, but in quantum-information terms it is the known fact that communication can fake any correlation |
| "Classical" = Diósi–Penrose gravity (continuous measurement of mass density sourcing a classical field) | Trillo & Navascués, PRD 111, L121101 (2025): Diósi–Penrose predicts gravitationally induced entanglement, so detecting it "is not enough"; Marletto, Oppenheim, Vedral & Wilson, arXiv:2511.07348: a c-number field that "modulates" an interaction does not "mediate" it; Feng, Vedral & Marletto, PRD 113, 104055 (2026) | Contested: entanglement certifies quantum gravity only if the entangling step is mediation | **Sharper, in bookkeeping.** The repo's own audit (`selector_literature_audit.md` §3) proves monitoring-only Diósi–Penrose dynamics (commuting local-sum mass operators, Gaussian classical noise) is a mixture of product unitaries and cannot entangle, for any noise correlation. In the full Trillo–Navascués model it finds negativity 9.6×10⁻⁵, which drops to zero when the feedback Hamiltonian is removed. Its §4 shows a parity instrument whose *conditional* states are maximally entangled while the *average* is separable. So the selector-style split (shared classical noise / records / feedback) locates Diósi–Penrose's entanglement entirely in the feedback Hamiltonian, the step MOVW call "modulation". Consistent with both sides of the 2025 exchange. **Checked 5 December 2026 (pass 22): the split is published in this form** — Sperzel (working paper, Dec 2026) proves noise alone cannot entangle (his Eq. (3): with the force term removed the threshold is 1, which no canonical correlation exceeds) and that below threshold the full dynamics is exactly one round of LOCC (Thms. 3.2–3.3); Feng–Vedral–Marletto (PRD 113, 104055 (2026), §IV) publish the same attribution in direction (field back-action alone is a local unitary; the entanglement sits on the monitoring side), though their monitoring-only calculation rests on the Eq. 13 reviewed in the audit — version note, 7 December 2026 (pass 24): the audit's §3 analyzes v3's Eq. (13) (closed form, (Gm²Δt/4ħ)[(f̃(0)−f̃(a)) + ½(f̃(d−a)+f̃(d+a)−2f̃(d))]); the Max(0,p)+Max(0,q) definition was v2's and is gone in v3 (revised 16 Apr 2026, the published PRD version), so pass 22's "still uncorrected in current text" is superseded — the live criticism is the audit's identification issue (v3's Eq. (13) equals Δt times a nonnegative projected eigenvalue, not a negativity) plus its d→∞ check, and the audit's §3.1 exact obstruction stands. The repo's exact three-way formulation (shared noise / records / feedback, with the averaged-vs-conditional distinction) remains its own sharpening. |
| "Classical" = a quantum-controlled classical (retarded) field | Martín-Martínez & Perche 2023 | Long-time BMV shows a quantum channel, not local quantum degrees of freedom | **Not covered.** The selector has no field model |
| Classical–quantum consistency costs: irreversibility / decoherence–diffusion | GGS, Quantum 7, 1142 (2023); Oppenheim et al. 2023 | A classical G coupled to quantum matter must be irreversible and noisy | **Same.** The repo's September `gravity_feedback_audit.md` derives a product bound on the two visibilities for a Kafri–Taylor–Milburn-type model and labels it a specialization of the known trade-off |

**Bottom line for I67.**
1. On the core question (does seeing entanglement rule out a classical go-between?), the selector's definitions are the field's definitions in different words.
2. They are **weaker** on mediation, which is exactly where the live dispute is; the selector cannot even state the premise.
3. They are **sharper** in one bookkeeping respect: they separate shared classical noise, readable records and feedback, which pins the Diósi–Penrose loophole on feedback. That is a modest, checkable contribution to an argument others are having; it is not a new theorem.
4. **The most useful next step:** state the mediation premise inside the selector framework (add the mediator as a system with its own events). Then the selector's R2 and GGS's classicality could be compared as theorems, not just as definitions. *Done 3 December 2026 in [selector-problem/mediator-axioms.md](../../selector-problem/mediator-axioms.md): R2 alone is strictly weaker than GGS classicality (coarse readable records still mediate entanglement); R2 plus complete records at every round is GGS's classicality in quantum theory, and the resulting separability theorem is prior art (GGS 2022; Krisnanda et al. 2017).*

**New calculation** (`i67_bmv_dp.py`; see SURVIVES above). With BMV-type parameters, the simplest Diósi–Penrose collapse erases each superposition in 0.012 s, while the entangling phase needs 8 s. Diósi–Penrose with any smoothing length below ~0.2 mm predicts no entanglement in that run. So the two-mass test is also a collapse test, independent of the mediation argument. Independent verification 3 December 2026 (`research/2026-12-gravity-ideas/i67_bmv_verification.md`) reproduces every number from scratch and checks the Trillo–Navascués caveat against the full model: no DP entanglement at this geometry for σ below ~0.52 mm. The threshold is ~0.2 mm in the repo's effective-radius convention, ~0.1 mm in the Gaussian-smearing convention.

**Update, 5 December 2026 (pass 22; Sperzel read in full text).** Sperzel independently confirms the threshold used here: for the Bose et al. design at C = 1 the two-branch state entangles only if σ > 524 µm (§6.1) — the repo's ~0.52 mm from Trillo–Navascués' E₋ criterion. One qualification the verification above does not cover: many-branch states have **no** critical distance (Sperzel §4, Thm. 3.2) — a critical distance is a property of a two-branch geometry, not of the model. What survives for many-branch states is a rate bound: the entangling rate is at most 0.12 σ_eff/d times the single-body dephasing rate (C = 1), so at this geometry the negativity peaks at order 10⁻⁵ half a dephasing time after preparation and then decays; entanglement of the size unitary gravity predicts still excludes the model (§6.2). The 'rules out DP below ~0.2 mm' conclusion therefore stands for the two-branch BMV design as built, and is now stated with its scope: it is a statement about the experiment's states, not about the model at all separations. Scope of Sperzel's results: position-eigenstate branches, no kinetic term; finite-width wavepackets are not covered (the criterion is degenerate there, §7); Proposition 4.2 is computer-assisted without interval arithmetic; the criterion (not the rate bounds or Thm. 3.3) is formalized in Lean 4. The paper is a working paper (Dec 2026, not peer-reviewed); its citation in `i67_bmv_verification.md` is corrected this pass — the arXiv ID previously given there (2611.00327) belongs to an unrelated paper (Arias et al., cosmic-string spacetimes) and is removed.

### I68 — Fully quantum links in the spacetime loop — OPEN; not built

**Literature.**
- Quantum graphity: Konopka, Markopoulou & Severini, PRD 77, 104029 (2008).
- Hamma, Markopoulou, Lloyd, Caravelli, Severini & Markström, PRD 81, 104032 (2010).
- Caravelli, Hamma, Markopoulou & Riera, PRD 85, 044046 (2012). They predict matter trapping and analogue horizons.
- Wilkinson & Greentree (PRD 92, 084007 (2015)) show the original model fragments into small pieces without an extra term.
- Mutual-information-to-geometry readouts: Cao, Carroll & Michalakis (PRD 95, 024031 (2017)); Cao & Carroll (PRD 97, 086003 (2018)). These have no feedback.
- No published model updates couplings from entanglement with fully quantum links.

**Why not build it.** Mutual information is a nonlinear function of the quantum state, not a measurable quantity. A rule "coupling ← f(mutual information)" acting on quantum links must be one of:
- (a) semiclassical (the links respond to averages), the same structure as semiclassical gravity;
- (b) nonlinear quantum mechanics, which allows faster-than-light signalling (Gisin, PLA 143, 1 (1990); Polchinski, PRL 66, 397 (1991));
- (c) measurement plus feedback, which is non-unitary and pays a monitoring cost.

A linear, unitary version must couple links to local matter operators. That is the Hamma model, already published, whose predictions are known. The toy's own e24 already reproduced Hamma's main effect.

So there is nothing to predict that the toy and the published models don't, unless one picks (b) or (c). Route (c) would predict a decoherence or heating rate set by the monitoring, which is testable but is the I52/I58 physics again. **Recorded as the reason not to build.**

## J. Magic numbers and whimsy

### I69 — The numbers from tonight — NOT PHYSICS (`i69_numbers.py`)

**Numbers with units** carry no unit-free law: 22 µg and 9,192,631,770 change when the units change (the cesium number is a definition of the second, fixed in 1967).

**The dimensionless small numbers are each derived:**
- 2/3 (calculus, I47);
- 9/8 (Buchdahl's theorem);
- π² (formula geometry, I47).

Any two small rationals combine into others, so relations among them carry no information. A known, unrelated 2/3 exists: the Koide lepton-mass relation (Koide 1982/1983).

**The large ones.** 4.2×10⁴² is *exactly* α(M_P/m_e)², an identity, not a coincidence. 10¹⁷ and 10¹²⁰ depend on choices of scale (I56, I59).

**Pattern search.** Searching the three large numbers for power relations (a ≈ b^(p/q), p, q ≤ 4, within 2%) found **none**. Random numbers spread over the same range produce at least one such "hit" **31%** of the time, so even a hit would have meant little.

**Known, cited coincidences** use different numbers:
- Dirac's large numbers (Nature 139, 323 (1937)), built on ~10⁴⁰ from the proton–electron force ratio, not tonight's 10⁴².
- Eddington (1931).
- Funkhouser's ~10¹²¹ cluster (Proc. R. Soc. A 464, 1345 (2008)).

### I70 — 3 October 1999 — NOT PHYSICS

One search found no physics paper, discovery or launch dated that day (could not source). The 1999 Nobel Prize in Physics ('t Hooft and Veltman, the quantum structure of electroweak interactions) was announced on 12 October 1999. The Randall–Sundrum extra-dimension paper appeared on arXiv later that month. Neither connects. Whimsy, kindly noted.

### I71 — Outsider plus AI — not tested

Which of tonight's ideas the search showed were already asked and answered, often in nearly Calvin's words:
- **"Gravity is about processes / computation / information":** Lloyd 2000 (I47), Jacobson 1995 and Verlinde 2011 (I60), Barbour and Rovelli (I44).
- **"Quantum waves come from gravity":** Calogero 1997 (I62), nearly verbatim.
- **"Things fall toward slower time":** the textbook weak-field limit (I45).
- **"Vacuum energy doesn't gravitate":** unimodular gravity (I59).
- **"The early universe was special":** Penrose (I64).

The pattern: Calvin's ideas about gravity and time land repeatedly on the *information and processes* reading of gravity, which a large established literature already occupies. The ideas that reached open ground (I67, the I47 bookkeeping point) came from combining two specific published things and computing, not from the big picture.

---

## What Calvin should know

**What died.**
- Quantum waves are not matter fighting gravity: gravity is far too weak, and atoms floating in space still behave as waves.
- Light does not live in "space only": its path is a line in spacetime where clocks don't tick. Physics *does* have an answer for it, and you were right to insist on that.
- The early universe wasn't tidy because it had few ingredients; it was tidy because it was *smooth*, which, with gravity, is the rare, low-entropy state.
- "Energy nearby slows processes" works only if "nearby" means the gravitational pull of the whole mass (the potential), not the energy sitting right at the clock; clocks a millimetre apart prove it.
- "The vacuum doesn't gravitate because nothing happens in it" fails too: an atom sitting still in its lowest state also has nothing happening, and it still gravitates.

**What's known** (someone got there first, cited in each section):
- time as counting processes (Barbour, Rovelli);
- falling toward slower clocks (Einstein's theory in its everyday limit);
- the speed limit on processes and the black-hole match (Seth Lloyd, 2000);
- gravity from information (Jacobson, Verlinde);
- quantum waves from gravity (Calogero, 1997);
- the 10¹²⁰ problem and its main fixes.

Your instincts keep landing where serious researchers already work. That is a sign the instincts are good, not that the ideas are new.

**What's still open.**
- Whether gravity is quantum at all (no experiment yet).
- Whether light alone can make a black hole (two physics papers currently disagree).
- Whether a "processes" rule can *produce* gravity's slowdown instead of just being consistent with it (no one has done it).

**What came out of this job.**
1. The "peak at 2/3" depends on how energy is counted; done properly from outside, there is no peak.
2. In the planned two-mass experiment, the simplest version of Penrose's collapse idea would wipe out the effect long before it appeared, so that experiment would test collapse as well as gravity. (This comparison is published — Aspelmeyer, *C. R. Physique* 27 (2026) — so it is a confirmed check of someone else's argument, not a new finding of ours.)
3. Your selector work uses the same definitions as the gravity papers on the main point. It is *weaker* where the current fight is (what counts as gravity "carrying" the effect), and slightly sharper on one point (it separates shared noise, readable records and feedback).

**Single best next step.** Add the gravitational field to the selector framework *as a system*, with its own events, so the "mediation" assumption that all the gravity papers rely on can be written inside your axioms. Then your readability condition R2 can be compared, as a theorem, with the definition of "classical" used by Galley, Giacomini and Selby. That is pure math, needs no lab, and it is where your project touches a live argument.

Plain-word glossary for this section:
- *Potential*: how deep you are in a mass's gravity well.
- *Entropy*: how many ways a situation can be arranged.
- *Superposition*: an object in two places at once in the quantum sense.
- *Collapse*: a proposed process that ends that.
- *Mediation*: the idea that gravity is carried *by something* travelling between two masses, rather than acting directly.
