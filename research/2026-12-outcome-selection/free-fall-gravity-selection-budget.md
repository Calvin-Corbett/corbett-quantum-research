# Can gravity already choose an atom’s path during free fall?

Dobkowski et al. split cold rubidium atoms between a magnetically held path and a freely falling path, then recombined them. They observed approximately 13 fringes as the duration varied. Gravity produced a measurable relative phase while the paths could still interfere. The published contrast constrains any proposed complete path choice during the flight. A separate calculation gives the much smaller effect predicted by the standard gravity-related collapse model at its allowed strength. [Free-fall interferometer, Figs. 1–3](https://doi.org/10.1126/sciadv.aec8045).

## What the actual free-fall data constrain

The measured output is the relative population after the final spin rotation, a one-atom observable averaged over the cloud. I read the red fringe envelopes in the published Fig. 2A. Their separation is about 0.79 at a flight duration of 0.5 ms and 0.23 at 2.0 ms. The article rounds the late visibility to about 0.20. The authors attribute the decline primarily to imperfect wave-packet overlap and recombination. This readback uses the displayed fit, with no new inference about the raw-shot uncertainty. [Fig. 2 and Methods](https://elib.dlr.de/226952/1/sciadv.aec8045.pdf).

Suppose a fraction \(q\) of the detected atoms acquired a complete record of which arm they occupied before recombination. Keep the record inaccessible to the final analyzer and assume the subsequent arm transport creates no new coherence between the alternatives. In the two-path phase scan this component contributes no fringe. The remaining fraction contributes at most unit contrast, so \(q\le1-V\). Using the paper's rounded late value gives an upper bound of about 0.80. The fringe at that time already rules out a compulsory choice in every measured atom. The observed contrast alone leaves technical loss and partial records unresolved.

For a more specific candidate, let \(\beta\) be a permanent selection hazard per radian of the **measured relative phase** accumulated during the duration sweep. The no-selection fraction for a phase interval \(\Delta\phi\) is \(e^{-\beta|\Delta\phi|}\). The paper's finite-kick model, Eq. (5), gives about 47 radians between 0.5 and 2.0 ms, with the stated 80 μs kick and 71 μs delay. If selection starts no later than the shorter-duration setting and has this same phase law, \(V\le e^{-\beta|\Delta\phi|}\) gives \(\beta\lesssim0.035\) per radian using \(V=0.20\). This uses the operational phase of the whole interferometer. A phase assigned to one arm by a change of reference frame would need an additional invariant definition to serve as a clock.

## The measured fringe does not acquire a condensate-mass multiplier

For standard Markovian Diósi–Penrose dynamics, the mass-density Fourier operator is additive. For a single atomic species with Gaussian smearing radius \(R_0\),

\[
\hat\mu(\mathbf k)=
m e^{-k^2 R_0^2/2}\sum_\sigma\int
 e^{-i\mathbf k\cdot\mathbf z}
 \hat\psi_\sigma^\dagger(\mathbf z)\hat\psi_\sigma(\mathbf z)\,d^3z .
\]

The operator that carries the one-atom interference is \(O=\hat\psi_\sigma^\dagger(\mathbf x)\hat\psi_\tau(\mathbf y)\). Its commutator with \(\hat\mu\) is

\[
[\hat\mu(\mathbf k),O]=m e^{-k^2R_0^2/2}
 (e^{-i\mathbf k\cdot\mathbf x}-e^{-i\mathbf k\cdot\mathbf y})O.
\]

The second commutator multiplies \(O\) by the conjugate mass difference. The gravitational dissipator therefore damps this observable at a rate determined by one atomic mass. This adjoint statement holds in every atom-number sector and even on correlated states. With one-body transport the normalized one-body density matrix closes under the full evolution. This matches the experiment's dilute regime after release, where the authors minimize atom-atom interactions. The roughly 20,000 atoms do not act in this observable as one object in a superposition of the whole cloud on the left and the whole cloud on the right. [Experiment, Methods](https://doi.org/10.1126/sciadv.aec8045) [Regularized gravitational master equation](https://arxiv.org/abs/1408.6460).

Using the Diósi normalization \(\Gamma=G\|\Delta\mu\|_C^2/(2\hbar)\), the one-atom rate at separation \(d\) is

\[
\Gamma(d)=\frac{Gm^2}{\hbar}
\left[\frac{1}{\sqrt\pi R_0}-\frac{\operatorname{erf}(d/2R_0)}{d}\right]
\le \Gamma_\infty=\frac{Gm^2}{\sqrt\pi\hbar R_0}.
\]

XENONnT constrains this white-noise model to \(R_0>4.5\times10^{-10}\,\mathrm m\) at 95% confidence. At that lower limit, \(\Gamma_\infty\simeq1.65\times10^{-17}\,\mathrm{s^{-1}}\) for rubidium-87. During the 2.0 ms ballistic interval the accumulated damping is at most \(3.31\times10^{-20}\). That is too small to account for the measured visibility loss. It is an upper bound even without assuming a particular arm separation. For the ideal ballistic separation \(d(t)=gt(D-t)/2\), with \(D=2.0\,\mathrm{ms}\), numerical integration gives \(3.30\times10^{-20}\). The same bound applies to the change in any one-body output probability in this interval. The one-atom dissipator is an average of momentum kicks at total rate \(\Gamma_\infty\), so under otherwise identical one-body controls the output statistics can differ only on the fraction \(1-e^{-\Gamma_\infty D}\) that received at least one kick in that representation. That representation supplies a bound on predictions from the master equation. It does not identify the kicks with physical outcome events. [XENONnT limit](https://doi.org/10.1103/2jm3-4976).

## Separate a slowly varying force from a proposed path choice

Run two matched complete interferometer lobes, with the holding and launching roles either repeated or exchanged between the lobes. Preserve the identity of the two arms and close each lobe. A spatially uniform fluctuating acceleration adds relative phases \(\phi_1,\phi_2\). In a Gaussian model the difference in negative log contrast between the repeated and exchanged settings equals \(2\operatorname{Cov}(\phi_1,\phi_2)\). For a nearly constant acceleration over both lobes it can be substantial. A local irreversible path-record hazard depending only on the magnitude of path separation contributes the same integrated rate to both settings. White acceleration noise has zero cross-lobe covariance as well, so the exchange needs an independently calibrated acceleration measurement to test that case. The exchange concerns physical paths and a measured phase, rather than a coordinate transformation.

The role of atom number can also be checked through genuinely higher-order path coherence. A controlled two-atom phase coherence has twice the log loss of one atom for independent exact path records, and four times the log loss for a fully shared Gaussian phase. Those ratios concern the specified noise models. Standard mass-density noise on nearby atoms need not be fully shared, its correlation depends on their spacing. A many-atom phase measurement or a calibrated record of the perturbing force is needed to distinguish those mechanisms.

**Verification.** Run `python free_fall_gravity_selection_check.py DLR_PDF` with Python, NumPy, SciPy, PyMuPDF and Pillow to verify the displayed contrast, the accumulated damping and the one-body commutator in finite atom-number sectors.
