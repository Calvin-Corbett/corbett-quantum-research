# How much of an outcome can a gravity signal record?

**Result.** Suppose the noise in a Diósi–Penrose model is a real continuous mass-density record that an ideal reader can sample in some spatial modes. That assumption gives a precise probability law for the reader, including its best possible latch time at a specified error. For a closed detector with the same total mass and center of mass in both branches, the useful long-wavelength information usually scales as the fifth power of the accessible spatial cutoff. A mirror-recoiling detector with the same quadrupole in both branches has a seventh-power suppression. A finite confidence latch on this classical Gaussian signal cannot read a perfectly certain label and can even bias the outcome frequencies.

## 1. Which meaning of gravity as a record?

The [previous gravity calculation](gravity-noise-and-one-outcome.md) studied the Diósi–Penrose averaged dephasing and distinguished it from an independent exact click. The proposal here is that the fluctuating gravitational signal itself is a readable record of the mass distribution. We model that as ideal access to the real Gaussian monitoring signal compatible with the Diósi–Penrose dephasing kernel. A random Newtonian potential acting as a Hamiltonian supplies a distinct representation of the same averaged dephasing, with conditional phases and unchanged branch weights. The real monitoring signal is a stronger physical hypothesis. Tilloy and Diósi treat spontaneous mass-density monitoring as an input and use its signal to source a gravitational potential. The [earlier repo feedback audit](../2026-09-catalog/artifacts/gravity-feedback-audit/gravity_feedback_audit.md) distinguishes the resulting gravitational force from the rule that supplies the record. [Tilloy and Diósi, stochastic semiclassical gravity](https://doi.org/10.1103/PhysRevD.93.024026). [Bauer, Benoist and Bernard, continuous limits of nondemolition measurements](https://arxiv.org/abs/1206.6045).

Use two quasistatic orthogonal pointer alternatives with mass profiles $\mu_0,\mu_1$, including recoil where specified. Suppose an ideal observer receives only spatial Fourier modes $|k|\le K$ of a field record. This is an assumed mode restriction, not a model of a particular gravitational sensor or of its distance from the detector. The complete field could contain finer information, while the observer has access only to long wavelengths. Use the Fourier convention $\widehat\mu(k)=\int e^{-ik\cdot x}\mu(x)d^3x$. In the Diósi–Penrose normalization of the preceding note, the contribution of the retained modes to pairwise dephasing is
$$
 \Gamma_K=\frac{G}{2\hbar}
       \int_{|k|\le K}\frac{4\pi}{|k|^2}
          |\widehat\mu_1(k)-\widehat\mu_0(k)|^2\frac{d^3k}{(2\pi)^3}.
 \tag{1}
$$
The full dephasing can be much larger. This calculation only tests how much of the proposed outcome information is available in the modes under observation.

## 2. Best possible readout of the retained signal

For a static branch $j$, standardize the retained real Gaussian field so its integrated record has drift $b_j$ and unit Brownian covariance on the relevant real signal directions. With a finite number of static branches the informative component lies in the finite span of the drift differences. Choose
$$
 \|b_1-b_0\|^2=8\Gamma_K .
$$
This normalization follows from the nondemolition Gaussian instrument. Relative to zero-drift Wiener measure, the diagonal amplitude of the instrument at accumulated vector signal $Y_t$ is $\exp(b_j\cdot Y_t/2-\|b_j\|^2t/4)$. Squaring gives the likelihood of drift $b_j$. Averaging an off-diagonal element gives $\exp[-\|b_1-b_0\|^2t/8]$, which matches (1). Any unobserved modes continue to dephase the conditional density operator and add no information to the retained signal. For an initial superposition the record law is the Born-weighted mixture of the two calibrated drift laws by the same instrument calculation. This statistical mixture representation does not by itself assert an initially selected physical branch. [Bauer, Benoist and Bernard](https://arxiv.org/abs/1206.6045).

For equal prior weights the log likelihood ratio $L_t$ starts from zero and, conditional on either calibrated preparation, has drift $\pm4\Gamma_K$ and variance rate $8\Gamma_K$. At a fixed deadline the optimal binary assignment thus has error
$$
 P_{\rm err}(t)=\Phi(-\sqrt{2\Gamma_K t}),
 \tag{2}
$$
where $\Phi$ is the unit normal cumulative distribution function. To turn the field evidence into a discrete record, a reader can latch when $L_t$ first reaches one of two thresholds. For equal calibrated errors $\delta<1/2$, the thresholds are $\pm a$ with $a=\log[(1-\delta)/\delta]$. The resulting expected decision time under either calibration is
$$
 \boxed{\displaystyle
 \mathbb E T_{\rm latch}
 = \frac{(1-2\delta)\log[(1-\delta)/\delta]}{4\Gamma_K}.}
 \tag{3}
$$
This is optimal among causal sequential decisions based on the specified classical field that have error at most $\delta$ under each of the two preparations and finite mean stopping time. The log likelihood at stopping under the first hypothesis has expectation $4\Gamma_K\mathbb E_1 T$ by the stopped Brownian martingale (the finite mean gives square integrability). This is the relative entropy of the stopped record between the two hypotheses. Mapping that record to the decision cannot increase relative entropy, so the expectation is at least the binary relative entropy $(1-2\delta)\log[(1-\delta)/\delta]$. The analogous argument applies under the other hypothesis. For the symmetric thresholds the calibrated errors are $\delta$, as follows from the exponential likelihood martingale at the two absorbing boundaries. The log likelihood is then exactly $\pm a$ at the boundary, giving equality. This is the Brownian form of the sequential probability ratio test. [Wald and Wolfowitz](https://doi.org/10.1214/aoms/1177730197).

The two drift laws are mutually absolutely continuous on every finite time interval. No rule on such a classical signal has a finite, positive-probability exact declaration that is impossible under the other branch. This also applies to a random finite stopping time: intersect the declaration event with $\{T\le n\}$ for every integer $n$ and use equivalence on each bounded interval. An ideal coherent measurement of an environment can offer additional operations, as in the [previous exact-declaration calculation](gravity-noise-and-one-outcome.md). That operation is outside this classical readout model. A noise signal accumulating evidence and a physical event that latches the result are two assumptions here.

### A confidence latch changes the predicted label frequencies

Let the incoming probability weight of branch 1 be $p$, with $\delta<p<1-\delta$. Suppose the latch chooses branch 1 once its posterior first reaches $1-\delta$, and branch 0 once it first reaches $\delta$. The posterior is a bounded continuous martingale in the predictive record law. At the two boundaries its values are exactly $\delta$ and $1-\delta$. Taking the stopped expectation gives
$$
 \Pr(\text{declare 1})=\frac{p-\delta}{1-2\delta}.
 \tag{4}
$$
For $p=0.8$ and $\delta=0.05$, the declaration frequency is $0.83333\ldots$, despite the posterior being unbiased at the level of its mean. In the limit $\delta\to0$ the frequencies tend to the Born weights, while (3) shows the growing observation time for exact calibration. A device with fixed likelihood thresholds rather than fixed posterior thresholds gives a noisy linear output law $\delta+(1-2\delta)p$. Another rule could sample the posterior at its chosen stopping time and obtain exactly $p$ on averaging by the martingale property. That rule introduces an actual random event beyond the confidence threshold. Thus a noisy field that gives posterior evidence does not by itself supply a finite-time latch with the exact Born frequencies.

## 3. Why a closed detector can hide its branch record in gravity

Let $\Delta\mu=\mu_1-\mu_0$, and assume the moments and the Coulomb energy needed below are finite. Equal total mass and equal mass dipole give $\int\Delta\mu(x)d^3x=0$ and $\int x\,\Delta\mu(x)d^3x=0$. The long-wavelength difference then starts with the second moment $\Delta Q_{ab}=\int x_ax_b\Delta\mu(x)d^3x$:
$$
 \widehat{\Delta\mu}(k)=-\tfrac12 k_a k_b\Delta Q_{ab}+O(|k|^3).
$$
Inserting this into (1), using $\int_{S^2}(n^{\mathsf T}\Delta Q\,n)^2d\Omega
=(4\pi/15)[(\operatorname{tr}\Delta Q)^2+2\operatorname{tr}(\Delta Q^2)]$, gives
$$
 \Gamma_K=\frac{G K^5}{300\pi\hbar}
   \left[(\operatorname{tr}\Delta Q)^2+2\operatorname{tr}(\Delta Q^2)\right]
   +o(K^5).
 \tag{5}
$$
If a pointer shift is analyzed without its recoil partner and changes the mass dipole, the leading ideal rate instead scales as $K^3$. For a closed detector, recoil can remove precisely that leading signal. This differs from the [original recoil audit](../2026-09-catalog/artifacts/recoiling-pointer/recoiling_pointer.md), which computed all-mode loss of coherence with a finite-length CSL noise kernel. The present result is about the Diósi–Penrose information in the retained long-wavelength modes and the earliest reliable decision from that record.

### A mirror-recoiling detector with an even weaker record

Take two spherical Gaussian lumps of masses $m,2m$ and common smearing width $\sigma$. In branch $+$ put the masses at axial positions $+2d,-d$, respectively. Branch $-$ is the reflected layout $-2d,+d$. Both have center of mass zero and identical second moments. With $z=dk_z$ the Fourier difference, up to a sign convention for the two labels, is
$$
 \widehat{\Delta\mu}(k)=2im\,e^{-\sigma^2|k|^2/2}
       [\,2\sin z-\sin(2z)\,]
 =2im\,d^3 k_z^3+O(|k|^5).
$$
The radial integral in (1) now starts at seventh order. Since $\int n_z^6d\Omega=4\pi/7$,
$$
 \boxed{\displaystyle
 \Gamma_K=\frac{4Gm^2d^6}{49\pi\hbar}K^7+O(K^9).}
 \tag{6}
$$
This yields a mode-resolution test. At fixed error and in the long-wavelength regime, halving the accessible cutoff multiplies the best mean decision time by about $32$ with a quadrupole difference, and $128$ for the mirror layout. This statement is about halving the admitted spatial bandwidth of a specified field record. A change in standoff distance for a real sensor has its own transfer function and need not be equivalent to this sharp cutoff.

## 4. Checks and physical scope

Direct angular and radial quadrature used the exact Gaussian form factors for the mirror layout and a control with two equal masses at $\pm d$ versus $\pm2d$. The control coefficient in (5) is $9Gm^2d^4/(25\pi\hbar)$. At $Kd=0.025$ and $\sigma/d=0.35$, the rates divided by the leading asymptotic expressions were $0.999679634$ for the control and $0.999751440$ for the mirror layout. Doubling the mirror cutoff from that point increased the rate by $127.9046$.

An independent boundary-value calculation for the Brownian log-likelihood checked the calibrated error and mean stopping time at $\delta=0.01,0.05,0.1,0.2$ to $2\times10^{-11}$ in dimensionless time. It also found the $0.833333333333$ declaration frequency for the $p=0.8$, $\delta=0.05$ posterior latch. The checks used synthetic fields and prepared mass profiles.

The calculation gives a precise version of spacetime carrying a record. If the specified stochastic field is an actual classical readout, it can carry discriminating information, at a rate that depends strongly on what physical modes can be read. The ordinary dephasing rate does not specify that access. An actual finite-time choice with exact calibrated probabilities still needs a physical latch or another outcome law beyond bounded-confidence readout of this Gaussian signal.
