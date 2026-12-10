# A moving selector detector can read a swept velocity band coherently

A late detector can recover part of a freely spreading packet by moving through the packet's velocity rays. The optimal classical label error and full marked-instrument error are set by the velocity weight outside the interval traced by the detector. A construction uses one coherent meter carried through all encounters, so the outcome does not retain the encounter time. This differs from repeated projective arrival measurements, including the [running first-detection protocol](https://arxiv.org/abs/1903.05907), which studies the statistics of the individual detection attempts.

## Moving region and the accessible mass

Use the excitation-preserving apparatus model of the [late-start result](selector-late-continuum-readout.md). The free bath is either the continuous-time nearest-neighbor lattice walk on the line or the free spatial Schrödinger equation. At detector arrival the occupied logical codeword is $u_L=U_0(L)w$, where $L$ is the packet age and $w$ is a fixed normalized seed. The other codeword is vacuum. The desired marked instrument preserves each codeword and its reference, followed by free evolution through the observation window.

Fix an observation time $\gamma L$ with $\gamma>0$. The center of the detector is $x_L(t)=L c(t/L)$, with $c$ a fixed Lipschitz path on $[0,\gamma]$. On the lattice the detector uses the sites within radius $R_L$ of this center. Choose $R_L=L^\alpha$ with $1/2<\alpha<1$. Its instantaneous velocity-ray coordinate is
$$
\xi(s)=\frac{c(s)}{1+s},\qquad
J=[\min_{0\le s\le\gamma}\xi(s),\max_{0\le s\le\gamma}\xi(s)] .
$$
The denominator accounts for the time the packet had already been propagating before arrival. If $\mu_w$ is the free group-velocity law in $w$, set $q_J=1-\mu_w(J)$. The required notion of velocity is the same as in the [ballistic weak limit](https://arxiv.org/abs/quant-ph/0409042).

With subexponential total action, every such moving-region protocol has limiting equal-prior label error at least $q_J/2$ and limiting full half-diamond error at least $\mathcal F(q_J)$, the [static two-mode optimum](selector-ballistic-instrument.md#the-exact-static-optimization). With a sufficiently large action allowance of order $L/R_L$ both bounds are attainable in the limit. The model permits supported finite-rank controls on the local one-excitation modes and imposes no independent peak bound.

[The control-action threshold](selector-moving-action-threshold.md) reduces the sufficient action to order $\sqrt{L/R_L}$ for fixed tolerance and shows that smaller order yields only an input-independent mark.

## Velocities missed throughout the trajectory

Take compact momentum windows on which the group velocities lie strictly above or strictly below $J$. Construct a normalized outgoing mode from the corresponding components of $w$ using the Gaussian smoothing of the [outgoing-mode comparison](selector-outgoing-mode-bound.md#a-mode-with-exponentially-small-later-overlap-with-the-detector). At a detector point $x$ and time $t$, the free propagation age is $\tau=L+t$. The ray $x/\tau$ differs from $\xi(t/L)$ by at most $R_L/L$. Consequently the chosen velocity windows have a fixed positive margin from all such rays for large $L$.

In the lattice proof of the outgoing estimate, use the contour shift with magnitude $h=aL/\tau$ and the sign chosen for velocities above or below the detector ray. The propagation bound on the relevant window then has the exponential factor $e^{-a\,\mathrm{margin}\,L}$. The Gaussian tails away from that window give the same uniform exponential control as in the fixed-region proof. On the spatial line the propagated Gaussian centered on velocity $k_0/m$ has its center at $(k_0/m)\tau$. Its distance from the moving detector is at least a constant times $\tau$, giving the same exponential bound. In either case the normalized missed mode $o_L$ satisfies
$$
\sup_{0\le t\le\gamma L}
   \|P_{S_L(t)}U_0(t)o_L\|\le C\sqrt{1+R_L}\,e^{-\kappa L}
$$
with some $\kappa>0$ for the selected windows. Its limiting squared overlap with $u_L$ is the velocity weight in the windows.

In the interaction picture, compress the local generator to leave $o_L$ alone. The Duhamel comparison costs at most twice the control action times the displayed overlap bound, and hence vanishes for subexponential action. For the compressed operation this mode is an untouched exterior factor on the vacuum-plus-one-excitation code. The label and marked-instrument lower bounds therefore apply with exterior weight $|\langle o_L,u_L\rangle|^2$. Exhaust the velocities outside $J$ to obtain the asserted limits.

## One coherent meter for a sequence of local pulses

Select a compact interval strictly inside the swept velocity band, omitting small neighborhoods of singular velocity endpoints in the lattice. Divide it into bins of velocity width $h_L$ comparable to $R_L/[2(1+\gamma)L]$. A bin centered at velocity $v_j$ can be probed at a time $t_j$ when $\xi(t_j/L)=v_j$. Choose these times in the order of a sweep from one extreme to the other, using successive first crossings. Lipschitz continuity separates the times of distinct adjacent bin centers by a constant times $Lh_L$, which grows like $R_L$.

In each bin, use a smooth velocity cutoff equal to one on the central fraction and vanishing at the bin boundaries. The bins are disjoint. Normalize the component of the arriving packet selected by that cutoff to obtain an input mode $b_j$, with projector $P_j=|b_j\rangle\langle b_j|$. These modes are orthogonal. The sum of their squared overlaps with $u_L$ approaches the full selected velocity mass as the discarded edge fractions tend to zero. Indeed if $a_j=\int\chi_j|\widehat w|^2$ and $b'_j=\int\chi_j^2|\widehat w|^2$, the recovered weight is $a_j^2/b'_j\ge a_j$, and it is at most the bin mass by Cauchy–Schwarz.

At age $\tau_j=L+t_j$, the free image of $b_j$ is concentrated inside the detector region. For a smooth seed with nonvanishing momentum amplitude on the selected regular windows, the normalized momentum amplitudes have derivative $L^1$ bounds $C_n h_L^{1/2-n}$. The velocity map has nonzero derivative on these lattice windows, so their momentum width is comparable to $h_L$. For $d=|x-x_L(t_j)|\ge3R_L/4$, the phase derivative of $kx-\tau_j E(k)$ has magnitude at least a constant times $d$. Indeed the bin velocity differs from $v_j$ by at most $h_L/2$, so the phase correction is at most $R_L/4$. Derivatives of the reciprocal phase derivative are bounded by $C_n d^{-1}h_L^{-n}$, because $\tau_j/d=O(1/h_L)$. Integrating by parts $n$ times gives a pointwise bound $C_n \sqrt{h_L}(h_Ld)^{-n}$. Summing or integrating its square gives the leakage norm bound
$$
\|\mathbf1_{d\ge3R_L/4}U_0(t_j)b_j\|
 \le C_n(h_L R_L)^{1/2-n}.
$$
The argument applies directly to a lattice site seed and to a free Gaussian. For general normalized seeds one can approximate in momentum $L^2$ by smooth seeds and choose compact regular windows on which the retained amplitude is bounded away from zero. Regions of small amplitude may be discarded at arbitrarily small cost in spectral weight. The code embeddings and ideal maps change continuously in the seed norm.

Approximate $U_0(t_j)b_j$ by its normalized local restriction strictly inside the detector region, using a smooth spatial cutoff on the continuum line. Use the [local gauge pulse](selector-ballistic-instrument.md#achieving-the-static-comparison-while-the-bath-moves) to apply a meter unitary $W_{\rm m}$ controlled by occupation in that local mode. Each pulse can be brief enough to stay inside the moving detector during the operation, including incident lattice bonds. It uses at most a constant total action per pulse, with a Hermitian logarithm of norm at most $\pi$ for $W_{\rm m}$ and an arbitrarily short positive duration for the bounded hopping or finite-rank kinetic correction. There is no separate peak cap. The detector keeps the same meter for all bins, reading it only at the end.

In the arrival interaction picture the idealized product of the controlled unitaries is
$$
\prod_j \big[I+P_j\otimes(W_{\rm m}-I)\big]
 =I+\left(\sum_j P_j\right)\otimes(W_{\rm m}-I).
$$
Only one occupied mode is present in the code, and the $P_j$ are mutually orthogonal. The meter state on the accessed component is therefore independent of the bin. The norm error from using the local approximants is bounded by the sum of projector errors. There are $O(1/h_L)$ bins, and $h_LR_L$ grows as $L^{2\alpha-1}$. Choosing the number of integrations by parts large enough makes the sum vanish. Total control action is $O(L/R_L)$.

The same pointer rotation and final measurement can implement the optimal static two-mode operation for the accessed weight, using the [occupation-controlled dilation](selector-ballistic-instrument.md#achieving-the-static-comparison-while-the-bath-moves). For a label alone it can use orthogonal meter outputs for accessed and missed components. Taking the velocity windows to exhaust $J$ proves matching upper bounds. The bath continues propagating throughout, and the coherent controlled operation preserves the reference behavior of the resulting marked instrument.

## Example and checks

In the lattice walk with $|g|=1$, start the detector at the origin at arrival and move it along $c(s)=2s$ for $0\le s\le1$. It sweeps the velocity interval $[0,1]$. The free site-origin velocity law gives accessed weight $\arcsin(1/2)/\pi=1/6$, so the limiting optimal equal-prior error is $5/12$. A detector that remains stationary with a sublinear radius sees vanishing weight in this large-age limit. A planned path spanning a wider interval can recover more, including both velocity signs when the path crosses between them.

A standalone Fourier calculation tested the coherent pulse product for interior bins of this path at ages through 4,096. At the largest age the norm error in the corresponding occupied pointer branch was about $0.00182$, and the marked weight was $0.132212$ against $0.132200$ for those bins without localization error. Those bins exclude velocity margins and cutoff edges. The analytic interval limit uses all bins in the swept interval and is $1/6$ in the example. The result is for a prescribed moving tube with a coherent meter, freely propagating bath, and the stated radius and action regime.

The [speed-limited trajectory optimization](selector-speed-limited-detector.md) determines the best prescribed path for a given motion cap and deadline. It gives turn thresholds and readout limits for lattice and Gaussian packets.
