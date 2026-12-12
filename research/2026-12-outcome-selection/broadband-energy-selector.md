# Can an energy-conserving detector choose a branch across a continuous range of tunnel gaps?

11 December 2026 · [Finite phase reference](finite-phase-reference-outcomes.md) · [Repeatable selection and the silence constraint](energy-conserving-repeatable-selection.md) · [Numerical checker](broadband-energy-selector-check.py)

A fixed discrete energy reference can support exact path clicks at its resonances. With a gap drawn from a continuous distribution, it gives zero exact clicks almost surely, even if the detector knows the gap in each run. A coherent continuous-energy reference can give exact clicks, but its mean energy bounds the number of gap settings it can serve. The sharp average bound is attained by a flat coherent energy packet. Unrecorded relative timing noise gives an independent obstruction: it keeps the energy spectrum intact and can fill every nominally dark output. These are restrictions on candidates that produce a branch record through an energy-conserving interaction.

## 1. Which part of the reference can make the event?

Use a zero-tilt tunneling doublet with energies 0 and $\delta>0$ and calibrated localized branches $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. The gap is held fixed during each trial, can vary between trials, and can be supplied to the detector as a classical setting. It carries no timing phase. Fix the initial pure reference state and its nonnegative energy law $\mu$. Any other independent resource starts invariant under time translation. The detector unitary conserves the total additive energy and the three flag effects, $+, -, ?$, commute with it. For an invariant measurement, compressing any initially stationary ancillary state leaves an invariant effect on the doublet and reference. A separately driven coherent timing resource must be included in the reference. [Loveridge and Busch, conservation and readable flags](https://arxiv.org/abs/1012.4362) · [Marvian and Spekkens, energy-shift modes of coherence](https://arxiv.org/abs/1312.0680).

The total energy law of the reference conditional on the signal energy 0 is $\mu$, and conditional on signal energy $\delta$ is its translate $\mu_\delta$. Use $\nu=\mu+\mu_\delta$ in the direct-integral form of the total-energy decomposition, with densities $u=d\mu/d\nu$ and $v=d\mu_\delta/d\nu$. At each total energy the two branch vectors are $(\sqrt u,\pm\sqrt v)/\sqrt2$ after absorbing calibrated phases into the energy modes. The two contributions are orthogonal at fixed energy because their signal energies are different. Energy-invariant flags can be optimized locally in each sector. A conclusive contraction must map the two inputs into orthogonal flag sectors. Symmetrizing over the branch swap, their output Gram matrix is the identity times the successful mass, which is at most the smallest input Gram eigenvalue $\min(u,v)$. One can attain it by attenuating the larger component to match the smaller, then writing the relative sign to a degenerate flag. Consequently the exact equal-prior success probability is

$$
P_{\rm exact}(\delta)=\int \min(d\mu(E),d\mu_\delta(E)). \tag{1}
$$

Choosing the same efficiency for both signs gives effective conclusive effects $P_{\rm exact}(\delta)|\pm\rangle\langle\pm|$. Thus if a conclusive event occurs its label is Born distributed for any input. These are the statistics of the instrument. Whether a physical jump actually occurs before the flag is measured is a separate dynamical hypothesis. [Ahmadi, Jennings and Rudolph, energy-invariant unambiguous readout on a ladder](https://doi.org/10.1088/1367-2630/15/1/013057).

Write $\mu=p(E)dE+\mu_s$, where the singular part lies on a Lebesgue-null set $N$. For almost every shift $\delta$, the translate of $\mu_s$ gives zero mass to $N$. This follows by integrating $\int 1_N(x+\delta)\,d\mu_s(x)$ over $\delta$ and applying Fubini. Its translate also has singular support, so it has no overlap with either continuous-density part. In particular a purely singular reference, including a finite or countable discrete ladder, has $P_{\rm exact}=0$ for almost every value in a continuous gap scan. For a ladder its exceptional shifts are among its level differences. For an arbitrary pure reference the only contributing weight for almost every gap is the absolutely continuous part in (1). A stationary broadband environment also cannot supply the requisite coherence simply by having a continuous noise spectrum. Invariance of its state makes the induced signal effects commute with signal energy, which gives identical probabilities for the two signs.

## 2. A sharp bandwidth budget for exact reports

Work in energy units and select $\delta$ uniformly from $(0,W)$, with a common reference preparation of mean energy at most $\mathcal E$. For the continuous density part $p$, write $m(z)=|\{E\ge0:p(E)>z\}|$. Its mass is at most one. At each layer $z$, the overlap contribution integrated from gap zero to gap $W$ counts pairs $x<y$ of points in that layer with $y-x\le W$. It is maximized for an interval of the same length $m$. One way to see this is to map the layer set monotonically to $[0,m]$ using its cumulative Lebesgue measure. The map preserves the layer measure and can only shorten the distances. The count is therefore bounded by

$$
g_W(m)=\int_0^W (m-\delta)_+\,d\delta.
$$

The energy of any layer is at least $m^2/2$, obtained by placing it against the lower end of the energy axis, so $\int m(z)^2dz\le2\mathcal E$. If the continuous part has unit mass, apply Jensen with probability measure $m(z)dz$. The function $g_W(m)/m$ is concave and increasing, equal to $m/2$ up to $W$, then $W-W^2/(2m)$. Thus the mean exact yield is at most $g_W(2\mathcal E)/(2\mathcal E W)$. For a continuous mass $w<1$, the same step gives $(w/W)g_W(2\mathcal E/w)/(2\mathcal E/w)$, which increases with $w$ at fixed $\mathcal E$. Hence over all pure references the sharp result is

$$
\sup \overline{P}_{\rm exact}=
\begin{cases}
\mathcal E/W,& 2\mathcal E\le W,\\
1-W/(4\mathcal E),& 2\mathcal E\ge W .
\end{cases} \tag{2}
$$

Both inequalities are equalities for a reference uniformly and coherently prepared across energies $[0,2\mathcal E]$. It gives $P_{\rm exact}(\delta)=(1-\delta/(2\mathcal E))_+$. The unrestricted bandwidth identity is also useful: $\int_0^\infty P_{\rm exact}(\delta)d\delta=\int m(z)^2dz/2\le\mathcal E$. This limits the total absolute gap range served by any fixed calibrated reference, even for a scan away from zero. Equation (2) optimizes the mean over the specified uniform scan with readout allowed to be tuned to the known gap. Retuning the *reference preparation* with the gap changes the optimization.

## 3. A branch that remains after the click

If a conclusive click also returns the source in the reported state, its pure source output factors from the rest. Let $s(E)dE$ be the unnormalized successful energy distribution of the rest, averaged over the two symmetric labels. The same per-total-energy Gram condition requires

$$
\frac{s(E)+s(E-\delta)}2\le\min[p(E),p(E-\delta)]. \tag{3}
$$

The convolution on the left is the energy law of the returned branch state plus the rest. As in the [finite ladder construction](energy-conserving-repeatable-selection.md), block-by-block contraction and unitary extension make this condition sufficient for a chosen pure successful rest amplitude $\sqrt{s}$. Leave the total energy unmeasured when writing the flag so that the returned branch retains its coherence.

Take a flat reference of width $B=2\mathcal E$ and resolve (3) into residue classes modulo $\delta$. A class with $N$ input energy levels has zero successful rest weight at its two ends. Adjacent interior weights must sum to at most $2/B$. The optimum sets every other interior weight to $2/B$, yielding $2\lfloor(N-1)/2\rfloor/B$ in that class. The upper bound follows by pairing adjacent entries, including an end zero when needed. Set $n=\lfloor B/\delta\rfloor$ and $r=B-n\delta$. Classes of length $n+1$ occupy residue measure $r$ and classes of length $n$ occupy $\delta-r$. Therefore the repeatable yield for this reference at $0<\delta\le B$ is

$$
P_{\rm keep}(\delta)=\frac{2}{B}\left[r\left\lfloor\frac n2\right\rfloor+(\delta-r)\left\lfloor\frac{n-1}{2}\right\rfloor\right]. \tag{4}
$$

For gaps above $B$ the yield is zero. A gap of exactly $B/2$ still allows exact reports if the source can be consumed, and it prevents any positive repeatable yield for the flat reference. At $B/3$ the repeatable yield is $2/3$. These changes are driven by the number of energy levels that can fit onto an exchange chain and can be tested by holding the reference width fixed as the gap is varied.

An objective one-attempt model can arm this interaction with an independently stipulated exponential clock of rate $\lambda$. Its two repeatable label probabilities by time $T$ are $P_{\rm keep}(\delta)(1-e^{-\lambda T})|a_\pm|^2$. If the attempt is inconclusive, no exact branch was reported. The no-label probability is $1-P_{\rm keep}(\delta)+P_{\rm keep}(\delta)e^{-\lambda T}$, which exhibits a floor with a single prepared reference. Always choosing eventually would require a different resource or dynamics. Repeating failed attempts without tracking the retained reference and the state disturbance would not justify replacing the floor by a new Poisson law. A conventional implementation uses the same invariant coupling as a reversible premeasurement and reads the flag later. The candidate that posits irreversible flag selection at coupling supplies the actualization assumption and can be tested by reversing the coupling before reading the flag.

## 4. A timing and spectroscopy control

Randomize a relative delay $t$ of the reference before the readout, independently of the signal, and leave that delay unrecorded. This preserves $p(E)$ and multiplies the cross term in each total-energy block by $\gamma(\delta)=\mathbb E[e^{-i\delta t/\hbar}]$. In an overlapping sector the two branch density matrices have determinant $u v(1-|\gamma|^2)/4$. If $|\gamma|<1$, both have the same full support there. Elsewhere the nonoverlapping contribution is identical for both signs. Thus no conclusive label is possible for that gap under any invariant measurement, even if the timing uncertainty is small. An independent record of the relative delay could be used for a phase correction and changes the test. For the flat calibrated analyzer the old acceptance is retained and the error among accepted flags becomes $(1-|\gamma|)/2$ with the calibrated phase. For a Gaussian relative delay of RMS $\sigma_t$, $|\gamma|=\exp[-(\delta\sigma_t/\hbar)^2/2]$.

Tunable gradiometric flux-qubit spectroscopy has demonstrated gaps from close to zero to above 10 GHz. Use that as the scale of an illustrative uniform 0–10 GHz scan in $\delta/h$, excluding the exactly degenerate point. A proposed coherent flat reference of mean energy $\mathcal E/h=5$ GHz gives the optimal average exact yield of 50 percent for a readout free to consume the source. At 2.5 GHz, it gives 75 percent exact and 50 percent repeatable yield. At 5 GHz, it gives 50 percent exact yield with zero repeatable yield. A 1 ps unrecorded relative delay at 5 GHz would give about $2.47\times10^{-4}$ errors among accepted flags of the exact pure-reference analyzer. The reference preparation, invariant detector and jitter values are prospective choices. The cited experiment demonstrated gap tunability and did not perform these branch tests. [Schwarz et al., gradiometric flux-qubit spectroscopy](https://arxiv.org/abs/1210.3982).

Run a coherent pointer reversal and protected-reference readout alongside the gap scan. Match plain energy exchange and reference populations across the fixed discrete, coherent broadband and randomized-delay runs. Vary ambient forces independently and check the returned branch state on accepted trials. A claim that a gravity field acts as a universal finite-energy, energy-conserving branch selector over a range of gaps needs an independent source of coherent energy differences or a different interaction accounting for the observed statistics. A discrete clock, a stationary noise spectrum, and an arbitrarily narrow but unread relative timing distribution do not act as the required reference in the corresponding controls. A restored protected-reference interference signal after reversal would limit any claimed irreversible event before the flag was read.

Run `python broadband-energy-selector-check.py 1210.3982.pdf` with NumPy, SciPy and PyMuPDF. It checks the broadband optimum against shifted histogram integrals, verifies the repeatable detector by linear programs and explicit success Gram matrices, and reads the published gap scale from the source PDF.
