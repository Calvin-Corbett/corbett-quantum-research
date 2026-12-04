# Item 9 audit, part 5: O2 promoted to proved — the last named entry

Analysis pass, 3 December 2026 (Jett, pass 17). Companion to
[OPEN-ITEMS.md](OPEN-ITEMS.md) item 9 and to
[item9_o2_exact.py](item9_o2_exact.py). This file closes the last named
entry of the item-9 general audit: O2 (`objectivity_tier.py`, 20000 sampled
isometries). C4/E4, M2/M1 and V1/V2/V2b/V3 were promoted in parts 1, 3 and
4; with O2, every named Monte Carlo entry in the general audit is now
backed by something exact. What remains is the unnamed residue: the
float-regression originals.

## What O2 was

`objectivity_tier.py` checks Lemma OB-1(i), the monotonicity floor: for a
selection event with branch overlap c = |<psi_0|psi_1>|, recorded by an
isometry V into S (x) F_1 (x) ... (x) F_N, every fragment's record-state
fidelity satisfies f_k >= c. The shipped check sampled 20000 Haar-random
isometries per cell (N = 1..3, c = 0.0/0.3/0.6) and reported the minimum
observed f_1 per cell, all above the floor. Two weaknesses, both named in
item 9's terms: the check only ever looked at fragment 1 (never S or the
other fragments), and a sampled minimum is not a theorem — a floor that
holds on 20000 draws could still fail on the 20001st, and the sampling
never comes close to the floor at larger N (see below).

## The theorem

The floor is a one-line consequence of the monotonicity of the fidelity
under trace-preserving quantum operations, applied to the partial trace.

**Theorem** (Nielsen & Chuang, Theorem 9.6 — monotonicity of the
fidelity). Let E be a trace-preserving quantum operation and rho, sigma
density operators. Then F(E(rho), E(sigma)) >= F(rho, sigma), where F is
the Uhlmann fidelity F(rho, sigma) = Tr sqrt(sqrt(rho) sigma sqrt(rho)).
M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum
Information*, 10th anniversary edition, Cambridge University Press, 2010,
Theorem 9.6. The proof goes via Uhlmann's theorem (A. Uhlmann, "The
'transition probability' in the state space of a *-algebra", *Rep. Math.
Phys.* 9, 273–279 (1976), DOI 10.1016/0034-4877(76)90060-4): the fidelity
of two states is the maximum overlap over their purifications.

**Proof of the floor.** The joint branch states |Psi_r> = V|psi_r> are
pure with overlap |<Psi_0|Psi_1>| = |<psi_0|psi_1>| = c, since V is an
isometry. For any subsystem k (S or any fragment F_k), the reduced states
rho_r^(k) = Tr_{!=k} |Psi_r><Psi_r| have the joint states as purifications
(the rest of the system purifies them). By Uhlmann's theorem,
F(rho_0^(k), rho_1^(k)) >= |<Psi_0|Psi_1>| = c. Equivalently, partial trace
is a trace-preserving quantum operation, so Theorem 9.6 gives the same
inequality directly. The floor holds for every isometry, every N, every c,
every subsystem — no sampling. ∎

**Corollary (Theorem OBJ, now on proved ground).** Perfect objectivity —
some fragment reading the record exactly, f_k = 0 — forces c = 0, since
0 = f_k >= c >= 0. Non-orthogonal selector branches cannot be objective.
The theorem's load-bearing lemma is no longer sampled evidence.

## The floor is tight

The bound cannot be improved: the isometry V|x> = |x>_{F_1} (x) |0>_S (x)
|0>_{F_2} ... (x) |0>_{F_N} puts the whole branch state into fragment 1,
so f_1 = |<psi_0|psi_1>| = c exactly, while f_S = f_k = 1 for k != 1.
Verified exactly in the check script (sympy) for c = 3/10 and c = 3/5:
V is an isometry, f_1 = c exactly, the other subsystems are |0>. So the
floor is sharp, and the symmetric SBS point f = c^(1/N) of O1 is the
opposite end of the same trade: all the distinguishability spread evenly,
versus all of it concentrated in one fragment.

## What the check script does

`item9_o2_exact.py` (own calculation; no repo code run):

- **A. O1 product identity, exact.** For N = 1..4 and c in {0, 3/10, 3/5},
  (c^(1/N))^N = c in sympy. This addresses the STATUS_DELTA note that O1
  as shipped is "exponent arithmetic" with "no isometry ever built": the
  identity is now verified exactly, and the tightness isometry above shows
  an isometry realizing branch vectors with the right overlap does exist —
  a linear map preserving inner products on the two-dimensional branch
  span extends to an isometry, so the SBS branch vectors O1 constructs are
  realizable, not just arithmetic.
- **B. O3 redundancy trade, exact.** f_1 * f_2 = c symbolically; the
  pure-state trace-distance formula D = sqrt(1 - F^2) is derived from the
  trace-norm definition (2x2 eigendecomposition, sympy) rather than
  assumed; the O3 table entries are recomputed exactly.
- **C. O4 ceiling table, exact.** sqrt(1 - (c^(1/N))^2) recomputed at
  50-digit precision for the full printed table (c in {0, 1/10, 3/10,
  3/5, 9/10}, N in {2, 10, 100}); every printed float is correct to its
  printed precision.
- **D. O2 independent re-run.** Different seed (20261203), 20000
  draws/cell, extended cells (N = 1..4, c = 0.0/0.3/0.6/0.9), minimum over
  ALL subsystems (S and every fragment, not just fragment 1), fresh
  fidelity implementation. No violations. One cell cross-checked with a
  second Haar construction (polar factor instead of QR) and a different
  seed: no violations. Closest approaches to the floor: N=1, c=0.9, min f
  = 0.900012 (margin +0.000012); N=1, c=0.6, min f = 0.600615. At larger N
  the sampled minima sit far above the floor (N=4, c=0.3: min f = 0.8067,
  margin +0.51) — random isometries spread distinguishability across
  fragments, so sampling almost never approaches the floor. That is the
  point: the sampling was weak evidence at exactly the place it looked
  strong, and the theorem is now what the floor stands on. The c = 0.0
  cells are vacuous (floor 0, fidelity >= 0 always) and are labelled as
  such in the output.
- **E. Sabotage controls.**
  - E1 (tightness): the construction above attains f_1 = c exactly — the
    floor is sharp, so the check's boundary is real, not vacuous.
  - E2 (mismatched pairs): pairing rho_0 from one draw with rho_1 from
    an independent draw violates the floor in 408/5000 cases at N=1,
    c=0.6 (min f = 0.1581) — the comparison can come out the other way.
  - E3 (broken isometry): a linear map W sending the branches to
    orthogonal images collapses the joint overlap from c to 0, and f_1
    collapses to 0 exactly (sympy, c = 3/10 and 3/5). The floor needs V
    to preserve inner products; without that, nothing forces f_1 >= c.

## Verdict

O2 is promoted: the monotonicity floor is a theorem (Nielsen & Chuang,
Theorem 9.6, via Uhlmann), tight, independently re-verified by sampling
over extended cells and all subsystems, with controls that fire. The
Monte Carlo lines in the original script stay as float regression
evidence, but they are no longer what the floor stands on.

**Item 9's general audit is now closed on all its named entries** — C4,
E4, M2, M1, V1, V2, V2b, V3, O2. The remaining open item is the unnamed
residue: the float-regression originals. The audit rule stands: a number
that can only come out one way is decoration — O1/O3/O4 as shipped were
printed tables and exponent arithmetic; they are now asserted exactly.
