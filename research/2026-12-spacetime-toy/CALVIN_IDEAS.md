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

**Status:** This is the hidden-variable position. Bell tests (2022 Nobel) rule out *local* hidden rules. Three versions survive: pilot-wave theory (instant connection), superdeterminism (settings correlated with the particles from the start), and retrocausal models, in which later settings influence earlier hidden variables (Price & Wharton, *Entropy* 17, 7752 (2015)). Calvin found superdeterminism natural ("isn't everything already set by rules?"). The objection discussed is that it needs a correlation tuned to fool every test, and no widely accepted working theory of it exists yet.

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

## Attribution boundary

Calvin supplied the questions, the push toward determinism, the light-speed idea and the instruction to iterate. The assistant supplied the pilot-wave and network equations, the specific feedback rules, the code and the readings of the results. Every physics ingredient is published work (see README).
