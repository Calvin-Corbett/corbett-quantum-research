# The Selector Problem (August 2026)

**Later work:** the [September 2026 catalog](../research/2026-09-catalog/README.md) records audits, unsuccessful models and corrections made after this statement. The statement below is historical; later notes do not constitute a solution of measurement.

**Measurement mechanism:** [Continuous outcome selection under a finite dephasing rate](../research/2026-12-outcome-selection/README.md) states a constraint on proposed dynamics and distinguishes conditional restart statistics from averaged decoherence.

**Two claims, in three sentences.** Under a stated set of operational axioms plus a "readability" condition, every mechanism that could select a definite outcome from a quantum measurement turns out to be mathematically equivalent to ordinary quantum mechanics with hidden quantum parts — not something stranger (Claim 1). Those same axioms, even with readability, do not force outcome-selection events to be local: a specific channel is readable, no-signaling, and still has no local implementation (Claim 2). Both are finite-dimensional mathematical results with named open gaps, not verified physical theories — see [OPEN-ITEMS.md](OPEN-ITEMS.md).

**This work is unreviewed.** No physicist has checked any of it. It was produced by one person directing an AI. Treat every claim here as unverified until someone with the relevant background looks at it.

---

## How this project is organized

This project is split into three sections, per the repo structure:

### 1. Novel work and ideas — Calvin's original contributions

- The axiomatization: the decomposition of event locality into three independent cuts (branch-local action, history-independence, control triviality), and the two independence proofs (Claims 1 and 2) built on it.
- The deployment of the E_wedge channel as an axiom-independence witness for Claim 2. The channel itself is not ours (see §2); the deployment is the claim, and whether it is new is an open question for a physicist (OPEN-ITEMS.md item 4).
- The foliation-gauge result: order-of-parts invariance as a proxy for foliation invariance, proved as a symbolic identity in the widened check (`foliation_gauge_wide.py`). Not a covariance proof — no Lorentz transformation appears in it.
- The metric on the unraveling fiber (`unraveling_metric.py`): a 1-Wasserstein distance over state-trajectory measures, the symbolic one-step sqrt(eps) lemma, and the k-growth result.
- The graded-recovery investigation (`graded_recovery_theorem.py`): the reduction of approximate-R2 stability to the commuting-pair question, and the Lin-vs-Voiculescu dichotomy (real-valued records stable, phase-valued records obstructed by the Bott index). **Part D of that file is retracted** (December 2026 sourcing pass): its Petz recovery used the branch state itself as the reference, so "recovery" held by construction; the fitted modulus and k-grading were artifacts. A correct version needs a reference independent of the branch.
- The adversarial/sabotage testing discipline itself (STATUS_DELTA.md): every numeric gets a control; the audit that found seven checks that could not fail.

Status stamps used throughout: PROVED / SKETCH / WITNESS / ASSUMED (see selector-statement-v3.md §6). Nothing here is peer reviewed.

### 2. Stuff people already did — prior art this project builds on

Almost none of the machinery is original. The load-bearing prior work, with sources:

- The Claim 2 witness channel E_wedge: Beckman, Gottesman, Nielsen & Preskill, *Phys. Rev. A* 64, 052309 (2001), §VI.B, arXiv:quant-ph/0102043. Theirs: the channel, the non-localizability proof via the Tsirelson bound, and a one-way classical implementation resembling our CM-1 construction.
- The ghost/selector constructions behind Claim 1: Diósi's orthogonal-jump unravelings — Diósi, *Phys. Lett. A* 112, 288–292 (1985); modern rate-operator work: Settimo et al., *Phys. Rev. A* 109, 062201 (2024), arXiv:2402.12445.
- The PR box: Popescu & Rohrlich, *Found. Phys.* 24, 379–385 (1994). The Tsirelson bound: Cirel'son, *Lett. Math. Phys.* 4, 93–100 (1980). Semicausal = semilocalizable: Eggeling, Schlingemann & Werner, *EPL* 57, 782–788 (2002), arXiv:quant-ph/0104027.
- Indefinite causal order (cited only for that, not for either-order compatibility, which is proved in-file): Oreshkov, Costa & Brukner, *Nat. Commun.* 3, 1092 (2012), arXiv:1105.4464.
- Records and ensembles: Hughston, Jozsa & Wootters, *Phys. Lett. A* 183, 14–18 (1993); Wiseman & Vaccaro, *Phys. Lett. A* 250, 241–248 (1998), and *Phys. Rev. Lett.* 87, 240402 (2001); Barnum, Caves, Fuchs, Jozsa & Schumacher, *Phys. Rev. Lett.* 76, 2818–2821 (1996); Zurek, *Nat. Phys.* 5, 181–188 (2009); Korbicz, Horodecki & Horodecki, *Phys. Rev. Lett.* 112, 120402 (2014).
- Collapse models: Ghirardi, Rimini & Weber, *Phys. Rev. D* 34, 470–491 (1986); Ghirardi, Pearle & Rimini, *Phys. Rev. D* 42, 78–89 (1990); Diósi, *Phys. Lett. A* 120, 377–381 (1987); Penrose, *Gen. Relativ. Gravit.* 28, 581–600 (1996); Tilloy & Wiseman, *Quantum* 5, 594 (2021), arXiv:2105.06115; Tilloy & Diósi, *Phys. Rev. D* 93, 024026 (2016), arXiv:1509.08705; Kafri, Taylor & Milburn, *New J. Phys.* 16, 065020 (2014), arXiv:1401.0946.
- The almost-commuting dichotomy: Lin, "Almost commuting selfadjoint matrices and applications," in *Operator Algebras and Their Applications*, Fields Inst. Commun. 13, AMS, 1997, pp. 193–233; Voiculescu, *Acta Sci. Math. (Szeged)* 45, 429–431 (1983); Exel & Loring, *Proc. AMS* 106, 913–915 (1989).
- The Stinespring continuity modulus: Kretschmann, Schlingemann & Werner, *IEEE Trans. Inf. Theory* 54, 1708–1717 (2008), arXiv:quant-ph/0605009.
- Quantum combs: Chiribella, D'Ariano & Perinotti, *Phys. Rev. A* 80, 022339 (2009), arXiv:0904.4483.
- Separability criteria used in the exact checks: Peres, *Phys. Rev. Lett.* 77, 1413–1415 (1996); Horodecki, Horodecki & Horodecki, *Phys. Lett. A* 223, 1–8 (1996); Sanpera, Tarrach & Vidal, *Phys. Rev. A* 58, 826–830 (1998); Augusiak, Demianowicz & Horodecki, *Phys. Rev. A* 77, 030301(R) (2008); Wootters, *Phys. Rev. Lett.* 80, 2245–2248 (1998) (concurrence); Horodecki et al., *Phys. Lett. A* 200, 340–344 (1995) (CHSH criterion).

Full attribution for every borrowed piece is in [selector-statement-v3.md](selector-statement-v3.md) §3.

### 3. Just ideas I have — the raw backlog

No raw idea backlog lives in this project. The idea catalog (I01–I28, continuing) is in the [September 2026 catalog](../research/2026-09-catalog/CALVIN_IDEAS.md), and the December ideas (I29–I43) are in [research/2026-12-spacetime-toy/CALVIN_IDEAS.md](../research/2026-12-spacetime-toy/CALVIN_IDEAS.md). Open questions and gaps in the work above are in [OPEN-ITEMS.md](OPEN-ITEMS.md) — they are gaps, not results.

---

## Read next

- [selector-statement-v3.md](selector-statement-v3.md) — the working statement itself, including what has already been retracted (§2) and full derivations
- [OPEN-ITEMS.md](OPEN-ITEMS.md) — everything unproved, unverified, or unattempted, ordered by how much damage each gap could do
- [mediator-axioms.md](mediator-axioms.md) (December 2026): adds the mediator G of the two-mass gravity test as a system with its own selection events, and states "A and B interact only through G" in the framework's terms. The result is mostly prior art translated (GGS 2022; Krisnanda et al. 2017; Kafri, Taylor & Milburn 2014; Trillo & Navascués 2025). Checks: `mediator_axioms_exact.py`, 23 exact checks
- [STATUS_DELTA.md](STATUS_DELTA.md) — the exact-arithmetic verification pass: which results moved from float regression to symbolic/exact proof, and the defects that pass found in the original scripts

## Running the verification suite

The scripts are independent — each one checks a single result and prints its own pass/fail. `verify_all_exact.py` runs the exact-arithmetic subset and prints a summary table.

From the repository root:

```bash
pip install numpy sympy scipy toqito
cd selector-problem
python verify_all_exact.py
```

`toqito` is used only as an independent cross-check in one script (`cm2_separability_exact.py`) and is optional — that check is skipped, not faked, if it isn't installed.

Individual scripts can be run directly, e.g. `python ns_polytope.py` or `python cm2_separability_exact.py`.

## Lean

`lean/` contains draft Lean statements for two of the results (`AD1Prime.lean`, `LemmaD.lean`). Neither compiles yet — see the status table in STATUS_DELTA.md.
