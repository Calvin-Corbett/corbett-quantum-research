# Can a detector report parity before the exact photon number is selected?

A superconducting detector has reported even or odd photon number in a single shot while leaving the reflected field in a superposition of different numbers. The archived state reconstructions limit any mixture of already definite photon numbers to **3.32% in the even reconstruction and 1.65% in the odd reconstruction**, allowing for the rounding of every matrix entry. Those are bounds on the archived reconstructions. The archive does not supply the statistical and systematic uncertainty required to give those percentages experimental confidence levels. [Besse et al., Phys. Rev. X 10, 011046 (2020), Sec. V and Fig. 3](https://doi.org/10.1103/PhysRevX.10.011046) · [ETH Zurich figure data](https://doi.org/10.3929/ethz-b-000432919).

## What the detector couples to

The circulating microwave pulse reflects from a cavity coupled to a transmon. At the operating point one photon adds approximately \(\pi\) to the relative phase of the two transmon states. With the transmon prepared in a Ramsey superposition, an idealized reflected number state evolves as
\[
 |n\rangle|+\rangle
 \longmapsto |n\rangle\frac{|g\rangle+(-1)^n|e\rangle}{\sqrt2}.
\]
An ancilla readout after the second Ramsey pulse registers parity without absorbing the traveling pulse. The experiment uses a separate phase-preserving amplification and heterodyne chain to characterize the reflected field. It records that field jointly with individual ancilla readouts. An even result can therefore coexist with a coherent superposition of zero and two photons, and an odd result with a superposition of one and three. The physical phase shift explains why the two detector outputs correspond to even and odd. [Experiment, Fig. 1 and Secs. II and V](https://doi.org/10.1103/PhysRevX.10.011046).

A model in which an early event fixes the exact photon number, followed by phase-covariant propagation and a phase-covariant parity instrument on the pulse, predicts a number-diagonal output on those trials. Passive loss can change the number while preserving diagonality. The hypothesis needs a calibration excluding coherent re-preparation of the reflected field from a separate quantum memory or phase reference. This test constrains a physical projection with the stated operational consequences. A hidden label that preserves coherence is outside that hypothesis.

## Bound any number-diagonal part of the reflected state

Let the conditioned density operator in the six reconstructed number levels be \(\rho=D+R\), with \(D=\operatorname{diag}(d_0,\ldots,d_5)\), \(d_n\ge0\), and \(R\succeq0\). A cohort on which exact number was made definite contributes to \(D\). Its weight is \(f=\operatorname{tr}D\). The maximum over such decompositions is the complement of the coherence weight. [Bu et al., coherence weight](https://doi.org/10.1103/PhysRevA.97.032342).

For any real symmetric \(W\succeq0\) with \(W_{nn}\ge1\),
\[
 f\ \le\ \operatorname{tr}(W\operatorname{Re}\rho).
\]
The contribution from \(D\) is at least \(f\), and the contribution from \(R\) is nonnegative. A real \(W\) uses only the experimentally archived real matrix. Let \(M\) be that printed matrix, \(\operatorname{tr}M=1\). If each entry differs from \(\operatorname{Re}\rho\) by at most \(\epsilon\), trace normalization makes the identity part of the uncertainty cancel:
\[
 f\le\operatorname{tr}(WM)+\epsilon\sum_{n,m}|W_{nm}-\delta_{nm}|.
\]
No positive-semidefinite repair of the archived matrix is needed. Both archived real matrices have small negative eigenvalues at their printed precision. The checker uses exact rational Gram matrices plus a nonnegative diagonal addition to prove \(W\succeq0\) and \(W_{nn}\ge1\). It also verifies exact positive-definite residual examples inside the rounding intervals, giving lower bounds on the *mathematically compatible maximum*. These examples do not estimate a fraction that actually collapsed.

| Assumed absolute error on each matrix entry | Even upper bound | Odd upper bound |
| --- | ---: | ---: |
| \(0.0005\), rounding to three decimal places | 3.32% | 1.65% |
| \(0.005\), sensitivity case | 7.57% | 8.35% |
| \(0.010\), sensitivity case | 10.33% | 14.57% |

For the rounding interval, the feasible examples reach 3.2309% and 1.5926%, respectively. Those values and the certified upper bounds bracket the maximum across the interval. The larger error margins in the table show sensitivity. They are assumptions, with no claim that they represent the apparatus's errors. The matrix results refer to the six-level reconstruction of the reflected mode conditioned on the parity result. They do not cover the unmeasured higher-number tail or every incident pulse.

The published fidelities without correcting for ancilla readout errors also give a weaker cross-check directly on the reported parity cohorts. If \(F\) is the overlap with the target cat and \(u\) is that cat's largest number-state probability, then \(F\le(1-f)+fu\). At \(\alpha=1.06\), \(u\) is about 0.589 for the even cat and 0.817 for the odd cat. The paper's uncorrected \(F=0.86,0.91\) imply point-estimate bounds of about 34% and 49%. The even overlap calculated from the archived real matrix and the stated real-amplitude, six-level target is 0.8944, while the paper quotes a corrected even fidelity of 0.88. The witness uses the archived matrix as its own input. Figure 8 independently shows a sizeable phase-sensitive \(\operatorname{Re}\langle a^2\rangle\) in both parity cohorts, which would vanish on a number-diagonal state. The even and odd row order stated in the Fig. 8 data header appears reversed relative to the colored groups in the plotted figure. The matrix percentages use only the unambiguous Fig. 3 files. [Experiment, Sec. V and Appendix D](https://arxiv.org/pdf/1912.09896) · [Source files for Figs. 3 and 8](https://www.research-collection.ethz.ch/entities/researchdata/6d51ba08-c165-4232-a27b-385b2c794eb6).

## Measure preservation of unknown same-parity amplitudes

Prepare a protected reference qubit entangled with \(|n\rangle\) and \(|n+2\rangle\) of the incident pulse. For even and odd heralds use \(n=0\) and \(n=1\), respectively. The ideal parity phase gives both components the same transmon state. Their reference entanglement survives after the corresponding parity has become a classical single-shot record. Exact-number projection instead gives a separable mixture, whose Bell fidelity can reach at most \(1/2\). Logging unnormalized herald probabilities, the complete reference tomography, and the higher-number tail would test the instrument without treating a fitted state in a truncated space as the full cohort.

With a systematic per-photon phase of \(\pi+\delta\), the overlap of the two ancilla states has modulus \(|\cos\delta|\). This is the ordinary Schur multiplier on the same-parity coherence when the ancilla record is discarded. Conditioned on a meter projector \(|r\rangle\langle r|\), the amplitudes are instead multiplied separately by \(k_r(n)=\langle r|[|g\rangle+e^{in(\pi+\delta)}|e\rangle]/\sqrt2\). The measured parity instrument and these phase errors can be calibrated with number states and a Ramsey phase scan. An early exact-number projection would erase the protected-reference entanglement even at \(\delta=0\).

## Reproduction

Download the [ETH SourceData.zip content](https://www.research-collection.ethz.ch/server/api/core/bitstreams/7a76ba0e-3742-48c6-bb29-f5f599ba9f15/content). Run `python research/2026-12-outcome-selection/verify_parity_number_selection.py SourceData.zip`. The archive is CC BY 4.0. The checker validates its SHA-256, reads `Fig3a.dat` and `Fig3b.dat`, and verifies the bounds and the two feasible decompositions using exact rational arithmetic with the standard library. The file contains derived optimization witnesses, with the original figure data kept at ETH.
