# Copy-and-freeze: every conditioned dilation is a Bell-type beable theory (discrete case)

3 December 2026 (Claude, session with Calvin; tracker "Pass 11"). Companion to
[OPEN-ITEMS.md](OPEN-ITEMS.md) item 2 and [claim1-tw-comparison.md](claim1-tw-comparison.md).
**Unreviewed. Do not claim novelty** (see "Prior art" below).

**Relation to PR #8 (Jett, passes 8–10, open at time of writing).** That PR's
`claim1-tw-subquestion-a.md` independently reaches the same discrete-scope conclusion with the same
tool, Bell jump rates. The two were done separately and agree. This note adds two things:

1. **It removes PR #8's pointer-stability assumption.** PR #8 assumes the measured ancilla's beable
   "stays at its outcome value", and its exact check uses only fresh ancillas that are never touched
   again. If a dilation touches a written ancilla again, the assumption can fail. Bell's process can
   then give record statistics that differ from the Lüders ones (by 0.03–0.10 in control C1 below),
   so R2 is not automatically "trivially satisfied for beables". Copy-and-freeze repairs this for every dilation.
2. **It checks the actual jump process end to end.** The joint record law is computed by integrating
   Bell's master equation on (configuration, memory), not assembled from per-event pieces.

## Result, stated first

In the repo's finite-dimensional, finite-event scope, the reverse inclusion of item 2 holds in its
discrete form. Every conditioned dilation can be rewritten as a Bell-type beable theory. Its beables
are discrete and jump with transition rates derived from the quantum probability current, which is
the "discrete case" in Tilloy & Wiseman 2021 §6.5. Its beable trajectory reproduces the record
statistics exactly, and its realized system state has TW Eq. (2)'s form,
ψ_x(t) ∝ ⟨x(t)|Ψ(t)⟩.

What remains open is the continuum version (item 1), plus the two caveats below.

## Construction

At the moment each record is written, copy it with a CNOT into a fresh register that no later
Hamiltonian touches. Take the configuration c of the copy registers as the beable. Let it jump with
Bell's minimal rates for the projector family {P_c}:

  T(c ← c′) = max(0, J_cc′) / p_c′,  J_cc′ = 2 Im ⟨Ψ|P_c H P_c′|Ψ⟩,  p_c = ⟨Ψ|P_c|Ψ⟩.

## Proof sketch

1. **Copying is reading.** To everything else, a CNOT into an untouched register acts exactly like
   reading the record. So the copied model reproduces the selector's record-resolved statistics.
   This holds even when reading would disturb, so R2 is not needed for this direction.
2. **Frozen.** After its copy window, no Hamiltonian acts on a copy register, so P_c H P_c′ = 0
   between different values of that register. The Bell current between those values is zero, and
   the beable value never changes again.
3. **Exact statistics.** Bell's rates are equivariant (Bell 1984; Vink 1993): the beable law at
   every time is |P_c Ψ(t)|². By step 2, the value at the final time equals the value at write time.
   So the joint law of the beable record values equals the quantum law of the copies.
4. **TW form.** Conditioning Ψ(t) on the beable configuration is conditioning on the records. That
   is the selector's conditioned state, in TW Eq. (2) form.

**Why the copy step is needed (corrected 3 December 2026 after Codex review on PR #10).** Freezing is
*sufficient*. It is not shown to be *necessary*. What the control shows is narrower: if a written
register is touched again and no copy is made, Bell's rates can stop matching the read-at-write
statistics. In the control, a re-touched register's two-time law P(0,0) is 0.676 under Bell's rates,
against 0.485 for quantum sequential reading. A moving beable does not always break agreement: a
register rotated deterministically from |0⟩ to |1⟩ moves, and still matches readings at both ends.
C1 also compares with one read-out protocol (read at write time), not every possible read-out. An
earlier version of this note claimed an exact characterization ("conditioned dilations correspond
exactly to Bell-type models whose record beables freeze"). **That converse is withdrawn as
unsupported.** Whether a clean necessary condition exists is open.

## Numerical check

Scripts: `copy_and_freeze_check.py`, `copy_and_freeze_controls.py`. Outputs are in `results/` and
`run_all.sh` reproduces them. The model has one system qubit and three record registers, written by
weak informative measurements, with precession in between. Everything is computed exactly, with the
Kolmogorov forward equation on (current configuration, recorded values); there is no Monte Carlo.

| Test | Result |
|---|---|
| T1: Bell beable law vs quantum read-out | Agree to 4.4e-5 at dt = 2e-4. The gap halves with dt (8.7e-5, 4.4e-5, 2.2e-5 at dt = 4e-4, 2e-4, 1e-4), so it is first-order integration error |
| T2: Bell current across a finished register | 0 exactly |
| T3: TW Eq. (2) state vs the selector's conditioned state | Agree to 4e-14 |
| C1 CONTROL: register touched again after writing (R2 broken) | Bell differs from read-at-write by 0.03–0.10, over 1 fixed and 6 random re-touch interactions. **The control fires** |
| C2: copy-and-freeze applied to every C1 model | Agreement restored to below 1e-4 (integration error) |

**Test-design failure, kept on record.** The first version wrote records with Z_S ⊗ Y_R. That rotates
the register by ±g, so the register's populations carried no information about the system. Every
record came out independent, and the control could not fire (it reported 0.0000). The fix was an
informative write, (1 − Z_S)/2 ⊗ Y_R. Lesson: confirm the record is informative before trusting a
control built on it.

## Prior art

- Bell jump process: J. S. Bell, "Beables for quantum field theory" (1984). Arbitrary basis:
  J. C. Vink, Phys. Rev. A 48, 1808 (1993), DOI 10.1103/PhysRevA.48.1808. Discrete time:
  arXiv:quant-ph/0506066.
- Measurement records as stable beables that reproduce quantum statistics are standard in Bell's
  1984 argument and in Bohmian measurement theory.
- Gambetta & Wiseman, PRA 68, 062104 (2003): non-Markovian SSEs as hidden-variable theories.
  Gambetta & Wiseman, "Modal dynamics for positive operator measures", arXiv:quant-ph/0306145:
  Bell-type modal dynamics for POVMs via Naimark dilation.
- Tilloy & Wiseman, Quantum 5, 594 (2021), §6.5: they pose the question and note that discrete jump
  models of non-Markovian SSEs exist (their refs. 53–55).
- **Searched (web, 3 queries, abstracts and one partial full text): no published statement of
  "every conditioned dilation admits a Bell-type representation via copy-and-freeze" was found.**
  Every ingredient is known, so an expert may call this a short corollary. That is the question to
  put to a physicist.

## Caveats

- Finite-dimensional and finite-event only. The continuum version is item 1. To run Bell's
  continuous-time rates, copies are written by finite-duration Hamiltonians, not instantaneous
  events.
- If the dilation has hidden quantum parts that are never recorded, the conditional *system* state is
  mixed. TW's Eq. (2) state is pure only because their beable is the whole bath configuration.
  Matching the pure form needs a record-complete dilation. T3 used a record-complete model.
- TW's linearity sub-question (b), noise linear in the hidden variables, belongs to continuous
  Gaussian baths. It has no direct discrete analog, so this note does not address it.
- Bell-type rates are nonlocal in general, as Bohmian guidance is. This says nothing about A6.

---

## Side check: a timeless universe with only local clocks (Page–Wootters)

Script: `page_wootters_clocks_check.py`. Verdict: **RESTATEMENT / KNOWN.** It is kept because it
gives a one-line reading of event locality, and because it flags prior-art risk for the foliation
result.

- **Global clock (history state).** Local selection events at different ticks give the same record
  statistics in either order, over 200 random trials (difference ~1e-15). This is known: Giovannetti,
  Lloyd & Maccone, PRD 92, 045033 (2015). It is essentially the order-of-parts invariance that the
  foliation result checks, which is the standard commutation of local instruments. **Cite this before
  presenting the foliation result as the repo's own** (see OPEN-ITEMS item 8).
- **Local clocks only** (one clock per party, no shared time). The history state is path-consistent
  for local events; the control, where two "local" events share a qubit, breaks it, as it should. An
  optimizer over local events found CHSH up to 2.828427, the Tsirelson bound.
- **Claim 2 witness** (the BGNP E∧ / PR-box channel). *Corrected after Codex review:* the first version built only the PR *correlation table*. It used an entangled Φ+ as shared randomness, which gives a different channel (Choi difference 0.5). With inputs and outputs dephased and a classical shared bit, the circuit equals the E∧ of `pr_event_witness.py` exactly (Choi difference 1e-16). The Toffoli it uses has operator Schmidt rank 2 across A|B and
  CHSH 4. It needs one clock tick shared by both parties. Controls: a signaling gate is detected.
- **Reading.** Event locality can be phrased as "every selection event has a reading on some party's
  own clock". This is a reformulation, not a derivation: "only local clocks" assumes locality.
  Neighbors: Castro-Ruiz, Giacomini, Belenchia & Brukner, Nat. Commun. 11, 2672 (2020) (temporal
  localisability of events); Baumann et al., arXiv:2105.02304 (Page–Wootters with several clocks).
