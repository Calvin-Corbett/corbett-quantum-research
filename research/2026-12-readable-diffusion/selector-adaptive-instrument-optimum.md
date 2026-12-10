# A sharp full-instrument limit for a symmetric feedback example

The [adaptive label argument](selector-adaptive-detector-readout.md) bounds report errors using the velocity weight a detector misses along each history. A related constraint on the quantum output gives a lower bound on the full marked operation, including arbitrary references. The lower bound is sharp for the symmetric lattice example with the two mirror paths. The optimal adaptive error there is approximately $0.525426$ in half-diamond norm. A fair mixture of two prescribed paths attains it by retaining a negative local coherence in the zero-mark branch.

## A constraint from each untouched mode

Take the same classical feedback model and action allowance as in the adaptive label result. Let $p_*$ be the maximal accessible velocity weight of a prescribed path and $q_*=1-p_*$, with $0<q_*<1$. In an interaction picture with the prescribed free bath motion removed, the ideal occupied output is its input codeword $u$.

Group terminal histories into finitely many classes using rounded velocity intervals. For each class choose a normalized protected mode $o$ whose squared overlap $q=|\langle o,u\rangle|^2$ is at least $q_*-\varepsilon$ in the large-age limit. Stop the tree if it leaves that class's expanded interval and compress the generator to leave $o$ alone. The [action-weighted comparison](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories) gives vanishing error in each class even when the feedback tree grows. Its purified-state comparison also holds with a reference, and conditioning on the class is a contraction for the resulting marked maps. The sum over the finitely many compared classes approaches the actual instrument on the code. One can first take the age large at fixed rounding and then shrink the rounding error.

Fix a fine Kraus branch of a compared class and choose the phase of $o$ so that $\langle o,u\rangle=\sqrt q$. On vacuum the branch amplitude in the bath vacuum is $s$. On the occupied input let the one-excitation output be $x u+y$, with $y\perp u$. Because the branch leaves $o$ alone, its amplitude in that mode must equal $\sqrt q\,s$. The orthogonal part of $o$ relative to $u$ has norm $\sqrt{1-q}$, so
$$
\|y\|^2\ge\frac{q}{1-q}|x-s|^2 .
$$
At $q=1$ the constraint is $x=s$. The same comparison permits excitation loss into the apparatus. Such a loss increases the weight outside the desired occupied output.

For mark $j$, sum the fine branches and define moments $a_j=\sum|s|^2$, $b_j=\sum|x|^2$, $d_j=\sum s\bar x$, and $z_j$ equal to the sum of the one-excitation weight orthogonal to $u$ and the lost excitation weight. Any limiting moment vector of the actual instruments obeys
$$
\sum_j a_j=1,\qquad
\sum_j(b_j+z_j)=1,\qquad
\begin{pmatrix}a_j&d_j\\\bar d_j&b_j\end{pmatrix}\succeq0,\qquad
z_j\ge \rho(a_j+b_j-2\operatorname{Re}d_j),\quad
\rho=\frac{q_*}{1-q_*}.
$$
Indeed these scalar moments are continuous in the compared code maps, and the classwise inequality holds with $q_*-\varepsilon$ before taking $\varepsilon\downarrow0$. This uses the coherent amplitude of the untouched mode, in addition to its undetectable probability.

## A finite lower-bound SDP

Test the instrument on a pure superposition with occupied weight $r$ and orthogonal reference vectors for the two codewords. Pinch each marked output onto the span of vacuum with its reference and $u$ with its reference, and the complement. The occupation loss is orthogonal to the desired output on this test because it has vacuum with the occupied reference. The other discarded weight is also orthogonal to the ideal output. Define
$$
J_j=\begin{pmatrix}a_j-\delta_{j0}&d_j\\\bar d_j&b_j-\delta_{j1}\end{pmatrix},
\qquad D_r=\operatorname{diag}(\sqrt{1-r},\sqrt r).
$$
The original half-diamond error is at least
$$
\frac12\max_{0\le r\le1}
  \left[\sum_j\|D_r J_j D_r\|_1+r\sum_j z_j\right].
$$
Taking $d_j$ real is sufficient in the relaxation. The constraints use its real part, and reducing the magnitude of the off-diagonal entry cannot increase the trace norm of a two-by-two Hermitian matrix with fixed diagonal.

This expression is the half-diamond norm of a difference channel on the two input levels, with a separate classical erasure flag for the $z_j$ weight. Number-phase covariance makes orthogonal-reference tests sufficient, by the same purification argument as for the [static optimization](selector-ballistic-instrument.md#the-exact-static-optimization). Its minimization over the moments above is the following SDP,
$$
\begin{aligned}
\mathcal G(q_*)&=\tfrac12\min t,\\
Y_j&\succeq \pm J_j,\\
\sum_j(Y_j)_{00}&\le t,\qquad
\sum_j\big((Y_j)_{11}+z_j\big)\le t .
\end{aligned}
$$
Here $Y_j$ are real symmetric two-by-two matrices. The constraints follow from the [diamond-norm dual](https://arxiv.org/abs/1207.5726), pinched by marks and erasure. Thus $\mathcal G(q_*)$ is a lower bound for arbitrary classical feedback. It uses the largest reachable mass and may omit geometric restrictions on how different paths cover the missed modes.

## Saturation with two mirror sweeps

Use the site-origin lattice example of the [randomized-path construction](selector-adaptive-detector-readout.md#a-strict-improvement-for-the-full-marked-state). The maximum prescribed speed is twice the maximum group velocity and the deadline is one packet age. The two mirror straight paths access complementary half-bands, so $q_*=1/2$. In the ballistic limit write the occupied codeword as $u=(i_++i_-)/\sqrt2$ in the two velocity modes. For the two path choices, the private orthogonal modes relative to $u$ are opposite, proportional to $i_+-i_-$ and $i_--i_+$.

Take any feasible moments of the SDP at $q_*=1/2$, and put $e_j=a_j+b_j-2d_j\le z_j$. On either path use a local instrument with vacuum population $\alpha_j$, surviving occupied population $\beta_j$, coherence $\delta_j$ and lost occupied population $\ell_j$, defined by
$$
\alpha_j=a_j,\qquad
\beta_j=4b_j+a_j-4d_j,\qquad
\delta_j=2d_j-a_j,\qquad
\ell_j=2(z_j-e_j).
$$
These form a valid excitation-preserving local instrument. In fact $\beta_j\ge0$ follows from the moment positivity, $\alpha_j\beta_j-\delta_j^2=4(a_j b_j-d_j^2)\ge0$, and the trace constraints give $\sum_j(\beta_j+\ell_j)=1$. An occupied excitation can be lost from the bath by transferring it to an unobserved local apparatus mode.

Select the two paths with equal probability and discard the path choice. The local instrument then has exactly the two-by-two code moments $a_j,b_j,d_j$. The cross terms with the orthogonal occupied mode cancel between mirror paths, because that mode reverses sign. Its remaining population is $e_j$, and local excitation loss contributes $\ell_j/2=z_j-e_j$ with the occupied reference. Both contribute as orthogonal error blocks on the optimal reference tests. As the mixed instrument is number-phase covariant, its full diamond error is exactly the maximization used in the lower bound.

The local instruments are realizable by the [coherent moving pulse construction](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses). Use the same neutral meter state for a surviving excitation in every visited bin. In a dilation with excitation loss, give each bin a distinct charged storage slot with the required mark amplitudes. The gate for a bin mixes the selected one-excitation bath mode with its own storage slot, and acts as identity on the other bath modes and the earlier charged slots. The surviving bath components therefore share a meter state across bins, while an absorbed excitation stays in the slot where it was transferred. The apparatus is read only after the pulses. To see that spatial truncation still works, write a bin gate as $I+W(S-I)W^\dagger$, where $W$ embeds the selected bath mode and its charged slot and $S$ is a unitary on that subspace. Replacing the bath mode by its normalized local truncation changes the gate by at most $4\|W-\widetilde W\|$. The local gauge pulse construction applies to the resulting number-preserving gate with the slot included in the apparatus. At the numerical solution the losses vanish, so the neutral meter alone suffices.

Thus the optimal adaptive full-instrument limit in this example is precisely $\mathcal G(1/2)$. The optimized fair mixture attains it, and further feedback cannot improve it. Numerically the local mark-one parameters are approximately $(\alpha_1,\beta_1,\delta_1)=(0.307409,0.882439,0.520836)$, and the local zero-mark coherence is approximately $\delta_0=-0.285344$. The negative zero-mark coherence reduces unwanted coherence in the mixed output. The earlier quoted mirror-mixture value $0.546327$ was for the subclass with local zero-mark coherence set to zero. With that restriction removed, the moment SDP and an independent direct mirror SDP give approximately $0.525426$ and agree within $5\times10^{-11}$.

The moment inversion and its trace constraints were also checked on 300 local instruments with both excitation loss and arbitrary real coherence.

## A sufficient condition for other path families

Let $p=p_*$ and $q=q_*$. Assume maximizing prescribed paths have reachable projections $P_i$ in the ballistic limit and can implement the local-mode instruments above. A sufficient geometric condition for saturation is a fixed finite path mixture with probabilities $w_i$ such that
$
\|P_i u\|^2=p,\qquad \sum_i w_i P_i u=p u.
$
For velocity-band projections the latter identity means that the mixture includes each occupied velocity with the same probability $p$, almost everywhere in the velocity measure of $u$.

For any feasible moments put $e_j=(q/p)(a_j+b_j-2d_j)$ and use the same local instrument on each path,
$
\alpha_j=a_j,\qquad
\beta_j=\frac{b_j+q^2a_j-2q d_j}{p^2},\qquad
\delta_j=\frac{d_j-q a_j}{p},\qquad
\ell_j=\frac{z_j-e_j}{p}.
$
Here $\beta_j\ge0$, $\alpha_j\beta_j-\delta_j^2=(a_jb_j-d_j^2)/p^2$, and $b_j+e_j=q a_j+p\beta_j$. These imply positivity and normalization. For a fine branch with local neutral amplitudes $s$ on vacuum and $\lambda$ on the reachable occupied mode, its code amplitude is $x=q s+p\lambda$. The orthogonal occupied component is $(\lambda-s)(P_i u-pu)$. Its squared weight sums to $e_j$ for mark $j$, and its cross terms with the code cancel by the second projection identity. The loss contribution is $p\ell_j$, so the error equals the objective in the SDP. The mirror pair satisfies this condition. [Uneven coverage bounds](selector-uneven-adaptive-coverage.md) show a strict gap above this SDP in some speed-limited cases, and give a faster randomized construction at the lattice band speed.
