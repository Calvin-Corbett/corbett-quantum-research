# What must happen before the first detector outcome?

**Result.** A first-click collapse law can preserve the Born click frequencies and still permit signaling if it gives different labels different probabilities of physical collapse. The failure comes from returning the source unchanged on runs without a collapse. For a sector-preserving law the necessary adjustment is a conditional change even during silence. The amplitude of each outcome sector must be weighted by the square root of that sector's remaining no-event probability, up to coherent evolution within the sector. Local versions of the corrected rule give the same spacelike joint event distribution in either calculation order. Published phase-qubit data exhibit the corresponding null update in an ordinary open quantum measurement.

## A condition left implicit by the finite first-click model

In the [finite reversible detector](finite-detector-collapse-echo.md), an actual first click has a calibrated time and label. The source either undergoes a sharp projection on that event or retains its coherent state. The unread detector is then reversed. That model lets the extra projection probability depend on the stopped-clock count while the count distribution is independent of the label. Extend it by allowing the projection probability to depend on the output channel as well. A physically imperfect detector can couple differently to its different outputs, so this is a needed check of the proposed law.

Let \(P_j\) be orthogonal stable source projectors. For an input \(\rho\), put \(p_j=\operatorname{tr}(P_j\rho)\). Calibrate \(d_j(t)\), the probability that the proposed sharp event has occurred by the local hold time \(t\) when the source is entirely in sector \(j\). Include all timed and clock-tag variants of the event in \(d_j\). For the finite clock with identical ordinary timing and a conditional sharp probability \(\xi_j\) at a click, \(d_j(t)=\xi_j[1-S(t)]\). The probability that a sharp event of type \(j\) has occurred is \(p_j d_j(t)\). This remains true for a purified input. The question is what state the law gives the run if that event has not occurred.

If a full detector reversal returns the source to its original state on every unprojected run, the resulting source rule for a pure input is
\[
\mathcal E_{\rm unchanged}(\rho)=
\left(1-\sum_j d_j p_j\right)\rho+\sum_j d_j P_j\rho P_j .
\]
The finite identical-clock example justifies applying a fresh analyzer after the reversal. Its actual detector configurations reset to ready, even when the probability of projection is made label dependent. No assumption of a new Born configuration distribution at the mid-run collapse is needed. Branch normalization cancels out of the relevant jump rates as in the [finite echo derivation](finite-detector-collapse-echo.md).

## A spacelike failure with an exact signal size

Take a maximally entangled pair and physically separate the stations. Alice runs the detector and echo in the \(Z\) basis. Bob can establish a conditional preparation for Alice using his \(Z\) or \(X\) basis. Without access to his results, Alice starts with the same \(I/2\) in both cases. Use an ordering of the spacelike operations in which Bob's measurement precedes Alice's run. The ordinary conditional ensembles are \(\{|0\rangle,|1\rangle\}\) and \(\{|+\rangle,|-\rangle\}\), each with equal weights. Bob can keep his record and never transmit it.

With a \(Z\) preparation each projected state equals the input eigenstate, so the unread prediction is \(\langle Z_A\rangle=0\). With an \(X\) preparation both pure states have \(p_0=p_1=1/2\). The unchanged part has \(\langle Z_A\rangle=0\) and the two sharp outcomes contribute with opposite signs. Therefore the predicted local difference is
\[
\langle Z_A\rangle_{B:X}-\langle Z_A\rangle_{B:Z}=\frac{d_0-d_1}{2}.
\]
Alice keeps every run. The proposed law would expose Bob's setting in Alice's local data. On the opposite ordering Alice encounters a still-entangled pair, with the same local Born weights \(1/2,1/2\), and Bob's subsequent choice cannot undo Alice's completed readout. Thus changing the ordering cannot be an invisible description choice under this extension. This is a quantitative detector instance of the preparation-equivalence argument for no signaling. For more than two labels the same reasoning applies inside any two-sector subspace. Equal \(d_j(t)\) across sectors is necessary and sufficient for the unchanged-survivor version to define an affine channel at that deadline. If any deadline can be chosen, the equality must hold at each of those deadlines. [Simon, Bužek and Gisin, no signaling and dynamics](https://doi.org/10.1103/PhysRevLett.87.170405)

## The state change required when no sharp event occurs

The trace left over for the no-event operation \(\mathcal N_t\) is fixed by the calibrated jumps:
\[
\mathcal N_t^\dagger(I)=I-\sum_j d_j(t)P_j
=\sum_j[1-d_j(t)]P_j .
\]
Assume that on no-event runs the update preserves the outcome sectors, so its Kraus operators are block diagonal in the \(P_j\). Independently of whether there is extra decoherence inside that operation, a live run with no sharp event has sector weights
\[
p_{j|\varnothing}(t)
=\frac{[1-d_j(t)]p_j}{1-\sum_k d_k(t)p_k}.
\]
For a single coherent no-event operation with no added phase or rotation, the positive operator is uniquely
\[
N(t)=\sum_j\sqrt{1-d_j(t)}\,P_j .
\]
Allowing rotations within a sector gives a unitary factor on the surviving supports. Allowing unobserved degrees of freedom can additionally lose coherence. The same sector weights apply with that extra freedom. The corrected unread channel is \(N(t)\rho N(t)^\dagger+\sum_j d_j(t)P_j\rho P_j\). It preserves every input sector population. It multiplies the \(j,k\) off-diagonal block by \(\sqrt{[1-d_j(t)][1-d_k(t)]}\) for \(j\ne k\).

For example, if \(d_0=0\), \(d_1=1/2\), and the input is \(|+\rangle\), the unchanged-survivor law gives an unread ground-state probability \(3/8\). With the filter it is \(1/2\). The conditional ground-state weight on a null record is \(2/3\) with the filter. The ratio of surviving branch amplitudes changes by \(1/\sqrt2\). These are conditional predictions for a known no-event outcome when such an outcome is accessible. If the sharp event is hidden, the unread population test still distinguishes the given mathematical laws, for stated values of \(d_j\).

For differentiable subchannel probabilities \(d_{j,m}(t)\) satisfying \(d_j=\sum_m d_{j,m}\), write the local timed jump operators as
\[
K_{j,m}(t)=\sqrt{\dot d_{j,m}(t)}P_j,\qquad
L_{j,m}(t)=\sqrt{\frac{\dot d_{j,m}(t)}{1-d_j(t)}}P_j.
\]
Here \(K\) is the event amplitude density relative to the initial preparation. \(L\) gives the hazard amplitude acting on the state conditional on no previous event. A sector with \(d_j(t)=1\) is absent from the survivor state. Between events the unnormalized state obeys
\[
\frac{d}{dt}\widetilde\psi=-\frac12\sum_{j,m} L_{j,m}^\dagger L_{j,m}\widetilde\psi .
\]
This law composes in time because on surviving sectors the continuation operator from \(t_1\) to \(t_2\) is \(N(t_2)N(t_1)^{-1}\). It supplies the exact odds change during silence. The square-root filtering and compensating jump terms are familiar from monitored quantum trajectories. Here they follow from matching the sharp first-click probabilities while maintaining preparation equivalence. [Dalibard, Castin and Mølmer, wave-function trajectories](https://doi.org/10.1103/PhysRevLett.68.580)

## Spacelike composition and a physical realization of the filter

Place the two detector operations in spacelike regions and let their operators act on separate source factors. Each clock uses its local proper time and a locally selected basis. For a specified pair of records \(r,s\), where either record can be the finite-deadline no-event result, the joint density is
\[
\mathsf P(r,s)=\|K_{B,s}K_{A,r}\psi\|^2=\|K_{A,r}K_{B,s}\psi\|^2.
\]
The stated equality uses commutation of these local operators, including \(N\). Summing and integrating the other station's complete set of records gives the local probabilities independently of its setting. Conditional labels can retain the joint Born correlations. This proves an order-independent event law for separated local operations in this model. An extension to interacting fields remains open. Related relativistic collapse theories use local operations on spacelike surfaces at a more general level. [Bedingham, stochastic EPR reduction](https://arxiv.org/abs/0907.2327) · [Tumulka, interacting relativistic flashes](https://arxiv.org/abs/2002.00482)

The filter already has a simple Hamiltonian realization as a detector interface. In source sector \(j\), couple \(|r\rangle\) to an orthogonal \(|j\rangle\) with \(H_j=E_* I-(\hbar\Omega_j/2)X_j\), where \(X_j=|r\rangle\langle j|+|j\rangle\langle r|\) and one common \(E_*\) is at least \(\hbar\max_j|\Omega_j|/2\). On a monotone window \(0\le \Omega_j t<\pi\) the outgoing population is \(d_j(t)=\sin^2(\Omega_jt/2)\) and the ready amplitude is \(\sqrt{1-d_j(t)}\), apart from the common energy phase. Conditioning on the ready register gives the required null state. This realizes the record statistics and the conditional amplitudes. Making the same instrument a physical single-event law still requires identifying which record physically actualizes and how a lasting record survives later access or reversal.

## Comparison with a published null-measurement experiment

Katz et al. prepared a phase qubit with a pulse that allowed \(|1\rangle\) to tunnel while leaving \(|0\rangle\) largely confined. They measured the state of the qubit when it remained in the well. Their Fig. 3A shows that the polar angle changes as the tunneling probability \(p\) increases. With \(d_0\simeq0\) and \(d_1=p\) the filter predicts \(\theta_{\rm null}=2\arctan[\sqrt{1-p}\tan(\theta_{\rm in}/2)]\); an unchanged null state has \(\theta_{\rm null}=\theta_{\rm in}\). [Katz et al., phase-qubit tomography, fig. 3A](https://doi.org/10.1126/science.1126475)

For a reproducible approximate readback, inspect the visible circle markers at \(p\gtrsim0.45\) on the \(\theta_{\rm in}/\pi=0.53\) series in the authors' [PDF](https://clelandlab.uchicago.edu/pdf/katz%20partial%20collapse%20science%202006.pdf). Page 1499 is the second PDF page. Render the rectangle \((34,452,294,585)\) at four pixels per point in top-left page coordinates. The script uses seven manually read centers and the axis ticks. Around \(p=0.82\), for example, the plotted null angle is about \(0.25\pi\), compared with \(0.28\pi\) for the coherent filter and \(0.53\pi\) for unchanged survival. Across those seven centers the approximate RMS angle discrepancies are \(0.030\pi\) for the filter and \(0.293\pi\) for unchanged survival. The strongest point deviates from the ideal filter by about \(0.067\pi\). These are graph estimates using the published central initial angle, with no raw data or precision fit. The measured interface establishes a state change on null readout in this apparatus. It leaves open whether a first detector click is a fundamental collapse event.

**Checks.** Run `python null_event_filter_check.py` with NumPy. Verified the exact steering difference on 384 seeded cases, the local marginal and order equalities on 240 entangled-state cases with independently random bases, and causal splitting of the calibrated event law on 216 more cases. The script reproduces the approximate figure readback.
