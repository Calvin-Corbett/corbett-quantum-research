# A clock condition for the continuum Bell counting record

In a weak quantum collision, the frozen pointer outcome has the usual counting limit. The exact time of its Bell jump within the collision has a pulse-dependent distribution. There is a deterministic calibration of that time for which the entire marked record and the final conditional quantum state converge in trace norm at order $h$, the collision duration. Using the uncalibrated physical clock can leave a nonzero total-variation gap even for a scalar coupling with a homogeneous Poisson limit.

This addresses the Bell-path convergence step left open in [PR #16](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/16) and the readable counting limit in [PR #15](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/15), following [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It covers fresh count pointers with bounded system couplings, including a retained finite-dimensional quantum memory. Repeated-interaction unitary limits and endpoint quantum-trajectory limits are established by [Attal and Pautrat](https://arxiv.org/abs/math-ph/0311002) and [Pellegrini](https://arxiv.org/abs/0709.3713). The calculation below treats the Bell jumps *during* a collision and measures error on exact reported timestamps together with the final conditional state.

## 1. One collision and its minimal Bell currents

Use a finite-dimensional system, including any retained memory, a bounded Hermitian $H$, and bounded count operators $L_1,\ldots,L_m$. A separate reference may be carried unchanged. Each fresh pointer starts in state $0$ in the basis $0,1,\ldots,m$. Put
$$
C=\sum_a L_a^\dagger L_a,\qquad
V=i\sum_a \bigl(L_a\otimes|a\rangle\langle0|-L_a^\dagger\otimes|0\rangle\langle a|\bigr).
$$
Write $s\in[0,1]$ for the fraction of a cell and $v(s)\ge0$ for an integrable pulse with $\int_0^1 v(s)\,ds=1$. Let $F(s)=\int_0^s v(r)\,dr$. The instantaneous generator in the $s$ variable is $hH\otimes I+\sqrt h\,v(s)V$, so the physical-time pointer coupling is $v(s)V/\sqrt h$. The earlier pointers are frozen and outside the support of this Hamiltonian.

Conditional on the previously frozen configuration, start the cell with a unit vector $\psi$ and pointer $0$. Denote the active pointer components by $\psi_a(s)$, including $\psi_0(s)$. Uniformly in $s$ and the input, a Dyson expansion gives
$$
\begin{aligned}
\psi_0(s)&=\psi-ihsH\psi-\tfrac h2F(s)^2 C\psi+O(h^2),\\
\psi_a(s)&=\sqrt h F(s)L_a\psi+O(h^{3/2}) .
\end{aligned}
\tag{1}
$$
Each factor $V$ changes whether the pointer lies in the zero sector. An even number is required for the first expansion and an odd number for the second. The two-$V$ integral is $F(s)^2/2$. The remaining terms are bounded using the ordered integrals of $h\|H\|+\sqrt h\,v(s)\|V\|$, so the constants depend on the area of $v$ and work for integrable pulses with that normalization.

The minimal Bell rates are the positive currents divided by the Born probability at the source. In cell-fraction units the only possible jumps are $0\leftrightarrow a$, and the signed current into $a$ is
$$
J_{a0}(s)=2\sqrt h\,v(s)\operatorname{Re}\langle\psi_a(s), L_a\psi_0(s)\rangle
  = h\,2F(s)v(s)\|L_a\psi\|^2+O(h^2 v(s)).
\tag{2}
$$
The rates can be singular at Born zeros. The estimate uses the expected jump measure, whose forward and reverse densities are $[J_{a0}]_+$ and $[-J_{a0}]_+$. The standard Bell construction with equivariant Born marginals is due to [Georgii and Tumulka](https://arxiv.org/abs/math/0312294). For this finite, absolutely continuous evolution the same argument uses just continuity of the probabilities, the current balance, and integrability of the sum of the absolute currents. On a positive-probability interval the outgoing hazard is at least $-\frac{d}{ds}\log p_a(s)$, so the survival probability to a zero is zero. The wait-and-jump series is dominated by the Born probabilities because the latter solve the corresponding positive integral equation on each interval between zeros. Its expected jump count is bounded by the integral of the absolute currents. There is therefore no explosion or loss at a zero, and the Born marginals follow from normalization. This argument also applies if the integrable pulse is unbounded at the cell start.

Since the leading term in (2) is nonnegative, the expected number of reverse jumps in a cell is $O(h^2)$. Call a cell clean if there is no reverse jump. It has either no jump or one forward jump of a known mark $a$. A nonclean cell has probability $O(h^2)$. Its contribution to the *expected forward jump measure* is also $O(h^2)$, since on a nonclean path the number of forward jumps is at most twice the number of reverse jumps.

Let $M_a^h\psi=\psi_a(1)$. For a clean forward jump with mark $a$, the final conditional state is the normalized vector $M_a^h\psi$ because the pointer ends in sector $a$. The full quantum wavefunction within the cell is determined by the input and the prescribed unitary. By (1)–(2), the clean joint jump density in $s$ differs in $L^1$ by $O(h^2)$ from
$$
2F(s)v(s)\|M_a^h\psi\|^2\,ds .
\tag{3}
$$
The same no-jump comparison replaces the clean no-jump probability by $\|M_0^h\psi\|^2$, at weight error at most the probability of a nonclean cell. These statements are uniform even when an output has zero weight. Conditional states are needed only for outputs of positive weight.

## 2. The calibrated record converges with its quantum state

Report a forward jump occurring at cell fraction $s$ in cell $k$ at time
$$
t_{\rm report}=kh+hF(s)^2.
\tag{4}
$$
Under density $2Fv$, the reported fraction $F(s)^2$ is uniform. This holds even if $v$ vanishes on subintervals, since they carry zero leading jump mass. Keep a flagged report for nonclean cells. By (3), one cell of the calibrated Bell record, jointly with its terminal state, differs by $O(h^2)$ in trace norm from the following linear quantum instrument. Measure the outgoing pointer in the frozen basis. Use conditional operation $M_a^h(\cdot)M_a^{h\dagger}$ and, when $a\ne0$, assign an independent uniform timestamp within the cell. A trace-norm bound follows directly by multiplying the scalar weight discrepancy on each record by the corresponding normalized terminal state. The flagged outcomes are included in the joint space.

The limiting quantum count instrument has no-count propagator
$$
W_t=\exp[t(-iH-C/2)]
$$
and jump operators $L_a$. In one cell, its no-count operator is $W_h$. For exactly one count of mark $a$ at time $r\in(0,h)$ relative to the cell start, its operator density in $dr$ is $W_{h-r}L_a W_r$. Two or more counts have probability $O(h^2)$ by the uniform intensity bound $\|C\|$. Equation (1) implies
$$
\|M_0^h-W_h\|=O(h^2),\qquad
\|h^{-1/2}M_a^h-W_{h-r}L_aW_r\|=O(h)
$$
uniformly in $r$. Thus the one-cell comparison between the uniform-timestamp instrument and the continuous counting instrument also costs $O(h^2)$ in joint trace norm. The estimates allow a reference since they use system operator norms and normalized input states.

On a horizon $T$ made of cells of duration $h$, the two comparisons telescope to $O_T(h)$. For the first comparison, take actual Bell prefixes and linear quantum-instrument suffixes. Conditional on the full existing prefix, the frozen pointer configuration specifies the input to the next collision. The one-cell bound is uniform on this input. The linear suffix is trace-norm contractive. This argument needs no claim of linearity for the microscopic Bell path law as a function of the input density operator. The second comparison uses two linear instruments. A last partial cell can be included using its own length, or omitted at $O(h)$ cost. An initial mixed state can be purified and the reference traced out at the end.

The result controls the full finite list of reported times and marks jointly with the final conditioned system and memory. It includes systems with state-dependent count rates and noncommuting internal dynamics. The continuum instrument also gives the usual conditional state at any fixed cut by the same argument.

## 3. The raw clock and the cost of making it uniform

For $H=0$ and a scalar $L=\sqrt\lambda I$, the active two-state pointer has excited probability $\sin^2(\sqrt{\lambda h}\,F(s))$. At small $h$ this is increasing, so the Bell path makes at most one jump in each cell. The events are independent across cells. Choose a fixed $b\in(0,1)$ and ask whether a count occurs in the first fraction $b$ of any cell through $T$. The probabilities for the raw Bell clock and the homogeneous Poisson process tend, respectively, to
$$
1-e^{-\lambda T F(b)^2},\qquad 1-e^{-\lambda T b}.
\tag{5}
$$
Any $b$ with $F(b)^2\ne b$ gives a nonzero lower bound on the limiting raw path distance. For the rectangular pulse $F(s)=s$, take $b=1/2$ to get a gap of at least $e^{-\lambda T/4}-e^{-\lambda T/2}$. The frozen count law in this same example converges on the grid. The raw-clock discrepancy is visible only in finer timing tests.

For a fixed pulse shape in this class, $F(s)^2=s$ is therefore necessary for a raw-clock theorem valid for all couplings. It is also sufficient by §2. Its pulse $v(s)=1/(2\sqrt s)$ is integrable and has an infinite peak. With a normalized finite peak bound $0\le v\le B$, $B\ge1$, the best total-variation error of the leading microtime density relative to the uniform law is exactly $1/(4B^2)$. In fact, $F(b)^2\le B^2 b^2$ and $b=1/(2B^2)$ gives the lower bound. To attain it take $\delta=B^{-2}$ and
$$
F_\delta(s)=
\begin{cases}
s/\sqrt\delta,&s\le\delta,\\
\sqrt s,&s\ge\delta.
\end{cases}
$$
The density is $2s/\delta$ on $[0,\delta]$ and one afterwards, giving TV $\delta/4$. With this pulse, the raw-time joint error through $T$ is $O_T(h+\delta)$. To see this, leave the first comparison (3) on the raw clock, then replace the phase density by one at per-cell cost $O(h\delta)$ since the emitted weight is $O(h)$. The second comparison is as before. For example, $\delta=h$ restores the $O_T(h)$ bound on the raw clock with peak physical coupling of order $h^{-1}$.

This establishes a timing premise for an exact-time continuum selector. The pulse gives the microscopic distribution of event times. A calibrated clock, or a suitable physical pulse, is required for the homogeneous local-time law in this family. This premise is separate from passive access. The frozen pointer outcome itself can be copied without physical disturbance because it is decoupled after the cell. The randomized uniform timestamp is readable at that endpoint and matches the calibrated Bell record in the limit, jointly with the system. To claim that a reader can copy the actual within-cell Bell jump time, one would additionally need a physical readout of that time and a nondisturbance test for it. The current calculation makes no assumption of that kind.

## 4. Checks

A two-dimensional system with $H=0.31X+0.23Z$, $L_1=0.8|0\rangle\langle1|$ and $L_2=0.45X+0.25iZ$ tests noncommuting drift and two distinct count operations. I exponentiated the six-dimensional cell generator for a rectangular pulse and used input $\sqrt{0.63}|0\rangle+i\sqrt{0.37}|1\rangle$. For $h=0.2,0.1,0.05,0.025,0.0125$, the integrated current-weight discrepancy in (3) divided by $h^2$ was $0.1363,0.1393,0.1407,0.1415,0.1418$. The trace difference between the linear uniform-timestamp cell and the exact continuum cell, including the multiple-count weight, divided by $h^2$ was $0.5652,0.5994,0.6173,0.6265,0.6311$. Norm conservation in the unitary check held to $8\times10^{-16}$.

For $\lambda=0.8$, $T=1$ and the first-half event in (5), the raw-clock probability gap increased from $0.14807$ to $0.14841$ as the number of cells went from 16 to 1024. With the calibrated clock, the same event gap decreased from $0.001124$ to $0.00001746$. Direct quadrature of the peak-limited shape gave TV errors $1/4,1/16,1/64,1/256$ at $B=1,2,4,8$. The raw-clock case tests a difference that agreement of the endpoint counts would miss.
