# How much early selection can an optical path tag conceal?

At the same total quartz thickness, the plotted polarization concurrence is $0.0246$ without the recovery apparatus and $0.5176$ with it. Xu et al. also measured a CHSH value of $2.210\pm0.003$ for the recovered, retained pairs. This is direct evidence that the local optical apparatus can recover correlations with a separate photon after a polarization-dependent path tag. The experiment discarded the dark outputs. The fraction of all input pairs that could have undergone a sharp projection at the path tag therefore needs a separate test. [Xu et al., experimental setup, Fig. 2 and Bell measurements](https://arxiv.org/abs/1010.1983v2).

## What the measured light rules out

The photon pair starts close to $(|HH\rangle+|VV\rangle)/\sqrt{2}$. Quartz adds a frequency-dependent phase $\theta(\omega)$ to one polarization of photon B. Ignoring frequency averages those phases and reduces polarization entanglement. A beam displacer then correlates B's polarization with its optical path. The local recovery circuit recombines paths and changes the weighting of the optical frequencies of retained pairs. Photon A is the reference. The verifier reads the two vector markers and the ends of their drawn error bars near a total thickness of $780\lambda_0$, where $\lambda_0=800\,\mathrm{nm}$.

| Fig. 2 panel | Total thickness in $\lambda_0$ | Concurrence | Drawn interval |
| --- | ---: | ---: | ---: |
| A, quartz only | 780.12 | 0.0246 | 0.0026–0.0459 |
| C, with local recovery | 780.20 | 0.5176 | 0.4935–0.5423 |

The paper independently reports $0.518\pm0.025$ at the recovery maximum in panel C. Both comparisons are from the same experiment. They do not give an input-to-output transmission probability. [Xu et al., Fig. 2](https://arxiv.org/abs/1010.1983v2).

If the tag always made an exact H/V projection of B before recovery, then for the ideal correlated input it would also fix the H/V polarization of A in each projected run. Subsequent operations local to B could keep or discard those runs, but could create no entanglement with A's polarization. The port-conditioned quantum states of the hit runs obey $S\le2$ for calibrated CHSH observables. By linearity and the quantum upper bound $2\sqrt{2}$, the reported values $S=2.336$ and $S=2.210$ imply at least 40.6% and 25.3% unprojected pairs within the respective retained samples in this ideal-input model. This uses a single retained ensemble for the analysis settings, as in a calibrated entanglement witness. The coincidence samples from the paper provide neither the leakage calibration needed to make these percentages robust to imperfect input nor a Bell test immune to setting-dependent losses.

## An event fraction bound that includes the discarded ports

Repeat the optical tag with a protected reference A, all output ports recorded, and a pair herald or independent input-pair calibration that does not reveal polarization. Suppose a fraction $f$ of the input ensemble is hit by an exact projection of the H/V path tag, with a constant or varying rate, and the rest can retain its input phase. Let $\ell=p_{HV}+p_{VH}$ be the wrong-polarization probability, calibrated at the tag. The two polarization bases are taken in the same order, A then B. The hit and no-hit contributions can have different populations. Their subnormalized populations add up to the calibration populations. After the tag, condition on any B-local recorded port $r$. Let $\sigma_r$ be the two-polarization output density matrix for that port, normalized to the **input pair rate**. An absent event contributes zero.

Use the input-normalized coherence $V=2\sum_r|\langle HH|\sigma_r|VV\rangle|$, estimated from the corresponding $XX,YY,XY,YX$ correlations on each port. Port-dependent phase corrections can align the coherences. The sum can also be bounded from below with fixed phase corrections calibrated on a separate sample. No output is renormalized by its own count.

For a positive block on the two reference polarizations, with diagonal masses $a,b$ and cross block $C$, $\|C\|_1\le\sqrt{ab}$ by positivity. A local instrument on B cannot increase the sum of cross-block norms, including for non-Hermitian $C$. Apply trace-norm contractivity to the Hermitian block matrix with off-diagonal blocks $C,C^\dagger$ and zero diagonal, keeping the outcome register. The unprojected part can therefore supply at most $1-f$. In the hit part, projection leaves the blocks for B's H and V tags separate. If their wrong-polarization masses sum to $\ell_h$, then the cross-block norms satisfy

$$
V_{\rm hit}\le 2\sqrt{f_H^{\rm right} f_H^{\rm wrong}}
  +2\sqrt{f_V^{\rm right} f_V^{\rm wrong}}
  \le 2\sqrt{\ell_h(f-\ell_h)}.
$$

Here each $f_j^{\rm right}$ and $f_j^{\rm wrong}$ is an absolute mass in the hit component, and their total is $f$. The error budget gives $\ell_h\le\ell$. This argument allows arbitrary hidden B modes within each tagged polarization and even a hit probability correlated with leakage.

Maximizing over the unknown leak mass gives

$$
V\le 1-f+2\sqrt{h(f-h)},\qquad h=\min(\ell,f/2).
$$

Using a lower estimate of $V$ and an upper estimate of $\ell$, the resulting upper bound on the hidden event fraction is

$$
f\le \min\!\left(1,\ d+2\ell+2\sqrt{\ell d}\right),
\qquad d=1-V.
$$

For $f>d$ and $f>2\ell$, this follows by squaring $f-d\le2\sqrt{\ell(f-\ell)}$ and using the upper root. If either premise fails the bound already holds. For example, a future experiment measuring $V\ge0.90$ and $\ell\le0.001$ could bound sharp tag projections to at most 12.2% of input pairs. For a homogeneous independent event clock acting over a dwell time $T$, $f=1-e^{-\gamma T}$, so that example would give $\gamma T\le0.1301$. The dwell time is the real elapsed time while the path tag is separated. The example contrasts with a conditional measurement on the retained port.

## Recover both optical outputs

One proposed implementation reverses the path-labeling operation after the chosen dwell time, then routes B through a polarization-insensitive spectral interferometer. The latter implements both factors $(1\pm e^{i(\alpha_2\omega+\phi)})/2$, with controllable phase $\phi$. The plus factor is the scalar filter in the ideal accepted branch of Xu et al. The complementary factor is part of this proposed instrument. Both routes stay usable for polarization analysis. Phase shifts that depend only on the route align the recovered polarization coherence. This construction does not assign the two discarded ports in the original experiment to a single usable output. [Xu et al., Eq. 6 and discussion of the dark ports](https://arxiv.org/abs/1010.1983v2).

Let $\chi(\alpha)=\mathbb E[e^{i\alpha\omega}]$ over the independently calibrated B spectrum, with the initial quartz phase equal to $\alpha_1\omega$. For an ideally prepared correlated input, the two port coherences before rotation, in units where the source contrast is one, are

$$
z_\pm=\mathbb E\!\left[e^{i\alpha_1\omega}
                      \frac{1\pm\cos(\alpha_2\omega+\phi)}2\right].
$$

Ignoring the route gives $z_++z_-=\chi(\alpha_1)$, which may be close to zero. Accounting for both routes gives $V=|z_+|+|z_-|$. At the matched delay $\alpha_2=\alpha_1$, choose $\phi=-\arg[\chi(2\alpha_1)]/2$ when the double-delay characteristic function is nonzero. Then

$$
V\ge |z_+-z_-|=\frac{1+|\chi(2\alpha_1)|}{2}.
$$

If $\chi(2\alpha_1)=0$, the same bound holds at any $\phi$. This contrast uses every input pair in the lossless model even when the phase is almost completely hidden in the quartz-only control.

A finer, polarization-insensitive frequency sorter can direct frequency bands into $M$ equal bins of phase modulo $2\pi$. Give each bin its fixed negative center phase. Every surviving phase is then within $\pi/M$ of the reference and the ideal corrected contrast is at least $\cos(\pi/M)$ for any frequency distribution. Eight ideal bins give $0.924$. Transmission losses, unresolvable frequencies, imperfect preparation and phase drift must be included in the measured $V$. Vary the path tag's dwell time at fixed spectral filter and independently monitor arm stability. The experiment tests a specific early projection on the physical path tag. The later absorption events and the law, if any, that picks one recorded outcome remain open.

## Reproduce

Pass the arXiv v2 PDF to the verifier.


```text
python optical-path-selection-bound.py 1010.1983v2.pdf
```

The script reads Fig. 2 and checks the event bound on 500 mixed states with randomized local optical instruments. It checks the spectral two-port identity on 500 discrete spectra.
