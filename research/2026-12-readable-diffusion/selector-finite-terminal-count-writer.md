# A finite terminal writer for the refocused count record

The raw terminal bin-count copy can be implemented as a finite Hamiltonian pulse in the autonomous, refocused detector. On the same scales $M=h^{-7/4}$, $\Delta=h^{3/4}$ and $I\ge h^{-35/4}$, the full optical state and its written tape are within $O_T(h^{1/4})$ in trace distance of the ideal sharp-copy experiment. The probability that a joint terminal test finds a tape value different from the optical count vector is $O_T(h^{1/2})$. With the new tape ignored, the pulse changes any number-preserving future probability by at most $O_T(h^{1/4})$.

This extends [autonomous terminal refocusing](selector-autonomous-terminal-clock-lens.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Number-dependent quantum readout and the instrument description of a coherent write are established. The calculation here implements the sharp terminal count comparison with smooth, spatially compact bin masks, a finite tape and residual motion during the write. [Guerlin et al.](https://arxiv.org/abs/0707.3880), [Ozawa](https://doi.org/10.1063/1.526000).

## 1. A record of the whole count vector

After the common refocusing time $S$, program a terminal write interval of duration $\tau$. Use bins of width $\Delta$ intersecting a fixed bounded interval containing the chiral release support $[-h,T]$ with a positive margin. Give each such bin $b$ a register of dimension $K+1$, initially in word zero. Let $A_b$ be a Hermitian logarithm of increment by one modulo $K+1$, with $e^{-iA_b}$ equal to the increment and $0\le A_b\le 2\pi$. The generators commute because they act on separate registers. The bound on the generators is uniform in $K$.

Write $f_b$ for the indicator of bin $b$ convolved with a nonnegative smooth unit-mass kernel of width $w<\Delta/4$. These masks agree with the sharp indicators off the width-$w$ boundary strips. At every position their sum is at most one, a bounded number overlap, and their first two derivatives are bounded by $C/w$ and $C/w^2$. In program coordinates the additional Hamiltonian is
$$
 V_{\rm wr}(Q)=g_\tau(Q)\sum_b
                  d\Gamma(f_b(Q-x)\mathbf 1_{\rm det})\otimes A_b,
 \qquad \int g_\tau(u)\,du=1 .
                                                               \tag{1}
$$
Here $\mathbf 1_{\rm det}$ is the projection onto the detached guide modes. The nonnegative envelope is smooth, supported in $[S,S+\tau]$ and satisfies $\|g_\tau^{(\ell)}\|_\infty\le C_\ell\tau^{-1-\ell}$. Each interaction is spatially compact along a guide and counts all designated guide contributions to that bin. The model uses a shared register for those contributions. The one-particle form is positive and has norm at most $C/\tau$, independent of the number of bins. The many-particle form is bounded by $C N/\tau$ at fixed resolution. It consequently fits the semibounded static apparatus Hamiltonian with the same quantum program clock. No new optical feedback is scheduled during the write.

In the comparison, use chiral translation during the write. At fixed retarded positions the masks in (1) are time independent. On the $n$-particle sector the tape operation at integrated pulse strength $z$ is exactly
$$
 U_z(\mathbf r)=
 \exp\!\left[-iz\sum_{i=1}^n\sum_b f_b(r_i)A_b\right].
                                                               \tag{2}
$$
On configurations with every particle off the boundary strips and $n\le K$, the operation at $z=1$ writes exactly the integer count in every bin. It also preserves every optical coordinate. The chiral amplitude estimate gives a bounded single-label intensity and $\Pr(N>K)\le C_T\sum_{n>K}B_T^n/n!$. Hence the probability of any boundary-strip hit is $O_T(w/\Delta)$, uniformly in the grid origin. The imaging phases before (1) preserve this position law. Taking $K=\lceil|\log h|\rceil$ makes the overflow tail smaller than any fixed power of $h$ asymptotically by the factorial bound. There are $O_T(\Delta^{-1})$ finite registers. Their tensor product can be embedded in the tape of the sharp count model by associating the basis values with counts $0$ to $K$.

The smooth and the ideal sharp writer agree on the complement of these two exceptional sets. Comparing the coherent vectors therefore costs
$$
 C_T\left(\sqrt{w/\Delta}+
                  \sqrt{\Pr(N>K)}\right).                   \tag{3}
$$
This accounts for retained optical coherences and for the tape jointly. An exact count projection after an ideal copy has no disagreement with the tape, including configurations spanning several occupied bins.

## 2. Keep the pulse in the autonomous comparison

Run the [full-field autonomous lens comparison](selector-autonomous-terminal-clock-lens.md#2-compare-the-quantum-clock-in-the-full-optical-state) up to $S$. Then turn its residual guide curvature off in the comparison only, through the new write and terminal clock margin. Keep the physical quadratic kinetic energy throughout. In the comparison the chiral translation during the write makes (2) valid and introduces no optical-coordinate displacement relative to the moving bin grid.

Just before (2), the refocusing phase in each guide is smooth on its release support, with gradient of order at most $Mh\le h^{-1}$. The spatial derivatives of the chiral reference still have orders $h^{-1}$ and $h^{-2}$. At fixed private tags the previous complete-history envelope controls these derivatives. Because the generators in (2) commute, the first and second derivative norms of $U_z$ in any one particle's coordinate are bounded by $C/w$ and $C/w^2$, respectively, for $0\le z\le1$. The bounds are uniform in the bin count and $K$. The product rule and summing the particle terms over sectors therefore give
$$
 \|d\Gamma(k^2)\Phi_{\rm wr}\|\le C_T(h^{-2}+w^{-2}).
$$
The sector calculation sums the same factorial envelope, with at most a polynomial factor in $n$, as the archive comparison. The missing physical residual kinetic term during the write and its idle margin has vector cost at most
$$
 C_T\frac{\tau+a}{M}(h^{-2}+w^{-2}),                         \tag{4}
$$
where $a=h^3$ is the program packet width. A nonzero pulse duration is included.

The added program derivative in the clock mollifier estimate is bounded by $C_T(\tau^{-2}+\tau^{-1}w^{-1})$ on the comparison vector. Differentiating (1) hits the time envelope or a translating smooth mask. The norm $\|N\Phi_{\rm wr}\|$ stays bounded because the new operation preserves number. Integrating over the write and the clock and mollifier margins gives $O_T(\tau^{-1}+w^{-1})$ when $a+\eta\le \tau$. The corresponding supremum generator norm during the write is bounded by $C_T(M+h^{-1}+w^{-1}+\tau^{-1})$. These bounds fit the previous $O_T(h^{-4})$ clock estimates when $\tau=h$, $w=h^{5/4}$. Thus the sufficient choices $\eta=h^{17/4}$ and $I\ge h^{-35/4}$ remain valid.

Use a fixed terminal laboratory time $S+\tau+a$. The translating-clock comparison has effective program coordinate in $[S+\tau,S+\tau+a]$. Freeze it at $S+\tau$ for the final test in the laboratory coordinate. The vector cost is at most $C_T a(M+h^{-1}+w^{-1})$ from the idle chiral generator. Perform this comparison on the smooth-write vector before replacing it by a sharp write. Thus the sharp edge of the target instrument creates no spatial domain requirement. The test bins use the fixed elapsed-time calibration $S+\tau-x$. The previously established autonomous lens error, the new kinetic term (4), the mask term (3) and this idle cost now sum to $O_T(h^{1/4})$. In particular, $\sqrt{w/\Delta}=h^{1/4}$ and $(\tau+a)/(Mw^2)=O(h^{1/4})$. Balancing these two write errors at other resolutions gives the scale $w\asymp(\tau^2\Delta/M^2)^{1/5}$ whenever the resulting width is small relative to the bins.

## 3. Accuracy and disturbance of the actual tape

Let $P_{\rm fail}$ be the terminal projection that compares the new tape in its word basis with the optical bin counts at the fixed read calibration. It also flags an optical count outside the covered range. Projectors on the optical and tape factors commute. The sharp target vector is annihilated by $P_{\rm fail}$. For the full physical vector $\Psi_{\rm phys}$, with the private pointers and program clock still included in its purification, the joint disagreement probability thus obeys
$$
 \Pr_{\rm phys}({\rm fail})=\|P_{\rm fail}\Psi_{\rm phys}\|^2
 \le \|\Psi_{\rm phys}-\Psi_{\rm ideal}\|^2
 \le C_T h^{1/2}.                                             \tag{5}
$$
This is a bound on an actual simultaneous readback and position test. It uses the vector comparison before discarding any private degrees of freedom.

Tracing out the new tape in the sharp target gives the raw count pinching. That pinching costs $O_T(h/\Delta)$ by the [private-tag bound](selector-many-count-private-clock-records.md) and the exact position refocusing in the comparison. Compare the physical experiment with the same apparatus and same terminal time with the write gate absent. Its extra idle curvature relative to the chiral comparison during the write interval has norm cost at most $C_T(\tau+a)/(Mh^2)$, which tends to zero at the stated scales. Combining these with the two physical-to-reference bounds gives a disturbance $O_T(h^{1/4})$ for any number-preserving terminal test with the new tape ignored. If the tape is read, the same joint comparison approximates the ideal sharp count instrument on the prepared detector states. The ideal copy isometry is contractive in trace distance, so the same order holds when the ideal instrument is applied to the physical terminal state of the apparatus without the write. Both statements are uniform over the bounded source and feedback class and its input reference. They concern terminal optical counts. A [high-carrier comparison](selector-finite-first-crossing-bin-record.md) shows when the same terminal pulse records the first-crossing bin counts of the physical trajectories.

## 4. Numerical checks

For a one-particle Gaussian at a bin boundary, a two-level tape can hold the right-bin count. With a positive generator $\pi(I-X)/2$, I integrated the exact smooth-mask vector difference from the sharp copy at widths $1/32,1/64,1/128,1/256$. Dividing by $\sqrt w$ gave $0.638098,0.638128,0.638135,0.638137$. The simultaneous tape and position disagreement divided by $w$ gave $0.203585,0.203604,0.203608,0.203609$.

I independently propagated the same finite writer and optical kinetic term by a standalone Fourier split-step calculation. At fixed $w=0.05$ and $M=48$, pulse durations $0.04,0.02,0.01,0.005$ gave vector differences from the frozen-coordinate smooth writer of $0.076972,0.042626,0.021986,0.011088$. The corresponding tape and position mismatch probabilities were $0.012687,0.010978,0.010369,0.010211$. Halving the time step changed the reported values by less than $1.5\times10^{-8}$. These calculations check the boundary and finite-motion errors independently of the many-count argument.
