# How far an outgoing interferometer can reach across a clock bin

A direct optical time-bin copy is approximately passive for later interferometers whose total temporal displacement is small compared with the bin width. A short-delay interferometer attains the same order for a scalar outgoing source. If an inaccessible Gaussian pointer has already been coupled to the output, its width also limits detectable disturbance.

This makes the allowed future access in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) quantitative. The [outgoing-crossing calculation](selector-outgoing-crossing-clock.md) allows count tests and commuting emitter controls. The [quantum timing bound](selector-quantum-timing-resolution-bound.md) treats a receiver that sees the pointer but loses the optical position. Here the future tester can coherently recombine optical times. The which-path and interference tradeoff is established in [Englert](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154).

## 1. A bound for bounded temporal displacement

Take the field after it has left the source, with retarded coordinate $r$. The projections $\Pi_{\mathbf n}$ give its count vector for a partition into time bins of width $\Delta$. Copying the vector and ignoring the copy acts as
$$
 \mathcal D(\rho)=\sum_{\mathbf n}\Pi_{\mathbf n}\rho\Pi_{\mathbf n}.
$$
Channel marks may be included by requiring the subsequent operations to preserve them. The time-only result permits channel as an internal degree of freedom. A spectator system can be appended.

In a fixed particle-number sector, the distance between configurations is the smallest possible maximum displacement in a particle matching. Match equal channel labels when channels are part of the record. A field Kraus operator has propagation range $d$ if its block between two position sets vanishes whenever their configuration distance exceeds $d$. A one-particle optical interferometer with this property induces it on every Fock number sector by second quantization. Products obey the sum of the propagation ranges, by the triangle inequality and position support projections. Consider later testers that can act adaptively, with range at most $d$ for the entire Kraus product on every branch and with terminal optical effects diagonal in position. The terminal effects can act jointly with the spectator.

The pulled-back effect $E$ of any one event of such a tester has range at most $2d$. Each term is $K^\dagger F K$, where $F$ is diagonal and $K$ has range at most $d$. Let $B$ be the union of strips of radius $2d$ about the time-bin boundaries and $Q_B$ the projection for at least one outgoing particle in $B$. For a configuration outside $Q_B$, its entire $2d$ neighborhood has the same count vector. Consequently
$$
 E-\mathcal D^*(E)=Q_B(E-\mathcal D^*(E))Q_B .
\tag{1}
$$
To use this support statement without pointwise kernels, first require all boundary distances to exceed $2d+\varepsilon$. The resulting set at fixed count vector is separated by more than $2d$ from the differing count vectors. Let $\varepsilon$ decrease to zero using the increasing position projections.

Both effects in the difference are positive contractions. Thus every event probability changes by at most
$$
 |\operatorname{tr}[(\rho-\mathcal D\rho)E]|
 \le \operatorname{tr}(\rho Q_B)
 \le \mathbb E_\rho N(B).
\tag{2}
$$
The same bound applies to total variation of the later classical transcript. Testing arbitrary terminal spectator effects jointly with that transcript gives twice this bound for its classical-quantum trace norm.

For an outgoing one-point intensity bounded by $\Lambda$ on a label interval of fixed length $T$, this is $O_T(\Lambda d/\Delta)$ for $d\le\Delta$, plus the expected count outside that interval. The chiral source bounds supply this bounded flux. At $d=0$ this recovers exact passivity for commuting position continuations. The bound uses the tester's cumulative displacement. Repeating many short-range operations can enlarge that displacement.

## 2. A short-delay witness

Use the one-quantum sector of a scalar coherent pulse with constant real amplitude on a bulk interval. Such a bulk exists for the finite-width constant scalar source. At each interior bin boundary $a$, pair the left strip $[a-s,a)$ with the right strip $[a,a+s)$ by translation of length $s$. For $s\le\Delta/2$ all pairs of strips are disjoint. Apply a balanced two-mode rotation to every pair and act as the identity elsewhere. This is an explicit unitary of range $s$. It is also the exponential of the bounded self-adjoint pair-mixing generator on those strips.

Let $p$ be the one-particle probability density on the flat interval. The constructive-output probability drops by $ps$ per boundary when the bin copy has removed the corresponding cross-bin interference. Choose $s=\min(d,\Delta/2)$ and sum over the bulk boundaries. The disturbance is of order $\min(1,d/\Delta)$. In the coherent source it can be measured without postselection by including the one-quantum test in the final event and multiplying by its positive probability.

A version applies to any exact bin reader when the two phase preparations are available. Take two flat-modulus wavefunctions with a constant phase and with phase $(-1)^b$ in bin $b$, respectively. Their block-diagonal density parts agree. An exact reader calibrated on the bins annihilates every other bin in each outcome's Kraus operators. Its ignored-read outputs therefore agree on the two preparations, including when it repairs the outgoing field. The finite-delay test without the reader gives a probability gap $2ps$ per boundary. At least one preparation suffers a shift of $ps$ per boundary when the reader is inserted. This gives a spatial realization of the [echo criterion](record-memory-compatibility.md#4-changing-the-reader-cannot-preserve-accessible-interference-and-reveal-the-branch).

The two phase preparations also have a bounded-drive version at nonzero source width $h$. Leave guard strips wider than $h$ at the bin edges when driving the scalar source. Its smoothed output amplitudes from separate bins then have disjoint support, so the alternating signs are exact on their surviving components. The paired flat regions lose only $O(h)$ length per boundary, sufficient for a witness with $h\ll\min(d,\Delta)$. The direct Lüders witness needs only the constant scalar drive.

## 3. Protection from an inaccessible Gaussian pointer

Suppose the one-quantum wavefunction $\psi(r)$ is supported in $[0,T]$ with intensity at most $\Lambda$. Couple its retarded position to a pointer by the translation $r\mapsto\phi(y-r)$, with Gaussian initial position variance $\sigma^2$. The later optical tester cannot act on that pointer. The common free pointer unitary disappears under the partial trace, leaving
$$
 \rho(r,s)=\psi(r)\overline{\psi(s)}e^{-(r-s)^2/(8\sigma^2)}.
\tag{3}
$$
One can include an accessible release slot by using a vector-valued $\psi$ with the same pointwise intensity after calibrated internal pointer shifts. The lower-bound example uses the scalar case.

Write $\rho$ as the mixture of unnormalized packets $f_y(r)=\psi(r)\phi(y-r)$ over $y$. Let $P_y$ project onto the optical bin containing $y$. Both density operators in the dephasing comparison can be compared to the rank-one operator of $P_y f_y$, which is invariant under the bin copy. Contractivity and the outer-product difference bound give
$$
 \tfrac12\|\,|f_y\rangle\langle f_y|
            -\mathcal D(|f_y\rangle\langle f_y|)\,\|_1
 \le 2\|f_y\|\,\|(I-P_y)f_y\|.
$$
The product of norms is at most $\Lambda \Pr(|Z|\ge q(y))^{1/2}$, where $q(y)$ is the distance from $y$ to the grid and $Z\sim N(0,\sigma^2)$. Integrate over a fixed enlargement of $[0,T]$. Each boundary contributes $O(\sigma)$ since the square root of the Gaussian tail is integrable at that scale. Outside the enlargement, bound the trace contribution by the total Gaussian pointer tail there. This gives the unrestricted optical estimate
$$
 \tfrac12\|\rho-\mathcal D(\rho)\|_1
 \le C_T\min(1,\sigma/\Delta).
\tag{4}
$$
With the range-$d$ restriction, combining (2) and (4) sharpens the event disturbance to $C_T\min(1,\min(d,\sigma)/\Delta)$ for this one-quantum benchmark.

The delay test also attains this order. On a flat bulk interval the drop in the constructive output is now $ps\exp(-s^2/(8\sigma^2))$ per boundary. Take $s=\min(d,\sigma,\Delta/2)$. If the future tester can instead access the pointer coherently, the inverse translation controlled by $r$ erases the encoding before interference. That erasing operation has zero displacement in $r$. The erased branch restores the $d/\Delta$ obstruction for an additional optical bin copy. An independently saved optical copy still suppresses the interference after it is ignored.

## 4. Numerical checks and the required scales

On a unit interval with sixteen bins and flat intensity, a direct discrete delay test on 512 position cells gave shifts $0.029297,0.058594,0.117188,0.234375,0.468750$ at displacements of $1,2,4,8,16$ cells, respectively. These agree with the fifteen paired boundaries. Separately diagonalizing discretized Gaussian kernels minus their bin-dephased parts gave the following optical trace distances. The last column is the delay witness with $s=\sigma$.

| $\sigma/\Delta$ | Unrestricted optical trace distance | Delay witness |
| --- | ---: | ---: |
| $1/32$ | 0.04450 | 0.02585 |
| $1/16$ | 0.09223 | 0.05171 |
| $1/8$ | 0.18561 | 0.10342 |
| $1/4$ | 0.33102 | 0.20684 |

These are finite-grid checks of the regimes, with no inference of a continuum leading constant. For direct copies with coherent access to the optical output, the future tester's temporal reach must be small compared with the bins to guarantee passivity in this class. For optical-only access after an inaccessible pointer, the pointer's localization supplies another sufficient condition. These conditions are separate from the [time resolution needed to match an actual first crossing](selector-fixed-plane-crossing-bins.md). Each refers to a particular continuation on the detached output.

[Shifted clock grids](selector-shifted-grid-resolution-limit.md) extend the delay comparison to a joint tape of several bin origins, with a fine-grid limit on passive copying.
