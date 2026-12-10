# Certified optimization of the continuum selector sweep

A detector that can slow down as a function of velocity has infinitely many ways to spend its contact time. At a fixed peak coupling and deadline, a finite semidefinite program approximates the smallest full marked error with an explicit error bound. The program allows randomization before the sweep and enforces the deadline on each path.

## Model and certificate

Use the [neutral position-diagonal meter](selector-traveling-potential-threshold.md) and the [full marked diamond error](selector-neutral-full-frontier.md). Let $b$ be the physical speed cap, $\Gamma\ge1$ the normalized deadline, and $g>0$ the relative angular rate coefficient. Here $g=4\kappa$ for balanced control and $g=2\kappa$ for a stationary vacuum generator. The occupied velocity law is $d\mu=f(v)\,dv$ on a compact interval or finite union of intervals $I\subset(0,b)$, with $\int_I f\,dv=1$. In the limiting ray model the proof below needs only $f\in L^1(I)$, $f\ge0$. The physical translation from finite detectors uses the regular ray approximation of the preceding work.

The [crossing-density reduction](selector-neutral-label-frontier.md#reduce-the-path-to-contact-time-and-a-final-ray) permits a stop $z\le \min(\sup I,b(1-\Gamma^{-1}))$, with baseline contact and remaining time
$$
\ell_0(v)=\frac1{b-v},\qquad H(z)=\log\Gamma-\log\frac{b}{b-z}.
$$
An admissible extra contact profile $e\ge0$ on $I_z=I\cap[0,z]$ has $\int_{I_z}e\,dv\le H(z)$. Its cap is $A(v)=\min(\pi,g[\ell_0(v)+e(v)])$ on $I_z$, and zero on later rays. One can cap $e$ at $E_{\max}=\pi/g$ because this retains every attainable angle. Denote the infimum half-diamond error, over all such prescribed schedules and all mixtures chosen before the readout, by $\Delta_f$. The meter's measurement outcome is the mark and the test includes the returned packet and an arbitrary input reference.

Partition $I$ into interval cells $J_i$ of width at most $h$, splitting at every support boundary and at the reach cutoff if it lies inside $I$. Write
$$
p_i=\int_{J_i} f(v)\,dv,\qquad
q(v)=\frac{p_i}{|J_i|}\quad (v\in J_i),\qquad
S_h=\max_i p_i,\qquad
\omega_h=\max_i\operatorname{osc}_{J_i}\ell_0 .
$$
Subdivide each cell into $M$ intervals of equal length. They each have weight $p_i/M$ under the density $q$. Choose a time step $\eta>0$ and let $K=\lfloor E_{\max}/\eta\rfloor$. Enumerate every admissible stop on a coarse cell boundary, including zero. Before each stop, assign each subcell an extra time density $e_{ij}$ from $\{0,\eta,\ldots,K\eta\}$, retaining only schedules for which $\sum_{ij}|J_{ij}|e_{ij}\le H(z)$. Use the safe constant caps
$$
A^-_{ij}=\min\!\left(\pi,g\left[\inf_{v\in J_i}\ell_0(v)+e_{ij}\right]\right)
$$
on visited subcells and cap zero on the rest. For this finite list solve the [weighted Choi-block program](selector-neutral-full-frontier.md#deadline-allocation-and-random-paths) using the $q$ weights and a common basis of subcell constants. Write $U_q$ for its exact optimum. Zero-weight cells may be omitted and given zero extra contact. To certify the best single path, take the minimum of the individual programs and use the same error bound below.

Put $B_h=\|\sqrt f-\sqrt q\|_{L^2(dv)}$ and
$$
D=2\sqrt{S_h}+g(\omega_h+\eta)+2\sqrt{K/M}+\frac1M.
$$
Then
$$
\boxed{\quad
\max(0,U_q-D-2B_h)\ \le\ \Delta_f\ \le\ \min(1,U_q+2B_h).
\quad}
$$
For any certified lower and upper bounds on the finite program, substitute them for $U_q$ on the corresponding sides. The statement concerns the large-age ray frontier. It gives no finite-age propagation rate.

## Approximation that keeps the deadline

First take the occupied density to be $q$. At fixed $z,e$, the marker field consists of unit vectors $m(v)$ with $\arccos\operatorname{Re}\langle m_0,m(v)\rangle\le A(v)$ for a common vacuum vector $m_0$. The mark flags are included in the meter. Replacing $m$ by $\widetilde m$ while keeping the vacuum vector changes the marked channel in half-diamond distance by at most
$$
\left(\int_I \|m(v)-\widetilde m(v)\|^2 q(v)\,dv\right)^{1/2}.
$$
Indeed this is the norm of the difference of the two isometries on the input code. The trace-norm estimate follows by expanding the difference of the two dilated output density operators and using trace-norm contraction under the common mark measurement and partial trace. The estimate also holds with an arbitrary input reference.

1. **Round the stop down.** Choose the last grid stop $z^-\le z$, and reset the meter on the removed rays to $m_0$. The removed weight is at most $S_h$, since intersecting the band removes at most a portion of one cell. The half-diamond change is at most $2\sqrt{S_h}$. Baseline travel time decreases, so the remaining allocation is feasible at $z^-$.
2. **Round time down and rearrange within each cell.** For a fully visited cell, consider the subsets with common level $k=\lfloor e(v)/\eta\rfloor$. For each positive $k$ keep a subset whose length is the largest whole-subcell multiple fitting that level. Send the remaining fragments to time level zero. This drops positive time on less than $K$ subcell lengths per cell, hence drops it on at most $K/M$ of the total occupied weight. Place each retained level into a union of whole subcells and place the zero-time remainder into the remaining subcells. A length-preserving measurable bijection modulo null sets exists between the corresponding subsets of equal length, for example by their cumulative length coordinates. Apply it to the marker field and time levels together. Since $q$ is constant on the cell, this also preserves its occupied law. The induced bath unitary fixes vacuum and the ideal occupied codeword. It also preserves the orthogonal complement to the constant in each coarse cell. Rounding and deleting time only reduced the time integral, and the rearrangement preserves it. This produces a schedule on the finite menu.
3. **Shorten marker angles.** On retained points, including points that originally rounded to zero, the safe cap can be smaller than the old cap by at most $g(\omega_h+\eta)$. Shorten along the real unit sphere to satisfy the new cap. The Euclidean distance is bounded by the angle shortened. On the discarded positive-time fragments use the bound $2$ on marker displacement. The additional half-diamond change is at most $g(\omega_h+\eta)+2\sqrt{K/M}$. The [cell compression channel](selector-neutral-full-frontier.md#the-finite-program-brackets-the-continuum) then realizes the compressed channel by constant marker vectors on the subcells. Since it fixes the ideal instrument, compression can only improve the objective.

For a single path the rearrangement is a bath unitary that fixes the ideal channel, so the full error changes only by the stated bounds. For mixtures, the rearrangement can depend on the path. The following use of a common bath channel and subcell permutations controls the joint error even when different paths cancel part of one another's error.

## Preserving the error bound for mixtures

Use a common bath channel $T$ that keeps the vacuum and coarse cell constants coherently. In each coarse cell it sends the population orthogonal to its constant to a separate orthogonal flag $d_i$. This fixes the ideal marked channel and is invariant under all the within-cell rearrangements above. Apply $T$ to the rounded fields before the subcell compression. On each path the resulting channel differs from $T$ applied to the original path by at most $2\sqrt{S_h}+g(\omega_h+\eta)+2\sqrt{K/M}$ in half-diamond distance. The same bound holds after averaging. The full error of the original mixture can only decrease under $T$.

Write $L$ for the subcell compression from step 3. The effect of $L$ on the coarse flagged output is explicit. For each subcell the variance population sent to its fine constant has squared overlap $1/M$ with the corresponding coarse constant. Thus $TL$ differs from $T$ by sending $1/M$ of that subcell's variance population from $d_i$ to the coarse constant. On a normalized channel output, even with a reference, all variance populations together have trace at most one. The additional half-diamond change is at most $1/M$.

After $L$, uniformly permute the $M$ fine constants independently in each coarse cell. This corresponds to permuting the extra times and marker vectors together. Each resulting schedule is also on the menu, since the durations and safe baseline are the same for subcells in a coarse cell. The average is an invariant channel supported on the fine constants and vacuum. Its block on vacuum and the coarse constants is unchanged by the permutations. Its block orthogonal to the constant in each coarse cell is a scalar multiple of the identity on that complement, with no cross terms between complements or with the coarse constants. To see this with an input reference present, the within-cell diagonal entries all agree, the off-diagonal entries all agree, and each between-cell block is constant in both velocity indices. These identities hold entrywise in the reference and mark blocks.

There is therefore a channel from the coarse flagged output that reconstructs the permutation average. It leaves the vacuum and coarse constants coherent and prepares the normalized identity of the cell complement on input $d_i$. The case $M=1$ has no complement on the fine support. This reconstruction fixes the ideal, so the full error of the permutation average equals its error after $T$, by trace-distance contraction in both directions. The same $T$ output is obtained by applying $T$ to the subcell-compressed channel before permuting, since $T$ is permutation invariant. The averaged menu construction therefore has error at most the original mixture's error plus $D$. It also retains the deadline on every randomized path.

Multiple occurrences of the same schedule can be combined by averaging their Choi blocks. For a probability law on channels, one can first approximate the average by a finite convex combination. The output space is separable and the input code is finite dimensional, so integrable Choi blocks can be approximated in trace norm by finite mixtures, which converge also in diamond norm. The upper inequality $\Delta_q\le U_q$ follows from the exact budgets and safe caps. This proves $U_q-D\le\Delta_q\le U_q$.

## Stability under a change of velocity law

Represent the occupied codewords by $\sqrt f$ and $\sqrt q$ in the common $L^2(I,dv)$ bath space, with an orthogonal vacuum sector. Keep the geometry and marker fields fixed. Changing the occupied packet changes the actual channel in half-diamond distance by at most $B_h$ by the same isometry estimate. Changing the packet in the ideal instrument costs at most another $B_h$. Any field on a region with zero input weight may be extended by $m_0$ there. The feasibility constraints on the prescribed schedule and the angle cap depend on the geometry and the generator strength. They apply unchanged with either occupied input. Thus $|\Delta_f-\Delta_q|\le2B_h$, for single paths as well as for mixtures. Combining with the finite menu bracket proves the claim.

As $h\to0$, absolute continuity gives $S_h\to0$, and compactness away from $b$ gives $\omega_h=O(h)$. Cell averages converge in $L^1$ (by approximation with continuous functions), so $B_h^2\le\|f-q\|_1\to0$. The other two terms vanish as $\eta\to0$ and $M\eta\to\infty$ at fixed $g$. With a positive Lipschitz density on each occupied band one can take $h=O(\varepsilon^2)$, $\eta=O(\varepsilon)$, and $M$ of order $\varepsilon^{-3}$ to obtain a bracket of width $O(\varepsilon)$. The number of schedules can grow exponentially. The proof gives convergence and a certificate for the continuum optimum of this model.

## Finite example and scope

For $b=1$, uniform velocities on $[0.2,0.75]$, $g=0.65$, $\Gamma=4.2$, and four equal cells, restrict extra contact density to $\{0,0.2,0.4,0.6\}$ per cell. The finite program gives approximate errors $0.246354$ for the best single schedule and $0.244606$ for the best mixture. A numerical optimizer gives roughly $92.2\%$ weight to stopping at $0.75$ with extra contact $(0.2,0,0,0)$ and $7.8\%$ to stopping at $0.6125$ with $(0.6,0.6,0.6)$. Seven schedules suffice after removing the no-contact schedule and those dominated by a larger allocation at the same stop. The numerical gap applies to this restricted menu. Whether randomization yields a strict gap between the two continuum optima remains open.

Standalone checks covered 800 sampled time profiles and 64 complex states with a reference. The profiles satisfied the budget, discarded-weight and retained-angle bounds. In the state checks the trace norms for the permutation average and its flagged output agreed to within $1.33\times 10^{-15}$ in trace norm.

This construction makes the continuum allocation quantitative once the local angular resource and its time budget have been specified. The [readable diffusion example](README.md) in PR #11 has no such quantum detector law. For physical application here, the assumptions are a prescribed path or a path randomized before readout, position-diagonal coupling to a neutral meter, and the regular ray limit. The certificate leaves open the optimum with detector motion conditioned on its live record or with coherent transport of excitation between velocities.
