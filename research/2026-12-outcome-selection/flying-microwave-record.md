# Does a reflected microwave pulse already hold a definite qubit outcome?

A microwave pulse can leave a dispersive detector and still be entangled with the qubit. This is stronger than recovering phase using a classical record alone. It means the detected pulse carried a quantum correlation that a completed choice of the qubit's energy state would erase in this interaction. The published joint tomography bounds how often that earlier choice could have taken place. A direct two-setting test can check the same stage without modeling the amplified histograms as tomography. [Traveling microwave experiment](https://doi.org/10.1126/sciadv.abn1778)

## What the emitted pulse already tells us

In Wang et al., a cavity reflects incident coherent pulses. The qubit shifts the cavity resonance, giving different reflected phases for the two energy eigenstates. The authors reconstructed the joint qubit and field state from qubit rotations and field quadrature measurements. For one and two reflected pulses, respectively, the reconstructed qubit–field negativities were $0.192\pm0.014$ and $0.135\pm0.010$. Figure 4 gives these hybrid states before conditioning the field on a final qubit result. The source analysis calibrates amplifier noise when estimating the incoming mode state. [Figure 4 and tomography](https://pmc.ncbi.nlm.nih.gov/articles/PMC8916730/)

Suppose a sharp energy outcome occurs in a fraction $p$ of runs at or before the tested reflection stage. In that branch the qubit is in a definite energy eigenstate. Subsequent state-preserving reflections can write that label onto additional pulses while leaving the qubit–field state separable. Local processing on either side preserves separability. This applies to branches chosen according to their path or previous apparatus history, as long as the tested branch really has the fixed label and no later interaction generates fresh qubit–field entanglement. Consider an unconditioned two-level qubit model, so leakage cannot act as a selective filter. The qubit's entanglement negativity with any field is at most $1/2$, the maximal product of its two Schmidt coefficients for pure states. The trace norm gives convexity for mixtures. Therefore $N_{\rm measured}\le(1-p)/2$. The reported point values imply $p\le0.616$ with one pulse and $p\le0.730$ with two. They bound a compulsory outcome during the studied qubit–field interaction. Their precision inherits the published tomography and calibration. A statistical exclusion would require uncertainties propagated through the reconstruction.

## A test using one label readout and one phase readout

Recenter the two coherent field alternatives to $|\alpha\rangle$ and $|-\alpha\rangle$, with $\alpha$ real after a common phase shift. Write the joint qubit and accessible field state as

$$
\rho=\tfrac12\bigl(|0,\alpha\rangle\langle0,\alpha|+|1,-\alpha\rangle\langle1,-\alpha|
+c|0,\alpha\rangle\langle1,-\alpha|+c|1,-\alpha\rangle\langle0,\alpha|\bigr)
$$

with $0\le c\le1$ after absorbing an overall phase. In the ideal linear loss model, define $D$ as half the integrated squared difference of the two full output field amplitudes, including the lost ports. If a fraction $\eta$ of this norm reaches the field analyzer, the accessible branch overlap is $s=e^{-\eta D}$, and $2\alpha^2=\eta D$. The complement gives $c=g e^{-(1-\eta)D}$, with $g$ a remaining coherence factor. This factor can include independent qubit dephasing, or the survival factor of an independent additional sharp-projection process. A fit to $g$ alone does not identify its origin.

Measure either field quadrature $x=(a+a^\dagger)/\sqrt2$ or $p_f=(a-a^\dagger)/(i\sqrt2)$. For $x$, use the sign of the result as the binary output. The vacuum variance is $1/2$, so the $Z$-qubit correlation is $A=\operatorname{erf}(\sqrt{\eta D})$. In the other setting use the sign of $\cos(2\sqrt2\,\alpha p_f)$ as the binary output. The conjugate-quadrature distributions have the same modulus on both branches and their relative phase is $2\sqrt2\,\alpha p_f$, up to a deterministic calibration phase. The $X$-qubit correlation is $B=cJ(2\sqrt{\eta D})$, where

$$
J(k)=\frac{1}{\sqrt\pi}\int_{-\infty}^{\infty}e^{-p_f^2}|\cos(kp_f)|\,dp_f
=\frac{2}{\pi}+\frac{4}{\pi}\sum_{j\ge1}
\frac{(-1)^{j+1}e^{-j^2 k^2}}{4j^2-1}.
$$

Choose the two qubit axes $Z\cos\theta\pm X\sin\theta$. Then the Clauser–Horne–Shimony–Holt (CHSH) score from the four joint correlations is $2(A\cos\theta+B\sin\theta)$, which reaches $2\sqrt{A^2+B^2}$. Include every pulse and assign a binary outcome on each side without heralds. If the setting choices are independent of the earlier event, and the two analyzers act locally on their respective systems after the last tested interaction, a completed choice branch contributes at most 2. A measured score $S>2$ gives $p\le(2\sqrt2-S)/(2\sqrt2-2)$ even for a history-dependent choice. Isolation or timing is required to justify the local analyzer model. The published tomography did not implement this direct test. [Optical hybrid CHSH tests](https://arxiv.org/abs/2406.04736)

There is an exact collection limit even with more general field measurements. If a collection channel is pure loss with $\eta\le1/2$, a passive splitter can give two outputs each of transmission $\eta$. The two reduced qubit–field states are identical. The two possible field measurements can then be performed on separate outputs, yielding a joint pair of preassigned field outcomes and the conditional qubit state. These local responses reproduce the experiment's two-setting correlations. Thus two field settings on the unconditional collected mode cannot beat 2 at or below half collection. Inferring a source state by calibrating noisy detection remains a different experiment from this direct score.

## What the published hardware can support

The reflected amplitude difference in a linear cavity with one external port is proportional to $\sqrt{\kappa_r}$ times the intracavity difference. The prompt reflection is common to the two qubit labels. The corresponding loss-port difference is proportional to $\sqrt{\kappa_i}$ times the same intracavity difference. After the cavity empties, the collected fraction before line losses is therefore $\kappa_r/(\kappa_r+\kappa_i)$. With the published rates $\kappa_r/(2\pi)=2.23$ MHz and $\kappa_i/(2\pi)=0.22$ MHz this gives 0.9102. This is a model of the cavity output. The noisy amplification used for the reported tomography does not establish that a direct phase-sensitive measurement collects this fraction. [Published device parameters](https://pmc.ncbi.nlm.nih.gov/articles/PMC8916730/)

A receiver that coherently captures the field can also work in the two-dimensional span of the output alternatives. In the orthogonal even and odd state basis of that span, the nonzero singular values of the qubit–field correlation matrix are $\sqrt{1-s^2}$, $c$, and $c\sqrt{1-s^2}$. This follows by writing $|\pm\alpha\rangle=\sqrt{(1+s)/2}|{\rm even}\rangle\pm\sqrt{(1-s)/2}|{\rm odd}\rangle$. The ideal field measurements are the coherent-state discrimination observable and the parity observable on this span. The optimum CHSH score is $2\sqrt{1-s^2+c^2}$. This receiver could use an independently calibrated coherent capture and cat-subspace analysis. [Two-qubit CHSH criterion](https://doi.org/10.1016/0375-9601(95)00214-N), [microwave cavity cat-state Bell readout](https://doi.org/10.1038/ncomms9970), [coherent microwave capture](https://doi.org/10.1038/s41586-018-0195-y)

For an illustrative follow-up, use $g=0.90$ and a qubit readout contrast of 0.94 multiplying both correlations, corresponding to 97% symmetric assignment accuracy. Multiply each hypothetical downstream efficiency by the 0.9102 cavity escape fraction. The predicted scores below maximize over the source pulse separation $D$ separately for the two analyzers. These are instrument targets, with the remaining phase factor treated as fixed over the compared pulse strengths.

| Downstream efficiency | Total collection | Homodyne score | Ideal measurements in captured field span |
|---:|---:|---:|---:|
| 90% | 0.819 | 1.935 | 2.215 |
| 95% | 0.865 | 1.973 | 2.276 |
| 98% | 0.892 | 1.999 | 2.316 |
| 100% | 0.910 | 2.019 | 2.343 |

At 95% downstream efficiency, the modeled separation for the captured-field optimum is $D\simeq1.42$, while the homodyne result is optimized near $D\simeq3.16$. Making the pulse brighter improves identification of the qubit state but also enlarges the copy in the unmonitored port. A coherent receiver is more tolerant of this tradeoff than the specified sign-binned homodyne measurements. An experiment can route the same pulse after it escapes either to the quantum receiver or to a candidate irreversible stage. The post-stage test requires quantum access to its outgoing carrier and no later coupling back to the qubit. A positive witness at a given cut constrains earlier sharp selection. A lost witness also admits ordinary leakage, so the independent rejected-port calibration is needed to attribute that loss to any additional mechanism. [Calibrated field recovery](homodyne-record-recovery.md)

Run `python flying_microwave_record_check.py` with NumPy and SciPy. The verifier checks the score and negativity formulas using the explicit bipartite density matrix, checks the homodyne integral independently of its series, and computes the pulse-strength optima.

The [Josephson amplifier analysis](microwave-pair-commitment.md) moves the test downstream into pair production and constraints on a completed photon-count record.
