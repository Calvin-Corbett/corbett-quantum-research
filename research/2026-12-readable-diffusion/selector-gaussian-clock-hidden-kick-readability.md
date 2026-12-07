# Hidden detector kicks and exact record recovery

An unobserved Gaussian kick leaves a strictly positive conditional mixedness at every bounded, finite checkpoint of a regular Gaussian clock monitor. Even an otherwise ideal subsequent record and an arbitrary terminal measurement cannot recover the exact sign of a hidden Gaussian impulse. Both effects can be computed from the same remaining displacement covariance.

This extends the [adaptive Gaussian record](selector-gaussian-clock-adaptive-record.md) and the continuum readability question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Gaussian conditional Riccati dynamics and Gaussian-state fidelity are established. [Genoni, Lami and Serafini](https://arxiv.org/abs/1607.02619), [Banchi, Braunstein and Pirandola](https://doi.org/10.1103/PhysRevLett.115.260501).

## A conditional purity balance

Use one clock mode with $[X,P]=i$ and vacuum covariance $I_2/2$. Let $\Sigma$ be its covariance conditioned on the observed path of a Gaussian monitoring block, beginning with a Gaussian state. The drift $A$ is Hamiltonian, so $\operatorname{tr}A=0$. A scalar observed innovation has measurement row $H$ and process correlation column $\sigma$ with $H\sigma=0$. In the ideal position-probe case these are $H=\sqrt b\,e_X^T$ and $\sigma=-h\sqrt b\,e_P$, using the strength $b$ and phase-to-strength ratio $h$. Write $\Omega=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and suppose the process covariance decomposes as
$$
 Q=\sigma\sigma^T+\Omega H^TH\Omega^T/4+Q_{\rm hid},\qquad Q_{\rm hid}\succeq0.
$$
Here $Q_{\rm hid}$ is noise remaining after accounting for the observed field and the quantum-limited backaction associated with its measurement strength. In particular it includes independent unrecorded classical displacements. The conditional Riccati equation is
$$
 \dot\Sigma=A\Sigma+\Sigma A^T+Q-(\Sigma H^T+\sigma)(H\Sigma+\sigma^T).
$$
Let $\Delta=\det\Sigma-1/4$ and $w=H\Sigma H^T$. An exact scalar law holds:
$$
 \dot\Delta=-w\Delta+\operatorname{tr}(\operatorname{adj}\Sigma\,Q_{\rm hid}),\qquad
 \Delta(T)=e^{-\int_0^T w}\Delta(0)+
   \int_0^T e^{-\int_s^T w}\operatorname{tr}(\operatorname{adj}\Sigma_s\,Q_{{\rm hid},s})\,ds .
 \tag{1}
$$
To verify it, differentiate the determinant by the adjugate. The drift contribution vanishes by trace zero. The cross terms in $\sigma$ vanish because $H\sigma=0$. The remaining measurement term is $-\det\Sigma\,w$, and the quantum-limited kick term is $w/4$, since $\operatorname{tr}(\operatorname{adj}\Sigma\,\Omega H^T H\Omega^T)=H\Sigma H^T$.

All terms in the solution are nonnegative. For a normal Gaussian state $\Sigma$ is positive definite, so the source is strictly positive wherever $Q_{\rm hid}\ne0$. If the initial state is pure, the final conditional state is pure exactly when the hidden covariance vanishes almost everywhere along the monitored interval. This statement holds pathwise for the bounded Gaussian blocks and adaptive changes of the [adaptive record construction](selector-gaussian-clock-adaptive-record.md). Symplectic feedback preserves the determinant at its jumps. For an ideal atomic probe of strength $b$, the determinant excess is divided by $1+b\Sigma_{XX}$, with $\Sigma_{XX}$ taken just before the probe. An independent Gaussian displacement of covariance $Q_{\rm kick}$ adds $\operatorname{tr}(\operatorname{adj}\Sigma\,Q_{\rm kick})+\det Q_{\rm kick}$ to the determinant, using the covariance just before that kick. Thus a finite sequence containing an unobserved nonzero kick also has strictly positive final excess.

A concrete loss model attenuates the normalized observed field by $\sqrt\eta$ and mixes in independent vacuum noise of weight $\sqrt{1-\eta}$, with $0\le\eta\le1$. The clock still experiences the original backaction. The observed measurement now has $H=\sqrt{\eta b}\,e_X^T$ and $\sigma=-h\sqrt{\eta b}\,e_P$. Its excess covariance is
$$
 Q_{\rm hid}=(1-\eta)b(h^2+1/4)e_Pe_P^T .
$$
This follows by subtracting the reduced correlation and the new ideal backaction from the unchanged total kick covariance $b(h^2+1/4)e_Pe_P^T$. Restoring $\eta=1$ makes the source in (1) vanish and attenuates the existing excess at rate $w$. It leaves positive excess at any finite regular checkpoint following a nonzero loss interval.

For one mode the conditional state has symplectic eigenvalue $\omega=\sqrt{\det\Sigma}$. Its purity is $1/(2\omega)$. Its trace distance to the nearest pure state is
$$
 1-\frac{1}{\omega+1/2}.
 \tag{2}
$$
A symplectic transformation gives a thermal state with largest eigenvalue $1/(\omega+1/2)$. For any pure target, its projector yields a lower bound on trace distance of one minus its expectation in the state. Equality is attained by the eigenvector of the largest eigenvalue. This gives a quantitative conditional-state obstruction from (1).

## What later measurements learn about one hidden impulse

Let the pre-kick clock be a known pure Gaussian state with mean $x_0$ and covariance $V_0$. Apply an independent unrecorded displacement $g\,\xi$ with $g\ne0$ and $\xi\sim N(0,\varepsilon)$, $\varepsilon>0$. After the impulse use quantum-limited Gaussian monitoring and affine Gaussian feedback as in the adaptive block model. At a fixed realized record, write $J,s,U,\Pi,z^\circ$ for its reference information matrix, score, response, conditional covariance and displacement.

For an initial phase-space point $x$, the observed likelihood is proportional to $\exp(x^T s-x^TJx/2)$. Given the kick $\xi$, the initial Gaussian density has mean $x_0+g\xi$ and covariance $V_0$. Put $A_0=V_0^{-1}+J$. Integrating the initial Gaussian against that likelihood gives the posterior
$$
 v=(\varepsilon^{-1}+I_\xi)^{-1},\qquad
 I_\xi=g^T(J-J A_0^{-1}J)g,\qquad
 \mu=v\,g^T(I_2-J A_0^{-1})(s-Jx_0).
 \tag{3}
$$
The posterior hidden label is $N(\mu,v)$. The calculation holds for adaptive choices because the likelihood and the matrices are evaluated on the same realized record for all initial points. Given $\xi$ and the visible record, the terminal Gaussian state has covariance and mean slope
$$
 \Sigma_p=\Pi+U A_0^{-1}U^T,\qquad
 d_\xi=U A_0^{-1} V_0^{-1} g.
$$
Its mean is affine in $\xi$. Its covariance is pure by (1) with $Q_{\rm hid}=0$ after the impulse and a pure input for every fixed $\xi$. Marginalizing the hidden impulse gives
$$
 \Sigma=\Sigma_p+v\,d_\xi d_\xi^T,\qquad
 4\det\Sigma=1+v\chi,\qquad
 \chi=d_\xi^T\Sigma_p^{-1}d_\xi.
 \tag{4}
$$
The determinant identity follows from the rank-one determinant lemma. The quantity $\chi$ is the inverse noise variance for the terminal quadrature best aligned with the hidden displacement. The posterior kick variance $v$ is positive at every finite regular checkpoint, and $d_\xi\ne0$ since $U$ and $A_0$ are invertible. Thus (4) locates the remaining impurity in the kick displacement direction.

The observed information and terminal quadrature information obey the pathwise budget
$$
 I_\xi+\chi\ \le\ \chi_0:=g^T V_0^{-1}g .
 \tag{5}
$$
Indeed $J-J A_0^{-1}J=V_0^{-1}-V_0^{-1}A_0^{-1}V_0^{-1}$. Also $\Sigma_p\succeq U A_0^{-1}U^T$, so $U^T\Sigma_p^{-1}U\preceq A_0$. Inserting this into the definition of $\chi$ proves (5). In particular the visible record cannot make the Gaussian label posterior narrower than $(\varepsilon^{-1}+\chi_0)^{-1}$, even with feedback. Access to an independent record of the source of the kick would give a different experiment.

## Error bound for the actual sign

Let $\pi$ be the current Gaussian posterior density of $\xi$ from (3), and suppose a terminal decoder may make any clock POVM after seeing that record. For $\xi=\pm z$ the conditional states are displaced pure Gaussian states with squared overlap $\exp(-z^2\chi)$. Give the decoder the extra classical information $|\xi|$ as a comparison. At each $z>0$ it has a binary pure-state discrimination problem with weights proportional to $\pi(z)$ and $\pi(-z)$. The trace norm of their weighted difference follows by diagonalizing it on their two-dimensional span. The actual sign error is therefore at least
$$
 \frac12\int_0^\infty
 \left[\pi(z)+\pi(-z)
 -\sqrt{(\pi(z)+\pi(-z))^2-4\pi(z)\pi(-z)e^{-z^2\chi}}\right] dz .
 \tag{6}
$$
Both posterior densities and the state overlap are positive at finite $z$, so the lower bound is strictly positive. Even the terminal clock and all visible outcomes therefore leave a nonzero probability of guessing the actual sign incorrectly.

For a centered posterior, define $\zeta=v\chi$. Using $1-\sqrt{1-u}\ge u/2$ in the integrand gives
$$
 \frac{1}{4\sqrt{1+2\zeta}}\ \le\ P_{\rm err}^{\rm opt}\
 \le\ \frac1\pi\arctan(\zeta^{-1/2}).
 \tag{7}
$$
The upper bound is achieved by homodyne measurement of the quadrature aligned with $\Sigma_p^{-1}d_\xi$. Removing its known offset and rescaling gives $\xi$ plus independent normal readout noise of variance $1/\chi$. The error of the sign test is the angular probability for two centered Gaussian variables. These bounds give matching order $\zeta^{-1/2}$ when $\zeta$ is large. The [sharp sign-receiver bounds](selector-gaussian-clock-optimal-kick-sign-receiver.md) identify the leading coefficient and show that a non-Gaussian receiver improves on homodyne. For an unconditional lower bound across any later protocol using only the kicked clock, apply (7) immediately after the kick, with $\zeta=\varepsilon\chi_0$. Quantum processing, feedback and a terminal read can be composed into a POVM on that clock, so they cannot lower the optimal error before processing.

Equations (1) and (6) concern different outputs of the same hidden-noise experiment. A purity deficit is a conditional-state consequence of keeping the kick unobserved. The sign bound quantifies the separate obstruction to treating an unobserved kick as an exactly readable record label.

## Numerical checks

A covariance integration with constant $b=1.6$, $h=0.6$ and efficiency $\eta=0.7$ until time $1/2$, then $\eta=1$, gave determinant excess $0.06424619$ at the switch and $0.03644254$ at time one. Integrating the scalar source law (1) agreed within $2.4\times10^{-13}$. A single hidden momentum impulse of variance $0.7$ followed by three phased probes gave $I_\xi=0.55327269$, $\chi=0.39253687$ and $v=0.50458055$ for a zero-mean observed record. Direct Gaussian conditioning and (4) agreed within $3\times10^{-16}$ in the covariance. Its purity was $0.91360726$.

For that centered posterior, numerical diagonalization in a 200-level Fock basis gave sign error $0.33763$, between the lower bound $0.21158$ and the homodyne error $0.36672$. Repeating at $\zeta=2,8,32$ gave numerical errors $0.16383,0.08854,0.04531$ and satisfied both bounds in (7). These numerical errors are truncated receiver checks. The analytic bounds apply to arbitrary terminal POVMs.
