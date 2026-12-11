# Did the first photon interaction choose an arrival time?

Stas et al. sent light in two coherent temporal modes separated by one microsecond. A silicon-vacancy centre transferred the phase difference to a nuclear spin. An electron-spin readout heralded photon presence with the temporal information hidden. A complete record of whether the photon arrived early or late would remove the single-photon phase before that transfer. The measured nuclear spin fringe can test this claim if the phase signal is isolated to the one-photon input sector. [Experiment, Fig. 3](https://doi.org/10.1038/s41586-026-10171-w).

## What the recorded fringe tests

The local diamond apparatus couples the reflected optical modes to an electron and a nucleus. It erases the outgoing optical mode with reference light and photodetection, then uses an electron measurement in the complementary basis to herald photon presence. The retained nucleus carries a phase that can be read after the herald. A selection of photon presence is compatible with the phase between the temporal modes, because both times belong to the same one-photon sector. A sharp early-versus-late record in every one-photon trial would remove that phase from the signal available to the remaining apparatus.

I extracted all 45 centers and displayed errors from the published Fig. 3c. The sinusoid amplitude is 0.162 in an equal-weight fit and 0.163 when weighted by the displayed errors, consistent with the paper's 16(1)% report. At the local reference setting \(|\alpha_{\rm LO}|=0.45\) listed in Extended Data Table 1, linear interpolation of the Fig. 3d markers gives an optical erasure success of about 0.053. This is an erasure rate, before any additional herald cut. The paper gives a component-by-component visibility model and reports availability of the raw records upon request. The vector readback does not give the per-trial photon number or those raw records. [Fig. 3 and Extended Data Table 1](https://www.nature.com/articles/s41586-026-10171-w).

The published local configuration uses \(\mu_{\rm sig}=1\). For a coherent input the chance of exactly two photons is \(e^{-1}/2\simeq0.184\), even when the pulse's common optical phase is randomized. The reported central fringe and an acceptance of at most 0.053 alone leave an explicit alternative. Reject the zero- and one-photon sectors and accept enough two-photon trials to give the same overall acceptance. On the two-photon state

\[
|\psi_2(\theta)\rangle=
\tfrac12|2,0\rangle+\tfrac{e^{i\theta}}{\sqrt2}|1,1\rangle
 +\tfrac{e^{2i\theta}}2|0,2\rangle ,
\]

the spin-one operator \(J_x\), whose adjacent off-diagonal entries are \(1/\sqrt2\), has expectation \(\cos\theta\). Accept with constant probability \(s\) in that sector and take the two accepted effects to be \(s[I\pm(dI+vJ_x)]/2\). They are positive when \(|d|+|v|\le1\) and give any conditional fringe \(d+v\cos\theta\) with that constraint. At erasure acceptance 0.053 the required \(s\) is only about 0.29. One-photon trials can have completely selected temporal modes in this example. It matches the given acceptance and fringe amplitude, with no claim that it reproduces the authors' separately calibrated apparatus or the full dataset. A complete early measurement of *all* temporal occupation numbers would kill the fringe in the two-photon sector as well.

## Isolate the one-photon fringe

A heralded single-photon input allows a direct test. Weak coherent inputs also suffice if different mean photon numbers are randomly interleaved and the common phase of each signal pulse is randomized independently of its encoded time-bin phase \(\theta\). Keep the optical reference and readout procedure fixed. Conditional on the input photon number \(n\), the prepared two-mode state must be the same at each intensity, with no auxiliary information about intensity available to the detector. [Photon-number decoy method](https://doi.org/10.1103/PhysRevLett.94.230504).

Give a trial value \(+1\) or \(-1\) for the two nuclear spin readouts after all herald conditions, and zero when it is rejected. Let \(h(\mu)\) be the **unnormalized** first Fourier coefficient of the mean of that value under uniform \(\theta\). This uses all input trials in its denominator. For Poisson light,

\[
h(\mu)=e^{-\mu}\sum_{n\ge1}\frac{\mu^n}{n!}c_n .
\]

The vacuum coefficient vanishes because it carries no encoded phase. Every \(|c_n|\le2/\pi\), by choosing the complex phase of the coefficient and bounding the corresponding integral by the mean of \(|\cos\theta|\). For \(J(\mu)=e^\mu h(\mu)/\mu\) and two intensities \(\mu>\nu>0\), define

\[
L=\frac{\mu J(\nu)-\nu J(\mu)}{\mu-\nu}.
\]

The two-photon term cancels. The absolute error from all higher occupations obeys

\[
|L-c_1|\le B=\frac2\pi\sum_{n\ge3}
\frac{\nu\mu^{n-1}-\mu\nu^{n-1}}{(\mu-\nu)n!}.
\]

For mean photon numbers 0.05 and 0.15, \(B=0.000837\) in the one-photon Fourier coefficient. For 0.10 and 0.30 it is 0.00352. These are deterministic preparation-sector bounds. Sampling uncertainty in both measured coefficients and independent tests for phase leakage into the vacuum or reference must be included when applying them.

## Compare the result with a proposed first trigger

Let \(a_1\) be the true one-photon acceptance averaged over \(\theta\). If an average fraction \(q_H\) of accepted single photons has already acquired a complete early-versus-late record, only the remaining fraction can carry a first harmonic. Specifically, on the two-mode one-photon space write \(A\) for the acceptance operator and \(O\) for the signed readout. Positivity gives \(-A\le O\le A\) and \(|O_{EL}|\le\sqrt{A_{EE}A_{LL}}\le\operatorname{Tr}(A)/2\). The first harmonic is \(O_{EL}/2\), up to conjugation. Applying the bound to the component with no complete record gives

\[
q_H\le 1-\frac{2|c_1|}{a_1}
\le 1-\frac{2[|L|-B]_+}{a_1}.
\]

The components in this test are fixed physical operations on the input space. The proposed sharp operation and its accessible records must together carry only a dephased state of the temporal alternatives to the later apparatus. A phase stored in an accessible auxiliary mode before the putative selection would also have to be accounted for. The bound saturates for equal acceptance of the two bins, with complete dephasing in fraction \(q_H\) and an ideal phase readout on the remaining fraction. An upper confidence bound on \(a_1\) can be substituted. For example, with phase-averaged total acceptance \(Y(\nu)\) and vacuum acceptance \(a_0\), nonnegative yields give \(a_1\le[e^\nu Y(\nu)-a_0]/\nu\).

The first-trigger model can be calibrated by feeding only the early or the late mode and testing when the proposed physical record is present. When a trigger claims to select the temporal mode before the erasure, the corresponding sharp fraction must obey the bound above in the same accepted population. A trigger associated only with photon presence need not damage the early-late coherence. The experiment and proposed control thus test **which physical alternative a trigger chooses**, which ordinary click counts cannot determine. [Independent first-trigger law](independent-trigger-law.md).

Run `python time_bin_arrival_record_check.py NATURE_PDF` with PyMuPDF and NumPy to reproduce the figure extraction, the explicit two-photon example and the decoy bound. The decoy and independently heralded single-photon tests remain proposed.
