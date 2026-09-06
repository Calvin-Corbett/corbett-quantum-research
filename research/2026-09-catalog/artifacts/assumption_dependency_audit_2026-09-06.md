# Which assumptions actually obstruct our measurement programme?

6 September 2026. Working audit directed by Calvin Corbett; analysis and literature checks by the assistant. No new physical mechanism, research priority, experimental discovery, or independent certification of the original selector theorem is claimed.

**Decision:** distinguish the easiest additional premise to remove from our selector argument from the most useful foundational premise to question. The former is non-disturbing readability (R2). My first foundational candidate is wavefunction completeness. Universal unitary evolution remains a competing target, rather than a rule we have already decided must fail. This is a research judgment, not a measured ranking of nature's weaknesses.

## What was checked

I read the project's [Working Statement v3, at commit dc393a25](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/dc393a25f725a49fafa1327994c934ab77b09b57/selector-statement-v3.md), including its axioms and retractions. This is a pinned version, not a claim to have checked the latest repository head. I also reread the saved assumption audit and consulted the textbook-reopening note. Primary papers were checked through arXiv and publisher records; Consensus supplied additional discovery results, whose unverified claims are not used here.

This task audits dependencies and possible escapes. It does not repeat the simulations, re-prove the general reconstruction theorem, or certify its unresolved continuum limit. The earlier long conversation comparing historical discoveries with Claude remains unavailable in full; this report does not pretend to reconstruct it.

## Three obstacles that must not be conflated

| Obstacle | What the argument constrains | What escaping it does not establish |
|---|---|---|
| Definite outcomes | Whether a wavefunction-only, linearly evolving description supplies one absolute detector result | The correct physical law, its probabilities, or experimental confirmation |
| Readable selectors | Whether selection histories admitting the specified quantum readers can be represented by conditioned quantum dilations | That the representation describes nature's actual constituents, or that unreadable alternatives are impossible |
| Entangled consistency | Whether the complete theory's accessible records let one laboratory detect another's spacelike choices | That all hidden dynamics must be local, linear, or without memory |

A quantum dilation is a mathematical representation using extra quantum degrees of freedom. Establishing such a representation is not establishing that nature literally contains the represented bath. The project itself distinguishes conditioned dilation from the more specific Tilloy–Wiseman representation.

## The foundational obstruction, with its premises exposed

Consider a calibrated ideal detector with ready state D and two distinct record states R and B. If its joint evolution U is linear,

\[
U(|0\rangle|D\rangle)=|0\rangle|R\rangle,\qquad
U(|1\rangle|D\rangle)=|1\rangle|B\rangle,
\]

then

\[
U[(a|0\rangle+b|1\rangle)|D\rangle]
=a|0\rangle|R\rangle+b|1\rangle|B\rangle.
\]

For nonzero a and b, the output contains both record branches. Identifying that wavefunction with the complete physical state, and requiring one absolute outcome, creates the familiar obstruction. The alternatives are to enlarge what describes reality, modify its evolution, or revise the requirement of one absolute outcome. This is the established measurement argument, not a new proof. [Bassi and Ghirardi (2000)](https://arxiv.org/pdf/quant-ph/0009020) also address imperfect detectors and uncontrolled environments; idealization alone is not their conclusion's foundation.

Notice what does not appear in the displayed step: white noise, memorylessness, a particular collapse rate, a gravity model, or the ability to inspect the hidden mechanism.

## Removing assumptions one at a time

| Premise to relax | What becomes possible | What still has to be supplied | Assessment for this project |
|---|---|---|---|
| **The wavefunction is the complete physical description** | The same wavefunction can accompany distinct actual configurations or events | What the extra variables are, how they evolve, how a detector record depends on them, and why observed frequencies follow | First foundational candidate: explanatory enlargement need not immediately sacrifice successful quantum predictions |
| **Universal unitary evolution** | A genuine stochastic reduction law can dynamically suppress competing branches | A precise law, physical ontology, probability account, entangled continuation and empirical bounds | Direct alternative; not compulsory if additional physical variables suffice |
| **One absolute outcome for the entire experiment** | Branch-relative or relational accounts can change what the problem asks to explain | An account of observers' records, agreement and probability within the revised framework | Legitimate alternative, but changes our current single-outcome objective |
| **R2: the selector's reader preserves stipulated multi-time statistics** | The project's reconstruction argument no longer applies as stated | A lawful disturbing reader and all its subsequent records | Weakest extra requirement in our selector setup; removing it is not an outcome mechanism |
| **R1: every realized selection label has an allowed reader** | Hidden trajectories need not all be operationally accessible | A concrete ontology and its accessible consequences | Already an explicit escape in the project, not newly discovered |
| **A2: all accessible probes obey the ordinary Born/instrument interface** | New probes could distinguish states or preparations ordinary quantum probes cannot distinguish | Their response and disturbance, entangled composition, causal rules and experimental viability | More consequential than merely adding an unseen variable; not a free extension |
| **A5 / a past-only underlying law** | Global boundary-conditioned or retrocausal descriptions may be considered | A normalized history law, treatment of interventions, observed causal behavior and quantum correlations | Keep as a serious alternative; local-memory dynamics do not accomplish this change |
| **A0: independence of experimental strategies and underlying variables** | Setting-dependent hidden distributions become possible | A physical account of the dependence and the meaning of experimental interventions | A substantial causal change; choosing convenient correlations to fit results is insufficient |
| **Bell-local factorization / local implementability** | Nonlocal underlying mechanisms can reproduce correlations inaccessible to local hidden-variable models | A law with appropriate observable marginals and the observed correlation strengths | Distinguish this from permission to send faster-than-light messages; also distinguish it from this project's particular A6 cuts |
| **Memoryless reduced dynamics** | Past interactions can affect later behavior | The relevant joint state or history and a law for it | Already accommodated by quantum theory and by the project's general setup; removing it alone misses the outcome obstruction |
| **Exactly pure, independently prepared quantum subsystem** | Initial system–environment correlations can invalidate a proof's product-input step | A preparation model matching actual calibration tests and explaining outcomes for the resulting joint states | A real premise in the Bassi–Ghirardi setup; ordinary imperfect preparation is not yet a foundational replacement |

The source of the R1/R2/A0/A2/A5 distinctions is the pinned project statement, not an assertion that these are universally accepted axioms of physics. In particular its **A1 “Completeness” means defined continuations after interventions and entanglement**. It is not wavefunction completeness. Confusing those two uses would make this audit wrong.

Preparation deserves care: within ordinary positive quantum states, an exactly pure subsystem marginal already implies a product joint density matrix. One cannot retain that exact purity and independently add quantum correlations with its environment. Approximate purity leaves room for correlations. Additional hidden-variable correlations require a separate analysis; the density-matrix fact does not prohibit them. This distinguishes a revisable physical preparation assumption from a mathematical consequence of the state formalism.

## Why completeness is a defensible first candidate

Bohmian mechanics supplies an existence example: retain a wavefunction, add actual particle positions, and let their evolution determine actual apparatus configurations. Quantum-equilibrium assumptions recover ordinary statistical predictions. That demonstrates that successful quantum predictions do not alone establish the absence of additional physical variables. It does not establish that Bohmian mechanics is true or uniquely preferable. [Dürr, Goldstein and Zanghì](https://arxiv.org/abs/quant-ph/0308039)

The PBR theorem is not an obstacle to this particular move: its constraints concern overlap of ontic distributions for distinct quantum states under preparation independence. It does not prove there are no variables beyond the wavefunction. [Pusey, Barrett and Rudolph](https://arxiv.org/abs/1111.3328)

This choice is therefore economical in empirical commitments. It is not automatically economical in mathematical complexity. Keeping exactly the same predictions might leave competing mechanisms observationally indistinguishable. A coherent new explanation could still matter, but experimental identification would require something further.

## The restriction on nonlinear response has identifiable premises

Suppose a proposed local output probability is F(rho), where rho alone specifies the relevant input. If a laboratory randomly uses preparations rho1 or rho2, ordinary averaging gives

\[
p F(\rho_1)+(1-p)F(\rho_2).
\]

If that random preparation is operationally equivalent to the state with density matrix p rho1 + (1-p) rho2 for this new device too, consistency requires

\[
F(p\rho_1+(1-p)\rho_2)=pF(\rho_1)+(1-p)F(\rho_2).
\]

This is affinity. A nonlinear response must give up some part of that package: for example, rho alone may no longer specify its input. Ordinary averaging of actual random preparations cannot simply be ignored. The closely related steering argument connects ensemble distinguishability to signaling under a specified quantum measurement interface. [Simon, Bužek and Gisin (2001)](https://arxiv.org/abs/quant-ph/0102125)

An important qualification: a subsystem density matrix need not encode its whole future when it remains coupled to a correlated environment, even in standard quantum mechanics. Comparing two such futures is not by itself a violation of quantum theory. [Pollock et al.](https://arxiv.org/abs/1512.00589) provide the established multi-time framework; their [operational Markov condition](https://arxiv.org/abs/1801.09811) identifies detectable memory.

A genuinely new local probe that distinguishes otherwise equivalent preparations is a different proposal. Fedida and Kent already examine extensions that violate mixture-equivalence principles. That programme precedes us; ordinary subsystem memory and their proposed new probes must not be conflated. [Fedida and Kent (2025)](https://arxiv.org/html/2412.12288v2)

## A concrete causal escape, and its limitation

Kent changes which state a hypothetical nonlinear reader uses: its input incorporates collapse events in its past light cone, rather than a remotely conditioned state on an arbitrary simultaneous slice. His construction demonstrates that a blanket claim that all nonlinearity enables superluminal communication is too strong. But objective collapse events are assumed in that construction. It does not derive their occurrence for us. [Kent, Nonlinearity without Superluminality](https://arxiv.org/html/quant-ph/0204106v4)

This route was already examined in our saved assumption audit. Repeating its Bell-pair example would repeat completed work.

## If we insist the extra mechanism is locally mediated

A Bell-local hidden-variable model with setting-independent underlying variables has the structure

\[
P(a,b\mid x,y)=\int d\lambda\,\mu(\lambda)
P(a\mid x,\lambda)P(b\mid y,\lambda).
\]

Adding arbitrarily elaborate shared past noise inside lambda preserves that structure. It therefore does not remove its Bell constraints. [Hensen et al.](https://arxiv.org/abs/1508.05949) experimentally test such constraints, including allowance for device memory; this does not mean every possible independence assumption was experimentally eliminated.

Local mediation with underlying dependence on future settings instead changes the causal package. Wharton and Argaman review such models and identify their generalization to all quantum phenomena as a challenge. That is a pre-existing research programme, not evidence of backward messaging or proof that our universe uses it. [Wharton and Argaman (2020)](https://arxiv.org/abs/1906.04313)

Thus “past noise drives both detectors” needs a sharper specification. Ordinary common causes, nonlocal evolution, setting-dependent hidden variables, and global boundary conditions are mathematically different choices. A long noise record does not decide between them.

## What this changes in our work

The previously suggested priority of universal unitarity was premature. The audit supports a staged choice:

1. Do not demand a non-disturbing window into a hypothetical mechanism. Final detector records must be accessible; that does not require every underlying selection to be readable under R1/R2.
2. First allow additional physical structure beyond the wavefunction. Keep unitary wave evolution provisionally, so we can identify whether a later failure actually forces its modification.
3. Require the extra structure to carry an actual configuration or event history, not only a better probability summary. Specify its interaction with a detector and its continuation when the experiment is interrupted or changed.
4. Declare the causal commitment explicitly. Do not quietly combine a purely local past-driven mechanism with correlations it cannot generate under the assumed setting independence.
5. Before calculation or simulation, compare the proposed law against Bohmian, modal, event-based, collapse and boundary-conditioned predecessors. Extra variables, colored noise, memory, feedback and an enlarged state space are not by themselves novelty claims.

An intentionally incomplete specification of the next candidate is a full physical state (Psi, X), an evolution law for X, and a rule identifying a macroscopic record from X. X might represent a configuration, field or event structure. This notation does not select which, derive its dynamics, or establish a new theory. Its purpose is to make the missing physical content explicit.

**The next model must fail review if its alleged mechanism is just “draw the detector result with Born probabilities” hidden inside X's definition, or if it imports unmodeled measurements to create the events it was meant to explain.** A fundamental stochastic law is allowed; it must describe physical events universally rather than use “measurement” as an unexplained trigger. Likewise, exact empirical equivalence is not automatically a failure, but then the contribution must be a demonstrable explanatory or structural improvement and must be described honestly.

The completed result here is a dependency audit and a revised research choice. We have not found an unoccupied theoretical territory or a replacement law. No experiment or simulation was run for this audit, and no existing paper is declared wrong.
