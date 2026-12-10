# Does a bright signal or a threshold click make an outcome final?

**Result.** Lvovsky et al. recovered entanglement after reversing a displacement to about \(1.6\times10^8\) photons in one optical mode. This rules out compulsory destruction of that entanglement at the brightness used in the preparation. A different question is what happens after a threshold detector has issued a bit. For the displaced optical states, a detector that measures only the threshold can preserve entanglement, while one that also records the exact photon number destroys it on the accessible optical modes. The public threshold probabilities are identical on every input. In the bright limit, the detector that keeps only the threshold bit can restore the original Bell pair on about \(20.2\%\) of trials while keeping that bit.

## 1. What has already been reversed in the laboratory?

[Lvovsky et al.](https://doi.org/10.1038/nphys2682) split a heralded photon between two optical modes \(A,B\). They superimposed a strong coherent field on mode \(B\) using an asymmetric beam splitter. In the ideal displacement description the encoded states are \(V|0\rangle=D(\alpha)|0\rangle\) and \(V|1\rangle=D(\alpha)|1\rangle\), with \(N=|\alpha|^2\). The authors measured branch-dependent photon-number statistics in one configuration. In a separate configuration, they applied the inverse displacement before tomography and found that the original entanglement had survived. Their Methods give \(N\simeq1.6\times10^8\) for the displacement and show that it is present in the common part of both configurations. [Bruno et al.](https://doi.org/10.1038/nphys2681) used a related preparation with independent single-photon detection and saw entanglement after displacements to more than 500 photons. These are coherent optical processes. They do not imitate a silicon avalanche or determine what happens after a destructive photon detector absorbs the pulse.

A direct bound comes from the witness used in [Lvovsky et al., Fig. 3(b)](https://arxiv.org/pdf/1212.3713#page=7):

\[
W(\rho)=2\left[|\rho_{01,10}|-\sqrt{\rho_{00,00}\rho_{11,11}}\right]_+ .
\]

Here the subscripts are measured photon numbers of \(A,B\). For a positive state, \(0\le W\le\operatorname{tr}\rho\): positivity gives \(2|\rho_{01,10}|\le \rho_{01,01}+\rho_{10,10}\). For every separable state, \(W=0\), by the \((00,11)\) principal minor after partial transpose. This remains true even if there is population outside the displayed four Fock configurations. The witness is convex and positively homogeneous. If fraction \(q\) of the tomographed ensemble experienced a physical event that destroyed all entanglement across the two laboratories, and later operations are local, that component is separable at readout and \(W\le1-q\).

The rightmost no-extra-attenuation point in the arXiv figure gives \(W\simeq0.426\) by reading its PDF vector coordinates. The left ticks at \(W=0,0.1,\ldots,0.5\) have vertical coordinates approximately \(189.918,174.764,159.619,144.464,129.310,114.165\) points. The rightmost marker is centered at \(125.367\) points. Allowing the caption's \(1.2\%\) weight outside the plotted block, even if the graph normalized that block to one, gives \(W\simeq0.421\) on the larger space. The graph-based bound is therefore \(q\lesssim0.58\) for the tomographic ensemble. It is a point estimate from the plot with the published tomography calibration, with no confidence limit inferred from raw shots. Preparation and readout loss can weaken this bound. Entanglement alone does not exclude triggers specific to absorption, electrical gain, or a permanent material record.

In this experiment common optical energy and information about the original alternative are distinct physical variables. Under ordinary pure loss with transmissivity \(\eta\), displacement covariance is exact:

\[
D(-\sqrt\eta\,\alpha)\,\mathcal L_\eta[D(\alpha)\rho D^\dagger(\alpha)]\,
D^\dagger(-\sqrt\eta\,\alpha)=\mathcal L_\eta[\rho].
\]

The beam splitter sends a common displacement into both output ports, so discarding the loss port makes any logical information carried there inaccessible. The common carrier cancels from the surviving logical state after undisplacement. This is a control for pure loss, distinct from phase noise. Phase fluctuations on a bright displacement can produce a large residual displacement after the reversal. The experiments calibrate ordinary optical effects; the brightness alone does not specify an irreversible operation.

## 2. One public bit, two physical measurements

Use the ideal code \(V\) with a protected reference and the Bell state \((|0_R\rangle V|0\rangle+|1_R\rangle V|1\rangle)/\sqrt2\). Relabeling the undisplaced reference by a local bit flip gives the same entanglement convention as in §1. At a chosen deadline the public bit is \(H\) for photon number \(n>k\), \(L\) for \(n\le k\). Let \(b_y\) be the set of photon numbers for bit \(y\), and \(\Pi_y=\sum_{n\in b_y}|n\rangle\langle n|\).

Consider two detector couplings.

- A threshold-only meter records a bit by coupling the bin projectors to a two-state memory, for example with \(\Pi_L\otimes I+\Pi_H\otimes X\) on a memory initialized to \(L\). It reports \(y\) and gives the optical operation \(\rho\mapsto\Pi_y\rho\Pi_y\). Coherences between different photon numbers in the same bin survive.
- An exact-number meter puts each \(n\) into a distinct orthogonal memory state but sends the same public bit \(y\). When the number memory is unavailable the operation is \(\rho\mapsto\sum_{n\in b_y}|n\rangle\langle n|\rho|n\rangle\langle n|\). Each number-conditioned operator has rank one. For every bit the accessible state is a sum of products with the reference and contains no entanglement. Destructive absorption with a sufficiently resolving environment can realize this kind of loss even when electronics reports a single threshold decision.

Both operations have effect \(\Pi_y\) and identical public output frequencies. They differ in how much information was physically copied beyond what the bit contains. These are quantum instruments for a real record. They do not derive from the unitary couplings alone the premise that precisely one outcome is actual.

## 3. How much can be recovered with the bit still written down?

Compress the threshold projector to the logical input qubit: \(G_y=V^\dagger\Pi_y V\). For a bit in the threshold-only instrument the unnormalized joint state is pure, with reduced reference matrix \(G_y^{\mathsf T}/2\). The bit probability is \(\operatorname{tr}G_y/2\), and the concurrence on the associated pure two-dimensional support is \(2\sqrt{\det G_y}/\operatorname{tr}G_y\). If \(G_y\) is positive definite, a heralded local inverse can restore the original Bell pair while leaving the bit in its memory.

To calculate the best reversal, let \(A_y=\Pi_y V\). A successful local operator \(R_y\) is \(\sqrt{\lambda_{\min}(G_y)}\,G_y^{-1}A_y^\dagger\); its norm is at most one and \(R_y A_y=\sqrt{\lambda_{\min}(G_y)}I\). If several operators are accepted as successful, each composition with \(A_y\) must be proportional to the identity to restore all logical inputs. Their probabilities sum to at most \(\lambda_{\min}(G_y)\) before conditioning on the bit, from \(\sum R^\dagger R\le I\). Summing over bits yields the optimal exact recovery probability \(\lambda_{\min}(G_H)+\lambda_{\min}(G_L)\) on original trials. The fine meter has zero chance of locally restoring the Bell pair after its number memory escapes. Reversing a filter in this sense follows the general measurement-reversal argument of [Korotkov and Jordan](https://doi.org/10.1103/PhysRevLett.97.166805).

For real \(\alpha>0\) the number amplitudes of the two encoded basis vectors are \(p_n^{1/2}\) and \(p_n^{1/2}(n-N)/\sqrt N\), with \(p_n\) the Poisson probabilities at mean \(N\). Hence \(G_H\) is the tail average of \(\begin{psmallmatrix}1&z\\z&z^2\end{psmallmatrix}\) with \(z=(n-N)/\sqrt N\). Using \(np_n=Np_{n-1}\) gives the exact expression

\[
G_H=
\begin{pmatrix}
s & \sqrt N\,p_k\\
\sqrt N\,p_k & s+(k+1-N)p_k
\end{pmatrix},\qquad
s=\Pr(n>k),\qquad G_L=I-G_H .
\]

For \(k=\lfloor N\rfloor\) and large \(N\), both diagonal entries tend to \(1/2\), and the off-diagonal tends to \(1/\sqrt{2\pi}\). With equally likely encoded \(X\)-basis inputs \(V(|0\rangle\pm|1\rangle)/\sqrt2\), guessing \({+}\) on \(H\) and \({-}\) on \(L\) is right with probability \(1/2+(G_H)_{01}\). This reproduces the paper's ideal single-shot discrimination limit of about \(89.9\%\). It uses an ideal number threshold, while the actual report's experimental preparation, balanced detector and conditioning gave about \(68\%\) discrimination in a separate run. The recovery probabilities below are predictions for the ideal bit meter and are not measured in either optical experiment.

| Mean displacement photons | Correct guess from bit | Concurrence after \(L,H\) | Exact Bell recovery, all trials |
|---:|---:|---:|---:|
| 4 | 0.89073 | 0.65194, 0.51190 | 0.19448 |
| 500 | 0.89888 | 0.60891, 0.59635 | 0.20205 |
| \(1.6\times10^8\) | 0.89894 | 0.60282, 0.60280 | 0.20212 |
| Bright limit | 0.89894 | 0.60281, 0.60281 | 0.20212 |

The same click can carry strong evidence for an alternative in both devices. In the threshold-only version it leaves part of the original entanglement, while the inaccessible exact-number record makes the optical state separable in the other version.

## 4. A detector test with the bit held fixed

A finite-range version can start with a cavity entangled with a protected qubit, displace the cavity by \(\alpha=2\), and use the bin \(n>4\). A number-selective control maps the threshold to a measured ancilla with a common phase within each bin. Once the bit is written, choose whether an additional meter resolves the photon number. Either choice leaves that bit's frequencies fixed in the ideal model. [Curtis et al.](https://doi.org/10.1103/PhysRevA.103.023705) demonstrated readout of programmable number bits up to 15 microwave photons. The ideal Bell-input overflow for the proposed displacement above 15 is \(9.5\times10^{-5}\), calculated from the trace of the tail effect. This is a starting point for choosing a resolved range, not a fidelity prediction for that apparatus.

Calibrate the two bit effects on four logical qubit inputs to catch mismatched probabilities, and separately calibrate phase variation within each bin, cavity loss, ancilla assignment, and any loss of the protected reference. Keep all trial counts, including failed reversals and overflow. In the ideal threshold-only setting the recovery prediction is \(19.45\%\) on original trials, with Bell fidelity one on the successful group. With the inaccessible exact-number record, every locally accepted group has Bell fidelity at most \(1/2\). Reporting the success-weighted Bell witness tests this distinction without attributing the rejected trials to the surviving group.

If the threshold bit itself forces a sharp irreversible choice of the original logical alternative, there can be no restored entanglement even in the threshold-only arm. Ordinary record dynamics predicts that the recoverable coherence depends on the coupling to additional degrees of freedom after the bit is produced. This comparison would locate where the original coherence becomes inaccessible. Establishing that a particular coupling causes a fundamental selection would require an additional observable or prediction that separates it from ordinary entanglement and loss.

### Checks

The exact tail matrices matched direct Fock probability sums for 180 seeded pairs of displacement and threshold to \(1.4\times10^{-13}\) per entry. Direct oscillator exponentials at mean displacements \(1.5,4,7.2\) checked both bit probabilities, the retained negativity for a coarse record, separability for the fine record, and the inverse contraction on both bins. The optical witness was read from vector markers and ticks in the published preprint figure. The cavity comparison is a calculated experimental proposal.
