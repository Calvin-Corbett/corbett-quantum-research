# What does an electronic quantum eraser establish about the outcome?

Two nearby electron interferometers can show recovered phase in their output current correlations. In a balanced single-pair model, the phase scans used in the electronic eraser have an exact ambiguity: the coherent interacting state and an explicitly separable state give identical joint output probabilities for every such scan. Directly reading which arm the system electron takes in one additional setting breaks that ambiguity.

## What the electronics actually measured

Weisz et al. coupled two electronic Mach–Zehnder interferometers by Coulomb interaction. The experiment used balanced beam splitters for the phase scans and measured the cross-correlation of two drain currents, rather than time-tagging separate electron pairs. At different magnetic fields the current cross-correlation versus the system's phase moved between strong and weak fringes. We digitized Figures 4c–d from the archived preprint. Around the marked 103 µT cut, the cross-correlation visibility is about 0.083 and the which-path proxy is 0.179 in its arbitrary units. Around 140 µT they are about 0.026 and 0.252. These are plot estimates over narrow windows, rather than direct event probabilities. The which-path proxy was inferred using the detector's noise response. The authors also report excess noise and that the eraser signal amplitude exceeds their ideal model estimate. The two panels cannot be combined as absolute spin or path correlations without additional calibration. [Published experiment](https://doi.org/10.1126/science.1248459) · [Figure 4 and methods](https://arxiv.org/pdf/1309.2007v2)

## An exact ambiguity of the balanced phase scans

Take a single electron in each interferometer, split evenly into its two arms. Let \(Z_S,Z_D\) denote the system and detector arm observables and let \(\gamma\) be the phase acquired when the two electrons occupy the interacting arms. After absorbing fixed local phase offsets, the controlled phase from that interaction is \(e^{i\gamma Z_SZ_D/4}\). On the initial state \(|+_x,+_x\rangle\) it gives

$$
|\Psi\rangle=\cos(\gamma/4)|+_x,+_x\rangle+i\sin(\gamma/4)|-_x,-_x\rangle.
$$

The balanced final splitters followed by current counting measure equatorial observables \(X_\phi=X\cos\phi+Y\sin\phi\). With \(\phi,\vartheta\) the two phases, and \(s,d\in\{-1,1\}\) the signed port outcomes, the entire joint distribution is

$$
P(s,d\mid\phi,\vartheta)=\tfrac14\left[1+s\,u\cos\phi+
d\,u\cos\vartheta+sd\,\cos\phi\cos\vartheta\right],\qquad
u=\cos(\gamma/2).
$$

The same expression follows if each pair is prepared in the product state \(|+_x,+_x\rangle\) with probability \(\cos^2(\gamma/4)\) and \(|-_x,-_x\rangle\) otherwise. There is no entanglement in this second preparation. The two models have the same marginals, all four joint probabilities at arbitrary phases, and the same connected correlation \((1-u^2)\cos\phi\cos\vartheta\). The ambiguity is exact for the model's equatorial outcomes. It does not make the experimental circuitry a classical mixture or reproduce every possible calibration with a different prepared input.

There are two separate implications. In the calibrated single-pair experiment, a sharp \(Z_S\) projection before the final analysis would remove the system arm off-diagonal block and erase its equatorial correlation with the detector. The nonzero recovered signal is evidence of phase coherence under the phase-analysis model. The alternative separable preparation retains that coherence in each local state. Thus recovery of the phase can exclude complete arm projection without establishing entanglement from those phase scans alone.

## Read an arm directly to break the ambiguity

Use the existing balanced \(X_S,X_D\) readout for one correlator. For the other, set the system's final splitter to route its arms separately so it reads \(Z_S\), and read \(Y_D\) in the detector. Use the same incident preparation and interaction, with the setting changes downstream. The inequality

$$
\mathcal W=|\langle X_S X_D\rangle|+|\langle Z_S Y_D\rangle|\le1
$$

holds for separable states. On a product it follows from the norm bound on the two relevant Bloch-vector components of each electron, and convexity gives the mixed-state case. The coherent pair gives \(\mathcal W=1+|\sin(\gamma/2)|\). The separable reproduction of the phase scans gives \(\mathcal W=1\). The arm–quadrature cross-correlation distinguishes them because it measures the system arm and the detector phase on the *same input ensemble*, rather than inferring a path sensitivity from the shape of a separate fringe.

Using the interaction scale \(\gamma\simeq\pi/12\) reported for the 0.5 nA setting gives an ideal witness of 1.131. If all four local axes have equal independent readout contrast \(v\), the raw witness would require \(v>0.941\) in that model. If the imperfect visibility instead consists of equal local, unrecorded phase damping in the two arm bases, the modeled pair itself remains entangled only for \(v>\sqrt{1+\sin^2(\gamma/2)}-|\sin(\gamma/2)|=0.878\). The latter threshold follows by partial transposition: the central populations in the \(X\) basis are \((1-v^2)/4\) and the exchanged off-diagonal magnitude is \(v|\sin(\gamma/2)|/2\). The paper's individual interferometers showed visibility of about 0.66. That figure alone does not identify an analyzer contrast, a physical dephasing channel, or the entanglement of the interacting electrons. The two thresholds are design comparisons under their respective assumptions.

## Connect the witness to the counted electrons

If exactly one electron is launched into each register per cycle, let \(N_S,N_D\in\{0,1\}\) count a selected port in that cycle. For each analyzer setting the raw pair correlation satisfies

$$
\langle sd\rangle=4\operatorname{Cov}(N_S,N_D)
+(2\langle N_S\rangle-1)(2\langle N_D\rangle-1).
$$

The covariance here must be the same-cycle covariance using calibrated detections. For stationary pulses, the integrated zero-frequency current cross-spectrum is proportional to the sum of the covariances over all cycle lags, including lag zero. For example, a detector stream that reports each outcome one cycle late can have the same zero-frequency correlation as the aligned stream and zero covariance with the actual same-cycle partner if the source trials are independent. Two synchronized pulsed sources or calibrated measurements of the neighboring lags can test this pairing premise. An error \(\epsilon\) in either same-cycle covariance changes the corresponding contribution to the witness by at most \(4|\epsilon|\). The independent assumptions on detection and equal preparation can be tested with positive counts at both outputs. [Single-electron pulse and interferometer calibration](https://doi.org/10.1038/s41565-025-01888-2)

This extension tests *what survives between the interaction and readout*. The electronic eraser's current fringes give phase-sensitive evidence about that interval. An objective outcome law still has to specify the physical record or intervention at which the joint state loses abilities it had earlier, and how that differs from ordinary noise and unobserved correlations.

Run `python research/2026-12-outcome-selection/electronic_eraser_witness_check.py` with NumPy, Pillow and PyMuPDF. It reproduces the extracted figure estimates and checks the joint-probability identity, the witness threshold and the cycle-pairing example.
