# A guided pointer for unbounded particle number

The [countable-mode pointer](selector-countable-mode-pointer.md) covers the vacuum-plus-one-excitation sector. This construction reads the full nonnegative integer number without putting a cutoff on occupation. It uses a phase pulse followed by a Fourier conversion into an inert integer register. The phase stage has a configuration flow. The conversion has a minimal Bell process whose expected total number of jumps is finite, including at the endpoint where the probability of remaining in the phase register goes to zero.

## Phase and conversion pulses

Let the bath have number operator $N$, number projections $P_n$ and free Hamiltonian $H_f=\sum_j\omega_jN_j$. Carry an arbitrary system–reference factor on which the readout acts trivially. Introduce a meter with space
$$
\mathcal P=L^2(\mathbb T,d\theta/2\pi)\oplus\ell^2(\mathbb Z).
$$
Its configuration space is a disjoint union of the circle and the integer register. Start in the circle sector with constant wavefunction $1$. In the first pulse use
$$
H_A(t)=\alpha(t)H_f+\eta(t)\Theta N ,
$$
where $\Theta$ multiplies by the coordinate representative $\theta\in[0,2\pi)$ on the circle sector, and $\int \eta(t)\,dt=1$. The pulses are smooth in time. The angle coordinate stays fixed in the guidance during this pulse. All the generators commute spectrally, so on the support in use the endpoint wavefunction is
$$
F(q,\theta)=\sum_{n\ge0} f_n(q)e^{-in\theta},\qquad
f_n=e^{-iH_f\int\alpha}\,P_n\Psi_{\rm in}.
$$
The jump at the seam of the angle representative has zero angle measure and does not enter the phase-stage equation of motion.

For the second pulse turn off the first Hamiltonian, so the bath configuration remains fixed during conversion. Use the bounded self-adjoint meter operator
$$
G=\begin{pmatrix}0&\mathcal F^*\\\mathcal F&0\end{pmatrix},\qquad
(\mathcal F F)_n=\int_{\mathbb T} e^{in\theta}F(\theta)\,\frac{d\theta}{2\pi}.
$$
Apply it with nonnegative smooth real rate $\beta(t)$ and integrated angle $b(t)=\int\beta$ increasing from zero to $\pi/2$. Since $G^2=I$, the two wavefunction components during conversion are $\cos b\,F(q,\theta)$ and $-i\sin b\,f_n(q)$. The terminal state is entirely in the integer register with amplitude $-if_n$ in each slot. Hence reading that register gives the exact projective total-number instrument, preserving coherence within each degenerate number sector. The free phase accrued in the first pulse is the stated number-conserving evolution. Disconnect the meter after the second pulse. Its label then stays fixed even as the unmeasured bath resumes its dynamics.

## The phase-stage configuration flow

With finitely many oscillator modes one can use position configuration $q$ in the standardized Gaussian representation. The number generator is $N_j=-\partial_j^2+q_j\partial_j$ relative to the Gaussian measure $\mu$ of the positions. At fixed $\theta$ the wavefunction evolves with real quadratic oscillator coefficients $\lambda_j(t,\theta)=\alpha(t)\omega_j+\eta(t)\theta$. In the Gaussian representation its current is
$$
J_j=2\lambda_j\,\operatorname{Im}\langle\Psi,\partial_j\Psi\rangle,\qquad
J_\theta=0,\qquad
\partial_t\rho+\operatorname{div}_\mu J=0,\quad \rho=\|\Psi\|^2 .
$$
Take finite-mode inputs in the domain of all powers of $N$, with finite system–reference dimension. This includes states with arbitrarily high occupied numbers. For a rigorous local flow, transform to the Lebesgue oscillator wavefunction. Ladder estimates for derivatives of the number eigenfunctions and Sobolev embedding give locally smooth, ordinarily differentiable wavefunctions for these inputs. For example, differentiating the degree-$n$ component $k$ times in position costs at most a constant times $(n+1)^{k/2}$ in $L^2$. Cauchy–Schwarz against sufficiently high moments gives locally uniform convergence of the differentiated series. A time derivative adds at most one further power of $n+1$ on a finite collection of modes. The ratio $J/\rho$ is then locally Lipschitz wherever $\rho>0$.

The survival argument for current flows applies directly. The integrals of $|J|$ and $|\partial_t\rho|$ are finite on the finite-duration pulse by the oscillator moments. The log-density term satisfies
$$
|J\cdot\nabla\log\rho|
\le 4\sum_j|\lambda_j|\,\|\partial_j\Psi\|^2
$$
on $\rho>0$. The local surviving flow carries a density dominated by the Born density by the continuity equation. Consequently both the expected length and the total variation of log density up to any finite exit are finite. A typical path has a finite limit and positive density at any putative exit, so the local ODE extends there. This proves global existence and equivariance during the phase pulse.

### A class with infinitely many modes and unbounded occupation

There is also a countable-mode example class that populates unboundedly many number sectors and can populate infinitely many distinct frequencies. Use the Gaussian Fock representation on a weighted space $E=\ell^2(r)$, with independent unit Gaussian coordinates and positive summable $r_j\le1$. Take a normalized finite superposition of field coherent vectors with system–reference coefficients. For each coherent amplitude $h$ in this finite list, require
$$
\sum_j (1+\omega_j)^2|h_j|^2/r_j<\infty .
$$
For example, with $\omega_j=j$ and $r_j=j^{-2}$, an amplitude proportional to $j^{-3}$ is allowed and occupies every nonnegative number sector.

The coherent wavefunction relative to the Gaussian reference is
$$
C_h(q)=\exp\!\left(\sum_j h_jq_j-\tfrac12\sum_jh_j^2-\tfrac12\|h\|^2\right).
$$
During the phase pulse replace each $h_j$ by $h_j e^{-i(\omega_j\int_0^t\alpha+\theta\int_0^t\eta)}$. The weighted condition makes the wavefunctions and their time and configuration derivatives converge locally along finite-mode truncations. For a single coherent vector, $J_j/\rho=2\lambda_j\,\operatorname{Im}h_j(t,\theta)$ exactly. The flow is the shift of the Gaussian mean $2\operatorname{Re}h_j(t,\theta)$. Thus infinitely many amplitudes have a direct guidance description. For coherent superpositions, the local velocity is again a smooth ratio on positive density and the preceding expected-length and log bound pass uniformly through the mode truncations. Indeed $\partial_j C_h=h_j C_h$ and $\|C_h\|_{L^2(\mu)}=1$, which bound the sum in the log estimate and the weighted norm of the current. The $L^1$ bound on $\partial_t\rho$ follows from the corresponding $L^2$ bound on the time derivative of each coherent vector. Under $|C_h|^2\mu$, the coordinates are Gaussian with mean $2\operatorname{Re}h$, so the linear Gaussian terms from that time derivative are square integrable uniformly along the pulse.

To pass to infinite modes, take the local flow on $E$ and compare it with the finite-mode flows up to any surviving time. Usual local ODE stability applies on compact path segments of positive density, and the Born densities at the initial and test times converge in $L^1$. For nonnegative bounded tests, Fatou then bounds the surviving-law density by the limiting Born density. As in the [one-excitation proof](selector-countable-mode-pointer.md), the expected-length and log estimates rule out finite exits. This establishes the equivariant pulse for these superpositions, on a fixed infinite-dimensional configuration space.

## The Fourier conversion has finitely many pointer jumps

For the conversion assume $\sum_n\|f_n\|_{L^2(\mu)}<\infty$. It holds for the finite-mode smooth inputs because $(1+N)\Psi$ is square integrable. It also holds for each coherent superposition above: the sector norms of a single coherent vector of amplitude $h$ are $e^{-\|h\|^2/2}\|h\|^n/\sqrt{n!}$. In particular, almost every fixed bath configuration $q$ admits absolutely summable vector coefficients $f_n(q)$. Put
$$
w(\theta)=\|F(q,\theta)\|^2,\qquad w_n=\|f_n(q)\|^2,\qquad
Z_q=\int w(\theta)\frac{d\theta}{2\pi}=\sum_n w_n .
$$
For $Z_q>0$ condition on this $q$. It remains fixed throughout conversion. Using the monotone clock $p=\sin^2 b$ on $[0,1]$, the Born weights on the two sectors are $(1-p)w(\theta)/Z_q$ and $p w_n/Z_q$. The signed current per unit $p$, from angle $\theta$ to integer $n$, is $g_n(\theta)/Z_q$, where
$$
g_n(\theta)=\operatorname{Re}\langle f_n(q),e^{in\theta}F(q,\theta)\rangle .
$$
Indeed the unrescaled Hamiltonian current carries the factor $2\beta\sin b\cos b=dp/dt$. The identities $\sum_n g_n(\theta)=w(\theta)$ and $\int g_n(\theta)d\theta/(2\pi)=w_n$ give the gain and loss of the sector weights. Both signs can occur locally even though the total mass moves from the circle sector to the integer sector.

Use the positive current parts divided by the respective source occupations. The angle-to-number rate is $[g_n(\theta)]_+/((1-p)w(\theta))$. The reverse rate density is $[-g_n(\theta)]_+/(p w_n)$ with respect to normalized angle measure. Empty states carry zero flux and can be omitted. Rates are locally integrable at occupied states for $0<p<1$, and starting in the angle sector also gives a well-defined first waiting time at $p=0$. Recursively use the integrated exit rate and its normalized destination kernel. The angle waiting survival from clock $p_0$ to $p$ is $[(1-p)/(1-p_0)]^{\sum_n[g_n]_+/w}$, and the integer waiting survival is $(p_0/p)^{\int[-g_n]_+/w_n}$ for a positive entry clock $p_0$. The latter integral uses normalized angle measure.

To verify the process at the singular endpoints, integrate the gain–loss equation with the no-jump survival factor at each state. For states in the empty integer sector at $p=0$, one can first integrate from an interior time and then decrease it to zero; the initial term is bounded by the vanishing Born weight $p w_n/Z_q$. Positive iteration of this formula shows that the sum of the laws of paths with finitely many jumps is dominated by the stated Born weights. The expected number of jumps of the resulting process, through any $p<1$, is bounded by
$$
\frac{1}{Z_q}\sum_n\int |g_n(\theta)|\,\frac{d\theta}{2\pi}
\le \frac{\|F(q,\cdot)\|_{L^2}}{Z_q}\sum_n\|f_n(q)\| .
$$
This bound is independent of $p$. There is no explosion and the Born domination becomes equality by normalization. The same bound over $[0,1)$ implies finitely many jumps up to the final cut almost surely. The Born probability of the angle sector goes to zero at that cut. A path with finitely many jumps has a limiting sector, so it ends in the integer register with probability one. Averaging the bound over the law $Z_q\,d\mu(q)$ is finite by Cauchy–Schwarz and the summability of the sector norms.

The terminal joint law of $(q,n)$ is consequently $\|f_n(q)\|^2d\mu(q)$. Conditional on the realized integer, the branch wavefunction is $f_n$ normalized. Conditioning further on the bath configuration gives the usual system–reference conditional wavefunction in that branch. The complete registered number is a persistent configuration label from the end of the conversion pulse. Thus the construction preserves the full number instrument, including its conditional quantum output, rather than only the law of the integer.

## Scope for Claim 1

Separating phase transport from Fourier conversion gives an exact configuration encoding for a countably infinite label set without a number cutoff. It avoids requiring a mixed-order transport current through arbitrary many-particle nodes. The phase proof covers smooth finite-mode states and a countable-mode class of coherent superpositions with weighted-regular amplitudes. The conversion uses an engineered Fourier meter and explicitly switches off the free bath Hamiltonian during that pulse. A general interacting field and a prescribed readout in a fixed apparatus require further work.

Number-dependent phase probes are standard in QND photon counting, as in [Gleyzes et al.](https://doi.org/10.1038/nature06057). The flow argument uses the current-integrability method of [Teufel and Tumulka](https://doi.org/10.1007/s00220-005-1302-0). The decoder uses the minimal rates of [Dürr et al.](https://arxiv.org/abs/quant-ph/0303056) and the Born-domination argument for nonexplosion of [Georgii and Tumulka](https://arxiv.org/abs/math/0312294), worked out here for the circle-to-integer pointer and its singular readout endpoint. No priority claim is made.
