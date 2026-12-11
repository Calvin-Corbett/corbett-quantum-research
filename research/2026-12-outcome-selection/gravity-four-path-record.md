# Can outgoing gravitational radiation identify one of four paths?

In linearized quantum gravity a closed mass motion can leave a coherent record in outgoing radiation. With four chosen histories that record can change interference in a way no classical mixture of phase shifts can reproduce. Identifying a particular history without mistakes is a much stronger requirement. In the almost single-mode example here, the best exact outcome rate falls as the cube of the mean graviton number. The effect is far too small to account for a prompt detector choice at the calculated laboratory scale.

## 1. Give the field four possible signals

Treat the conserved matter histories as prescribed sources and the outgoing transverse radiative modes as initially in vacuum. The linear interaction displaces those modes. Up to calibrated single-branch phases the reduced matter channel multiplies each coherence by

\[
C_{jk}=\langle\alpha_k|\alpha_j\rangle
=\exp\!\left(\alpha_k^*\mathbin{\cdot}\alpha_j-\tfrac12\|\alpha_j\|^2-\tfrac12\|\alpha_k\|^2\right).
\]

This is the radiative overlap used in the [two-history energy budget](closed-quadrupole-radiation-budget.md). Helm et al. show that multimode coherent states can describe Markovian phase damping, including phase damping without a random-unitary representation. This calculation uses a short four-history pulse and measures one specific bound on that representation. [Coherent states and phase damping](https://arxiv.org/abs/1012.4685), [Radiation from closed mass interferometers](https://arxiv.org/abs/1807.07015), [Gravitational radiative-state overlaps](https://arxiv.org/abs/1905.05333).

Use a single normalized radiation mode first and set \(\alpha_j=\sqrt n\,v_j\) for \(v=(0,1,-1,i)^{\mathsf T}\). The undriven history is dark. The other three have mean number \(n\). The six fringe magnitudes alone are reproduced exactly by applying the classical phases \(\sqrt n(X\operatorname{Re}v_j+Y\operatorname{Im}v_j)\) with independent standard Gaussian \(X,Y\). The field also produces overlap phases from products of displacements in the two quadratures. An observable that uses both the magnitudes and the phases can test the whole class of phase mixtures.

Let \(R\) project orthogonally to the all-ones vector and \(Q\) project orthogonally to the span of that vector and \(v\). For any classical phase vector \(z\) with \(|z_j|=1\),

\[
\|Rz\|^2\le160\|Qz\|^2.
\]

To see this, remove the common phase so \(z_0=1\). Put \(a=(z_1+z_2)/2-1\), \(b=(z_1-z_2)/2\), \(c=z_3-1\), and \(e=c-ib\). Unit modulus gives \(|b|^2\le 2|a|\), \(|\operatorname{Re}b|\le |a||b|\) and \(\operatorname{Im}b=|c|^2/2+\operatorname{Re}e\). Since \(|b|\le1\), \(|c|\le2\), one has \(|c|^2\le |b|^2+3|e|\). Thus \(|b|\le2|a|+2.5|e|\) and \(|c|\le2|a|+3.5|e|\). The squared distance to the all-ones vector, \(2|a|^2+2|b|^2+|c|^2\), is at most \(40(|a|^2+|e|^2)\). Before fixing the common phase, the linear forms giving \(a,e\) each vanish on both the all-ones vector and \(v\), and their squared row norms sum to 4. This proves the inequality. By averaging, a classical random phase channel obeys

\[
w=\operatorname{Tr}[(R/160-Q)\rho_{\rm paths}]\le0
\]

when the input is the equal path superposition and \(\rho_{\rm paths}=C/4\). The null bound holds for arbitrary correlations among the four classical phases. Fixed phase calibration also leaves the class of random phase channels invariant.

For the coherent output, the first-order term projected by \(R\) is \(nRvv^\dagger R\) with trace \(11n/4\). The projection by \(Q\) has no first-order term. The coefficient of \(n\) in the exponent of every \(C_{jk}\) has nonpositive real part and magnitude at most 2, so the first-order entrywise error is at most \(2n^2\). The corresponding error bounds on \(\operatorname{Tr}(RC)\) and \(\operatorname{Tr}(QC)\) are \(24n^2\) and \(16n^2\). Hence \(w>0\) for \(0<n<2.75/2584\). For example \(n=0.0005\) gives \(w=2.06845\times10^{-6}\) in the single-mode model. The Gaussian phase mixture matched to the same six fringe magnitudes obeys \(w\le0\). This is a witness against input-independent scalar phase noise, conditional on a calibrated population-preserving path process. It does not require observing the field.

## 2. A zero-error field report is much rarer than interference loss

Let \(p_j\) be the probability of a conclusive and correct report on branch \(j\), with any ambiguous outcomes called inconclusive. A receiver with zero wrong labels exists for those probabilities exactly when \(C-\operatorname{diag}(p)\) is positive semidefinite. The remaining matrix is the Gram matrix of the inconclusive output vectors. Conversely, use a decomposition into such vectors and append orthogonal success flags of amplitudes \(\sqrt{p_j}\). The result preserves the input Gram matrix and can be implemented by an isometry on the span of the field states. The largest uniform probability is consequently \(\lambda_{\min}(C)\). Detecting just one specified label can achieve \(h_j=\det C/\det C_{\hat j}\), where \(C_{\hat j}\) omits row and column \(j\). The Schur complement bounds the success for that label even when other labels also have flags. [Unambiguous discrimination of coherent states](https://arxiv.org/abs/quant-ph/9807023), [Four-state optical receiver experiment](https://doi.org/10.1038/ncomms3028).

In a single mode the \(k\)th number-state amplitude is \(e^{-n|v_j|^2/2}(\sqrt n v_j)^k/\sqrt{k!}\). Expanding a Gram determinant of \(m\) branches by Cauchy–Binet, the first nonzero term uses number states \(0,\ldots,m-1\). Its value is \(n^{m(m-1)/2}\) times the squared Vandermonde product divided by \(\prod_{k=0}^{m-1} k!\). It follows that

\[
h_j=\frac{n^3}{6}\prod_{k\ne j}|v_j-v_k|^2[1+O(n)]
\]

with products \(1,8,8,4\) for the four specified labels. The three larger eigenvalues are bounded below by a positive constant times \(n^2\), using the first three linearly independent number-state columns. Thus \(\lambda_{\min}(C)\sim1/\operatorname{Tr}(C^{-1})\) and the best uniform probability is \(n^3/9\) to leading order. Even with asymmetric reports the best mean over four equiprobable inputs is \(n^3/3\) to leading order. For the upper bound, test positivity of \(C-\operatorname{diag}(p)\) on the smallest-eigenvalue vector. This vector tends to the normalized vector with entries \(1/\overline{\prod_{k\ne j}(v_j-v_k)}\), orthogonal to the first three number-state columns. Its smallest squared entry is \(1/12\). Thus \(\sum_j p_j/4\le3\lambda_{\min}(C)[1+o(1)]\). A receiver that reports only one of the labels with product 8 attains the leading value, at the cost of no conclusive reports on the other labels.

The cubic law depends on the number of radiating modes and the four chosen histories. A general simpler bound survives extra modes. When one branch emits vacuum and each other branch has mean number \(n\), a zero-error flag for any branch has probability at most \(1-e^{-n}\). For each flag, project its effect onto the orthogonal complement of one alternative state with overlap modulus \(e^{-n/2}\). The norm squared of the desired state in that complement is \(1-e^{-n}\), which bounds the flag probability. This holds even for measurements collecting all radiative modes.

## 3. The scale for a mass pulse

Consider a balanced closed source with total moving mass \(M=1\,\mathrm g\) at opposite positions of nominal radius \(L=1\,\mathrm{cm}\). The pulse changes each radius to \(\sqrt{L^2+2L\delta f_j(t)}\), with \(\delta=1\,\mathrm{nm}\). This specifies a trace-free quadrupole change \(B f_j(t)\) with \(\|B\|^2=8M^2L^2\delta^2/3\). The calculation assumes the full source, including the drive, is conserved and its leading radiative quadrupole agrees with this balanced mechanical model. Use \(f_j=(0,f,-f,g)\), with \(f\) a Gaussian envelope times a cosine carrier, and \(g\) proportional to that same envelope times a sine carrier. Take carrier frequency \(1\,\mathrm{kHz}\) and Gaussian width \(\tau=14/(2\pi\times1000)\,\mathrm{s}\). These are illustrative closed motions, with asymptotic rather than compact support. Normalize the sine pulse to the same emitted number as the cosine. Using \(\widehat f(\omega)=\int e^{i\omega t}f(t)dt\),

\[
n=\frac{G\|B\|^2}{5\pi\hbar c^5}\int_0^\infty\omega^5|\widehat f(\omega)|^2\,d\omega
=2.7644\times10^{-31}.
\]

The \(\omega^5\) weighting comes from dividing the differential quadrupole radiation energy by \(\hbar\omega\). It also gives the normalized inner product between the two emitted mode profiles. For \(x=\omega\tau\), the two spectra are proportional to \(A+B'\) and \(i(A-B')\), with \(A=e^{-(x-14)^2/2}\), \(B'=e^{-(x+14)^2/2}\). The checker computes the orthogonal fraction of the sine mode as \(7.3037\times10^{-98}\) in this leading quadrupole model and evaluates the full two-mode Gram matrix at high precision. The best uniform conclusive probability is \(2.35\times10^{-93}\). The best mean is bounded by \(7.05\times10^{-93}\). The phase-noise witness is of order \(10^{-33}\). These very small cubic estimates rely on the ideal waveform and on neglecting higher multipoles and any additional drive records. The bound \(1-e^{-n}\), about \(2.8\times10^{-31}\) at the modeled radiated number, is independent of the mode concentration. Distinct nonradiative fields or unknown extra couplings require their own channels and calibrations.

A laboratory analogue can use a common electromagnetic mode, prepare the four coherent displacements, and reconstruct the six complex path coherences and populations or measure the score operator directly. The reference for the comparison is the imposed classical Gaussian phase ensemble with the same pairwise attenuation. Independently measure the conclusive receiver probabilities as a function of drive strength while counting all inconclusive trials. This would test the readout assumptions at a larger controllable coupling. For the modeled mass motion, ordinary outgoing radiation supplies a process for transferring path information and an explicit upper limit on how often that process can yield a sharp report. An additional physical interaction would be needed for that scale of motion to produce prompt gravity-driven outcomes in essentially every run.

## 4. A continuum of coherent pointer shifts blocks exact bin selection altogether

Extend the same single-mode output to a continuum of distinct bounded pointer amplitudes \(\alpha(x)\). An effect \(E_B\) reporting a bin \(B\) without wrong labels must have \(\langle\alpha(x)|E_B|\alpha(x)\rangle=0\) for every \(x\notin B\). If the excluded amplitudes contain infinitely many distinct points with a finite accumulation point, positivity forces \(\sqrt{E_B}|\alpha(x)\rangle=0\) on that set. For any test vector \(|u\rangle\), the function

\[
z\longmapsto\langle u|\sqrt{E_B}\, e^{za^\dagger}|0\rangle
\]

is entire, because its number-state coefficients are bounded by the norm of \(\sqrt{E_B}|u\rangle\) and the coherent-state series converges uniformly on compact sets. It has zeros at all the excluded amplitudes. The identity theorem forces it to vanish for every complex \(z\). Since the coherent states span the mode, \(E_B=0\) on the entire accessible field space. This holds even if different bins are separated by a gap. A finite set of exact hypotheses, as above, can have conclusive flags. For disjoint continuum bins with accumulated amplitudes outside each bin, this particular field and any receiver on it cannot supply such flags. An extra record-forming coupling would have to change the outgoing state family or the criterion for an exact outcome. The conclusion pertains to the source histories represented by the calibrated states \(|\alpha(x)\rangle\); a finite-resolution readout with errors is allowed.

For finite error checks let the same effect have report probabilities \(p\) for one in-bin history and \(q\le\epsilon\) for one excluded history. The norm of \(\sqrt{E_B}\) is at most one. Apply the reverse triangle inequality to the two state vectors after that operator, choosing their relative phase to maximize their overlap. Then

\[
p\le \left(\sqrt{\epsilon}+\sqrt{2[1-e^{-|\alpha(x)-\alpha(y)|^2/2}]}\right)^2.
\]

When the amplitudes approach one another at a continuous bin boundary, a fixed nonzero exact-report rate cannot persist uniformly as the allowed false rate tends to zero. The four-path cubic rate and this continuum impossibility refer to the same specified output mechanism at different label resolutions.

Run the [checker](gravity_four_path_record_check.py) with Python, NumPy, SciPy and mpmath. It checks the phase witness, its matched Gaussian control, the asymptotic conclusive rates and the two-mode benchmark.
