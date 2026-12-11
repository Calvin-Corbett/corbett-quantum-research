# Does each photon leaked by a stable latch fix its phase?

A bistable superconducting resonator can store opposite phases as long-lived alternatives. A suitable photon counter can register each leaked quantum without identifying the phase. Earlier work in this repo analyzed reversing the known phase changes from those counts. This pass derives the different count statistics expected if some of the same leakage events irreversibly chose a phase. The unconditioned coherence decay has a counterintuitive dependence on the selection fraction. Conditioning on an actual count gives a more direct discriminator. [Earlier bistable-latch analysis](bistable-phase-latch.md)

## The loss event can flip the interference sign

For well-separated stable phases $|+\alpha\rangle$ and $|-\alpha\rangle$, one photon loss applies $a|\pm\alpha\rangle=\pm\alpha|\pm\alpha\rangle$. It therefore multiplies the relative phase between the two alternatives by $-1$. A record of the photon count can track that sign. The cat stabilization maintains the displacement parameter $n=|\alpha|^2$, and for large $n$ the losses are Poisson at rate $\mu=\kappa n$, where $\kappa$ is the single-quantum energy decay rate. In the proposed alternative, fraction $p$ of the actual losses sharply dephase in the phase-well basis. Those losses erase the relative phase regardless of its sign. This model changes the operation at a loss, with the loss rate held fixed. [Photon-jump tracking](https://doi.org/10.1038/nature13436) · [Coherent control of a bistable resonator](https://doi.org/10.1038/s41586-024-07294-3)

Conditioned on $k$ actual losses and no other noise, the signed coherence is $[-(1-p)]^k$. Averaging over the Poisson count gives

$$
C_{\rm unrecorded}(t)=e^{-(2-p)\mu t}.
$$

A larger fraction of sharp phase decisions therefore makes the unrecorded decay slower in this model. A reversible single loss would give a negative interference contribution, while a phase selection gives zero. If a separate, independent phase-decay mechanism is also present, it changes the total decay rate and prevents inferring $p$ from this lifetime alone.

There is an exact finite-overlap version in the projected cat subspace. In the orthogonal even and odd states $|C_e\rangle,|C_o\rangle$, the one-photon jump has $a|C_e\rangle=\alpha\sqrt{\tanh n}|C_o\rangle$ and $a|C_o\rangle=\alpha|C_e\rangle/\sqrt{\tanh n}$. The phase-well basis for the sharp event is the pair of orthogonal sum and difference states of these cats. The total jump intensity out of each parity is $\mu_e=\kappa n\tanh n$ and $\mu_o=\kappa n\coth n$, respectively. On parity populations a reversible jump exchanges them. A sharp phase decision after that jump leaves the outgoing even and odd populations equal. The parity difference $z$ obeys

$$
z(t)=\operatorname{sech}(2n)+[z(0)-\operatorname{sech}(2n)]
      e^{-(2-p)\kappa n\coth(2n)t}.
$$

This is exact for the effective jump projected onto the stabilized two-state manifold. Leakage from that manifold, thermal photon gain and perturbations of the stabilizing drive have to be calibrated separately.

## Why conditioning on one count exposes the selection

Collect true loss photons with efficiency $\eta$ and allow independent dark counts of intensity $d$. In the large-$n$ model, given the number $m$ of registered counts in the gate, each is genuine with probability $f=\eta\mu/(\eta\mu+d)$. Correct the phase by $(-1)^m$. The signed corrected coherence is

$$
C_m(t)=C_{\rm base}(t)\,
     e^{-(2-p)(1-\eta)\mu t}
     [\,2f-1-fp\,]^m.
$$

Here $C_{\rm base}$ includes preparation, measurement and any phase decay independent of the count. Genuine registered counts contribute $1-p$ after correction. A dark count contributes $-1$ because the applied phase correction is spurious. Missed losses supply the exponential factor. Thus $C_1/C_0=2f-1-fp$. This ratio cancels the contribution of missed photons and any independent, count-blind loss of contrast. Signed parity or a calibrated reference quadrature is needed because taking absolute values discards the sign of a dark-count correction.

With dark counts negligible, averaging the corrected signal over all registered outcomes gives a decay rate $\mu[2(1-\eta)+p(2\eta-1)]$. At exactly 50% collection this average is independent of $p$. The separately recorded zero- and one-count results still distinguish the models.

The exact finite-overlap count law can use a two-state generator. Write $D=\operatorname{diag}(\mu_e,\mu_o)$ and let $L=[(1-p)X+p\mathbf{1}\mathbf{1}^{\mathsf T}/2]D$, where $X$ exchanges the two parity populations. The generating matrix for the registered count is $-D+(1-\eta+\eta s)L+d(s-1)I$, with $s$ the counting variable. Its coefficients give the unnormalized even and odd parity populations for each count. The checker evaluates this matrix and compares it with the simple count formula across both large and small cats.

## Compare with reported phase and loss lifetimes

In Réglade et al.'s 2024 bistable resonator, I extracted the 15 vector markers in Fig. 4(c) and independently read the two plotted slopes. The through-origin fit is $0.024766$ MHz per photon for $\Gamma_Z/2\pi$ and matches the solid line. The dashed reference is $0.018600$ MHz per photon. The solid slope is about one third larger. Converted using the ordinary loss formula, these give effective lifetimes of 12.85 and 17.11 microseconds, respectively. The device section independently quotes a 17 microsecond single-photon lifetime. The paper's caption gives the same direction as the plotted slopes and quotes a 25% difference. Its body text says the inferred lifetime is 25% longer, which has the opposite sign. The numerical comparison here uses the plotted points and reference. [Réglade et al., Fig. 4(c) and device parameters](https://arxiv.org/pdf/2307.06617) · [Published article](https://doi.org/10.1038/s41586-024-07294-3)

I also extracted nine phase-lifetime markers and error bars from Fig. 4(b) of Hazanov et al.'s 2026 preprint. Their reported single-photon reference is $T_1=8.2\pm1.6$ microseconds at those operating points. Where the measured latch stability reaches seconds-long bit-flip times, the phase lifetime is still much shorter. At $n=24.2$ the digitized phase lifetime is about 113 ns. Loss alone gives approximately 169 ns for reversible loss and 339 ns if every loss selects a phase. The nine data points span $nT_Z=2.42$ to $5.28$ microseconds, compared with the nominal loss-only predictions of 4.1 and 8.2 microseconds. Fitting one scale to all nine points gives 3.87 microseconds with poor residuals. These are plot-level comparisons with different operating points and a varying loss calibration. Additional ordinary decay can mask a slower loss contribution, so neither figure estimates a physical selection fraction without a controlled loss change or a count-conditioned measurement. [Hazanov et al., preprint Fig. 4 and Methods](https://arxiv.org/abs/2611.04868)

## Test a timed loss port on the same latch

Hold $n$ and the stabilization fixed. Open a calibrated extra loss port during a fixed gate and match preparation and final parity readout across different loss settings. A sweep of the extra loss rate $\kappa_{\rm add}$ predicts an excess parity-decay slope of $(2-p)n\coth(2n)$ if that port adds only the specified loss process. Check heating, phase drift, and changes in the stabilizer separately. A count-conditioned measurement through that port gives an independent test using the zero- and one-count classes at the same setting. Tunable cavity loss and photon-parity tracking have both been demonstrated. [Tunably induced loss](https://doi.org/10.1103/PRXQuantum.5.020321) · [Tracking photon jumps](https://doi.org/10.1038/nature13436)

For an illustrative gate with mean one actual loss, 65% efficiency and mean 0.05 dark counts, $C_1/C_0$ is 0.857 for reversible losses, 0.625 for a selection probability of 0.25, and −0.071 if every true loss chooses a phase. These are design predictions. A positive, calibrated lower bound for the ratio rules out compulsory selection at the tested loss event if the count calibration and source controls support the model. To test irreversibility at a detector's later electrical latch, keep the count record and introduce that latch at a controlled time before the final phase readout. Latch-induced phase disturbance has to be distinguished from genuine loss of coherence by a recovery control.

Run [cat_loss_selection_check.py](cat_loss_selection_check.py) with the two arXiv PDFs in the order linked above. It requires Python, NumPy, SciPy and PyMuPDF. It checks the finite-cat formulas against exact matrix evolution and independently digitizes both published or preprint figures.

