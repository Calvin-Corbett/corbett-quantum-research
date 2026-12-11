# Does a counted detector have a spatial continuum limit?

**Result.** In a one-dimensional box, the minimal nearest-neighbor Bell detector converges as its position mesh is removed. The conditional wave, actual position and detector count record converge together. The key variable is the cumulative probability to the left of the actual position. Its lattice jump noise vanishes in the spatial limit, even at quantum nodes. The remaining stochastic changes in this variable come from the actual detector counts and from conditioning on silence.

This extends the [joint time-continuum construction](counted-detector-continuum.md) from a fixed graph to a chain whose spacing tends to zero. We take the count-cell time limit for each fixed spatial graph first. Higher-dimensional configuration spaces and general interacting fields remain separate problems.

## 1. Define the spatial model and the limiting detector

Take a particle on \([0,1]\) in units with \(\hbar=m=1\), Dirichlet boundary conditions, and a smooth real potential \(V\). A finite set of counted detector channels couples by multiplication with real smooth \(\ell_\alpha(x)\). Use smooth even extensions of the multipliers and the potential through the endpoints. Take a normalized smooth initial wave with a smooth odd extension, for example a finite sine superposition. The no-count state is the normalized solution of
\[
\partial_t\phi=\left(-i H-\tfrac12 k(x)\right)\phi,\qquad
H=-\tfrac12\partial_x^2+V,\qquad
k=\sum_\alpha k_\alpha,\quad k_\alpha=\ell_\alpha^2.
\]
A count in channel \(\alpha\) multiplies the wave by \(\ell_\alpha\) and normalizes it. This is the counting instrument of the preceding result, with \(V\) and the count probes diagonal on the lattice.

On a chain \(x_i=ia\), \(i=1,\ldots,N\), \(a=1/(N+1)\), replace the kinetic term by the standard nearest-neighbor Dirichlet Laplacian. Write the normalized lattice values as \(\varphi_i\), using \(p_i=a|\varphi_i|^2\). Between counts the current across edge \(i,i+1\), positive to the right, and the mass equation are
\[
J_i=a^{-1}\operatorname{Im}(\bar\varphi_i\varphi_{i+1}),\qquad
\dot p_i=J_{i-1}-J_i+(\bar k-k(x_i))p_i .
\]
The actual lattice configuration \(Q\) uses the minimal jump rates \(J_i^+/p_i\) to the right and \((-J_{i-1})^+/p_i\) to the left. Currents vanish at the ends. A real count at site \(i\) has rate \(k_\alpha(x_i)\) and leaves \(Q\) unchanged when the wave updates. The conditional Born property of the joint law is the one established for finite graphs. [Bell-type currents](https://arxiv.org/abs/quant-ph/0303056).

For the proposed limit let \(F_t(x)=\int_0^x|\psi_t(v)|^2\,dv\), where \(\psi\) is the normalized wave for the public record, and use its generalized inverse \(F_t^{-1}\). Introduce a rank variable \(U_t\) with \(U_0\) uniform on \([0,1]\) and actual position \(X_t=F_t^{-1}(U_t)\). Between counts let
\[
\dot U_t=B_t(U_t),\qquad
B_t(u)=\bar k_t u-\int_0^u k(F_t^{-1}(v))\,dv .
\tag{1}
\]
A count has actual intensity \(k_\alpha(X_{t-})\), and the rank update, using the pre-count wave, is
\[
U_t=\frac{\int_0^{U_{t-}} k_\alpha(F_{t-}^{-1}(v))\,dv}
            {\int_0^1 k_\alpha(F_{t-}^{-1}(v))\,dv}.
\tag{2}
\]
This accounts for the change of the wave's cumulative distribution without moving the actual position at the count. On positive-density intervals, differentiating \(F_t(X_t)=U_t\) gives \(\dot X_t=j_\psi(X_t)/|\psi_t(X_t)|^2\). With \(k=0\), (1) is the conserved quantile of ordinary one-dimensional guidance. The rank flow in (1) remains Lipschitz in \(u\) even when the position-side velocity is singular. [Brandt et al., quantile motion](https://arxiv.org/abs/quant-ph/9809053).

## 2. The lattice rank noise vanishes

At lattice site \(i\), use the midpoint rank \(R_i=\sum_{j<i}p_j+p_i/2\). Under a right jump \(R\) changes by \((p_i+p_{i+1})/2\). At fixed \(i\), the current part of \(\dot R_i\) is \(-(J_{i-1}+J_i)/2\). Let \(B^a_t\) be (1) for the atom distribution \((x_i,p_i)\). The remaining part of \(\dot R_i\) is exactly \(B^a_t(R_i)\). Adding the jump compensator leaves the following extra current drift at site \(i\):
\[
C_i=\frac{|J_i|-|J_{i-1}|}{2}
+\frac{J_i^+}{2p_i}(p_{i+1}-p_i)
-\frac{(-J_{i-1})^+}{2p_i}(p_{i-1}-p_i).
\tag{3}
\]
Terms at the interval ends are interpreted with the zero boundary currents.

Use the record-conditioned Born law before inserting any microscopic bound on the rates. With \(U,V,L\) fixed as above, between counts the discrete \(H^2\) norm of \(\varphi\) is controlled by its initial \(H^2\) norm on that interval. One way to see this is to commute the discrete Laplacian with the potential and loss multipliers. Their first and second differences are uniformly bounded, so the commutators are bounded by a constant times the discrete \(H^2\) norm. Gronwall and the lower norm bound for unnormalized no-count evolution give the estimate for the normalized wave. A count with norm \(\|\ell_\alpha\varphi\|_a\ge\delta\) increases that norm by at most a constant times \(1/\delta\). Here \(\|f\|_a^2=a\sum_i|f_i|^2\). Stop the estimate at a dark count or after too many counts to make these constants uniform in \(a\).

Under a uniform discrete \(H^2\) bound, one-dimensional Sobolev estimates bound both \(\varphi_i\) and their first differences divided by \(a\). Thus \(\max_i p_i=O(a)\) and \(\max_i|J_i|=O(1)\). Also \(\sum_i|p_{i+1}-p_i|=O(a)\) by Cauchy–Schwarz on the first differences, and \(\sum_i|J_i-J_{i-1}|=O(1)\) using \(J_i-J_{i-1}=a\,\operatorname{Im}(\bar\varphi_i\Delta_a\varphi_i)\). Consequently,
\[
\sum_i p_i |C_i|=O(a),\qquad
\sum_i |J_i|\left((p_i+p_{i+1})/2\right)^2=O(a).
\tag{4}
\]
The second expression is the Born average of the rank martingale's quadratic variation rate. The weights cancel the inverse occupations in both estimates. Sites of exactly zero probability have zero outgoing flux.

Up to the stopping just described, the cumulative current-drift error is \(O(a)\) in mean and the expected bracket is \(O(a)\) on a fixed horizon. Doob's inequality bounds the supremum of the compensated rank noise by \(O(\sqrt a)\) in root mean square. The stopping restrictions can be removed after convergence: the count intensity is bounded, and the expected number of accepted marks for which \(\|\ell_\alpha\varphi\|_a<\delta\) is at most \(mT\delta^2\), where \(m\) is the number of channels. This is the same near-dark estimate used in the time-continuum proof. The crucial difference from suppressing every microscopic hop is that (4) controls their net *rank effect*. The number of hops can grow as \(a\) decreases.

## 3. Pass the actual count history to the spatial limit

Fix a bounded number of count proposals and first exclude accepted marks with norm below \(\delta\). Along matched sequences of count times and labels, the finite-difference waves converge on each interval to the continuum wave. A direct proof compares the discrete evolution with the sampled smooth continuum solution. The difference Laplacian of the latter has a uniformly vanishing residual, and the unnormalized no-count propagators are contractions. The even and odd extensions provide compatible endpoint derivatives. On counts away from the dark cutoff, the normalized multiplier maps are continuous under this convergence. It follows that the position measures from the normalized phases converge uniformly in time within each such interval in Wasserstein distance \(W_1\) on the box. A piecewise-constant interpolation of the site weights converges in \(L^1\), and moving that mass back to its atom positions costs at most \(a\) in \(W_1\).

In one dimension the two quantile functions give a coupling attaining \(W_1\). It bounds the difference between the integrated rate terms in \(B^a_t\) and \(B_t\):
\[
\sup_u |B^a_t(u)-B_t(u)|\le
2\,\mathrm{Lip}(k)\,W_1(\mu^a_t,\mu_t).
\]
The drifts are uniformly Lipschitz in rank. On an interval with a common count history, (4) and Gronwall thus couple \(R^a\) to \(U\) with vanishing supremum rank error in probability. Initially take the same \(U_0\) to choose the lattice atom, so the initial rank error is at most \(\max_i p_i(0)/2\).

There is a convenient exact marginal check on the limiting rank process. Between counts its rank flow has derivative \(\partial_u B_t=\bar k_t-k(F_t^{-1}(u))\) almost everywhere. In the killed transport equation for trajectories making no count, a uniform rank density multiplied by the survival factor \(e^{-\int\bar k_tdt}\) solves the transport and killing terms. Conditional on no count it remains uniform. At a count, the conditional density of the old rank is proportional to \(k_\alpha(F_{t-}^{-1}(u))\); (2) is its cumulative distribution and makes the new rank uniform. Thus for a fixed public count history the rank is uniform at the sampling times, and the position has the Born law.

Use common Poisson proposals for each channel at its maximum rate and use the same uniform acceptance threshold for both experiments. At a proposal with a matched past, the rank convergence and convergence of the position measures give position convergence whenever \(F_t^{-1}\) is continuous at the limiting rank. Its jump discontinuities are a countable set for each wave. Uniform conditional ranks and the proposal compensator give zero probability of hitting those discontinuities at a proposal. The independent mark threshold then matches the two accept/reject decisions in probability. At a matched count the lattice and continuum CDFs of the updated waves converge uniformly; the unchanged position and the vanishing mid-cell correction give convergence of the new ranks. Repeating over the finitely many proposals, then removing the dark and proposal-count bounds, gives joint convergence of count times, labels, and positions at those times together with the conditional wave.

For general smooth probes this couples the position paths in \(L^1\) of laboratory time and at fixed deterministic times. When the continuum CDF is strictly increasing on each closed between-count interval using the appropriate one-sided wave at its ends, the inverse is jointly continuous there. The position convergence is then uniform in time in probability under the coupling. This includes isolated amplitude nodes. For example, a nonzero analytic wave stays full support between finitely many counts with analytic even multipliers. Smooth probes supported in separate detector regions are also covered by the count and \(L^1\) conclusions. Their rates vanish outside their respective regions, so a first count gives the corresponding actual location label in this model even when the post-count wave has gaps. If arbitrary time and space meshes are removed together, the iterated proof gives convergent diagonal sequences. It supplies no uniform relation between the two mesh sizes.

## 4. Two spatial laws with one public count distribution

The above vanishing rank noise is a property of the minimal lattice current. To isolate the extra physical premise, initialize the normalized real ground mode \(h(x)=\sqrt2\sin(\pi x)\) of the box and take two count intensities
\[
k_\pm(x)=\tfrac{\gamma}{2}(1\pm s\cos(\pi x)),\qquad 0<s<1 .
\]
Their sum is constant, so the conditional wave is the stationary ground mode until the first count. The first clock has rate \(\gamma\), with two equally probable records. The minimal configuration stays fixed. A different equivariant dynamics adds the nearest-neighbor rates \(\nu h(x_{i+1})/(a^2 h(x_i))\) to the right and their reflected analogues to the left. The added fluxes are balanced in the Born weights. The microscopic process already moves before the clock even though the first-count law is identical.

These added rates are the ground-state Doob transform of the killed symmetric random walk. Its continuum generator is \(\nu\,\partial_x^2+2\nu\pi\cot(\pi x)\partial_x\). Equivalently its semigroup is obtained by multiplying by \(h\) before and dividing by \(h\) after the killed Dirichlet heat semigroup and restoring the ground eigenvalue. The discrete subprocess has the same transform, so its semigroup limit follows from the Dirichlet finite-difference heat limit. With Born initialization, the \(1/h(x)\) factor is integrable under the weight \(h^2\). [Mazzolo, one-dimensional taboo-process construction](https://arxiv.org/abs/1805.07215).

Set \(f(x)=\cos(\pi x)\) and let \(S=\pm1\) be the first public record. Under the diffusing law \(f\) decays as the mode with rate \(3\nu\pi^2\). This follows from \(hf\) being the second Dirichlet mode. In the minimal law it is constant along the path. Using the independent exponential clock and \(\mathbb E[f(X_0)^2]=1/4\), the correlations with the initial configuration are respectively
\[
\mathbb E[f(X_0)S]=\frac{s}{4}\quad\hbox{and}\quad
\mathbb E[f(X_0)S]=\frac{s}{4}\frac{\gamma}{\gamma+3\nu\pi^2}.
\]
For \(s=0.8\) and \(3\nu\pi^2=\gamma\), the two values are \(0.20\) and \(0.10\). A proposed physical probe of the early configuration would need to preserve the stated dynamics or supply its own calibrated backaction. The count archive alone contains neither discriminator. Taking space and time continuous can preserve the assumption that selects the microscopic trajectory.

## Reproduction

Run python spatial_counted_detector_check.py with NumPy and SciPy. The check compares an independent sine-basis continuum calculation with four lattice refinements. It propagates a tag on the initial lowest \(37\%\) of position ranks and computes the joint first-count probabilities for that cohort up to time \(0.7\). The reference masses are \(0.151674895\) and \(0.053056720\) in the two channels. The maximum lattice error falls from \(0.009483800\) at 15 sites to \(0.001577519\) at 127 sites. The script also checks the nodal cutoff sensitivity of the numerical forward equation, the scaling of both quantities in (4), and the separate symmetric-jump example. These are model calculations. Selecting the physically correct outcome law requires evidence beyond convergence.
