# The inverse-square bound for a physical moving detector

A detector with a finite spatial radius can couple neighboring velocity components during one sweep. The one-pass action-accuracy bound still holds when its ray moves forward or backtracks by at most a fixed multiple of one detector radius in ray units. For each fixed action multiple $K\ge1$, the large-age full readout error is at least $c/K^2$. This permits arbitrary classical feedback subject to the geometric and action bounds on every history.

Work with either nearest-neighbor lattice hopping or free Schrödinger evolution on the line. The detector has radius $R_L=L^\alpha$, $1/2<\alpha<1$, and the observation time is at most $\gamma L$, with $\gamma$ fixed. It uses the [local excitation-preserving apparatus model](selector-moving-detector-readout.md) with total action at most $K\sqrt{L/R_L}$ along each history. If $\xi_h(t)=x_h(t)/(L+t)$ is its ray coordinate, assume
$$
\sup_{s\le t}\xi_h(s)-\xi_h(t)\le B R_L/L
$$
for a fixed $B$. A monotone sweep has $B=0$.

For a fixed velocity interval $J$, the target marks precisely the occupied spectral component in $J$ and returns the projected bath state. Vacuum and the occupied component outside $J$ have mark zero. Explicitly, apply the two spectral projections with mark one on $J$ in the occupied sector and its complement with mark zero, followed by the common free propagation. This preserves reference behavior. When the input packet is supported in $J$, the target is the full readout of the vacuum and occupied codewords. For a packet with weight outside $J$, this target is the band projection instrument itself.

Assume a fixed normalized seed with Fourier amplitude smooth on regular momentum windows, or piecewise smooth with finitely many support boundaries. Assume $J$ has positive occupied weight on a regular interior interval. The [free velocity law](https://arxiv.org/abs/quant-ph/0409042) has a finite density bound in a neighborhood of such an interval, away from lattice velocity extrema. The constant $c$ can depend on the packet, the target interval and the geometric parameters. The density may diverge at other velocity edges.

## Compressing spatial control to neighboring velocity cells

Write $h\asymp R_L/L$ for a velocity cell width. At fixed approximation tolerance discard arbitrarily small seed weight by restricting to finitely many compact momentum windows away from dispersion extrema and support boundaries. Choose cells fully inside the retained windows in velocity, and omit cells crossing the target boundary. In each retained cell use one normalized packet component cut out by a smooth velocity filter, equal to one on most of the cell and supported in its interior. The modes for different cells are exactly orthogonal. The projection of the packet onto their span approximates the packet in norm as the discarded weight and filter margins shrink. This follows from the [moving-bin recovery estimate](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses).

Label the stages by the cell of the running maximum of the detector ray on each history. The ray itself lags that maximum by at most $B R_L/L$. Call a cell active if it is within a fixed padded range of cells around the running maximum, with the range large enough to include the detector radius and lag. A cell is active during at most $W$ consecutive stages for a fixed $W$. Stages occur in order on every history, with zero-action stages inserted when needed. At a given stage the padded active range has width at most $W$. Cells well outside the retained velocity interval can be treated as having no retained modes.

At any branch time, a nonactive mode $b_j$ is separated from the whole spatial detector by a ray gap of order $h$. At age $\tau=L+t$, the Fourier phase is $kx-\tau E(k)$, where $x$ is a detector position. Its first derivative has magnitude at least a constant times $R_L$ across the mode's momentum support. For fixed regular windows and filter margins, the normalized amplitude has derivative $L^1$ norms at most $C_m h^{1/2-m}$, by smoothness and normalization in a bin. Repeated integration by parts, as in the moving-bin estimate, gives
$$
\|P_{S(t)}U_0(t)b_j\|\le C_m(hR_L)^{1/2-m}.
$$
Here $b_j$ is written at arrival age and $P_{S(t)}$ projects onto the detector's spatial region on that history. The same estimate uses an integral in place of a sum on the spatial line. Windows of positive velocity density suffice for the construction. Windows of very small weight can be discarded first.

Let $P$ project onto the span of all nonactive retained modes in the arrival interaction picture. There are $O(1/h)$ retained modes at each fixed trimming tolerance. By orthogonality and the individual norm estimates,
$$
\|P_{S(t)}U_0(t)P\|\le C_m h^{-1/2}(hR_L)^{1/2-m}.
$$
Compress the detector generator on each branch to leave these modes as spectators. More explicitly, on the sector with one excitation in $P$ and a neutral apparatus, give it just the vacuum apparatus generator. Keep the original generator compressed to the orthogonal sector. Locality makes the difference on the spectator sector at most a constant times the preceding overlap norm times the original generator norm. Indeed the physical generator already acts as on vacuum for a bath excitation supported outside its spatial region. The off-diagonal matrix elements into or out of the spectator sector have the same bound by self-adjointness. The compression preserves the action cap.

The [action-clock comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) bounds the record-retaining isometry change by the overlap bound times the total allowed action, up to a fixed factor. Since $hR_L$ grows as $L^{2\alpha-1}$, choose the integration power $m$ sufficiently large. The difference then tends to zero, uniformly over allowed histories at each fixed $K$ and trimming tolerance.

The compressed protocol has a sliding front on the retained modes. The entire orthogonal bath complement can be treated as part of its apparatus, including any charge it stores. The approximating input is in the retained span, so the complement starts vacant. Bath excitation left in the complement is still included in the total charge. Projecting the final bath onto one of the retained modes places the complement in its vacuum. This is enough for the prefix and fidelity tests.

## The lower bound uses a regular interior part of the target band

Work first on the normalized approximating occupied input $u=\sum_j a_j b_j$, writing $p=\sum_{j\in J}|a_j|^2$. Phases can be chosen so $a_j\ge0$. Use a fixed compact tested interval strictly inside $J$ and inside a regular velocity region, with a positive fraction of the target weight. Its tested cells, and a fixed neighborhood of each, have input weights at most $C h$. Their total input weight is bounded below independently of the trimming tolerance once that tolerance is small. This choice keeps the lower-bound constants uniform when more of the packet is retained near other velocities.

Let $\phi$ be the record-retaining vacuum apparatus vector and $y_j$ the mark-one apparatus vector accompanying the returned mode $b_j$ on the occupied input. Put $b'_j=a_j/\sqrt p$ for $j\in J$ and $\xi=\sum_{j\in J}b'_j y_j$. If $\Delta$ is the full half-diamond error against the band projection target, its vacuum mark, occupied mark-one projector onto the normalized band component, and total mark-one tests give
$$
\|\Pi_1\phi\|^2\le\Delta,\qquad
\|\xi\|^2\ge p-\Delta,\qquad
\sum_{j\in J}\|y_j-b'_j\xi\|^2\le 2\Delta.
$$
For the last inequality, the sum is $\sum_{j\in J}\|y_j\|^2-\|\xi\|^2$ and the first term is at most $p+\Delta$.

Each tested cell has the [bounded lifetime of a sliding block](selector-revisit-action-tradeoff.md#revisits-confined-to-neighboring-blocks). At its start, cells behind the interacting range are finalized and cells beyond the range are untouched. The prefix population test of the band projection target, with the mark ignored, returns the same prefix population as the input. Thus the active occupied weight including all charge in the apparatus is at most $\Delta+C h$ during entry to the cell's lifetime. Use an action cutoff $\theta$ on that lifetime, keeping final records with action below the cutoff in $Q_j$. Make the tested cell a spectator in the capped comparison to obtain
$$
\|Q_j(y_j-a_j\Pi_1\phi)\|\le C\theta\sqrt{\Delta+C h}.
$$

The sum of tested lifetime actions on any history is at most $W K\sqrt{L/R_L}$. Each tested cell has $|b'_j|^2\le C h$, so a cutoff $\theta=C' K\sqrt h$ with a sufficiently large fixed $C'$ removes at most half the tested weight on any final record. Applying this count to the record components of $\xi$ leaves a constant multiple of $\|\xi\|$ in the direct sum of $Q_j b'_j\xi$. The mark-one approximation and vacuum false-positive bounds cost at most $(\sqrt2+1)\sqrt\Delta$ there. If $\Delta$ is small, a positive constant remains. Meanwhile the local inequalities above give a direct-sum norm at most $C K\sqrt{\Delta+C h}$. Therefore
$$
\Delta\ge c/K^2-C h
$$
in the compressed model, with constants independent of the small trimming tolerance. The large-error case gives the desired lower order directly for $K\ge1$.

The actual physical instrument and the band projection target are both continuous in the codeword norm uniformly in the allowed protocol. At fixed trimming tolerance take the age large and use the vanishing comparison error. Then shrink the trimming tolerance to zero, keeping the same regular tested interval. This proves the claimed lower bound on the physical sweep.

## Matching upper bound for comparable regular bin weights

Suppose the band to be marked can be swept in order with time and velocity margins, and its retained bins across the occupied part have weights comparable to $h$ with uniform constants. One example is a packet with momentum amplitude smooth on each of finitely many regular support intervals and with velocity density bounded above and below there. End cells can be dropped at vanishing weight. Smooth internal filters can lose arbitrarily little weight while preserving these comparability constants.

Apply the [lossless one-pass reserve profile](selector-one-pass-action-accuracy.md#a-reserve-that-empties-at-the-final-bin) to those moving bins. With regular bin weights the action is at most $C\sqrt{L/R_L}/\rho$ and the full error from the adjusted returned amplitude is at most $C\rho^2$. The exterior keeps the vacuum meter state. Bin localization errors vanish at each fixed filter margin, and the action constants are uniform as the retained weight approaches the desired band weight. Taking $\rho$ proportional to $1/K$ gives a matching $O(K^{-2})$ upper bound at large $K$ for this class of physical sweeps. [The return-distance bound](selector-return-distance-action.md) controls larger backward excursions and gives the matching distance scale for local capture-and-release loops when the deadline permits them.

A standalone Fourier calculation sampled the operator norm of the nonactive-mode overlap with the spatial detector through ages up to 32,768. It also checked the compression inequality for 100 finite-dimensional local generators. The asymptotic comparison above uses the analytic integration-by-parts estimate.
