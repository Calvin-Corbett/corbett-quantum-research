# Can a vibration split before its source has been decided?

A detector can lose its fast vibration signal because that vibration breaks into two lower-energy excitations. The pair can inherit the entire record of where the vibration came from. I derive exactly how much interference can be recovered by reading only one daughter and evaluate a frequency receiver on three published optical downconversion spectra. The acoustic reversal is a proposed test of whether a split has already selected a source.

## What survives the split

Begin with a coherent alternative between two source sites, labeled $L$ and $R$ by a source qubit and a protected reference. Write the joint state after the split as

$$
\frac{|00\rangle|\psi_L\rangle+|11\rangle|\psi_R\rangle}{\sqrt{2}}.
$$

The same closed-system evolution acting on both branches preserves their joint overlap. Its output has to include the converter and any recoil, electronic or thermal modes it excites. In an ideal common lattice, for sources related by an exact lattice translation $d$, the translated pair amplitude acquires total phase $d(k_1+k_2)$, with $k_j$ the wavevector component along the separation. For a one-to-two split the output crystal wavevectors sum to the input wavevector modulo a reciprocal lattice vector, whose additional phase is an integer multiple of $2\pi$. Interfaces and inequivalent sites require their own branch-state calibration, including the support modes. Here wavevector refers to lattice translation. Mechanical recoil can reside in a separate mode. [Geant4 physics reference on lattice phonons](https://geant4.web.cern.ch/documentation/pipelines/master/prm_html/PhysicsReferenceManual/solidstate/phonon_lattice_interactions/phonon.html)

The copper-treated substrate in Iaia et al. suppresses the poisoning signal at its probe. The joint state of the copper and its outgoing excitations is outside that measurement. The controlled converter calculation below assumes a fixed outgoing pair. [Iaia et al., Figure 2](https://doi.org/10.1038/s41467-022-33997-0) · [Site-record analysis](phonon-site-record.md) · [Substrate momentum analysis](substrate-phonon-record.md)

## How much one daughter can restore

Let $A$ be the captured daughter and $B$ the inaccessible daughter plus any other lost modes. Put

$$
X=\operatorname{Tr}_B|\psi_L\rangle\langle\psi_R|,
\qquad \rho_B^b=\operatorname{Tr}_A|\psi_b\rangle\langle\psi_b|.
$$

Read $A$ with positive operators $E_y$ that sum to the identity. The unnormalized conditional source-reference matrix element is $\operatorname{Tr}(E_y X)/2$. For each result rotate the source phase to make that contribution real and positive. The best recovered contrast $C=2|\rho_{00,11}|$ is

$$
C_A = \max_{\{E_y\}}\sum_y|\operatorname{Tr}(E_y X)|
    = \|X\|_1
    = \big\|\sqrt{\rho_B^L}\sqrt{\rho_B^R}\big\|_1 .
$$

The phase-weighted sum of the $E_y$ is a contraction. It is the compression of a diagonal unitary by the isometry $|v\rangle\mapsto\sum_y\sqrt{E_y}|v\rangle|y\rangle$. For achievability, use the spectral projectors of a polar unitary $U$ maximizing $|\operatorname{Tr}(UX)|$ and apply their corresponding phases. The last equality is Uhlmann's variational expression for root fidelity on $B$. The finite-mode argument gives a continuum supremum by approximating the two branch vectors with finite mode projections. Recovery improves when the inaccessible states of $B$ are harder to distinguish, even if $B$ carries away energy. [Watrous, The Theory of Quantum Information, Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/)

An exact two-bin case illustrates the role of correlations. In the daughter basis take $|\psi_L\rangle=(|00\rangle+|11\rangle)/\sqrt{2}$ and $|\psi_R\rangle=(|00\rangle-|11\rangle)/\sqrt{2}$. Each daughter alone has the same mixed state for either source. The joint pair states are orthogonal. Detecting the first daughter's bin tells the source to apply phase $0$ or $\pi$ and restores full contrast while the second daughter escapes. Translated wavevectors produce this example when $2d(k_{\rm high}-k_{\rm low})=\pi$ for two equally weighted pair components with matched wavevector spacings. The two sites give identical energy statistics.

## A momentum receiver and a continuum benchmark

For translated copies with a common momentum distribution $p(k_1,k_2)$, measuring the first daughter's momentum and feeding back the result gives

$$
\begin{aligned}
C_0(d)&=\left|\int p(k_1,k_2)e^{id(k_1+k_2)}\,dk_1\,dk_2\right|,\\
C_1(d)&=\int\left|\int p(k_1,k_2)e^{id(k_1+k_2)}\,dk_2\right|dk_1 .
\end{aligned}
$$

For finite detector bins, sum the complex terms within each bin before taking its absolute value. This momentum receiver can fall short of the general optimum. Measuring both momenta exactly gives a known total phase and $C_2=1$ in the phase-only model. A separate lost record changes the underlying phase-coherence terms and can lower all three values.

For an unchirped Gaussian pair take independent Gaussian $K_\pm=k_1\pm k_2$ with variances $\sigma_\pm^2$. Centering the carrier wavevectors contributes only an overall phase. The contrasts are

$$
C_0=e^{-d^2\sigma_+^2/2},\qquad
C_1=\exp\left[-\frac{d^2}{2}\frac{\sigma_+^2\sigma_-^2}{\sigma_+^2+\sigma_-^2}\right].
$$

The exponent for $C_1$ comes from the variance of $K_+$ conditional on $k_1=(K_++K_-)/2$. This receiver is optimal for the real, pure Gaussian amplitude. A position measurement of the inaccessible daughter has variance $V_x=1/(4\sigma_+^2)+1/(4\sigma_-^2)$ from Fourier conjugacy. The means are displaced by $d$. The classical root fidelity $e^{-d^2/(8V_x)}$ upper-bounds the quantum root fidelity and equals the contrast achieved by measuring momentum on the captured daughter.

For independent Gaussian measurement error of standard deviation $s$ on the first daughter's momentum, the conditional variance formula replaces $\sigma_-^2$ by $\sigma_-^2+4s^2$. At $d\sigma_+=3$, the unread contrast is $0.011109$. Reading one daughter gives $0.956424$ at $\sigma_-/\sigma_+=0.1$ and $0.017422$ at $\sigma_-/\sigma_+=3$. Both pairs have identical total-momentum widths. At the smaller ratio and $s=0.1\sigma_+$, the contrast drops to $0.807118$.

With independently collected, distinguishable daughters, branch-independent efficiency $\eta$ per daughter, exact momentum resolution and known collection flags, the recovered contrast across all attempts with a pair is $\eta^2+2\eta(1-\eta)C_1+(1-\eta)^2C_0$ in the symmetric Gaussian example. Measuring efficiency takes a separate calibration of the emitted pairs.

## Recomputed recovery from measured optical spectra

Faleo et al. measured joint spectral intensities of photon pairs using a dispersive time-of-flight receiver. For an optical control, coherently condition a common delay $\tau$ of both daughter waveforms on the source label. This gives the same phase law with $\tau(\omega_1+\omega_2)$ in place of $d(k_1+k_2)$. This common delay is distinct from the relative delay in the published Hong–Ou–Mandel measurement. [Faleo et al., Appendix A.3 and B.1](https://arxiv.org/html/2603.03428v1) · [Coincidence histograms](https://doi.org/10.5281/zenodo.18833943)

I used the full archived histograms from the three files in the non-polarization-resolved TOFS folder, with all 80 ps bins and no background subtraction. I converted the time axes using the reported $-1350$ ps/nm dispersion and linearized frequency at 1551 nm. Centering each axis removes an arbitrary constant phase in this model. Each row uses the same illustrative $1$ ps common delay. The two single-daughter columns use a deterministic source phase correction for each measured bin.

| Optical setting | Coincidences | No read | Read row arm | Read column arm |
| --- | ---: | ---: | ---: | ---: |
| 4 bins, 2 symmetric modes | 16,339,362 | 0.0961 | 0.5849 | 0.5648 |
| 4 bins, 4 modes | 11,764,465 | 0.1318 | 0.7262 | 0.6772 |
| 6 bins, 4 modes | 17,508,873 | 0.1374 | 0.5093 | 0.4715 |

These are modeled contrasts from measured coincidence intensities, conditional on the sampled optical modes. The calculation uses bin centers about 7.38 GHz apart. For photons within the nominal frequency bins, the two center approximations together change an individual phase by at most $0.047$ radians at 1 ps. Timing jitter and unknown absolute wavelength offsets add calibration uncertainty. Sweeping a common frequency scale over ±5% still gives higher calculated contrast with either arm read across all three tables. This sweep is a sensitivity check. Measuring actual recovery would require the controlled delay and source-reference experiment.

## The detector-stage test

1. Prepare a source-reference Bell pair controlling two matched emission paths. Calibrate the unsplit parent or the bypass for its source-reference coherence. Route both paths through a common phase-coherent converter and establish the pair-production probability and any remaining parent amplitude. Use separate characterization runs to measure both daughters' spectra, collection probabilities, converter excitations and branch dependence. The acoustic gate experiment of Qiao et al. demonstrates coherent single-phonon routing and number-resolved detection using prepared phonons. The proposed trial additionally needs a calibrated one-to-two decay. [Qiao et al., acoustic phonon phase gates](https://www.nature.com/articles/s41567-025-03027-z)
2. On reversal trials let the second daughter go. Randomly switch between using and ignoring the captured daughter's momentum result in source phase correction. Independently vary the separation or phase delay. Include loss and no-count flags. A branch-blind pair herald can define a calibrated sample if it preserves the two site alternatives and acts independently of the late receiver setting. Coincidence postselection on the escaping daughter changes the test.
3. Measure the source and reference jointly after the correction. With mismatched basis populations $P_{01},P_{10}$, use $W=2\max(0,|\rho_{00,11}|-\sqrt{P_{01}P_{10}})$ as an entanglement signal. A sharp source projection forces a separable state across the protected reference and everything the receiver controls. Downstream operations on the source side cannot restore entanglement on those trials. If the calibrated fraction of true splits in the acceptance sample is $v$, the irreversible selection fraction $q$ among true splits satisfies $vq\le 1-W$. The bound follows from $|\rho_{00,11}|\le\sqrt{P_{01}P_{10}}$ for separable states, concavity of the geometric mean, and $2|\rho_{00,11}|\le 1$ on the remaining trials. A lower confidence bound on $W$ above $1-v$ excludes compulsory selection at or before the split in that sample.
4. Compare a controlled converter with a damping layer after establishing a positive recovery control. A failure to recover is consistent with a site record in the absorber or additional modes. Testing gravity-linked or other intrinsic noise would take an independently varied coupling and evidence that the ordinary lost records were unchanged.

Reproduce with Python and NumPy using [phonon_daughter_eraser_check.py](phonon_daughter_eraser_check.py). For the optical computation, use the archive option shown in the checker's help and supply the dataset.zip file from the linked deposit. The checker verifies the archive checksum, compares the optimal receiver with independent lost-state fidelity calculations and evaluates the Gaussian formulas by direct continuum quadrature.
