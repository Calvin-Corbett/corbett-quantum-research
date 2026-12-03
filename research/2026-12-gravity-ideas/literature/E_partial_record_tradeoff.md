# E. Is there a noise-vs-entanglement tradeoff for a spacetime that only partly records matter?

3 December 2026 (Claude, session with Calvin; tracker pass 11). Literature check only. **No code
was run** (literature first (CLAUDE.md: check first, don't redo published
work). Sources were read as fetched summaries of the arXiv PDFs (first ~100k characters each), not
line by line.

## Verdict, first

**RELATED PRIOR WORK FOUND; the exact question was NOT found.** (Corrected 3 December 2026 after
Codex review on PR #13. The first version said KNOWN. That overstated it.)

- Published: a tradeoff between entanglement and *noise* (2605.26215, 2611.21546), and the
  coarse-record limit (Devetak–Shor 2005).
- Not found in this search: a tradeoff between entanglement and *how complete a physical record
  is*. In 2611.21546, λ is a ratio of force noise to coupling and η is the locally simulable
  fraction of the averaged interaction; the measurement outcomes in its proof are auxiliary
  variables. No correspondence between record completeness and the noise strengths is shown.
- The search was short (4 queries, summaries only). Treat "not found" as weak.

## What exists

- **The threshold.** A bilinear coupling of strength K_g between two systems, each with white force
  noise of spectral density S_A, S_B, keeps separable states separable when S_A·S_B ≥ K_g².
  Entanglement is possible only below that. Stated as independent of the initial state, mode
  number, Gaussianity and added mediators. For gravity: ħGm/d³ against γk_BT.
  "Universal Bound for Entanglement Generation", arXiv:2605.26215.
- **The interpolation between classical and quantum.** With λ = √(Λ_AΛ_B)/Λ_c and
  Λ_c = Gm_Am_B/(ħd³): for λ ≥ 1 the leading coupling can be imitated by measurement, classical
  messages and local pushes; for λ < 1 only a fraction η = λ can, and the rest carries entangling
  power; at λ → 0 the full capacity is reached. This is noise versus entangling capacity, not
  record completeness.
  "The speed limit of gravitational entanglement and the cost of noise", arXiv:2611.21546.
- **Hybrid dynamics as measurement plus feedback**, with detector efficiencies η_k ∈ [0,1]:
  "General quantum-classical dynamics as measurement based feedback", arXiv:2403.19748.
- **Entanglement in Markovian hybrid gravity**: generated iff det Re κ₂ < c²; the Tilloy–Diósi model
  entangles only for d ≲ 0.85 R₀. arXiv:2501.16253. See also Trillo & Navascués,
  arXiv:2411.02287, and the reply arXiv:2503.19774.
- **Coarse records (PR #9's qutrit witness, blocks {0,1}|{2}).** A mediator whose record reveals
  only a block label is a channel that carries classical and quantum information together. Its
  tradeoff is the Devetak–Shor region: Devetak & Shor, Commun. Math. Phys. 256, 287 (2005),
  arXiv:quant-ph/0311131. Hybrid (block-diagonal) memories: Kuperberg, arXiv:quant-ph/0203105.
  For block sizes d_i used with probabilities p_i, the entanglement passed per use is at most
  Σ p_i log d_i, and the record carries at most H(p). (This one-line bound is this note's reading
  of those results, not a quoted theorem.)

## What those papers leave open (their words, summarized)

- Noise with memory, and non-uniform noise (2611.21546).
- Necessity of the threshold beyond Gaussian, parallel-mode dynamics; correlated noise for general
  couplings; non-perturbative regimes (2605.26215).
- Jump (non-diffusive) hybrid dynamics; the relativistic measurement part (2403.19748).
- 2605.26215's proof averages over the measurement outcomes. Record-resolved statements are not
  made. Per-trajectory separability under LOCC is immediate, so this is unlikely to hide a result.

## Consequence for the selector work

The noise-side tradeoff is taken. A record-completeness tradeoff, stated in PR #9's vocabulary
(R1/R2 vs block-diagonal vs commutative mediator), was not found and is a candidate open question.
Search harder before any math. The framework's own
open items (1: continuum limit; 6: interactive completeness, PR #8) remain the places where it
could add something.
