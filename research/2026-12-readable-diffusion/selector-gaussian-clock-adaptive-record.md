# Adaptive Gaussian clock records

When a controller chooses later measurements from earlier outputs, the Gaussian clock's four fixed-schedule statistics need additional information. The information matrix and conditional response can depend on the controller's choices. Keeping them gives an exact online description. For ideal pure Gaussian probes, an invariant eliminates the conditional covariance and leaves ten real parameters, in addition to the time or shot index. A six-probe example shows that keeping only the four score and displacement coordinates can lose which readout setting was used and hence which conditional clock state is present.

This extends the [deterministic online record update](selector-gaussian-clock-online-record.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Gaussian innovations, reference probability and feedback through observation-adapted coefficients are established. [Kalman and Bucy](https://doi.org/10.1115/1.3658902), [Bouten and van Handel on controlled quantum flows](https://arxiv.org/abs/math-ph/0511021), [Bouten, van Handel and James on quantum filtering](https://arxiv.org/abs/math/0601741).

## Adaptive filter and likelihood

Let a fixed causal rule choose later strengths and phases from the observed prefix. Between choices, the clock can undergo free drift or prescribed affine Gaussian Hamiltonian evolution for that branch. For the continuous version considered here, use a finite number of feedback choices on a bounded interval. A block may end at a bounded record stopping time, with its schedule otherwise fixed by the previous decisions. The atomic version uses a bounded number of shots with branch-dependent settings and possible stopping. A Gaussian unitary at a decision can have a symplectic matrix and displacement specified by the prefix.

Use the same classical reference model with deterministic initial point $x$. At finite shots, condition on the actual preceding data. The selected coefficients are then known and the new meter is independent of the past. Gaussian conditioning gives the previous recursions for the zero-initial prediction $z^\circ$, the sensitivity $U$ to $x$, and the conditional covariance $\Pi$. After a known affine unitary with symplectic matrix $S$ and displacement $a$, update them as
$$
 z^\circ\longmapsto S z^\circ+a,\qquad U\longmapsto SU,\qquad
 \Pi\longmapsto S\Pi S^T .
$$
The classical terminal law given the raw prefix is Gaussian with mean $z^\circ+Ux$ and covariance $\Pi$, path by path. Its mean is affine in the initial point while the covariance is common to all initial points for that path.

For a shot, write $w_i$ for the zero-initial predicted residual, $R_i$ for its conditional variance, and $r_i=U_-^T e_X$. On a realized history the two likelihoods differ only by the shift from $w_i$ to $w_i-r_i^T x$. Thus the accumulated log likelihood relative to the zero-initial reference is
$$
 \log\frac{dP_x}{dP_0}=x^T s-\tfrac12x^TJx,\qquad
 \Delta s=\frac{r_i w_i}{R_i},\qquad
 \Delta J=\frac{r_i r_i^T}{R_i}.
 \tag{1}
$$
There is no additional density factor for selecting a setting or stopping, since the same rule applies to the same realized prefix under either reference law.

Within a continuous block the same innovation equations hold with the block's known coefficients and with the initial covariance and response inherited from the earlier block. If $dI=dY-H z^\circ dt$ is the zero-initial innovation, use $ds=U^T H^T\,dI$ and $\dot J=U^T H^T H U$. For bounded coefficients on a bounded interval, the covariance and $U$ stay bounded by the Riccati and linear flow estimates. The likelihood exponential has bounded integrand $HUx$ for each fixed $x$, so it is a martingale. Sampling it at a bounded record stopping time gives (1) there. The affine conditional-state formula at a stopping time follows from the deterministic-cut formula by upper dyadic approximation of the stopping time and continuity inside the block. One can use right limits at scheduled atomic probes. Repeating this argument at the finite block decisions gives the result for the adaptive continuum schedule. The statement here uses fixed rules acting on actual past observations and fresh probes at each step.

## Instrument sufficiency and Gaussian purity

Let $T$ denote the recorded stopping time or the endpoint index, and
$$
 S_T=(z^\circ,s,U,J,\Pi)_T .
$$
The reference path likelihood (1) depends only on this summary. Conditional on the path and $x$, the terminal mean and covariance also depend only on it. Consequently the conditional law under $P_0$ of the raw stopped path given $(T,S_T)$ supplies a classical reconstruction kernel independent of $x$. This kernel, acting on the summary only, reconstructs the joint record and terminal clock law of the reference model for every initial point.

For a coherent clock input, draw the classical reference initial point from the Gaussian phase-space density of that state. At an atomic step the one-shot joint characteristic identity implements the Gaussian Wigner transition on the same history, including the correlation between the observed meter coordinate and its kick. A Gaussian unitary acts by the corresponding affine phase-space map, and a continuous block with a specified schedule has the same joint record and terminal Weyl law as its classical reference. Because the controller uses only the observed record, conditioning and applying the next chosen block preserves this correspondence for coherent inputs. For a continuous block stopped by the record, use the bounded stopping argument and the continuous conditional Gaussian state along that block. The reconstruction kernel thus matches record and terminal Weyl tests for every coherent input. The coherent-state separation argument of the deterministic proof promotes this to equality of the instrument on arbitrary quantum inputs, including reference entanglement.

The matrices in $S_T$ may themselves carry information about the setting history. They need not all be kept independently for ideal probes. Use canonical order $(X,P)$ and let $\Omega=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Define $d=\det U$. For the pure Gaussian model of the previous proof,
$$
 d=1-\tfrac14\det J>0,\qquad
 \Pi=\frac{U\Omega J\Omega^T U^T}{4d}.
 \tag{2}
$$
In particular $U/\sqrt d$ has determinant one and $\Pi$ follows from $U,J$. One can store its three symplectic parameters, the three entries of the symmetric $J$, and the four coordinates of $z^\circ,s$. This is a ten-parameter representation. A known deterministic schedule makes all the matrices deterministic, recovering the four data-dependent numbers.

### Proof of the purity invariant

In a continuous block write $K=\Pi H^T+\sigma$, $Q=\sigma\sigma^T+\nu\nu^T$, and use the covariance and response equations
$$
 \dot\Pi=A\Pi+\Pi A^T+Q-KK^T,\qquad
 \dot U=(A-KH)U,\qquad \dot J=U^T H^T H U.
$$
Hamiltonian drift has $\operatorname{tr}A=0$. The ideal Gaussian probe has $H\sigma=0$ and $\nu\nu^T=\Omega H^TH\Omega^T/4$. Write $w=H\Pi H^T$. Differentiating $d$ gives $\dot d=-wd$. Differentiating $\det\Pi$ by the adjugate gives $(\det\Pi)'=w(1/4-\det\Pi)$. Here the $A$ terms vanish by trace, the $\sigma$ terms cancel because $H\sigma=0$, and $\operatorname{tr}(\operatorname{adj}\Pi\,\Omega H^TH\Omega^T)=w$. Thus $d+4\det\Pi=1$, from its initial value, and $d$ stays positive at finite time.

Put $W=U^{-1}\Pi U^{-T}$ and $a=U^TH^T$. The relation $U^{-1}\Omega=\Omega U^T/d$ gives
$$
 \dot W=Waa^TW+\frac{\Omega aa^T\Omega^T}{4d^2}.
$$
For a symmetric two-dimensional matrix $W$,
$Waa^TW-(a^TW a)W=-\det W\,\Omega aa^T\Omega^T$. As $a^T W a=w$, one obtains
$$
 (4dW)'=\frac{1-4\det\Pi}{d}\,\Omega aa^T\Omega^T
        =\Omega\dot J\Omega^T .
$$
Integrating gives the second identity in (2). Its determinant implies $\det\Pi=\det J/16$, giving the first identity.

An affine Gaussian unitary preserves these equations at its jump because the symplectic matrix has determinant one and $J$ remains fixed. For an atomic probe of strength $b$ and phase $c$, one can check (2) by realizing that update as a zero-drift continuous block of total strength $b$ and constant phase-to-strength ratio $c/b$. The position is constant throughout the block. The measurement drift and its correlation with the accumulated kick both depend only on the integrated shot, and the orthogonal Brownian residual is independent of it and of the clock. Thus the block has exactly the atomic update for $U,J,\Pi$. The identities consequently hold along each realized adaptive path, including ones with both atoms and continuous blocks.

Extra unobserved kick noise alters the invariant. For example a single real Gaussian shot followed by an independent momentum kick of variance $\varepsilon$ still has $U=I$, $J=b e_Xe_X^T$, while $\Pi=(b/4+\varepsilon)e_Pe_P^T$. The second identity in (2) would give $b/4$ in that covariance element. The reduction relies on quantum-limited probe noise. The [hidden-kick analysis](selector-gaussian-clock-hidden-kick-readability.md) gives the resulting conditional purity deficit and an operational bound on recovering a missing kick label.

## A setting that the four numbers cannot recover

Use five equally spaced real Gaussian probes of strength one, at times $0,1/5,\ldots,4/5$. The fourth finite difference of their outcomes, with weights $(1,-4,6,-4,1)$, is independent of the retained clock and of the four current scores. The proof is the [discarded test calculation](selector-gaussian-clock-online-record.md#an-actual-earlier-decision-can-be-lost): the readout signal and its terminal covariance columns have degrees at most three in the shot index. Save the sign of that difference as a branch bit. At time one, use a real Gaussian probe of strength $1/2$ or $2$ according to the bit.

For a centered coherent input, the conditional distribution of the final four coordinates $(z^\circ,s)$ on each branch is the distribution they would have with that last strength fixed from the start. The branch is independent of the precursor's sufficient statistics and terminal clock, and the final probe is fresh. Each branch distribution is a centered nondegenerate Gaussian on $\mathbb R^4$. To see nondegeneracy, in the corresponding fixed schedule the four signal and terminal-covariance columns restricted to the first five shots have distinct degrees zero through three. Thus the two continuous densities are positive on the same space and the branch is not determined by the four coordinates.

In each branch the terminal covariance for a coherent input is $\Sigma=\Pi+U(2I_2+J)^{-1}U^T$. The conditional position variance just before the last probe is common to both branches, and a final unphased probe of strength $b$ changes it from $v$ to $v/(1+bv)$. Thus at the same four coordinates the conditional clock states have different covariances. They are pure Gaussian states and have nonzero mutual overlap at finite strength. Even a joint read of the retained clock with the four coordinates cannot infer the branch with certainty. A reconstruction kernel acting just on those coordinates would multiply the same conditional clock density operator by a scalar branch probability. The target joint instrument instead has two different conditional density operators attached to the two branches. This proves failure of that four-coordinate compression, while $(z^\circ,s,U,J)$ retains the missing information.

## Numerical checks

For 20 nonuniform 12-shot schedules with choices of strength and phase based on the last observation, the pathwise likelihood (1) agreed with direct fixed-branch Gaussian density evaluation within $2.2\times10^{-14}$ in log likelihood. The largest absolute discrepancy in (2) over those paths was $4.5\times10^{-15}$. Direct integration with time-varying strength, phase and trace-zero Hamiltonian drift reproduced the invariant within $5.5\times10^{-13}$. For the two branches above the final position variances were $0.4176948959$ and $0.2567992758$, and both state covariance determinants were $1/4$. The overlap integral of the square roots of the two four-coordinate densities was $0.9292362558$, which gives a branch-guessing error of at least $0.31525$ for those coordinates alone.
