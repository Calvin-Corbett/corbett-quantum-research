# Transfer-event selector: a constructive test and its counterexample

Status: finite-dimensional toy model, not a gravitational derivation. It improves the previous record-writing model by avoiding its Zeno suppression under a stipulated transfer dissipator. It does not resolve objective outcome selection.

Take orthogonal ready states |A,r>, |B,r> and outgoing record states |A,o>, |B,o>. Define V_A=|A,o><A,r|, V_B=|B,o><B,r|, V=V_A+V_B. For κ>0 and 0≤η≤1 choose the fixed jump operators

L_0=sqrt(κ(1−η)) V,
L_A=sqrt(κη) V_A,
L_B=sqrt(κη) V_B.

Use the GKSL generator sum D[L]. The sum L†L=κ P_ready is independent of η. With an initially ready balanced superposition, the ready block is exp(−κt)ρ_0, the outgoing block is (1−exp(−κt))[(1−η)ρ_0+η diag(ρ_0)], in the respective label basis.

Consequently the completion probability q=1−exp(−κt) is independent of η, exact branch-selecting jump probability is ηq in this unraveling, and joint label coherence V_echo=1−ηq (after coherently aligning ready/outgoing records or measuring the corresponding joint X observable). For general α,β the selected A/B probabilities are ηq|α|² and ηq|β|². The event-free dynamics and coherent transfer do not change normalized branch weights. Unlike projecting a memory under a writing Hamiltonian, this model postulates transfer directly as a jump; it does not demonstrate that arbitrary physical transfer avoids Zeno suppression.

## Two fatal identifiability controls
Unitary mixing of jump operators leaves the generator invariant. Replace L_A,L_B with (L_A±L_B)/sqrt(2). In that realization every nonzero transfer jump preserves normalized branch weights, though one gives a relative phase. The same channel predicts no exact selection in that realization.
Alternatively the finite-time channel on the ready input subspace has Kraus maps
sqrt(1−q) P_ready, sqrt(q(1−η)) V, sqrt(qη) V_A, sqrt(qη) V_B.
Attach a four-state environment and map |ψ> to Σ_j K_j|ψ>|j>. This is an isometry, extendible to a unitary; tracing the environment gives the same output. If the whole environment is controlled, the isometry can be reversed and the initial superposition restored. No objective branch destruction is required. This is standard Stinespring dilation, not a new theorem.
Energy conservation is possible in the toy model with exactly degenerate free energies; this is not a demonstration of conservation for an interacting microscopic implementation. The dissipator itself is postulated, and a time-independent autonomous reservoir that yields exactly exponential transfer forever has not been constructed.

## Numerical check
Run python scripts/transfer_event_audit.py. In the executed script, 300 randomized values of κ, η and t matched the analytical populations and coherence and the equivalent generator to maximum absolute error 2.842170943040401e−14. Positivity and normalization were checked. Another 100 arbitrary pure inputs matched the explicit environment dilation. At κt=3, q=0.950212931632: η=0, 0.5, 1 yields joint coherence 1, 0.524893534184, 0.049787068368.
These are numerical checks of the model, not experimental data.

## Consequence for future research
Any putative transfer-event law needs an independently defined event ontology, or an operational distinction from an ordinary carrier plus hidden environment. Reproducing reduced channel dynamics, record completion and heat alone will not achieve that goal. The next constructive target is a multi-time instrument or causal process with specified event observables and a falsifiable restriction on what may be reversed. Compare existing quantum instruments, local friendliness, process tensors, and gravitational Poissonian spontaneous localization before claiming novelty.
