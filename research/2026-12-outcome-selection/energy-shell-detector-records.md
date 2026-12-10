# What must a prepared memory supply for an energy-conserving click?

**Result.** An interaction with a passive equilibrium memory can erase source interference while leaving no readable outcome in that memory. An energy-conserving controlled interaction can make an exact record if the prepared memory has enough unoccupied states at the same energy. Its maximum probability of giving an exact answer depends on the rank and spectrum in each energy sector. An initially full-rank memory can give a highly reliable guess but has zero probability of an error-free declaration, even if it is allowed to report an inconclusive result. The calculation supplies the maximal success probability of a physical record stage and, when repeated with fresh memories, a first-label law.

## 1. The detector stage and what counts as a record

Let \(\{P_j\}_{j=1}^K\) be the proposed outcome sectors of the measured system, with \(K\ge2\). They commute with its Hamiltonian \(H_S\). An accessible detector memory \(D\), including any part of the environment available to the readout, has Hamiltonian \(H_D\). Prepare it independently in a stationary state \(\sigma\), with \([\sigma,H_D]=0\). This memory can have coherence within a degenerate energy sector. The copy interaction is
\[
U=\sum_{j=1}^K P_j\otimes U_j,\qquad [U_j,H_D]=0 .
\]
It preserves the source sector and the energy of both the source and the memory. There is no transfer of an energy quantum from the source in this model. If the measured basis mixes source energies, the [finite phase-reference calculation](finite-phase-reference-outcomes.md) applies to a different interaction. A destructive source-to-memory swap is also a different process.

A certain source label \(j\) produces memory state \(\sigma_j=U_j\sigma U_j^\dagger\). A decoder acting on that memory has either \(K\) guesses, or exact labels and an inconclusive result. An exact label must have zero probability on each different source sector. These criteria concern the physical distinguishability of records under the specified dynamics. They separate the creation of a distinguishable record from postulating that a single record becomes actual.

For a Gibbs memory, each \(\sigma_j=\sigma\), so the full memory holds no information about \(j\). This follows directly from \(U_j\) commuting with \(H_D\), regardless of the number of bath degrees of freedom in the finite model. Including a previously correlated external system or an initially prepared memory resource changes the input state whose distinguishability must be tested. General thermally implemented measurements can also trade information for disturbance of the source. [Mohammady, thermodynamically free quantum measurements](https://doi.org/10.1088/1751-8121/acad4a). [Guryanova, Friis and Huber, finite-resource limits on projective measurements](https://doi.org/10.22331/q-2020-01-13-222).

The \(\sigma_j\) have the same distribution of energy outcomes as \(\sigma\) under every branch. Only the states inside a degenerate sector can carry a record. Write \(w_E\) for the probability of an energy sector, \(d\) for its dimension, and \(p_1\ge\cdots\ge p_d\) for the eigenvalues of its normalized state. Let \(r\) denote the rank. Define the piecewise-linear top-weight function \(F(x)=\sum_{i\le\lfloor x\rfloor}p_i+(x-\lfloor x\rfloor)p_{\lfloor x\rfloor+1}\), with the last term absent at \(x=d\). The following probabilities apply within one occupied sector with equal prior labels. Since the \(\sigma_j\) are block diagonal and the weights \(w_E\) are independent of \(j\), the optimal average probabilities for the full memory are the sums of the sector values weighted by \(w_E\). Pinching the decoder into the energy sectors preserves all such probabilities. The sector-wise readout can therefore use only a compatible energy measurement and operations inside each degenerate block.

## 2. Optimal always-answer and exact records

**Always answer.** The exact optimum correct-label probability is
\[
P_{\rm guess}^{\max}=F(d/K).
\tag{1}
\]
For any effect \(M_j\), \(0\le M_j\le I\). Given \(m_j=\operatorname{tr}M_j\), the maximum possible overlap with a state of this spectrum is bounded by assigning the trace of \(M_j\) to the largest eigenvalues, so \(\operatorname{tr}(M_j\sigma_j)\le F(m_j)\). The average obeys (1) by concavity and \(\sum_jm_j=d\). To attain it put \(a=\lfloor d/K\rfloor\), \(b=d-Ka\). Give each \(M_j\) unit weight on its own \(a\)-dimensional subspace. If \(b>0\), take \(K\) unit Fourier frame vectors in the remaining \(b\) dimensions, \(v_{j,\ell}=e^{2\pi ij\ell/K}/\sqrt b\). Add the effect \((b/K)|v_j\rangle\langle v_j|\) to \(M_j\). These effects sum to identity. Align the state's \(a\) largest eigenvalues with the private subspace and the next one with \(v_j\). The rotations required are inside one energy sector. A Gibbs block has \(p_i=1/d\), so equation (1) gives exactly blind guessing, \(1/K\).

**Give an exact answer or say inconclusive.** The maximum average conclusive probability is
\[
Q=\min\!\left(Kr,\left\lfloor\frac{K(d-r)}{K-1}\right\rfloor\right),\qquad
P_{\rm exact}^{\max}=F(Q/K).
\tag{2}
\]
Here \(Q\) counts how many independent support dimensions can be reserved for exclusive label effects across the \(K\) possible memory states. General methods for mixed-state discrimination take the encoded states as fixed. In (2) the encodings and the decoder can both be chosen, subject to the fixed spectrum. [Unambiguous mixed-state discrimination](https://arxiv.org/abs/0807.3923).

For the proof let \(S_j\) be the support of the memory state for label \(j\), and define
\[
k_j=r-\dim\!\left(S_j\cap\sum_{i\ne j}S_i\right).
\]
A positive exact-label effect vanishes on the other supports. Its compression to \(S_j\) has rank at most \(k_j\) and operator norm at most one, so success on label \(j\) is at most \(F(k_j)\). Choose a complement \(V_i\subset S_i\) to the intersection used to define \(k_i\). For each fixed \(j\), the spaces \(V_i\) with \(i\ne j\) are linearly independent modulo \(S_j\). Indeed, if a sum of one vector from each \(V_i\) lies in \(S_j\), isolating any one vector puts it in the sum of the other supports. Its defining complement then forces it to vanish. This gives \(\sum_{i\ne j}k_i\le d-r\) for every \(j\). With \(q_{\rm slots}=\sum_i k_i\), we have \(q_{\rm slots}\le Kr\) and \(q_{\rm slots}-\lfloor q_{\rm slots}/K\rfloor\le d-r\). Therefore \(q_{\rm slots}\le Q\), and concavity establishes (2).

To attain the bound choose the \(k_j\) as balanced integers summing to \(Q\). Give label \(j\) a private orthogonal subspace of dimension \(k_j\), occupied by its largest eigenvalues. Put the remaining \(r-k_j\) eigenvectors into a common subspace of dimension \(r-\min_j k_j\). The private subspaces and the common subspace fit by the same dimension inequality. Read a private subspace as an exact label and report the common subspace as inconclusive. The average then equals \(F(Q/K)\). The best worst-case success within a fixed single-sector code is \(F(\min\{r,\lfloor(d-r)/(K-1)\rfloor\})\): to attain it allocate that many private dimensions to every label. To see optimality, take the smallest \(k_j\) and use \((K-1)\min_i k_i\le d-r\). A uniformly randomized label permutation, known to the controller and decoder, can attain the larger average probability equally for every label. A maximally mixed energy-degenerate seed retained as an accessible register is one way to implement the permutation without adding a pure seed.

Several consequences are immediate. A full-rank memory has \(P_{\rm exact}^{\max}=0\) even with a decoder that is free to say inconclusive. All \(K\) labels can be exactly recognized on every trial if and only if \(d\ge Kr\). For some rank-deficient memories one exact label is possible in a fixed code while the others can never be announced in that code. The randomized protocol can then share the successful trials among all labels.

| Sector dimension | Labels | Nonzero eigenvalues | Optimal guess | Optimal exact declaration |
| ---: | ---: | --- | ---: | ---: |
| 2 | 2 | 1 | 100% | 100% |
| 2 | 2 | 0.99, 0.01 | 99% | 0 |
| 2 | 2 | 0.5, 0.5 | 50% | 0 |
| 5 | 3 | 0.6, 0.4 | 86.67% | 73.33% |
| 5 | 3 | 0.4, 0.3, 0.2, 0.1 | 60% | 13.33% |
| 8 | 4 | 0.7, 0.3 | 100% | 100% |

The [reproduction script](energy_shell_memory_check.py) checks 320 seeded spectra and encodings and enumerates 220 full integer allocation problems. The constructive probabilities agreed within \(3.4\times10^{-16}\). Independent numerical optimizations over decoders for 42 seeded noncommuting encodings gave no excess over either upper bound within solver tolerance. The exact-decoding optimization was constrained to the kernel of the other encoded states. Solvers can be marginal near degenerate boundaries, so the algebraic support argument and explicit attaining operations supply the proofs.

## 3. Turning the memory into one timed label

The system instrument for a successful flag \(j\) is \(q_j P_j\rho P_j\), where \(q_j=\operatorname{tr}(M_j\sigma_j)\). For the branch pair \(k,\ell\), the coefficient that survives this flag is \(\operatorname{tr}(M_jU_k\sigma U_\ell^\dagger)\). This matrix of coefficients is positive by its Gram representation. A zero diagonal for any \(k\ne j\) forces its corresponding off-diagonal coefficients to vanish. Thus on a successful flag, the conditional source state is supported in the declared sector. The proof applies to degenerate source sectors and preserves the state inside the declared sector.

With the fair protocol \(q_j=q\) for each sector, and fresh memories at Poisson trial rate \(\nu\), the first exact flag has
\[
\Pr(T_{\rm flag}>t)=e^{-\nu q t},\qquad
\Pr(T_{\rm flag}\le t,J=j)=
\operatorname{tr}(P_j\rho)\big(1-e^{-\nu q t}\big).
\tag{3}
\]
The trial clock here is an imposed physical arrival process for independent memory probes. Between trials each branch weight must remain constant. A failed attempt leaves those weights unchanged because the failure probability is the same for every branch. For allowed architectures above, (2) bounds \(q\) per fresh memory. This connects available low-entropy memory directly to the attainable rate of exact Born-weighted detector records. The stochastic premise for one actual flag is still an input. The coherent controlled interaction gives the same instrument when its memory is later read.

For comparison, if a full-rank sector has largest and smallest eigenvalues \(p_{\max},p_{\min}>0\), a declaration chosen after seeing any nonzero effect has conditional error probability at least
\[
\frac{(K-1)p_{\min}}{p_{\max}+(K-1)p_{\min}}
\]
under equal priors. Its overlap with the stated label is at most \(p_{\max}\operatorname{tr}M\), while each other overlap is at least \(p_{\min}\operatorname{tr}M\). Even extremely rare reported outcomes cannot become exact in this model. The binary two-dimensional example at 99% memory polarization attains this nonzero error bound.

Since every \(U_j\) commutes with the Gibbs reference \(\gamma_D\), the preparation's relative entropy \(D(\sigma\|\gamma_D)\) equals
\[
D(\bar\sigma\|\gamma_D)+\frac1K\sum_j D(\sigma_j\|\bar\sigma),
\qquad \bar\sigma=\frac1K\sum_j\sigma_j .
\]
The second term is the Holevo information and upper-bounds the mutual information of any decoder. For an exact-label probability \(q\), the outcome gives all \(\log K\) nats on conclusive runs and at most \(\log K\) nats of remaining uncertainty on inconclusive runs. Hence the memory free-energy excess satisfies \(\Delta F\ge k_BT\,q\log K\) relative to the Gibbs state at the same bath temperature. This is a bound on the preparation resource. It does not include the electronics or a finite-time reset cost. In the binary degenerate sector, a 99/1 preparation has free-energy excess \(0.6371\,k_BT\) relative to equal populations at that temperature.

## 4. A detector control with the same energy and the same lost interference

A binary memory can be represented by one photon in two resonant storage modes. Let \(|0_D\rangle,|1_D\rangle\) denote the two locations of the photon and let \(Z_D\) be their relative phase flip. Use \(U_0=I\), \(U_1=Z_D\) and the two preparations below. In the ideal resonant model they have identical full energy distributions and identical rail populations.

| Ready memory | Conditional records after the interaction | Optimal correct label |
| --- | --- | ---: |
| \(|+\rangle_D=(|0_D\rangle+|1_D\rangle)/\sqrt2\) | \(|+\rangle_D,|-\rangle_D\) | 100% |
| \(I_D/2\) in the same energy sector | \(I_D/2,I_D/2\) | 50% |

Both runs give zero source coherence when the memory is ignored, because \(\operatorname{tr}(\sigma Z_D)=0\) in both preparations. Reversing the controlled phase restores the source and an isolated reference to their original entangled state in both cases. Direct matrix propagation verified Bell recovery with unit fidelity after the inverse and Bell fidelity \(1/2\) before the inverse. The distinction lies in what the memory can tell us before reversing it. Mere loss of interference does not separate the two preparations.

Program the late choice between memory readout and inverse evolution while keeping the source preparation and first interaction the same. On readout runs use definite inputs to verify the full record confusion matrix, including failed attempts. On echo runs do not export an earlier copy and use a reference to check the returned coherence. In the prepared-memory arm, a sharp extra selection before the inverse would remove the entanglement on the selected trials. In the equilibrium-memory arm, the same dephasing with no readable record makes it possible to test a trigger claimed to follow only the conserved energy or the initial ensemble's loss of interference. Conditional gates and logical erasure readout have been demonstrated in bosonic circuits. Exact resonance, switchable energy-preserving coupling and isolation of the echo are assumptions of this proposed control, and any pumps that supply energy must be included in a hardware energy audit. [Chou et al. on bosonic dual-rail readout](https://doi.org/10.1038/s41567-024-02539-4). [Mehta et al. on an entangling gate for dual-rail erasure qubits](https://doi.org/10.1038/s41586-026-10822-y).

This construction specifies a physical requirement for an exact nondestructive detector record at fixed energy: the accessible memory needs enough prepared support imbalance inside its energy sectors. It cannot obtain that resource by acting on passive equilibrium noise alone. A claimed physical selector still needs to specify the event that turns the available distinguishable record into one actual label, and an intervention that distinguishes its event dynamics from the coherent copy and reversal.
