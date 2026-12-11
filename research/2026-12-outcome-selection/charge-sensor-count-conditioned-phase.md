# Does each sensor electron choose a side of a charge qubit?

A charge detector can disturb an electron even when its mean current responds weakly to the electron's location. Haldar et al. measured that disturbance during continuous charge sensing. The detector's own fluctuating charge shifts the energy of the electron being observed. Changing the detector's dwell times while keeping its mean current fixed gives a way to test whether the disturbance follows those energy shifts or a hypothesized sharp position choice at individual detector transfers.

## Measure how much the current actually tells us

Haldar et al. used a double quantum dot as the target and a tunnel-coupled detector dot as its charge sensor. At a detector current of about 270 pA, the microwave fit's linewidth parameter \(\Gamma/(2\pi)\) rose from 0.710 GHz at blockade to 1.150 GHz with the detector active. At a setting with roughly twice the current, the detector's current sensitivity to the gate fell from about 200 nS in magnitude to 4 nS, while the linewidth rose to 2.220 GHz. The added linewidth thus grew by a factor of 3.43 while the small-signal sensitivity fell by a factor of 50. The measured linewidth includes detector disturbance and the calibrated baseline, with susceptibility measured by an auxiliary resonator. These measurements did not resolve each individual transfer through the detector dot. [Experiment, Figures 2 and 3](https://doi.org/10.1103/PhysRevLett.134.023601)

We extracted the six vector markers in Figure 3b of the arXiv version. Fitting the plotted linewidth against \(I/e\), with the baseline fixed at the authors' 0.710 GHz, gives slope 0.281, equivalent to an angular-rate slope of 1.765 quoted on the \(\Gamma\) scale. This reproduces the reported approximate slope of 1.8. The extracted markers and the selected linewidths stated in the text differ slightly. We use the explicitly reported 1.150 GHz and 0.710 GHz for the point-(c) analysis. The one-level charge-fluctuation calculation gives 0.250 GHz of the measured added 0.440 GHz there, with additional mechanisms including other charge fluctuations and information obtained by the sensor discussed by the authors. [Figure and supplementary detector model](https://arxiv.org/pdf/2406.11383v1)

A complementary electrical experiment already counted individual electrons after they traveled through a two-arm device. Its Aharonov–Bohm visibility exceeded 90% at a low sensor bias. Each registered arrival could result from coherent addition of the two paths. The sensor registered arrival at the destination, and these data constrain a sharp choice of path **before** the paths recombined. [Time-resolved single-electron interference](https://doi.org/10.1021/nl801689t)

## Hold the current fixed and change the charge history

Consider a detector operated within a single transport channel, far from the Fermi edges. An electron enters an empty detector dot at rate \(a\) and leaves the occupied dot at rate \(b\), with backward transfers negligible. Define \(j=I/e\) and \(\Sigma=a+b\). One transmitted electron uses a loading and an unloading step. A cycle is a sum of independent exponential dwell times, so its average rate and the long-time Fano factor of the number of exiting electrons are

$$
j=\frac{ab}{a+b},\qquad F=\frac{a^2+b^2}{(a+b)^2},\qquad
\Sigma=\frac{2j}{1-F}.
$$

The stationary occupation \(n(t)\) has variance \(ab/\Sigma^2\) and its autocovariance decays as \(e^{-\Sigma |t|}\). The two-sided angular-frequency spectrum in this classical model is

$$
S_{nn}(\omega)=\frac{2j}{\Sigma^2+\omega^2}.
$$

This gives a test that can vary both barriers at the same \(j\). For example, with \(I=270\) pA and \(F\) changed from 0.50 to 0.94, the model gives \(S_{nn}^{\rm high\,F}(0)/S_{nn}^{\rm low\,F}(0)=0.0144\), and the ratio at \(2\pi\times6.716\) GHz is 0.370. The corresponding weak-coupling phase noise is therefore strongly dependent on barrier asymmetry and analysis frequency even at a fixed mean current. These are illustrative **unidirectional single-channel** parameters. Haldar's point (c) sits near a Fermi edge and its broadened quantum spectrum differs from this classical formula. The authors' Fermi-edge theory also predicts a bias-polarity test. The fixed-current barrier test can be performed separately in a calibrated transport regime.

## Compare with a sharp choice at a detector transfer

Suppose, as a candidate law, each microscopic detector loading or unloading event independently projects the measured electron onto a definite side with probability \(q\), and otherwise leaves only its ordinary detector-induced phase. For a target with negligible interdot mixing during the probe interval, a position projection destroys its off-diagonal element while the ordinary time-dependent energy shift only rotates it. With ordinary phase shifts absent, the weighted detector transition rates for the coherence are \((1-q)a,(1-q)b\), and the diagonal escape rates are still \(-a,-b\). The exact asymptotic coherence decay rate is

$$
\gamma_{\rm jump}=
\frac{\Sigma-\sqrt{\Sigma^2-4ab(2q-q^2)}}{2}
=2jq+O(q^2).
$$

For the same fixed-current Fano settings and \(q=0.27\), the ratio of these exact jump-only rates is 0.878. A Poisson approximation for the detector's microscopic transfers would miss this finite-\(q\) correction. The weaker sensitivity to the barrier asymmetry provides a contrast with pure occupation noise. Both estimates require matched couplings and measured background.

For orientation, turn a **hypothetical independent-Poisson** site-projection rate \(2jq\) into the paper's spectroscopic linewidth. If the target energy eigenaxis makes an angle \(\theta\) with the site axis, secular averaging gives transverse decay \(2jq(1+\cos^2\theta)/2\). The linewidth convention of Eq. (2) uses \(\Gamma/2\) for transverse decay. With the reported \(t/h=2.8\) GHz and \(E/h=6.716\) GHz, \(\cos^2\theta=1-(2t/E)^2\). Taking all 0.440 GHz of the extra linewidth at point (c) would correspond to \(q\simeq0.63\). Taking only the 0.190 GHz residual after the modeled occupation contribution would correspond to \(q\simeq0.27\). These are rate equivalents, not estimates or bounds on objective projection. Net current does not count back-and-forth barrier transfers near the Fermi edge, and several ordinary sources contribute to the residual.

## Condition the phase test on the detector's actual record

For a future long-lived target in a commuting charge-basis probe, count the exiting electrons \(N\) and measure only the detector dot's occupations \(n_i,n_f\) at the ends. Charge conservation gives the number of microscopic detector transfers

$$
K=2N+n_f-n_i.
$$

Pair that record with Ramsey phase data from the target. If \(\mathcal C_0(N,n_i,n_f;t)\) is the complex coherence for ordinary energy shifts in a given block, the exact candidate projection model predicts

$$
\mathcal C_q(N,n_i,n_f;t)
=(1-q)^{2N+n_f-n_i}\mathcal C_0(N,n_i,n_f;t).
$$

The identity holds for either conditional coherence or its probability-weighted value, because the independent projection attempt does not modify the detector's count probabilities in this model. It does not require an exponential phase envelope or Poisson counts. Calibrate the ordinary phase distribution from an independent detector charge record or from control runs with changed dwell statistics. The scaling comparison is possible on blocks with nonzero ordinary coherence. Resolving all junction transfers at the currents of the published GHz device was not part of that experiment. An implementation requires a detector with counting bandwidth matched to the chosen current, or an independently validated counting method that supplies the same record. A residual consistent with the factor above could also come from ordinary irreversible information leakage at transfers. To identify a new law, the leakage must be controlled or the physical selector must predict another distinguishing observable.

Run `python research/2026-12-outcome-selection/charge_sensor_counting_check.py` with NumPy, SciPy and PyMuPDF. The verifier recovers the graph markers, checks the rate and linewidth conventions numerically, and solves the count-resolved coherence equations with and without the proposed projection.
