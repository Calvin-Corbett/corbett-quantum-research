# A joint space and time continuum limit for a counted quantum detector

**Result.** For a particle on a periodic configuration space of any fixed finite dimension, the conditional wave, the minimal Bell position path and the detector counts converge together as the spatial spacing and the detector-cell time step tend to zero. With smooth potentials and diagonal count probes, the two spacings need no prescribed ratio. The new estimate controls the probability of *ever entering* a low-density region, even when near-node jump rates diverge. The proof covers first-click times, labels and positions.

This extends the [fixed-graph time limit](counted-detector-continuum.md) and the [one-dimensional spatial limit](spatial-counted-detector.md). The position process uses the minimal-current prescription, and the result does not distinguish that prescription from every equivariant alternative.

## 1. The model

Use a unit flat torus of dimension \(d\), with a normalized smooth initial wave, smooth real potential \(V\), and finitely many smooth real count multipliers \(\ell_\alpha\). In units with \(\hbar=m=1\), let
\[
H=-\tfrac12\Delta+V,\qquad k_\alpha=\ell_\alpha^2,\quad k=\sum_\alpha k_\alpha .
\]
Dimension \(d\) may include the coordinates of finitely many particles with a smooth interaction potential. The dimension stays fixed throughout.

On a periodic grid of spacing \(a\), take \(H_a\) with the nearest-neighbor finite-difference Laplacian. Use wave values \(\varphi_i\) normalized in the weighted norm \(\|f\|_a^2=a^d\sum_i|f_i|^2\). The Born occupation of site \(i\) is \(p_i=a^d|\varphi_i|^2\). Between detector cells the wave evolves with \(H_a\). Across an oriented nearest-neighbor edge \(i,j\), the probability current and the minimal actual jump rate are
\[
J_{ij}=a^{d-2}\operatorname{Im}(\bar\varphi_i\varphi_j),\qquad
q_{ij}=\frac{[J_{ij}]_+}{p_i}.
\]
The endpoint detector cell of duration \(h\) has operators \(\sqrt h\,\ell_\alpha\) and \(B_h=\sqrt{I-hk}\) for a count and for silence, respectively. If the actual site at that cell is \(i\), the recorded count probability is \(h k_\alpha(x_i)\), with no positional jump caused by the diagonal cell itself. The initial actual site is sampled from the Born weights. The conditional site distribution given the earlier record remains \(p_i\): between cells this is current equivariance, and at the cell it follows by multiplying by the diagonal outcome likelihood. [Bell-type jump construction](https://arxiv.org/abs/quant-ph/0303056).

The continuum candidate evolves the unnormalized no-count wave by
\[
\partial_t\phi=(-iH-k/2)\phi .
\]
Its position follows \(v=\operatorname{Im}(\bar\phi\nabla\phi)/|\phi|^2\). A count of type \(\alpha\) at position \(X\) occurs at rate \(k_\alpha(X)\); the wave is then multiplied by \(\ell_\alpha\) and normalized, and the position is unchanged. The count record can be latched when first reported. Smooth probes supported in separate detector regions give corresponding location labels.

## 2. Why rare low-density visits can be controlled

For the continuum no-count segment put \(\rho=|\phi|^2\), \(j=\operatorname{Im}(\bar\phi\nabla\phi)\). Then \(\partial_t\rho+\nabla\!\cdot j=-k\rho\). Until it reaches a node, a local position trajectory follows a smooth ODE and can be killed by the next count at rate \(k\). The density of surviving trajectories is bounded above by \(\rho\): the Jacobian along any surviving characteristic and its exponential survival factor solve that continuity equation, and characteristics interrupted at a node do not contribute. On such trajectories the expected variation of the clipped logarithm of the density is bounded by the time integral of
\[
\int |\partial_t\rho|\,dx+\int |j|\,|\nabla\rho|/\rho\,dx
\ \le\
2\|\phi\|_2\|\partial_t\phi\|_2+2\|\nabla\phi\|_2^2 .
\]
The first bound follows by transporting the density of surviving trajectories. The second follows from \(|j|\le|\phi||\nabla\phi|\) and \(|\nabla\rho|\le2|\phi||\nabla\phi|\). Letting the clipping level decrease proves that almost every Born-start trajectory avoids an exact node before the next count. Reaching a node would require unbounded variation of the log density. Since the space is compact and the velocity is smooth on any positive-density compact tube of the trajectory, loss of local ODE existence can occur only on approach to a node. This adapts the log-density argument for closed-system Bohmian trajectories to a segment with killing. After an actual count, weighting by \(k_\alpha\) gives precisely the Born density of the updated wave. This restarts the argument, and the bounded count intensity makes the construction global on every finite horizon. [Teufel and Tumulka, trajectory existence and log-density control](https://arxiv.org/abs/math-ph/0406030).

The key spatial estimate is discrete. For \(z,w\in\mathbb C\) and \(\epsilon>0\), define \(g_\epsilon(r)=\log(\max\{r,\epsilon\})\). Then
\[
|\operatorname{Im}(\bar z w)|\,
\big|g_\epsilon(|z|^2)-g_\epsilon(|w|^2)\big|\le 2|z-w|^2 .
\tag{1}
\]
To see this, suppose \(|z|\ge|w|>0\). The current factor is at most \(|w||z-w|\). Also \(|w|\log(|z|/|w|)\le|z|-|w|\le|z-w|\). Clipping only reduces the log difference, and a zero amplitude has zero edge current. The expected total variation rate in the log density due to all actual position jumps is therefore bounded by
\[
\sum_{\{i,j\}}a^{d-2}|\operatorname{Im}(\bar\varphi_i\varphi_j)|
       |g_\epsilon(|\varphi_i|^2)-g_\epsilon(|\varphi_j|^2)|
\ \le\ 2\|\nabla_a\varphi\|_a^2 .
\tag{2}
\]
The sum is over unoriented edges. The probability weight \(p_i\) has already canceled the denominator in the jump rate, using conditional Born equivariance. The total jump *count* rate can grow like \(1/a\), while the log variation budget stays bounded.

At a fixed site the expected within-cell variation rate is at most \(2\|\varphi\|_a\|\partial_t\varphi\|_a\). A no-count cell multiplies the density at site \(i\) by \((1-hk(x_i))/(1-h\langle k\rangle)\), so its log variation is \(O(h)\) uniformly. On a count \(\alpha\), the corresponding factor is \(k_\alpha(x_i)/\langle k_\alpha\rangle\). The *expected* absolute log jump per unit time is bounded by the suprema of \(x|\log x|\) on the bounded rate intervals, since any \(k_\alpha(x_i)=0\) has zero count probability and the conditional mean rate is \(\langle k_\alpha\rangle\). This bound does not require excluding dark sites.

For uniform regularity estimates, stop after \(M\) accepted counts or just before an accepted count whose pre-count norm \(\|\ell_\alpha\varphi\|_a\) is below \(\eta>0\). The probability of such a rare count is at most \(m(T+h)\eta^2\) for \(m\) channels, by the conditional Born law. The probability of more than \(M\) counts is bounded by the bounded total rate divided by \(M\). Energy estimates in each fixed-order discrete Sobolev norm are uniform on these stopped paths. The kinetic term commutes with grid differences. Smooth multiplication obeys the discrete Leibniz bounds. No-count multipliers have Sobolev growth \(1+O(h)\), and each retained count multiplies the norm by at most a fixed constant divided by \(\eta\). Normalizing the no-count step also has growth \(1+O(h)\). Thus the expected log variation up to the stop is bounded by a constant \(C_{T,M,\eta}\) independent of the spatial and time mesh and of \(\epsilon\). The initial expected absolute log density is bounded by the initial smoothness and finite volume. Markov's inequality, with \(\epsilon<\delta\), gives
\[
\Pr\{\inf_{t\le T,\ {\rm before\ stop}}|\varphi_t(Q_t)|^2<\delta\}
\le C'_{T,M,\eta}/|\log\delta| .
\tag{3}
\]
The same estimate holds for the normalized continuum density, applying the no-count variation bound and the bounded expected count-update logs. This is an excursion estimate, stronger than bounding the time spent near nodes.

## 3. Coupling the full space and clock limits

Away from small density, the lattice positional drift is the central continuum current divided by the density, up to vanishing error. In coordinate \(e\), its forward and backward contributions are respectively the positive forward current and the negative part of the preceding edge current, each multiplied by the mesh step. If the wave and its first two position derivatives converge uniformly, their difference converges to \(v_e\) on the region with density bounded below. The position's compensated jump martingale has expected bracket bounded by \(O(a)\): its bracket rate averaged with the Born weights is \(a^2\sum_{\{i,j\}}|J_{ij}|\), which is bounded by \(C a\|\varphi\|_a\|\nabla_a\varphi\|_a\). Doob's inequality makes its uniform fluctuation vanish on stopped paths. Lifting neighboring jumps periodically to \(\mathbb R^d\) supplies the same estimate for distances on the torus.

For matched count histories with at most \(M\) counts and norm bounded below at those counts, the waves do converge in the required strong spatial norms. First compare in the weighted \(L^2\) norm. Between counts the discrete unnormalized update is \(B_h e^{-iH_a h}\). Its one-step error relative to the sampled smooth continuum no-count evolution is \(O(h^2+h a^2)\) on uniformly regular states. The \(O(h^2)\) term uses the bounded discrete fourth-order Sobolev norm to expand the kinetic exponential and the smooth multiplier \(B_h\). The finite-difference consistency contributes \(O(h a^2)\). These errors telescope with stability because the unnormalized one-step operator is a contraction. Counts multiply by a smooth function and normalize with denominator bounded below. A mismatch of at most \(h\) in matched count times costs \(O(h)\) in \(L^2\) on either side of the time alignment. The normalized comparison is stable on every time interval considered. The uniform higher discrete Sobolev bounds interpolate with \(L^2\) convergence to give convergence of first and second spatial derivatives of the trigonometric interpolants. For the lattice symbol, \(|a^{-1}\sin(\pi a k)|\) is comparable to \(|k|\) on the represented Fourier modes, so these high-norm bounds control the interpolants uniformly. This argument never expands the kinetic exponential in its full operator norm.

Couple detector counts using common dominating Poisson proposals with total rate \(\Lambda=\sum_\alpha\|k_\alpha\|_\infty\), fixed mark proportions, and independent uniform acceptance thresholds. The cell model can be written with a Bernoulli \(h\Lambda\) proposal and acceptance \(k_\alpha(Q)/\|k_\alpha\|_\infty\) at the end of the cell. It agrees with the corresponding Poisson proposal in each cell except for a probability \(O(h^2)\) for a multiple proposal or the Bernoulli/Poisson mismatch. Over a bounded horizon the discrepancy probability is \(O(h)\). The actual positional jumps run throughout each cell, and need no one-microscopic-jump-per-cell assumption.

Couple the initial position with the grid cell of the continuum draw, with vanishing correction for the small difference in cell probabilities. Between successive common proposals, on the low-density-stopped region Gronwall compares the lifted lattice position to the continuum ODE. The approximation uses the away-from-node drift error and the vanishing martingale. At a proposal, the continuum and lattice positions give convergent intensities. The independent uniform threshold then agrees in the limit with probability one. For an accepted proposal the wave updates match as above, at times differing by at most \(h\), and the positions themselves do not jump at that update. The interval of unmatched wave updates has length at most \(h\). On stopped paths the positional drift is uniformly bounded there and its martingale still goes to zero. Induction over the finitely many proposals now gives uniform-in-time convergence in probability of position, and joint convergence of the wave and counts after aligning their update times. Finally let \(M\) grow, make \(\eta\) small, and then make \(\delta\) small using (3). This yields the claimed limit as \(a,h\to0\) along arbitrary sequences.

The wave and counts may have jumps, so the joint law uses the Skorokhod \(J_1\) topology for those components and uniform convergence for the continuous limiting position. The first accepted proposal supplies the first time, recorded label and position, with a continuous distribution in time on finite horizons. This argument applies to fixed dimension with smooth bounded coefficients. It leaves open increasing configuration dimension, singular interactions and a cutoff-free relativistic field.

## 4. An example with moving nodes in two dimensions

The checker uses the normalized wave with three Fourier components, of wavevectors \((0,0),(1,0),(0,2)\). At time zero it vanishes at \((1/3,1/3)\), and the components' unequal energies move the nodes. In one test the total count intensity is constant and the two output labels have opposite smooth position dependences. A probabilistic tag of the starting position weights each run. The statistic is the signed first-label probability before the deadline, weighted by that starting tag. It tests an earlier position correlated with a later record rather than a final state alone. The continuum reference integrates the guidance paths and the first-count hazard. The lattice calculation evolves the tagged subensemble's forward current equation through the changing wave. They are independent calculations with numerical density floors checked separately.

| Sites per direction | Tagged first-label statistic error | RMS drift error away from nodes | Position jump bracket rate |
|---:|---:|---:|---:|
| 16 | 0.001108 | 1.604 | 0.4391 |
| 24 | 0.001103 | 1.122 | 0.3009 |
| 32 | 0.000996 | 0.888 | 0.2278 |
| 48 | 0.000795 | 0.601 | 0.1530 |

In a separate test with a spatially varying total count rate, simultaneous refinement from 12 spatial sites and 12 time cells to 72 of each reduces the first-label probability error from \(0.000940\) to \(0.000156\) relative to a fine spectral calculation. The two numerical checks concern the proposed detector dynamics. The proof controls the shared limit, while the data still needed to decide the physical outcome mechanism would have to distinguish this trajectory law from a rival law. The [one-dimensional example](spatial-counted-detector.md#4-two-spatial-laws-with-one-public-count-distribution) already illustrates why agreement on the count record is insufficient.

### Reproduction

Run python multidimensional_counted_detector_check.py with NumPy and SciPy. It checks the edge inequality in the moving-node example, the lattice drift and position bracket, a tagged trajectory comparison and the simultaneous space–time count refinement.
