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

**Status:** This is the hidden-variable position. Bell tests (2022 Nobel) rule out *local* hidden rules. Two versions survive: pilot-wave theory (instant connection) and superdeterminism (settings correlated with the particles from the start). Calvin found superdeterminism natural ("isn't everything already set by rules?"). The objection discussed is that it needs a correlation tuned to fool every test, and no working theory of it exists yet.

### I33 — Neutrinos as non-disturbing probes

**Calvin's idea:** Since neutrinos barely interact, maybe one could read a quantum state without causing decoherence.

**Status:** Fails in principle. Decoherence *is* information leaving the system: a probe that learns nothing causes none, and a probe that learns something causes some. The real version of the idea is weak measurement, which trades information for disturbance gradually. He also expects neutrinos to matter a lot; neutrino mass is a known crack in the Standard Model, and leptogenesis / DUNE was discussed.

### I34 — Space as a fabric with one hidden piece holding everything (antimatter guess)

**Calvin's idea:** Fields need a fabric to ride in; maybe antimatter is that fabric.

**Status:** The antimatter part is wrong: antimatter is ordinary matter's mirror image, made routinely, for example in PET scans. The question underneath, what spacetime is made of, is real and open (quantum gravity). It led to the entanglement-builds-space piece of the toy.

### I35 — Light speed is a key piece: things at light speed don't experience time

**Calvin's idea:** Travelling at light speed changes how something moves through spacetime. Maybe "at that speed everything is everything", and that should be built into the theory.

**Status:** The most productive idea of the session. Along a light ray the spacetime interval is exactly zero, so the two photons of a Bell pair are each zero interval from their common source (the Price–Wharton direction). Penrose's conformal cyclic cosmology uses the related fact that massless things carry no clock. Page–Wootters gives time from entanglement with a clock. In the numerical toy, a finite propagation time was the one ingredient that kept space local (see [README](README.md), Idea H). That is a toy-model result, not physics evidence.

### I36 — Outsiders working with AI might crack it by asking naive questions

**Calvin's idea:** Someone without training who keeps asking "stupid" questions and pushing an AI past its usual paths could stumble onto something.

**Status:** A working method, not a claim. A caveat recorded during the session: the AI is not obliged to follow the user where the math doesn't go. Saying so is part of the method.

### I37 — "Don't talk English, just run math over and over"

**Calvin's instruction:** Iterate numerically until the ideas run out or the thread fails.

**Status:** Followed. Twelve rule variants were tried (see README). Where it stopped: in these dynamics, pairwise entanglement per link drops sharply as particles gain neighbors, so only 1D survived; region-level glue needs simulations larger than exact methods allow. (An earlier draft credited this to the monogamy theorem; that theorem is about a different measure and doesn't establish it.)

### I38 — Combine the toys: the September ideas inside the spacetime loop

**Calvin's instruction:** Bring the earlier catalog ideas (I10 noise isn't random; I21/I22 the past as an index / the whole history underlies the present) into today's loop and see what happens.

**Status:** Tested (`e16.py`, `e17.py`). Memory changed nothing; keeping the whole history turned every run into a blob; white noise made it worse; patterned noise was no better than none across 8 seeds. None built a 2D space or a single connected space from scratch. One finding worth keeping: in this toy, local space required each round to forget the last.

*(I39–I41 are proposed in PR #5, `sourcing/pass-1`; numbering continues after them.)*

### I42 — Scale it up to find out, not to confirm

**Calvin's instruction (2 December 2026):** Rerun the key experiments on a local GPU (RTX 3080, 64 GB) at larger sizes and see whether the conclusions hold or change. Every claim needs a control or a seed count; if a result kills an idea, say so at the top.

**Status:** Done (`e23.py`, `e24.py`, `e25.py`; README rows gate, S1–S5, Q2, Q3, M5, M5b). Nothing changed with size: 2D still dies at 16–24 particles, and random starts never connect. Two apparent effects died under controls Calvin asked for: the ring's "size fragility" (a kick artifact; per-link fractions and a size-fair kick removed it) and the two-particle "attraction" on quantum links (an artifact of shared points). A "matter" defect leaves only a local dent, and two defects do not attract.

### I43 — Don't redo math someone already did; work at the frontier

**Calvin's instruction (2 December 2026):** "We want to be at the front of where math is, not redoing work unless you think it could be wrong."

**Status:** Adopted as a standing rule ([CLAUDE.md](../../CLAUDE.md); the same rule appears in the proposed `AI_README.md`, PR #5). Applied here: e24 turned out to overlap Hamma, Markopoulou et al. (2009), so it was not extended; a literature search ([LITERATURE_OPEN.md](LITERATURE_OPEN.md)) chose the next question, Q5, which was run as e25. A worked example of checking instead of re-deriving: PR #5's h = 0 dilution formula (I40) was tested against full simulation (`code/check_dilution_h0.py`). It matches exactly (0.2851 ring, 0.0549 degree-4) on graphs without triangles, and misses by about 6% on the 3×4 torus, whose short direction wraps into triangles that the formula assumes away.

## Attribution boundary

Calvin supplied the questions, the push toward determinism, the light-speed idea and the instruction to iterate. The assistant supplied the pilot-wave and network equations, the specific feedback rules, the code and the readings of the results. Every physics ingredient is published work (see README).
