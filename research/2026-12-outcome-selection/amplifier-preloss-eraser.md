# Can the amplifier tell whether an early record escaped or became irreversible?

A qubit can write its $Z$ label into a microwave pulse. Amplifying and measuring the pulse's other quadrature makes the random phase of the qubit recoverable. Some phase remains missing. In the model below, a pulse leaking before the amplifier and an exact early projection can produce **the same complete state of the qubit and the field that reaches the amplifier**. Changing the amplifier gain or reversing that amplifier cannot identify which of the two happened. Collecting the lost upstream output changes what the experiment can decide.

I digitized Murch et al.'s conditional tomography of the amplified field. The measured transverse components rotate with the detected voltage while the population component stays near zero. The coherent amplitude of that rotation is about 0.53 in the plotted data, compared with 0.57 predicted from the paper's ordinary measurement and dephasing calibration. This establishes a physical phase tag in the received pulse. A gain sweep and upstream recovery are proposed extensions of that measurement. [Murch et al., Fig. 2](https://doi.org/10.1038/nature12539)

## What the amplifier can recover

Take a nondemolition interaction that sends the two $Z$ branches into coherent states $|\alpha\rangle$ and $|-\alpha\rangle$ of a known outgoing mode, with real $\alpha$. Their overlap is $e^{-d}$, where $d=2\alpha^2$. An inaccessible exact $Z$ projection on an input-independent fraction $f$ of trials multiplies the off-diagonal qubit block by $1-f=e^{-\chi}$. Assume this proposed projection commutes with the record write and does not change the branch-conditioned field dynamics. Use vacuum losses of transmissivity $\eta_1$ before the amplifier and $\eta_2$ afterward. The phase-sensitive amplifier amplifies the $P$ quadrature with power gain $G$ and compresses $X$, with $[X,P]=i$ and vacuum variance $1/2$. The branch displacement is along $X$.

The detector measures

$$
m=\sqrt{\eta_1\eta_2G}\,p_0+\sqrt{(1-\eta_1)\eta_2G}\,p_1+\sqrt{1-\eta_2}\,p_2 ,
$$

with independent vacuum quadratures $p_j$. The relative phase sensitivity to $p_0$ is $2\sqrt2\alpha$. Conditioning on $m$ gives variance $\tfrac12(1-\eta_{\rm eff})$ for $p_0$, where $\eta_{\rm eff}=\eta_1\eta_2 G/(\eta_2G+1-\eta_2)$. Subtracting the conditional mean phase yields

$$
\frac{V_{\rm rec}(G)}{V_{\rm base}}
   = e^{-\chi-d(1-\eta_{\rm eff})},
\qquad
\frac{V_{\rm raw}}{V_{\rm base}}=e^{-\chi-d}.
$$

Here $V_{\rm base}$ is the visibility of a matched sequence without the record write. $V_{\rm raw}$ ignores the field record and $V_{\rm rec}$ uses it. The result is optimal among measurements of the received mode followed by qubit phase correction. For the two pure field branches, the cross operator after discarding all loss ports has trace norm equal to the root fidelity of the two loss-port states. The complex phase attached to each outcome of a POVM makes a contraction, so the averaged phase-corrected coherence is at most that trace norm. The upstream loss-port overlap gives $e^{-(1-\eta_1)d}$. For the downstream loss port, the two states have the same $X$ variance $(\eta_2+(1-\eta_2)/G)/2$ and a squared $X$ separation $4d\eta_1(1-\eta_2)/G$. The equal-covariance Gaussian root fidelity then yields the additional factor $e^{-d\eta_1(1-\eta_2)/(\eta_2G+1-\eta_2)}$. The conjugate homodyne calculation attains their product. [Gaussian fidelity](https://doi.org/10.1103/PhysRevLett.115.260501)

## Why gain cannot locate the cause

Before amplification the available field states have displacements $\pm\sqrt{\eta_1}\alpha$. The joint qubit-field off-diagonal block has the form

$$
\rho_{01}\,e^{-\chi-(1-\eta_1)d}
|\sqrt{\eta_1}\alpha\rangle\langle-\sqrt{\eta_1}\alpha|.
$$

The diagonal blocks depend only on the accessible displacement. Therefore the entire available qubit-field channel, including an entangled reference, is fixed by $A=d\eta_1$ and $L=\chi+(1-\eta_1)d$. Every later operation on those outputs has the same input when $A,L$ match. Rescaling the emitted displacement and changing the unmeasured attenuation can exactly mimic changing the projection fraction.

In the ideal two-loss model, the gain dependence $r(G)=\ln[V_{\rm rec}(G)/V_{\rm raw}]=A G/(G+b)$ with $b=(1-\eta_2)/\eta_2$ calibrates the downstream noise penalty. For nonzero $A$ and $\eta_2$, $G/r(G)$ is a straight line in $G$. Together with $D=-\ln(V_{\rm raw}/V_{\rm base})=d+\chi$, this identifies $A,b$ and $D$. If $A\leq D$, the entire allowed interval $A\leq d\leq D$ is compatible with the same data by taking $\eta_1=A/d$ and $\chi=D-d$. The phase recovery alone permits at most $f=1-e^{-(D-A)}$ for the independent projection model. An independently calibrated emitted displacement or monitored upstream port is needed to separate its attenuation from a putative sharp event.

## Trace the output that was missing

In a calibrated two-port version, collect a fraction $q$ of the previously discarded upstream field and erase its phase tag together with the main port. Correct separately calibrated downstream noise. The residual log loss is then

$$
L(q)=\chi+(1-q)(1-\eta_1)d .
$$

The slope counts the contribution from the missing field. The residual at full collection is the putative extra dephasing under the model. Independent ordinary qubit dephasing and any further uncollected modes must also be accounted for before attributing that intercept to selection. For example, at $A=0.6,L(0)=0.4$ the receiver initially sees exactly the same state in three models: ordinary loss, an equal log-loss mixture of ordinary loss and projection, or projection alone. At 50% recapture the respective residuals are 0.2, 0.3 and 0.4. This test acts on the same original pulse and can be run with the extra port either retained or deliberately discarded.

## The measured phase tag

The checker reads the 38 vertices of each of the three measured polylines in Fig. 2d of the published PDF and excludes the 151-segment theory curves. It fits $X+iY$ to a complex offset plus a rotating term. The all-vertex amplitude is 0.530, with slope $21.03$ rad/V. The easier-to-read central region $|V_m|\leq0.11$ V gives 0.533 and slope $21.11$ rad/V. The central $Z$ RMS is 0.018 over these points. These are descriptive fits to reconstructed bin means. The shot counts per voltage bin are unavailable from the plotted traces.

In the paper's calibration $S=3.62$, $\eta=0.49$, $\tau=1.8\,\mu\mathrm{s}$ and $T_2^*=20\,\mu\mathrm{s}$. The expressions in the paper yield $d=S/(8\eta)$ and the bare exponential factor $e^{-\tau/T_2^*}$. They predict a phase-corrected amplitude of 0.571 and an unconditioned amplitude of 0.363. Attributing the full difference between 0.571 and the measured central 0.533 to an extra constant multiplier would give roughly 7%. This is a sensitivity calculation using central values and cannot identify an additional process. The published experiment phase-tags an output at one configured amplification. It neither collects the missing upstream field nor separates every contribution to the residual.

Run `python amplifier_preloss_eraser_check.py path/to/paper.pdf` using NumPy, SciPy and PyMuPDF. Download the [mirrored Nature PDF](https://www2.unifap.br/rsmatos/files/2013/10/Observingsinglequantumrajectoriesoasuperconductingquantum-bit.pdf). The checker verifies its hash, calibrates the plotted axes, compares the Gaussian loss and recovery formulas, and constructs identical qubit-field matrices for the three examples.
