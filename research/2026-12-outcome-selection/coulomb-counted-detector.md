# Coulomb forces, actual paths and indistinguishable detector clicks

A counted detector can have an actual position path through a Hamiltonian with genuine Coulomb poles, without tying the detector clock step to the spatial mesh. The path and its click record have a joint limit. There is also an exact ambiguity in the limiting detector model. A second path law can change how an earlier position predicts a later click while preserving the probability of every public click sequence. Consequently the counted detector can test the quantum dynamics and its readout probabilities, but its clicks alone do not specify which actual motion, if any, produced them.

This builds on the [smooth space and time limit](multidimensional-counted-detector.md) and the [one-dimensional count ambiguity](spatial-counted-detector.md#4-two-spatial-laws-with-one-public-count-distribution). The repository's [Coulomb density instrument](../2026-12-readable-diffusion/selector-coulomb-density-point-limit.md) concerns a different, diffusive readout and evolves the conditional state. Here the limit includes an actual path and its joint law with discrete records. Coulomb trajectory existence for closed Bohmian systems has precedents in [Berndl et al.](https://arxiv.org/abs/quant-ph/9503013) and [Teufel and Tumulka](https://arxiv.org/abs/math-ph/0406030). The additional steps here concern the monitored joint limit and what its record can distinguish.

## 1. A detector with Coulomb interactions

Use a unit periodic box for a fixed finite number \(N\) of nonrelativistic particles. Write \(X=(x_1,\ldots,x_N)\in\mathbb T^{3N}\) and use equal unit masses and \(\hbar=1\). The Hamiltonian is \(H=-\Delta/2+V\). Each singular term in \(V\) is a real constant times \(1/|r|\) near \(r=0\), with \(r=x_i-R\) for a fixed nucleus or \(r=x_i-x_j\) for a pair. Away from the poles the potential is smooth and periodic. Let \(\Sigma\) be the union of the collision sets. Initialize the continuum wave in \(\bigcap_m D(H^m)\). A normalized smooth wave supported away from \(\Sigma\) suffices. The finitely many real smooth detector multipliers \(\ell_\alpha(X)\) are constant in a neighborhood of \(\Sigma\). The intensity at an actual position is \(k_\alpha=\ell_\alpha^2\), with \(k=\sum_\alpha k_\alpha\).

On the grid of spacing \(a\), use the nearest-neighbor Laplacian and average each singular term in the three-dimensional relative coordinate cell. This averages \(1/r\) in the central cell and leaves a central potential of order \(1/a\). Write \(H_a\) for the resulting lattice Hamiltonian and use the weighted norm \(\|f\|_a^2=a^{3N}\sum_i|f_i|^2\). Assume the initial waves converge in \(L^2\) under step embedding and have a uniform discrete \(H^2\) bound. Sampling the stated smooth initial examples meets these conditions.

Between time cells of length \(h\), the wave evolves with \(H_a\) and the position follows the [minimal Bell jump law](https://arxiv.org/abs/quant-ph/0303056). For an oriented edge \(i\to j\), its jump rate is \([a^{3N-2}\operatorname{Im}(\bar\psi_i\psi_j)]_+/(a^{3N}|\psi_i|^2)\) at occupied sites. The detector at the cell boundary counts in channel \(\alpha\) with probability \(h k_\alpha(X)\) and otherwise stays silent. Its normalized wave updates are multiplication by \(\ell_\alpha\) or \(B_h=\sqrt{1-hk}\), respectively, followed by normalization. The update leaves the actual position fixed. Initial position is Born distributed. Between updates the lattice currents preserve the Born law, and at each update Bayes' rule gives the Born law of the updated wave conditional on the public history.

**Joint limit.** On any bounded time interval, the lattice position, conditioned wave and ordered count record converge jointly as \(a,h\to0\), along arbitrary sequences. In the limit the unnormalized no-count wave obeys \(\partial_t\phi=(-iH-k/2)\phi\). The position follows
\[
\dot X=v(\phi,X),\qquad v=\frac{\operatorname{Im}(\bar\phi\nabla\phi)}{|\phi|^2}.
\]
It starts with distribution \(|\psi_0|^2\). At an accepted count it stays continuous and the wave updates by \(\ell_\alpha\) as above. Position converges uniformly in a coupling, the conditioned wave converges in the \(L^2\)-valued Skorokhod \(J_1\) topology, and matched count times, labels and positions converge. The conditioned wave is normalized between counts.

## 2. Wave and current estimates

For each relative coordinate \(r\), \(1/r\) is in \(L^2\) locally and cell averaging preserves that norm bound by Jensen's inequality. In the corresponding lattice coordinate fiber, Fourier Cauchy–Schwarz gives the uniform embedding \(H^s_a\to\ell^\infty\) for \(3/2<s<2\). The estimate holds uniformly at the shifted cell centers of a fixed nucleus. For a pair, hold \(x_j\) and the other coordinates fixed and let \(x_i\) vary. Integrating the fiber bound in the remaining coordinates and summing the singular terms gives the uniform infinitesimal graph bound
\[
\|V_a u\|_a\le \epsilon\|\Delta_a u\|_a+C_\epsilon\|u\|_a.
\]
Here the fiber kinetic norm is bounded by the full discrete kinetic norm. The same argument works in the continuum. Thus \(D(H)=H^2\) and the lattice graph norms of \(H_a\) are uniformly equivalent to discrete \(H^2\) norms.

Let \(I_a\) insert a grid function as cellwise constants and \(S_a\) sample smooth functions. On the smooth \(H^2\) core, \(I_a H_aS_af\to Hf\) in \(L^2\). For the potential term, approximate each relative-coordinate potential by a smooth function in three-dimensional \(L^2\). Jensen bounds the sampled-cell error in each fiber uniformly. On the smooth approximation, sampling in the full configuration cells and averaging in the relative cells both converge uniformly. The kinetic term uses ordinary finite-difference consistency. Extend \(I_aH_a I_a^*\) by zero on the orthogonal complement of the step functions. The self-adjoint resolvent bound and the dense range of \((H-i)\) on the smooth core then give strong resolvent convergence. The corresponding unitary groups converge strongly and uniformly on compact time intervals. The bounded perturbation \(-k_a/2\) preserves strong semigroup convergence by Duhamel's formula.

For the discrete no-count steps, smooth multiplication has a uniform graph bound and the commutator \([H_a,k_a]\) maps discrete \(H^2\) to \(L^2\) uniformly. The potential commutes with the probe, and the finite-difference product rule bounds the kinetic commutator. Integrating the commutator in the Lie product error gives \(O(h^2)\) per step on bounded graph-norm sets for \(e^{-hk_a/2}e^{-ihH_a}\) compared to \(e^{h(-iH_a-k_a/2)}\). Replacing \(e^{-hk_a/2}\) by \(B_h\) adds \(O(h^2)\) in operator norm. The exact cell product is an \(L^2\) contraction, and each step grows the graph norm by at most \(1+Ch\) because \(B_h-1\) and its first two derivatives are \(O(h)\). Normalization at a silent step has the same bound on its cost. Each count multiplies by a smooth function. For histories with at most \(M\) counts whose update norms are all at least \(\eta>0\), these estimates give uniform \(H^2_a\) bounds and \(L^2\) convergence of the waves along matched intervals. The splitting errors telescope to \(O(h)\) between counts, and strong semigroup convergence is uniform on compact families of inputs. These continuum input families, for at most \(M\) regular counts and update times in a bounded interval, are compact in \(L^2\) by continuity of the semigroup and of the count updates. Shifting count times by at most \(h\) leaves the same \(L^2\) limit on aligned intervals.

The trigonometric interpolants of the lattice waves have uniform \(H^2\) bounds because the continuum frequencies and the lattice sine frequencies are uniformly comparable. Their \(L^2\) difference from the step insertions is \(O(a)\) on bounded discrete \(H^1\) sets. The \(L^2\) convergence and the graph bounds give strong \(H^1\) convergence of the trigonometric interpolants. The inserted first differences converge strongly in \(L^2\) to the same gradient, using the frequency-symbol error \(O(a|\xi|^2)\) and the bound for insertion versus interpolation. Consequently products of the wave and first differences converge in \(L^1\).

Write \(\rho_a=|\psi_a|^2\), let \(b_a\) be the positional drift, and use \(D^+u_i=(u_{i+e}-u_i)/a\), \(D^-u_i=(u_i-u_{i-e})/a\) for one coordinate direction. Exactly,
\[
\rho_a b_{a,e}=[\operatorname{Im}(\bar\psi_a D^+\psi_a)]_+
               -[-\operatorname{Im}(\bar\psi_a D^-\psi_a)]_+ .
\]
Both products converge to \(j_e=\operatorname{Im}(\bar\psi\partial_e\psi)\). Since the positive-part map is Lipschitz, \(I_a(\rho_a b_a)\to j\) in \(L^1\), where \(\psi\) is the normalized corresponding wave. In addition,
\[
\mathbb E(|b_a(X)|^2\mid\text{public history})\le 2\|\nabla_a\psi_a\|_a^2 .
\]
The opposite directions contribute a difference of two nonnegative numbers, whose squared difference is at most the sum of the squares. Each squared current divided by \(\rho_a\) is bounded by the corresponding squared difference of the wave. The position martingale has Born mean bracket rate bounded by \(C a\|\psi_a\|_a\|\nabla_a\psi_a\|_a\). These estimates control actual sampled motion even near the singular configurations or near wave zeros.

## 3. From current to joint path and count convergence

A smooth multiplier constant near \(\Sigma\) preserves \(D(H^m)\) for integer \(m\). Its commutator with \(H\) is first order and supported away from \(\Sigma\), where local elliptic regularity gives a bound by the \(D(H^m)\) norm for the derivatives needed in the commutator. Induction with \(H(fu)=fHu+[H,f]u\) gives the graph norm bound. The unitary group preserves all these norms. The no-count propagator and the count updates preserve them by the multiplier bound and Duhamel's formula. Thus the continuum waves are locally smooth off \(\Sigma\), uniformly on compact time intervals with bounded count number and update norms bounded away from zero. The deterministic velocity is locally Lipschitz where also \(\rho=|\phi|^2>0\).

During a no-count segment the unnormalized density satisfies \(\partial_t\rho+\nabla\cdot j=-k\rho\). For local characteristics killed at rate \(k\), the surviving position measure is dominated by \(\rho\) up to exits from the smooth region, by the characteristic Jacobian. Neither nodes nor collision sets are reached almost surely before the next count. For nodes use the expected variation of the logarithm of density, bounded by the time integral of
\[
2\|\phi\|_2\|\partial_t\phi\|_2+2\|\nabla\phi\|_2^2 .
\]
For each collision variable \(r\), the analogous bound for the logarithm of distance near the pole involves
\[
\int |j|\,|\nabla_X\log|r||\,dX\le
C\|\nabla\phi\|_2\|\phi/r\|_2 .
\]
The local three-dimensional Hardy inequality in the relative coordinate bounds the right side. The same inequality bounds the initial position's expected negative log distance. The initial expected negative log density is finite on the compact configuration space. Applying the variation bounds to clipped logarithms and sending their cutoffs to infinity excludes finite-time visits to the singular sets. The same argument backwards with the survival factor inverted costs at most \(\exp(T\|k\|_\infty)\). It implies that the terminal density has no positive mass of points whose backwards characteristics are missing. The killed transport density therefore equals \(\rho\). At a count the likelihood is \(k_\alpha(X)\), giving the next Born density by multiplication by \(\ell_\alpha\) and normalization. The count intensity is bounded, so this constructs the limit process for finite horizons.

To compare the processes, couple the initial Born draws by their cell probabilities. Use the same marked Poisson proposals and uniform acceptance thresholds for both count records. The lattice proposal in a cell has probability \(h\sum_\alpha\|k_\alpha\|_\infty\), with the same mark distribution. Matching presence and marks of proposals to the continuum Poisson process costs \(O(h)\) in probability over a bounded horizon. Proposals in a time cell use the lattice position at the cell boundary. On histories with at most \(M\) counts, exclude counts with continuum update norm below \(2\eta\), which have probability bounded by \(4\eta^2T\) times the number of channels. Exclude small density and small collision distance along the continuum path, events of arbitrarily small probability by the log estimates and continuity of the paths. At an accepted count the new density is positive along the path almost surely since acceptance requires \(k_\alpha(X)>0\). The good path, including the one-sided wave limits at counts, then lies in a tube where the continuum drift is bounded and Lipschitz, with uniform constants after these cutoffs.

Before the next matched proposal, compare the lattice drift to a clipped continuum drift in the tube. For conditioning purposes use a continuum wave driven by the *lattice's public history*, with counts at the cell boundaries. On aligned intervals this wave and the reference wave are close in \(L^2\) by the update-time continuity, and in \(C^2\) on compact sets off \(\Sigma\) by interpolation with the uniform local elliptic bounds. The synthetic drift thus approximates the reference drift in the good tube. The \(L^1\) current and density convergence bounds the Born mean drift error there. Indeed, multiply the pointwise error by \(\rho_a\), apply the triangle inequality to the current difference and the density difference times the bounded target drift, and sum. Restricting to a tube chosen using the reference path only decreases this nonnegative bound, which is computed for the synthetic wave conditional on the lattice's own record. Intervals between a matched count and its cell boundary have total length at most \(Mh\). Cauchy–Schwarz and the Born mean-square drift estimate control their integrated drift by \(O(\sqrt{Mh})\) in mean, using the lattice's own count and update-norm cutoffs. The martingale goes uniformly to zero by the bracket estimate and Doob's inequality.

Gronwall's inequality for the stopped paths now controls their separation through each proposal. Intensities are continuous in position and the independent uniform threshold almost surely differs from the limiting acceptance probability. Hence, with probability tending to one, the decisions match and the waves do the same update at times differing by at most \(h\). Iterating over the finitely many proposals, aligning the count times and removing the cutoffs proves the joint limit. The lattice needs neither a uniform pointwise drift near nuclei nor a bound on \(h/a\).

## 4. The click law leaves actual motion undetermined

In a smooth patch away from \(\Sigma\), fix a smooth compactly supported \(\chi(X)\) and a constant antisymmetric matrix \(A\). With \(\rho=|\phi|^2\) put
\[
c(\rho)=A\nabla(\chi\rho^2/2),\qquad
\widetilde v=\frac{j+c(\rho)}{\rho}.
\]
The added current has zero divergence. Its velocity contribution extends smoothly across density zeros in the patch, since \(c(\rho)/\rho=A(\chi\nabla\rho+\rho\nabla\chi/2)\). The collision log bound is unchanged close to each pole, and the density log estimate picks up a bounded contribution supported in the patch. This second law has the same killed continuity equation, initial Born distribution, count intensities, and wave updates as the minimal-current limit. Applying killed transport and Bayes' rule repeatedly shows that **the entire time and label record has the same law**. At every count or no-count stage the conditional position density is the same. The equality also holds when these bounded probe rates are chosen using the prior public record, with the same choice in both laws. Each no-count survival curve and count probability follows from the conditional wave.

The histories of the actual positions can still differ, including their connection to a later click. Let \(g\) be a smooth count intensity for one channel, bounded and constant near \(\Sigma\), and let \(f\) weight runs by an earlier position. For the first count time \(\tau\), the time density of the first count in that channel, weighted by \(f(X_0)\), is
\[
F(t)=\mathbb E[f(X_0)g(X_t)\mathbf1_{\tau>t}] .
\]
Subtracting the initial slopes for the two laws yields
\[
\widetilde F'(0+)-F'(0+)=\int f(X)c(\rho_0)(X)\cdot\nabla g(X)\,dX.
\]
Differentiation along the smooth flow gives the velocity term and the common survival term \(-k g\). The difference only uses the compact patch. Choose an initial wave and \(\chi\) for which \(c\ne0\) there, and a positive smooth intensity \(g\) varying along that current. For example, a local bump added to a positive constant permits such a gradient and has a smooth square root. An \(f\) proportional on the patch to \(c\cdot\nabla g\), shifted and scaled into \([0,1]\), gives nonzero slope difference. The constant part vanishes by the divergence identity. This is a path statistic. An ordinary detector that supplies an earlier position tag also updates the conditional wave, and folding that tag into the public record restores the equality above. A physical discriminator would need a specified coupling that senses actual motion independently of the quantum instrument described here, or a theory giving different public outcomes under accessible interventions.

The calculation takes an actual position and a current-based motion law as premises. It works at fixed finite particle number and fixed smooth detector probes, in nonrelativistic periodic space. It gives a concrete candidate for what happens during a click and a precise ambiguity in trying to infer the law from these clicks. A universal outcome law, including any proposed gravitational source of definite records, still needs a physical choice of dynamics and a distinct tested prediction.

The [ground-state force test](passive-force-ground-state.md) checks one possible extra coupling in a spherical trap. A prescribed rotating actual position can excite a resonant receiver while the work from its gate tends to zero. A passive force source cannot reproduce that response without changing the force history or supplying energy.

## 5. Numerical check

Run python coulomb_counted_detector_check.py with NumPy and SciPy. It uses one attractive \(1/r\) pole, two nonconstant count channels, a sequence varying both the spatial mesh and clock, a 48-point-per-axis spatial reference with continuous no-count propagation, and cell-averaged potentials. The center value comes from integrating over six regions grouped by their nearest cube face. The current error is the \(L^1\) difference of the density-weighted drifts at the final time on the common spatial refinement. The count error is the largest absolute first-label probability error by the deadline. The script checks the second-moment drift bound and normalization at every tested resolution.

| Sites per axis | Time cells | Central potential magnitude | Potential \(L^2\) norm | First-count error | Weighted current error |
|---:|---:|---:|---:|---:|---:|
| 10 | 9 | 23.80 | 1.7803 | 0.00006678 | 2.20452625 |
| 16 | 16 | 38.08 | 1.8302 | 0.00004503 | 1.66828832 |
| 24 | 35 | 57.12 | 1.8555 | 0.00002272 | 1.35595036 |
| 32 | 52 | 76.16 | 1.8672 | 0.00001663 | 0.93976305 |

The 48-point reference first-count probabilities are \(0.016237764\) and \(0.015858293\) in the two channels. On that grid the discrete analogue of the initial first-count slope difference is \(0.02603117\) with the passive tag and zero to roundoff without it. The joint path convergence and the indistinguishability of the two public count laws are analytical results.
