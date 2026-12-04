# A finite passive record of first-crossing bins

In the high-carrier autonomous detector, a finite terminal pulse can write the actual first-crossing bin counts with probability of disagreement $O_T(h/\sqrt{\Delta})$. The same tape agrees with the optical terminal bins with probability of disagreement $O_T(h^3/\Delta+h^4)$. With the new tape ignored, the change in any number-preserving terminal test is $O_T(h/\Delta)$. Here $h$ is the detector scale and $h\le\Delta\le1$ is the bin width in fixed units. The matching holds simultaneously for every plane in a fixed interior fraction of the source–detector gap.

This combines the [finite terminal writer](selector-finite-terminal-count-writer.md) with the [fixed-plane first-crossing construction](selector-fixed-plane-crossing-bins.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The link is directly between physical trajectories and a newly written terminal tape. The earlier pointer timestamps need not be used in the matching. First-exit statistics from a trajectory current and the limitations on universal arrival-time instruments are established subjects. [Daumer, Dürr, Goldstein and Zanghì](https://arxiv.org/abs/quant-ph/9512016), [Vona, Hinrichs and Dürr](https://arxiv.org/abs/1307.4366).

## 1. Add the writer to the high-carrier autonomous detector

Use the [smoothed physical first-crossing apparatus](selector-actual-crossing-time-match.md) with guide mass $M=h^{-7}$, program clock mass $I\ge h^{-22}$, initial program packet width $a_{\rm clk}=O(h^3)$ and clock mollifier width $\ell=h^{10}$. Keep the smooth native pointer-word edges of width $h^2$ and the same source, transfer and feedback schedule. Calibrate each raw private pointer to absolute retarded time by centering the transferred packet at its known guide offset. The writer for the native words then bins this absolute coordinate. This is the guide-wise translation of the original internal pointer coordinate, which commutes with the laboratory spatial coordinate, program clock and internal pointer momentum. It leaves all gradient estimates unchanged. Keep these raw pointer tags inaccessible.

Once the detector program has ended at $S$, run the [terminal counter pulse](selector-finite-terminal-count-writer.md#1-a-record-of-the-whole-count-vector), with pulse duration $\tau=h$ and optical boundary masks smoothed on width $w=h^3$. The pulse counts the time-bin occupations with the channels summed. One finite counter per bin, of size $K+1$ with $K=\lceil|\log h|\rceil$, suffices. Use all bins meeting a bounded interval with a margin around the chiral emission support. The pulse is controlled by the same $Q$ as the original static program. It acts on detached guides by functions of $Q-x$ and shifts the new registers. It creates or destroys no particles. A register jump preserves every spatial particle coordinate, and the potential commutes with internal pointer momentum. Its one-particle operator norm is $O(1/\tau)$ and its spatial derivative norm is $O(1/(\tau w))=O(h^{-4})$, uniformly in the number of bins. The form is positive as in the terminal writer. The existing finite-horizon trajectory construction extends to the additional finite registers. At fixed $h$ their off-diagonal transition flux is integrable by a constant times the expected particle number, and the jump terms leave the continuous spatial law and its current formula in place.

The reference for the full vector is the translating clock with zero residual guide curvature, using the same smooth writer. Adding this writer preserves the strong $O_T(h^2)$ physical-to-reference error. The original terms in the vector comparison retain their bounds. In the pulse, with retarded positions held fixed, its accumulated unitary is multiplication by the commuting masks. Its first two spatial derivatives per particle are bounded by $C/w$ and $C/w^2$. The complete-history derivative envelope therefore gives $\|d\Gamma(k_x^2)\Phi\|\le C_T(h^{-2}+w^{-2})$ on the reference during and after the write. The additional dispersion in the vector comparison is at most
$$
 C_T(\tau+a_{\rm clk})M^{-1}(h^{-2}+w^{-2})=O_T(h^2).
$$
The new clock commutator costs at most $C_T\ell(\tau^{-1}+w^{-1})$. The writer contribution to the generator estimate is below the original $O_T(h^{-15/2})$ scale, including the new $w^{-1}$ first spatial derivative. Thus the same clock parameters suffice. These comparisons retain the optical guides, both sets of words, the clock and any input reference. The bound also holds if the new pulse is omitted and the same terminal time is used.

## 2. Bound the drift in the actual apparatus with the write present

Let $E_x,E_y$ be the physical expectations of the spatial envelope momentum square and the internal pointer momentum square summed over particles, as in the [trajectory estimate](selector-actual-crossing-time-match.md#2-the-physical-trajectory-is-close-to-right-translation). The new writer commutes with the total number and with the operator defining $E_y$. In particular the bounds $\mathbb E N\le C_T h^{-1}$ and $\sqrt{E_y}\le C_T h^{-7/2}$ remain valid. Its only contribution to the spatial energy estimate is bounded by
$$
 C_T h^{-4}\sqrt{\mathbb E N\,E_x}.
$$
This follows from the multiplication commutator in the same spatial form domain as the original writer. Both this new coefficient of $\sqrt{E_x}$ and the original pointer-translation term are $O_T(h^{-9/2})$. The same differential bound therefore yields $\sup_t\sqrt{E_x(t)}\le C_T h^{-9/2}$. The carrier current formula and equivariance give
$$
 \mathbb E D_h \le M^{-1}\int_0^{T_*}\sqrt{\mathbb E N\,E_x(t)}\,dt
       \le C_T h^2,\qquad
 D_h=\int_0^{T_*}\sum_i|\dot x_i(t)-1|\,dt .                 \tag{1}
$$
Here $T_*=S+\tau+a_{\rm clk}$. The derivative bound used the full static Hamiltonian at every value of its physical clock. It does not require comparing paths of two different apparatuses or excluding early quantum-clock tails.

## 3. Match the terminal tape to first passages

Fix $c\in(0,1/2)$ and use all planes $\xi\in[(1+c)h,(2-c)h]$. Source births and deaths occur below $h$, and guide transfers occur at $x\ge2h$. At the terminal time the probability of any live-guide occupation is $O_T(h^4)$, since the chiral reference has no such occupation and the vector distance is $O_T(h^2)$. On $D_h<ch$, any lineage that crosses one of the chosen planes survives. Returning far enough to die would require backward variation at least $ch$. Every terminal detached particle must have crossed every chosen plane before entering its first guide, since its spatial coordinate is continuous through the transfer. On the event with no live residue this gives the same bijection between terminal optical particles and first-crossing lineages for every plane. Multiple captures in a guide cause no counting ambiguity here, as the new tape counts its full occupation.

For a matched particle $i$ let $r_i=T_*-x_i(T_*)$ and $s_i(\xi)=t_{\times,i}(\xi)-\xi$, the retarded first-crossing time. Integrating the velocity along the lineage gives
$$
 \sup_\xi |s_i(\xi)-r_i|\le D_i,\qquad \sum_iD_i\le D_h.
$$
For a tolerance $g<ch$, all crossing bins agree with the raw optical terminal bins unless $D_h>g$, there is live residue, or a raw terminal label lies within $g$ of a bin boundary. The translating-clock reference has a bounded single-label intensity on a fixed finite interval, uniformly in the grid origin. The smooth writer preserves the position density at each fixed $Q$. The raw label is obtained from its chiral retarded label by a translation of at most $a_{\rm clk}$ on the terminal clock support. Hence the reference probability of the boundary event is $O_T(g/\Delta)$. Comparing the norm of its probability projection with the reference adds only $O_T(h^4)$ to a constant times this probability. With (1),
$$
 \Pr(\text{crossing and optical bins differ at any chosen plane})
 \le C_T\left(h^2/g+g/\Delta+h^4\right).
                                                               \tag{2}
$$
Taking $g=(c/2)h\sqrt{\Delta}$ gives $O_T(h/\sqrt\Delta)$.

For the simultaneous new-tape and raw-optical readback, in the reference the two counts agree unless there is counter overflow or a label lies within $w+a_{\rm clk}$ of a boundary. Indeed the tape writes exactly at the chiral coordinate off its smoothing strips and the laboratory calibration differs by at most $a_{\rm clk}$. The overflow probability is superpolynomially small by the factorial number envelope. Apply the same probability-projection comparison to get
$$
 \Pr_{\rm phys}(\text{new tape}\ne\text{raw terminal count})
       \le C_T\big((w+a_{\rm clk})/\Delta+h^4\big)
       =O_T(h^3/\Delta+h^4).
                                                               \tag{3}
$$
Equations (2) and (3) give the first-crossing statement on the very histories of the apparatus with the writer present. A terminal emitter and reference can be included by carrying their Born conditional state at the terminal configuration in this coupling. Replacing the tape label by the first-crossing bin vector then changes the classical–quantum output norm by at most twice the failure probability.

## 4. Passivity and resolution

To compare the optical experiments with and without the new write, first condition the translating-clock reference on its terminal program coordinate. In this description the smooth pulse differs from sharp pinching in trace distance by at most $C_T\sqrt{w/\Delta}$ plus the negligible overflow term. This follows from the coherent mask comparison of the finite writer. At each clock coordinate, the sharp pinching has $O_T(h/\Delta)$ disturbance by the [private-tag estimate](selector-many-count-private-clock-records.md). The subsequent chiral laboratory translation is the same for both experiments. Averaging the clock coordinate and tracing its register is contractive. Finally transfer both experiments back to their physical outputs at cost $O_T(h^2)$. Because $\sqrt{h^3/\Delta}\le h/\Delta$ for $h\le\Delta\le1$, the total disturbance is $O_T(h/\Delta)$.

At $\Delta=h^{3/4}$ the crossing mismatch bound is $O_T(h^{5/8})$, the tape-to-terminal mismatch bound is $O_T(h^{9/4})$, and the disturbance bound is $O_T(h^{1/4})$. The record also matches the first-crossing counts at $\Delta=h$ with mismatch $O_T(\sqrt h)$, while the stated passivity estimate is useful on coarser grids with $h/\Delta\to0$. The result concerns time-bin counts in this specified trajectory law and a fixed terminal laboratory read. The bounds use the high-carrier regime and give no universal exact arrival-time instrument.

## 5. Independent geometric check

For a free Gaussian packet with width $0.18$, initial center $-0.8$, detuning $4$ and terminal time $2$, I evaluated the bin mismatch for all planes in $[0.15,0.30]$. I used a grid of width $0.12$ and origin $0.03$, and restricted the initial coordinate to four Gaussian standard deviations. The exact free characteristics have velocity above one on this set for all tested masses. Thus the apparent first-crossing labels are monotone across the plane interval and their extrema come from its endpoints. Integrating the Gaussian over the initial-coordinate intervals induced by each bin boundary gave mismatch probabilities $0.284331885$, $0.139506825$, $0.069065860$ and $0.034357603$ at masses $128,256,512,1024$. A separate inverse-CDF sampling calculation with half a million points and bisection for both endpoint crossings agreed to within $2\times10^{-6}$. In each case the mean integrated drift times the mass was $8$. This checks the plane-uniform geometry of the bin comparison independently of the many-particle write.
