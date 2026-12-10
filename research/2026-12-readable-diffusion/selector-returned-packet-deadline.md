# The full readout deadline with unrestricted steering at smaller radii

The minimum deadline for vanishing full readout error survives throughout the radius regime $\sqrt L\ll R_L\ll L$ for the smooth neutral detector on the free Schrödinger line. The detector may steer, wait and reverse in response to arbitrary finite record trees whose depth and size grow with $L$. The proof compares the amplitude for the correct mark and the intact packet. That amplitude admits a uniform comparison even where the [conditional-hold construction](selector-adaptive-hold-phase.md) separates the physical and ray marked channels.

## Model and threshold

Use the [microscopic finite-radius model](selector-finite-radius-feedback.md#microscopic-model-and-result), with spatial derivative bounds $C_1/R_L^2$ and $C_2/R_L^3$ on the neutral position-diagonal generator, uniformly over histories. Record operations act independently of the bath position. The detector starts at the origin, its physical speed is at most $b$, and its common deadline is $t_f=(\Gamma-1)L$ at packet age $L$. The fixed normalized seed $w$ has velocity profile $a(v)=\sqrt m\,\widehat w(mv)$, with $|a|^2=f>0$ almost everywhere on a compact band or finite union $I\subset(0,b)$. The occupied input has freely evolved to age $L$. Write $g=4\kappa$ for balanced control of peak $\kappa/R_L$, or $g=2\kappa$ when the vacuum generator is zero.

For $g>0$, vanishing full half-diamond error requires
$$
\log\Gamma\ \ge\ T_*(g)
=\int_0^{\sup I}\max\left\{\frac1{b-v},\frac{\pi}{2g}\mathbf 1_I(v)\right\}\,dv.
$$
With strict slack the [prescribed monotone potential](selector-neutral-sweep-optimization.md#a-monotone-schedule-and-exact-ray-calibration) attains vanishing error. Thus this is the sharp infimum for smooth neutral controls with classical steering at these radii. It also applies to feedback trees with many distinct paths and long contacts at a macroscopic set of velocities.

## Testing the returned wavepacket

In the occupied sector use the [quadratic-phase velocity transform](selector-finite-radius-feedback.md#uniform-comparison-in-velocity-coordinates). With $\tau=L+t$, the exact generator is $P^2/(2m\tau^2)+D_{1,h}(t,\tau v)$, where $P=-i\partial_v$ and $h$ is the active history. The ray dynamics drop $P^2/(2m\tau^2)$. All record isometries and the vacuum evolution are common. The true occupied input and the freely evolved target in this representation are close to $a$ in norm, with error $O(L^{-1}\|X^2w\|_2)$ when $a\in H^2$.

Let $U_{\rm p}(t_f,t)$ and $U_{\rm r}(t_f,t)$ be the physical and ray isometries from the active history sectors at laboratory time $t$ to the terminal sectors. Include all records and the final mark in those orthogonal terminal sectors. Let $m=(m_h)_h$ be an arbitrary unit terminal apparatus vector, possibly supported on a single mark. A test for the returned wavepacket uses the vector $(a(v)m_h)_h$, with the same $a$ in every terminal history. We bound the difference between the physical and ray amplitudes for every such test, uniformly in $m$.

For this comparison write $R=R_L$ and let
$$
B_h(v)=\frac1R\int_0^{t_f}
 {\bf1}_{\{|(L+t)v-x_h(t)|\le3R\}}\,dt .
$$
For a cutoff $K\ge1$ define $q_h(v)$ by smoothing the indicator of $\{B_h\le K\}$ with a smooth probability kernel of radius $\delta=R/(4\Gamma L)$. Use the trimmed terminal test $d_h(v)=q_h(v)a(v)m_h$. The cutoff is separate for every terminal history. Since $\int B_h(v)\,dv=6\log\Gamma$ by direct integration over the tube,
$$
\begin{split}
 \|(a m_h)_h-d\|_2^2
 &\le \|a\|_\infty^2 \sum_h\|m_h\|^2 |\{B_h>K\}|\\
 &\le 6\|a\|_\infty^2\log\Gamma/K .
\end{split}
\tag{1}
$$
This estimate uses the product form of the test. The sum runs over an arbitrarily large tree, while the squared norms of the terminal meter components sum to one.

## Propagating the trimmed test backward

Define $y_{\rm r}(t)=U_{\rm r}(t_f,t)^*d$. Its backward propagation uses the same record adjoints as the physical process. To bound its velocity derivatives at $v_0$, restrict the ray tree to terminal histories for which $q_h$ can be nonzero somewhere in $|v-v_0|<\delta$. For such a history there is a velocity $w$ with $B_h(w)\le K$ and $|w-v_0|\le3\delta$. Consequently on that history the $2R$ tube about $v_0$ stays inside the $3R$ tube about $w$ and has total contact time at most $KR$. Histories removed by this restriction have zero terminal test throughout the neighborhood, so pruning them leaves $y_{\rm r}$ unchanged there.

Move to the vacuum interaction frame and reschedule the remaining branches on the $2R$ contact clock of $v_0$, as in the [contact derivative estimate](selector-contact-time-ray-comparison.md#derivatives-controlled-by-contact-on-each-history). The clock and the pruned tree are fixed on the neighborhood. Every retained history uses at most $KR$ of the clock. Pruning retains the original edge unitaries and replaces affected record splits by their projections onto retained children. Those maps are contractions independent of $v$. Thus the derivative estimate from the unpruned case still holds on the pruned propagator, including when starting from the active history sectors at an intermediate laboratory time. The first derivative has norm at most $CKL/R$, and the second at most $C(K+K^2)(L/R)^2$. The same bounds apply after taking the adjoint. This step uses a local subtree for the derivative bound. The backward evolution of $d$ itself is the one on the whole original tree.

The first two derivative norms of the diagonal terminal multiplier $q_h$ are bounded by $C_j(L/R)^j$, uniformly in $h$. For $a\in H^2$, the product rule and the pruned propagator bounds give
$$
\|\partial_v^2 y_{\rm r}(t)\|_2
\le C\left(\|a''\|_2+(1+K)\frac L R\|a'\|_2+
        (1+K)^2\frac{L^2}{R^2}\|a\|_2\right).
\tag{2}
$$
The bound is uniform in laboratory time. The physical backward propagation is contractive, including at every adjoint record split. Compare it with $y_{\rm r}$ from the same trimmed terminal vector and use Duhamel between common splits. The propagation residual is $P^2y_{\rm r}/(2m\tau^2)$. Integrating (2) gives
$$
\|[U_{\rm p}(t_f,0)^*-U_{\rm r}(t_f,0)^*]d\|_2
   \le C(1+K)^2 L/R^2 .
$$

Taking its overlap with the initial state and restoring the terminal test using (1) gives, for a fixed $H^2$ seed profile, an amplitude discrepancy bounded by
$$
 C\left(L^{-1}+K^{-1/2}+(1+K)^2 L/R^2\right).
\tag{3}
$$
This includes the physical free input and free target corrections. The bound is uniform in all unit $m$ and over the tree. With $K$ of order $(R^2/L)^{2/5}$ the discrepancy is $O(L^{-1}+(L/R^2)^{1/5})$. For any fixed $L^2$ seed, apply this bound on an $H^2$ approximation and use contraction to bound the input and test changes by their norm differences. This yields uniform convergence without a rate for such seeds.

## From the return amplitude to the deadline

Suppose the full physical error tends to zero. The exact vacuum and ray vacuum channels agree, so the ray false-positive probability tends to zero. In the physical model the probability of the occupied mark and projection onto the freely evolved occupied codeword tends to one. In a dilation its square root is the norm of the terminal apparatus vector after taking that bath overlap and selecting mark one. It is also the supremum of return amplitudes against unit meter vectors $m$ supported on mark one. By (3) the two square roots differ by at most the bound there, so the two probabilities differ by at most twice that bound. In particular the ray probability tends to one.

In particular the ray occupied miss probability tends to zero, and the unmarked return probability tends to one. These are the tests required in the [common-exposure and angular bound](selector-feedback-neutral-deadline.md#a-common-exposure-from-return-of-the-occupied-packet). The comparison uses the actual [finite-width contact](selector-finite-radius-feedback.md#finite-width-contact-keeps-the-time-budget). Its integrated time budget is exact, while the uncovered-ray and minimum crossing estimates differ in velocity endpoints by at most $R/L$. Taking the same fixed contact cap and interior endpoint limits gives $\log\Gamma\ge T_*(g)$. Positivity of $f$ almost everywhere suffices by restricting the angular integral first to $\{f\ge\eta\}$ and sending $\eta$ to zero. The calibrated monotone upper construction has smooth spatial control and transverse crossings, so the earlier contact comparison applies at $R/\sqrt L\to\infty$.

The conditional-hold effect remains visible on the mark by itself. Its click history contains a narrow velocity interval, and those branches have vanishing total weight in the projection onto the original entire packet as the intervals shrink. This is why the backward test can transfer the high-fidelity deadline in the same range of radii where marked channels can differ by a fixed amount.

Standalone checks on 240 finite complex record trees verified that backward pruning preserves the test and respects the derivative bounds. A separate quadrature test for a narrow-window scanner exhibited a mark probability tending to $0.003386$ while the probability of that mark together with intact return decreased in proportion to the window spacing. The threshold follows from the analytic bounds. At radii of order $\sqrt L$ or below, a [transparent prescribed potential](selector-transparent-moving-front.md) attains vanishing error with strict time slack, down to a fixed sufficiently large radius. The lower bound in that radius range, and the deadline with excitation storage or general interacting baths, remain open.
