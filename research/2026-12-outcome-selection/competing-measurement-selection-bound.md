# Rotate competing detector axes to bound a fixed physical selection process

Two continuous detectors can monitor incompatible properties of one qubit. The experiment of Hacohen-Gourgy et al. showed persistent motion under that competition, with independent tomography on subsets of detector records. The later detector-current data of Atalaya et al. show a small coherent rotation as well. A direct readback of their Fig. 3 gives $12.28\,\mathrm{kHz}$ with the reported rates held fixed, close to their $12\,\mathrm{kHz}$ fit. This distinction matters when using the qubit's motion to look for an additional process. The coherent rotation belongs to the Hamiltonian. The symmetric loss of phase sets the budget for additional unobserved projections. [Hacohen-Gourgy et al.](https://doi.org/10.1038/nature19762), [Atalaya et al.](https://doi.org/10.1038/s41534-018-0091-1).

If the additional process has a fixed physical axis or distribution of axes, rotating the measurement plane changes the part of the apparatus noise that can conceal it. Three settings with sufficiently different normal axes can cap the total rate without knowing the candidate axis. The inequalities below apply to positive, Markovian, unobserved dephasing added to the calibrated measurement. They also show what additional observation is needed to distinguish an exact projection from random phase noise.

## Separate the coherent rotation from phase loss

Let $n_1,n_2$ denote the two measured Bloch axes and let $\dot r=Mr$ be the unital ensemble dynamics. Atalaya et al. show that for positive lag and their phase-backaction-free detector model the normalized correlation with detector $i$ earlier and detector $j$ later is

$$
K_{ij}(\tau)=n_j^{\mathsf T}e^{M\tau}n_i.
$$

The leading term in $K_{12}-K_{21}$ is $\tau n_2^{\mathsf T}(M-M^{\mathsf T})n_1$. Thus a static unobserved dephasing rate gives no linear term in the antisymmetrized correlator. A residual coherent rotation does. In the published setup the two axes are in the $xz$ plane and the residual Hamiltonian rotates about $y$. Their angles, detector gain and filtering are calibrated. [Atalaya et al., Eqs. 9–19 and Fig. 3](https://arxiv.org/abs/1702.08077).

I extracted the blue trace in the embedded Fig. 3 image and fitted the finite-lag expression with $\phi=\pi/2+0.036$, $\Gamma_z=\Gamma_\phi=1/(1.3\,\mu\mathrm{s})$ and, in fixed-decay fits, the published background rate. The published electronics have finite bandwidth, so the fit over $0.2$–$3.45\,\mu\mathrm{s}$ avoids the earliest points. The other windows test sensitivity. The figure pixels are correlated and provide no shot-level confidence interval.

| Lags included ($\mu\mathrm{s}$) | Rotation with fixed decay (kHz) | Rotation with fitted decay (kHz) |
| --- | ---: | ---: |
| 0.05–3.45 | 12.265 | 12.235 |
| 0.20–3.45 | 12.277 | 12.288 |
| 0.30–3.00 | 12.460 | 12.239 |
| 0.50–2.80 | 12.614 | 12.668 |

The fitted decay in the second row is $0.7948\,\mu\mathrm{s}^{-1}$, consistent with the nominal $1/1.3+(1/60+1/30)/2=0.7942\,\mu\mathrm{s}^{-1}$. The fit diagnoses rotation and in-plane decay. Estimating a three-dimensional phase-loss matrix for a new setting needs independent ensemble tomography, including the normal to the measurement plane.

## Let the detector noise constrain an additional selection process

A sharp projection at independent rate $\gamma$ in the eigenbasis of $m\cdot\sigma$, with unit $m$, gives the unobserved Bloch drift

$$
\dot r=-\gamma(I-mm^{\mathsf T})r .
$$

Represent a mixture of such possible clocks by a positive matrix $Q=\int mm^{\mathsf T}d\gamma(m)$. Its trace is the total event rate. Use the same convention for all ordinary Hermitian Pauli dephasing. If $S=-(M+M^{\mathsf T})/2$ is measured on all three axes, the corresponding total rate matrix is

$$
K_{\rm tot}=\tfrac12\operatorname{Tr}(S)I-S .
$$

This follows from $S=\operatorname{Tr}(K_{\rm tot})I-K_{\rm tot}$. In the monitor model of the paper, detector $i$ independently certifies an observed rate $k_i=1/(2\tau_i)=\eta_i\Gamma_i$ from output responsivity and noise. The sufficient assumption is that the remaining unobserved dynamics after subtracting those monitored terms have a positive Pauli rate matrix. Calibration against elementary drives and independent decays is needed if additional coherent, nonunital or non-Markovian terms are relevant.

For setting $s$, define the budget $B_s=K_{{\rm tot},s}-\sum_i k_{i,s}n_{i,s}n_{i,s}^{\mathsf T}$. Known ordinary unobserved rates can be subtracted if independently established; leaving them in gives a conservative budget. The extra selection process obeys

$$
0\preceq Q\preceq B_s.
$$

For one candidate axis $m$, the exact maximum $\gamma$ compatible with the budget is $1/(m^{\mathsf T}B_s^+m)$ for $m$ in the support of $B_s$, and zero otherwise. Here $B_s^+$ is the inverse on that support. Multiply the matrix inequality by its inverse square root on the support to obtain a rank-one positive-semidefinite test.

In the Atalaya configuration, the reported $\eta_z=0.49,\eta_\phi=0.41$ and dephasing times $1.3\,\mu\mathrm{s}$ give $0.3923$ and $0.4538\,\mu\mathrm{s}^{-1}$ of unobserved budget along the two detector directions. Their separately quoted $T_1=60\,\mu\mathrm{s}$ and $T_2=30\,\mu\mathrm{s}$ enter the rotated Bloch model as $S_{\rm bg}=\operatorname{diag}(0.025,0.03333,0.025)\,\mu\mathrm{s}^{-1}$. Including all of this as potential budget gives trace $0.8878\,\mu\mathrm{s}^{-1}$, but only $0.00833\,\mu\mathrm{s}^{-1}$ along the normal $y$. Thus their nominal calibration allows an added clock far more readily along either measured direction than along the unmonitored normal. These rates are a model-budget evaluation of published calibration values, not an experimental confidence bound on a hidden event. [Atalaya et al., Eqs. 4–8 and experimental parameters](https://arxiv.org/abs/1702.08077).

## Rotate the plane while keeping the physical candidate fixed

For each setting choose a calibrated low-budget probe direction $u_s$. If the physical clock is fixed in the common frame, its rate matrix $Q$ must fit all settings. Put $F=\sum_s u_su_s^{\mathsf T}$. Then

$$
\lambda_{\min}(F)\operatorname{Tr}Q
\le \operatorname{Tr}(FQ)
\le \sum_s u_s^{\mathsf T} B_s u_s.
$$

The first inequality uses $Q\succeq0$; the second follows from the budget of each setting. If the probe directions span three dimensions, this gives a finite bound on the total rate for *any* axis distribution of the specified type. The normals need not be perfectly orthogonal. Their calibration determines the smallest eigenvalue. A setting with an independently known time-dependent transformation $R_s(t)$ of the physical candidate uses the averaged $R_s(t)^{\mathsf T}u_su_s^{\mathsf T}R_s(t)$ in $F$ if the dynamics admit that rate averaging. A passive relabeling of the same detector and candidate axes supplies no new constraint.

Illustratively, three orthogonal normals each calibrated to the $0.00833\,\mu\mathrm{s}^{-1}$ budget of the one published orientation would cap the total fixed-clock rate at $0.0250\,\mu\mathrm{s}^{-1}$, about 36 times below that one setting's trace budget. Those additional planes have not been measured in the cited experiment. Generating them requires changing the monitored properties relative to the proposed physical axis, including accounting for the Rabi rotating frame. A mechanism whose rate or axis follows the detector setting falls outside the common-$Q$ inference.

## What the detector records can distinguish

The exact projection channel averaged over its two outcomes is $\Delta_m=(\mathrm{Id}+\operatorname{Ad}_{m\cdot\sigma})/2$. A Poisson process of hidden projections at rate $\gamma$ thus has the same generator as hidden unitary phase flips at rate $\gamma/2$. This remains true with noncommuting monitored channels. Interleave the same monitored instruments with the two equal hidden channels over short intervals. Every accessible outcome string has the same probabilities and conditional states, even if later controls depend on the registered outcomes. Taking the continuous limit preserves equality for the specified independent, Markovian processes. This argument uses a clock whose extra event label is inaccessible to the monitored instrument.

A process offered as the physical cause needs an independently testable event effect. For example, suppose its putative physical carrier can supply a tag whose false-positive fraction is bounded by $\epsilon$ in the selected ensemble. Prepare both signs of a known transverse Bloch component, time-tag the suspected event, then measure signed retention of that component using calibrated, matched local controls. For an exact projection at a true tag the retained component is zero. For a calibrated $\pi$ phase flip it changes sign. If both inputs have the same tag rate, false positives can contribute at most $\epsilon$ to normalized transverse retention for a projection. A true phase flip retaining baseline contrast $v$ gives signed retention at most $-(1-\epsilon)v+\epsilon$. The calibration must verify that the marker and tomography cannot write a fresh input-dependent transverse phase. This tag measurement is a separate physical requirement on a proposed mechanism, beyond the readout of the two competing observables.

## Reproduce

Pass the Atalaya arXiv PDF to the verifier.


```text
python competing-measurement-selection-bound.py 1702.08077.pdf
```

The script uses PyMuPDF, NumPy and SciPy. It digitizes the reported antisymmetrized correlator, reconstructs the nominal budget, and checks the rank-one and common-rate bounds on 500 synthetic calibrations.
