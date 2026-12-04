# Actual first crossings and the detector's reported times

In the autonomous dispersive detector, the reported time can be paired with the first crossing of a real particle trajectory. For a plane between the source and detector, all first crossings and completed count reports can be matched, with their channel labels, except on an event of probability $O(h)$. The mean bounded timing error of the matched record is also $O(h)$. The comparison uses stronger carrier scaling and a smooth edge on the pointer-bin writer.

This advances the physical exit question of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) using the [continuous-position Bell law](selector-continuous-autonomous-trajectories.md). Quantum flux and first crossings of Bohmian paths are related by established results. Here a finite-horizon drift estimate controls returns to a plane, and the actual detector tape is matched to the resulting particle lineages. [Daumer, Dürr, Goldstein and Zanghì](https://arxiv.org/abs/quant-ph/9512016).

## 1. Smooth the pointer-bin edges

Use the [stored-word detector](selector-stored-exit-clock-feedback.md) with $h=\epsilon$, spatial aperture offset $\delta=2h$, pointer width $\sigma=h$ and bin size $\eta=h$. The transfer, pointer and write pulses have width proportional to $h$, and the feedback pulses have width proportional to $h^3$. Hold the number of prescribed interventions fixed. The continuous trajectory law includes all occupied guide positions, the clock and the selected words. Channel labels are unchanged by transfer. The only births and deaths are the source creation and absorption terms, supported in $0<x<h$. A guide transfer changes guide and internal pointer coordinates at fixed $x$, in the detector slab $x\ge2h$. All other jumps leave a particle's spatial coordinate and existence unchanged.

In the tape writer replace each hard bin function of the pointer coordinate by a smooth nonnegative function that equals it outside a distance $w=h^2$ of any bin boundary. Choose these functions to sum to one with bounded overlap and derivatives $O(w^{-1})$, including the outside symbol. The writer is still a convex combination of the same register generators. Its form bound and positivity estimate stay the same. The smooth edges permit controlling the physical pointer momentum after a write, even if the autonomous clock has a small amplitude in an old transduction zone.

The modification has probability cost $O_T(h)$ in the chiral comparison. Conditional on a latent coordinate, the pointer noise density $\nu$ has width of order $h$ and $\|\nu'\|_1=O(h^{-1})$. For bins spaced by $\eta$, the wrapped density is bounded by $\eta^{-1}+\|\nu'\|_1$. One obtains the bound by comparing each sampled density value with its average over one bin and bounding the difference by the variation on that bin. Hence the probability that one pointer lands within $w$ of a bin boundary is at most $Cw(\eta^{-1}+\|\nu'\|_1)=O(h)$, uniformly in the latent coordinate. The expected capture count on the fixed horizon is bounded in the chiral comparison. This follows also from the count-resolved exponential-series bound of the stored-word construction. Thus the total probability of a boundary event is $O_T(h)$.

For the comparison of the two writers, a boundary event can be flagged in the detached guide. Its pointer position is preserved during and after the write in the chiral reference, and subsequent controls act through the tape. A virtual read of that flag therefore leaves the later output instrument unchanged. Until the first boundary event the two writer unitaries agree, including their effects on subsequent feedback. Taking the two subnormalized output branches gives an instrument cost at most twice the failure probability. The usual multiple-capture and pointer-overflow events retain their $O_T(h)$ bounds. On the good chiral branch each nonblank word is matched to one auxiliary-guide particle, with the same channel. Its analog report $u$ differs from that particle's retarded label $r$ by the finite pointer noise and an in-bin offset, with mean absolute difference $O(h)$ when summed over the horizon.

The [program-clock comparison](selector-autonomous-program-clock.md) applies to the smoothed writer with the same spatial momentum estimates on its chiral reference. The writer still has a smooth spatial mask that equals one on the whole captured support. Its program derivative differentiates the pulse and spatial mask, and the pointer-coordinate bin functions are fixed at each release. Guard intervals and the same pause construction suffice. In what follows choose the field mass $M=h^{-7}$, mollifier radius $\ell=h^{10}$ and clock mass $I\ge h^{-22}$ in fixed units. The clock wavefunction has initial position width $a=O(h^3)$ as before. To see that these masses suffice for a uniform vector error $\delta_h=O_T(h^2)$, the detached-guide bound on $d\Gamma(k_x^2)$ is $O_T(h^{-5/2})$. The guide carrier is now $O(h^{-7})$. Multiplying it by the total-number norm bound $O_T(h^{-1/2})$, or differentiating the source carrier phase with the live smearing norm $O(h^{-1/2})$, gives $O_T(h^{-15/2})$ in the corresponding clock terms. Multiplication by $\ell$ gives $O_T(h^{5/2})$, while $1/(I\ell^2)=O(h^2)$. The other clock terms obey the earlier bounds. In particular the [late tape-current estimate](selector-autonomous-completed-record-law.md) still gives probability $O_T(h)$ of any change after a word is declared complete.

## 2. The physical trajectory is close to right translation

Remove the fixed spatial carrier $M$ in the physical guide wavefunction and let $k_x=-i\partial_x$ denote envelope momentum. Write
$$
 E_x(t)=\langle d\Gamma(k_x^2)\rangle_t,\qquad
 E_y(t)=\langle d\Gamma(p_y^2)\rangle_t .
$$
Use zero internal pointer momentum on the live guide. These energies refer to the actual dispersive state, including the moving quantum clock. The number moment estimate for vacuum input gives $\mathbb E N\le C_T h^{-1}$ uniformly in the masses. The current law gives, for each occupied spatial coordinate,
$$
 \dot x=1+M^{-1}\,\frac{{\rm Im}\langle\Psi_{\rm env},\partial_x\Psi_{\rm env}\rangle}
                                {\|\Psi_{\rm env}\|^2}
$$
between jumps, wherever the configuration has positive Born weight. Here the one comes from removing the carrier. Summing over coordinates and using equivariance and Cauchy–Schwarz bounds the expected integrated drift error by
$$
 \mathbb E\int_0^{T_*}\sum_{\text{live particles at }t}|\dot x_i-1|\,dt
 \le \frac1M\int_0^{T_*}\sqrt{\mathbb E N\, E_x(t)}\,dt .
\tag{1}
$$
The sum includes all extant particles in any guide, and $T_*$ is the terminal apparatus time.

The following commutator bounds are on the physical state. Kinetic terms commute with the corresponding momentum energies, including the clock kinetic energy and the clock-position coefficient of the free internal pointer term. The pointer translation commutes with $p_y^2$. A transfer pulse couples to a rank-one pointer packet $\phi_\sigma$ with $\|p_y^2\phi_\sigma\|\le C h^{-2}$. Its contribution to the derivative of $E_y$ is at most $C h^{-3}\mathbb E N$ because the transfer pulse height is $O(h^{-1})$. The smoothed writer has a one-particle pointer derivative bounded by $C h^{-1}w^{-1}$. The form commutator of a multiplication term with the kinetic energy is bounded by twice the norm of its derivative times the appropriate position and derivative factors, summed over particles. This gives
$$
 \dot E_y\le C h^{-3}\mathbb E N
       +C h^{-1}w^{-1}\sqrt{\mathbb E N\,E_y}.
\tag{2}
$$
Controls of the emitter and stored words commute with $E_y$. The pointwise bound on the writer derivative is independent of the number of accepted bins, since the transition windows have bounded overlap and the register generators have bounded norms.

For $E_x$, the transfer and writer derivatives are bounded by $C h^{-2}$. The pointer translation term has spatial derivative of size $C h^{-1}p_y$. The source commutator with $d\Gamma(k_x^2)$ replaces its smearing by $k_x^2g_h$, of norm $O(h^{-5/2})$. Thus
$$
 \dot E_x \le C h^{-5/2}\sqrt{\mathbb E(N+1)}
      +C h^{-2}\sqrt{\mathbb E N\,E_x}
      +C h^{-1}\sqrt{E_y E_x}.
\tag{3}
$$
The carrier phase of the source depends on the program position and is constant in the differentiated envelope coordinate. Likewise, the bounds for the position derivatives of each pulse are uniform in the actual clock position. The estimates use no bound on how long the physical clock spends in a particular zone.

The inequalities can be obtained on finite number sections first. The cut commutes with both momentum energies and all number-preserving terms. Difference quotients of the acted-on coordinate give the multiplication form estimates, and the transfer commutator in $y$ is bounded directly by the packet derivative. One first propagates the internal $y$ derivative with (2), and then the spatial $x$ derivative using it in (3). The one-coordinate estimates use the same uniform first-derivative bounds of the multipliers for difference quotients as for the formal derivatives. Passing to the physical unitary by the increasing number form cores and lower semicontinuity yields the energy bounds with no number truncation. The adjacent-sector number bound is uniform along this approximation.

With initial guide vacuum, (2) and $w=h^2$ give $\sup_t\sqrt{E_y(t)}\le C_T h^{-7/2}$. For example, compare (2) with the square of a function whose initial value is the square root of the integrated constant term and whose slope bounds the coefficient of $\sqrt{E_y}$. Then (3) gives $\sup_t\sqrt{E_x(t)}\le C_T h^{-9/2}$. Inserting both scales into (1) gives the position-history bound
$$
 \mathbb E\int_0^{T_*}\sum_i|\dot x_i-1|\,dt
 \le C_T h^{-5}/M=O_T(h^2).
\tag{4}
$$

## 3. Match first crossings to completed words

Follow a particle from its source birth until death or the terminal cut. Its $x$ coordinate is continuous along that lineage, including transfer and record jumps. By the one-dimensional area formula, the integral over plane positions of the expected number of downward crossings is at most the expected total backward variation:
$$
 \int_{5h/4}^{7h/4}\mathbb E N_{\rm down}(a_*)\,da_*
 \le \mathbb E\int_0^{T_*}\sum_i(-\dot x_i)_+\,dt
 \le C_T h^2 .
$$
The area formula applies to each absolutely continuous lineage and the finite number of jumps. For almost every plane the crossing count is unaffected by levels reached only at a derivative failure or with zero velocity. Fubini allows choosing one deterministic plane $a_h\in(5h/4,7h/4)$ with probability of any downward crossing at most $C_T h$. The plane is outside the source and before any transfer. On that good event a particle that crosses cannot return into the source to be absorbed, and it has just one first upward crossing.

At the terminal time use the joint Born law of the actual position configuration, words and offsets. In the chiral reference the live guide is empty, and all surviving detector particles are paired to the words on the complement of the exceptional events in §1. The strong physical-to-reference clock bound $\delta_h=O_T(h^2)$ transports these probability estimates to the dispersive device, also for the added location and number tests on detached guides. On the good event there is exactly one particle of the recorded channel in each occupied guide. Every such particle was born inside the source and reached its guide via the spatially local transfer above $a_h$. Conversely an upward crossing must survive to the terminal time in the absence of a downward crossing, hence appears in a guide because the live guide is empty. This gives a bijection between upward first crossings and terminal count reports. Outside the additional late-write exception the same bijection holds for the selected words at their release declarations. The aggregate probability of failing these matches is $O_T(h)$.

The identity of the matched particle can also be retained from declaration onward. A later transfer into or out of a declared guide requires the physical clock to occupy that guide's earlier transfer zone. The rank-one transfer kernel has integrated absolute current bounded by $C h^{-1}\langle 1_W(Q)N\rangle$ when summed over the disjoint mature transfer zones $W$. The chiral reference is outside their union and the physical clock weight there is at most $\delta_h^2$. Using the same sixth number moment as for late tape writes gives a total late-transfer probability at most $C_T h^{-2}\delta_h^{5/3}=O_T(h^{4/3})$. Off this further event, the particle paired at the terminal cut was already in that guide at its declaration and cannot be replaced by another particle after release.

For a matched trajectory write $t_\times$ for its first crossing of $a_h$ and $x(T_*)$ for its terminal position. Its geometric retarded label satisfies
$$
 \left|(t_\times-a_h)-(T_*-x(T_*))\right|
 \le \int_{t_\times}^{T_*}|\dot x-1|\,dt .
\tag{5}
$$
Summing this over the matched particles and averaging costs at most (4). In the reference the final latent retarded label is $Q-x(T_*)$, and $|T_*-Q|\le a$ on the translating clock support. The pointer and bin estimate of §1 therefore shows that the sum of $|u-(T_*-x(T_*))|$, truncated at one and averaged on the matched sector, is $O_T(h)$. The bound transfers to the actual terminal configuration since it is a bounded test of positions, tape and offsets. Using (5) proves the matching estimate
$$
 \mathbb E\!\left[1_{\rm match}
       \min\left(1,\ \sum_i|u_i-(t_{\times,i}-a_h)|\right)\right]=O_T(h).
\tag{6}
$$
The common constant offset $a_h$ calibrates the crossing to the same retarded clock used by the detector. The actual plane-crossing time is $t_{\times,i}$.

Equations (5)–(6) give convergence for bounded tests Lipschitz in the matched time labels, with the channel marks held fixed. One can append a terminal emitter test by using the conditional density obtained from the Born configuration of the terminal apparatus. Averaging over configurations at fixed tape returns the ordinary output instrument. The same bounded time discrepancy then controls the change in a Lipschitz terminal classical-quantum test. The [reported-time instrument](selector-stored-exit-clock-feedback.md) already converges to the point-count model, so the true crossings have that same limiting law in this time metric. The [latent-label counterexample](selector-finite-resolution-exit-pointer.md#4-what-a-check-of-the-latent-coordinate-would-see) describes why arbitrary discontinuous tests of the two times require a stronger premise.

## 4. Checks and scope

For a numerical timing check I used the exact free Gaussian Bohmian characteristics
$$
 x(t)=x_c+(1+k_0/M)t+
          (x_0-x_c)\sqrt{1+t^2/(4M^2\sigma^4)} .
$$
At width $\sigma=0.2$, center $x_c=-0.65$, detuning $k_0=4$, plane $0.35$ and terminal time $2$, I solved the first-crossing equation by bisection on the initial Gaussian restricted to $4.5$ standard deviations. Multiplying the mean error in (5) by $M$ gave $4.5844,4.3170,4.1658,4.0848,4.0429$ at $M=32,64,128,256,512$. The limiting value is $4$. This checks the arrival calibration and the drift scale for one free particle. A separate quadrature of the Gaussian pointer boundary windows with standard deviation and bin width both $h$ gave transition mass divided by $h$ within $1.1\times10^{-8}$ of two for $h=1/8,1/16,1/32,1/64$ over shifts covering the whole bin. These checks isolate the spatial drift and pointer-boundary estimates.

The plane is chosen within a shrinking interval by the integrated backward-variation estimate. The result gives lineages and timestamps for the counted particles in this specified trajectory law. A [fixed-plane and bin-resolution comparison](selector-fixed-plane-crossing-bins.md) subsequently removes the plane choice for first passages and characterizes coarse latent-time readability. Detailed motion inside the source and recovery at arbitrary time resolution remain open.
