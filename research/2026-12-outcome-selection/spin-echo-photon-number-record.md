# Does spontaneous emission already leave a complete photon-number record?

In the erbium memory experiment of Stuart et al., an inverted ensemble emits an early optical field and stores the associated excitation in the material. Spin control and optical rephasing later produce a second field. The early field and the retrieved field violate a continuous-variable separability bound. This lets us test a specific candidate for the first outcome. A complete photon-number record at emission would erase the phase correlation between the early light and the stored excitation. [Experiment, Fig. 11](https://doi.org/10.1103/bgbx-ph24).

## A bound on a physical record at the emission stage

Call the matched optical modes \(a\) for the early field and \(b\) for the echo. Let \(n_a=\langle\delta a^\dagger\delta a\rangle\), \(n_b=\langle\delta b^\dagger\delta b\rangle\), and \(k=\langle\delta a\,\delta b\rangle\), where \(\delta a=a-\langle a\rangle\) and similarly for \(b\). These are detected-mode moments in calibrated vacuum units.

Suppose a fraction \(q\) of trials had a complete record of the early photon's number before the later spin rephasing, and the subsequent operations never jointly couple the emitted field to the memory again. Such a record dephases distinct early-field number sectors on the accessible state. It gives \(k_{\rm record}=0\). The same conclusion holds if the record concerns the total number in a larger early time window containing mode \(a\), since \(a\) changes that total by one. Phase-insensitive local attenuation and vacuum noise preserve this condition.

For any state, the matrix

\[
G_a=
\begin{pmatrix}
n_a+1&k\\
k^*&n_b
\end{pmatrix}
\]

is positive by Cauchy–Schwarz. A second positive matrix interchanges which mode receives the vacuum term of one. Under mixing, each matrix is a weighted sum of the centered component matrices plus a positive outer-product term from differences in the component means. In the sharp-record component, the off-diagonal vanishes and its matrix stays positive even after removing its vacuum term. Subtract that term with weight \(q\) in the observed matrix. Thus

\[
|k|^2\le(n_a+1-q)n_b,\qquad
|k|^2\le n_a(n_b+1-q).
\]

For nonzero occupations the resulting bound is

\[
q\le1-\max\!\left(\frac{|k|^2}{n_b}-n_a,\,
                          \frac{|k|^2}{n_a}-n_b\right).
\]

This argument allows different means, photon-number statistics and intensities in the two components. The bound can be attained in the regime \(0<q<1\) with no extra information about the sharp component. For \(n_a\ge n_b\), put vacuum in the sharp component. Put two-mode squeezed vacuum with mean \(n_a/(1-q)\) per mode in the residual, and attenuate its second mode by \(n_b/n_a\). Its observed moments saturate the first inequality. Exchange the modes for the opposite occupation order.

This bound uses the strength of the measured correlation relative to the energy in both modes. It distinguishes the early photon-number hypothesis from an ordinary population correlation. Entanglement of the first field with the retrieved mode also establishes that part of the phase information survived in the material during the delay. It does not locate an outcome at the terminal readout. [Earlier rephased spontaneous-emission experiment](https://doi.org/10.1103/PhysRevLett.117.020501).

## Estimate from the published covariance curve

In the convention where each vacuum quadrature has variance one, write \(I=a+a^\dagger\) and \(Q=-i(a-a^\dagger)\). The published curve, with early-mode weight \(w\) and phases chosen for destructive cross terms, has the form

\[
\lambda(w)=w[2+4n_a]+(1-w)[2+4n_b]
-8\sqrt{w(1-w)}\,|\operatorname{Re} k|.
\]

I digitized the blue measured line in the native raster for Fig. 11, excluding the inset, legend, red theory overlay and shaded uncertainty bands. The fit gives \(n_a\simeq0.911\), \(n_b\simeq0.155\), and \(|\operatorname{Re}k|\simeq0.439\). It reproduces the reported minimum near \(1.81\) at \(w\simeq0.17\). Using only the reconstructed real part in the bound is conservative with respect to a possibly unmeasured imaginary part. These central moments give a complete-record bound of about **0.67**. Varying the blue mask changes that central value by less than 0.01, which measures image-extraction sensitivity only. The published point has a reported standard error of approximately 0.05 in \(\lambda\). The plot cannot reconstruct the joint uncertainty of all three inferred moments.

A second check can use only one \(\lambda(w)\) value and the quadrature commutator. The number-record component contributes at least two vacuum units to \(\lambda\). Any residual component contributes at least \(2|2w-1|\) by the variance uncertainty relation. Hence the reported central value \(1.81\) at \(w=0.17\) gives \(q\le0.721\) directly. The more constraining weight for the reconstructed moments is \(w\simeq0.111\). The covariance-based bound uses no loss correction. [Published Fig. 11 and Eq. (9)](https://journals.aps.org/prxquantum/pdf/10.1103/bgbx-ph24).

The ANU archive is a single 22.6 GB ZIP. Its download response did not support partial-range reads, so the analysis uses the published raster and reported point rather than reprocessing the 5,000 shots. It provides a central-value reconstruction in the receiver's effective modes, with no assigned statistical confidence level on the 0.67 estimate. [Data archive](https://doi.org/10.25911/fcw8-3676).

## Controlled record test

Add a switchable, phase-insensitive photon-number probe of the early field before the echo is requested. Keep the same optical mode and matched storage control. In runs where the new probe makes an exact unread number record, the model gives \(k=0\) with the two photon-number marginals preserved. For a calibrated mixture of such interventions and untouched runs, with intervention probability \(s\) independent of the state, \(k\) falls by the factor \(1-s\). The cross term in \(\lambda(w)\) shrinks in the same way. This compares a demonstrably recorded event with the ordinary early radiation and subsequent rephasing. A probe that absorbs the early light would change the experiment, so this version needs number readout that leaves the optical mode available for heterodyne measurement, or a separately calibrated coherent transfer to another mode for that measurement.

The verified result is that an actual emission can create an outgoing field while a phase correlation remains stored in a solid. An always-present, complete record of the number of photons emitted in the measured time window is incompatible with that surviving correlation under the stated protocol. A model assigning actual terminal detector outcomes still needs a distinct mechanism and a test of its observable consequences.

Run `python spin_echo_photon_number_record_check.py APS_PDF` with NumPy, PyMuPDF and Pillow to verify the curve extraction, the one-point bound and examples saturating the moment inequalities.
