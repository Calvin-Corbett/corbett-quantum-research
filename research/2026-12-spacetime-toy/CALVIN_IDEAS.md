# Calvin's ideas — 1 December 2026 session

Continues the numbering of [the September catalog](../2026-09-catalog/CALVIN_IDEAS.md). Paraphrased from a mixed voice and text conversation. Kept because they drove the work, **not because they are established or claimed to be original**.

### I29 — "You have to learn to see" undercuts observer-first theories

**Calvin's idea:** Infants calibrate vision against touch by trial and error. If consciousness rendered or constructed reality, there would be nothing to learn or correct against. He applied this to Hoffman's conscious agent theory after the Trace interview.

**Status:** The argument ended his own rendering theory (August 2026). Against Hoffman it is weaker: Hoffman's "headset" is itself something evolution and learning built, so learning to see fits inside his picture. What does undercut Hoffman is the gap Yokoyama concedes in the interview: nothing yet ties the math to experience.

### I30 — The world is there; evolution and then technology build the tools to see it

**Calvin's idea:** Eyes evolved because light is everywhere and carries information. Instruments now extend what eyes started.

**Status:** Close to ordinary scientific realism. Convergent evolution of eyes (many independent origins) supports "the world is primed for eyes" in the limited sense that physics makes some solutions keep winning.

### I31 — Skepticism of many worlds and of taking "infinite" at face value

**Calvin's idea:** When a calculation gives infinity, science usually questions it instead of accepting it. "Every possibility exists" sounds more like sci-fi than anything the world has shown.

**Status:** The point about infinities is sound: they usually mark where a theory breaks. Corrections given: many-worlds branches split from a shared history and only cover outcomes quantum mechanics allows. They also cannot interact, because of decoherence, which has been measured. Many-worlds remains untested either way.

### I32 — Everything runs on rules; quantum odds are a harder math problem, not the end

**Calvin's idea:** Quantum mechanics predicts odds, but there should be rules underneath that decide each outcome.

**Status:** This is the hidden-variable position. Bell tests (2022 Nobel) rule out *local* hidden rules. Three versions survive: pilot-wave theory (instant connection), superdeterminism (settings correlated with the particles from the start), and retrocausal models, in which later settings influence earlier hidden variables (Price & Wharton, *Entropy* 17, 7752 (2015)). Calvin found superdeterminism natural ("isn't everything already set by rules?"). The objection discussed is that it needs a correlation tuned to fool every test, and no widely accepted working theory of it exists yet. Prior art for the superdeterministic branch: Palmer's invariant set theory proposes that physical states lie on a fractal invariant set, so measurement settings and hidden variables are correlated from the start — T. N. Palmer, "The Invariant Set Postulate: A New Geometric Framework for the Foundations of Quantum Theory and the Role Played by Gravity", *Proc. R. Soc. A* 465, 3165–3185 (2009), DOI 10.1098/rspa.2009.0080, arXiv:0812.1148 (developed further in arXiv:1507.02117). It is a concrete version of the "everything already set by rules" position; no widely accepted working theory exists yet.

### I33 — Neutrinos as non-disturbing probes

**Calvin's idea:** Since neutrinos barely interact, maybe one could read a quantum state without causing decoherence.

**Status:** Fails in principle. Decoherence *is* information leaving the system: a probe that learns nothing causes none, and a probe that learns something causes some. The real version of the idea is weak measurement, which trades information for disturbance gradually. He also expects neutrinos to matter a lot; neutrino mass is a known crack in the Standard Model, and leptogenesis / DUNE was discussed.

### I34 — Space as a fabric with one hidden piece holding everything (antimatter guess)

**Calvin's idea:** Fields need a fabric to ride in; maybe antimatter is that fabric.

**Status:** The antimatter part is wrong: antimatter is ordinary matter's mirror image, made routinely, for example in PET scans. The question underneath, what spacetime is made of, is real and open (quantum gravity). It led to the entanglement-builds-space piece of the toy.

### I35 — Light speed is a key piece: things at light speed don't experience time

**Calvin's idea:** Travelling at light speed changes how something moves through spacetime. Maybe "at that speed everything is everything", and that should be built into the theory.

**Status:** The most productive idea of the session. Along a light ray the spacetime interval is exactly zero, so the two photons of a Bell pair are each zero interval from their common source (Calvin's zero-interval idea; the Price–Wharton direction is different — a retrocausal zigzag via the intersecting past light cones, not a zero-interval path). Penrose's conformal cyclic cosmology uses the related fact that massless things carry no clock. Page–Wootters gives time from entanglement with a clock. In the numerical toy, a finite propagation time was the one ingredient that kept space local (see [README](README.md), Idea H). That is a toy-model result, not physics evidence.

### I36 — Outsiders working with AI might crack it by asking naive questions

**Calvin's idea:** Someone without training who keeps asking "stupid" questions and pushing an AI past its usual paths could stumble onto something.

**Status:** A working method, not a claim. A caveat recorded during the session: the AI is not obliged to follow the user where the math doesn't go. Saying so is part of the method.

### I37 — "Don't talk English, just run math over and over"

**Calvin's instruction:** Iterate numerically until the ideas run out or the thread fails.

**Status:** Followed. Twenty-five runs are listed in the README table (see README). Where it stopped: in these dynamics, pairwise entanglement per link drops sharply as particles gain neighbors, so only 1D survived; region-level glue needs simulations larger than exact methods allow. (An earlier draft credited this to the monogamy theorem; that theorem is about a different measure and doesn't establish it.)

### I38 — Combine the toys: the September ideas inside the spacetime loop

**Calvin's instruction:** Bring the earlier catalog ideas (I10 noise isn't random; I21/I22 the past as an index / the whole history underlies the present) into today's loop and see what happens.

**Status:** Tested (`e16.py`, `e17.py`). Memory changed nothing; keeping the whole history turned 7 of 9 runs into a blob; white noise made it worse; patterned noise was no better than none across 8 seeds. None built a 2D space or a single connected space from scratch. One finding worth keeping: in this toy, local space required each round to forget the last.

### I39 — Does the selector's "restriction is the identity" need the full "completely" reading?

**Calvin's thread:** The selector problem's Lemma D says a channel whose restriction to a tensor factor is completely the identity factorizes as Λ ⊗ id. The question is how much "completely" is doing — and whether checking the restriction on product inputs would already be enough.

**Status:** Answered in the proof file ([lemma-D-proof.md](../../selector-problem/lemma-D-proof.md)). By linearity, product-input preservation and all-input preservation are the *same* hypothesis (product states span the operator space), so the "completely" reading costs nothing extra over product inputs. What it does rule out is the weaker check: basis states or classical distributions only. CNOT preserves the B-marginal on every computational-basis product state and still fails the hypothesis — on |+⟩_A ⊗ |0⟩_B it makes a Bell state. The proof is written out in the same file (Choi-state proof plus a dimension-free Heisenberg version). Citation still open: no published source found.

### I40 — The dilution has a formula: test it at h = 0

**Calvin's thread:** From the toy's e15 result (neighbor entanglement drops 3–10× when a particle gains neighbors). If the drop has a mechanism, the mechanism should give a number.

**Status:** Derived in the h = 0 limit ([DILUTION_DERIVATION.md](DILUTION_DERIVATION.md)). For H = Σ J Z_i Z_j, initial |+⟩^⊗n, the pair coherences carry cos(2τJ)^(d−1) — one factor per extra neighbor — and at τJ = 1.16 the closed form gives MI 0.285 (degree 2), 0.055 (degree 4), 0.012 (degree 6), against e15's measured 0.220 vs 0.055 at h = 0.5. Testable prediction: run e15 with h = 0 and compare against those numbers exactly. If the h = 0 run disagrees, the derivation is wrong; if it agrees, the next question is how the transverse field deforms the scaling.

**Tested (2 December 2026, `code/check_dilution_h0.py` → `results/check_dilution_h0.txt`):** the closed form matches full state-vector simulation exactly (0.2851 ring, 0.0549 4×4 torus) on graphs without triangles, and misses by about 6% on the 3×4 torus used in e12/e15, whose short direction wraps into triangles that the formula assumes away.

### I41 — How much can a neutrino (or any weak probe) learn before it disturbs?

**Calvin's thread:** From I33 (neutrinos as non-disturbing probes). The qualitative answer was given — a probe that learns nothing causes no decoherence, and one that learns something causes some — but never as a number.

**Status:** Answered quantitatively — see [I41_TRADEOFF.md](I41_TRADEOFF.md). The tradeoff is real and now has numbers: Fuchs & Peres (Phys. Rev. A 53, 2038, 1996) and Banaszek (Phys. Rev. Lett. 86, 1366, 2001), both citations verified. For a qubit probe, Banaszek's bound gives F ≤ 1 − 6ε² where ε is the estimation-fidelity gain over random guessing — the forced disturbance is *second order* in the information gained, so a weak probe like a neutrino is nowhere near the bound. I33 stands: a neutrino probe is limited by its own interaction strength, not by the tradeoff. Closed 2 December 2026 (reality-check pass): the concrete model is in [I41_NEUTRINO_EPSILON.md](I41_NEUTRINO_EPSILON.md) — for a 1 MeV neutrino on one electron, ε ≲ 4×10⁻²⁴ at the absolute de Broglie limit (realistically ≲ 10⁻²⁹), forced infidelity ≲ 10⁻⁴⁶. A qubit next to a reactor is hit once per ~10²² years; in the relic background, once per ~10³³ years.

### I42 — Scale it up to find out, not to confirm

**Calvin's instruction (2 December 2026):** Rerun the key experiments on a local GPU (RTX 3080, 64 GB) at larger sizes and see whether the conclusions hold or change. Every claim needs a control or a seed count; if a result kills an idea, say so at the top.

**Status:** Done (`e23.py`, `e24.py`, `e25.py`; README rows gate, S1–S5, Q2, Q3, M5, M5b). Nothing changed with size: 2D still dies at 16–24 particles, and random starts never connect. Two apparent effects died under controls Calvin asked for: the ring's "size fragility" (a kick artifact; per-link fractions and a size-fair kick removed it) and the two-particle "attraction" on quantum links (an artifact of shared points). A "matter" defect leaves only a local dent, and two defects do not attract.

### I43 — Don't redo math someone already did; work at the frontier

**Calvin's instruction (2 December 2026):** "We want to be at the front of where math is, not redoing work unless you think it could be wrong."

**Status:** Adopted as a standing rule ([CLAUDE.md](../../CLAUDE.md); the same rule appears in [AI_README.md](../../AI_README.md)). Applied here: e24 turned out to overlap Hamma, Markopoulou et al. (2009), so it was not extended; a literature search ([LITERATURE_OPEN.md](LITERATURE_OPEN.md)) chose the next question, Q5, which was run as e25. A worked example of checking instead of re-deriving: PR #5's h = 0 dilution formula (I40) was tested against full simulation (`code/check_dilution_h0.py`). It matches exactly (0.2851 ring, 0.0549 degree-4) on graphs without triangles, and misses by about 6% on the 3×4 torus, whose short direction wraps into triangles that the formula assumes away.

*(I44–I71, the gravity ideas of the evening of 2 December 2026, are in [research/2026-12-gravity-ideas/CALVIN_IDEAS.md](../2026-12-gravity-ideas/CALVIN_IDEAS.md).)*

## Attribution boundary

Calvin supplied the questions, the push toward determinism, the light-speed idea and the instruction to iterate. The assistant supplied the pilot-wave and network equations, the specific feedback rules, the code and the readings of the results. Every physics ingredient is published work (see README).
