# A stored detector record for continuum feedback

A finite register can hold the time bin and channel of an outgoing quantum, and the source can use that register without an intermediate projective measurement. A read-only continuous offset within the stored bin supplies the analog report. Using this report for feedback preserves the linear continuum rate even for discontinuous time-dependent policies. The stored discrete word can be copied without changing any later emitter or outgoing-count test in the prescribed apparatus.

This extends the [Hamiltonian exit pointer](selector-finite-resolution-exit-pointer.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Deferred measurement and controlled quantum gates already give circuit descriptions of conditional measurements. Photon-number-dependent pointer operations are also established. The calculation here estimates the record-writing error, the finite tape alphabet and the continuum comparison for the same spatially coupled source. [Griffiths and Niu](https://arxiv.org/abs/quant-ph/9511007), [Guerlin et al.](https://arxiv.org/abs/0707.3880).

## 1. Write a finite word

Use the dispersive lead and the smooth transfer and pointer pulses of the preceding construction, with launch spacing $h$, source width $\epsilon$, aperture offset $\delta$, and transfer and pointer durations $\tau,\kappa$. Let $r_j=t_j-\delta$. The chiral reference transfers into guide $j$ only on $r\in(r_j-3h,r_j)$. In that guide the internal pointer gives a provisional coordinate $q=r_j+y$. Its corresponding noise law is $q=r+Z$ with density $\nu(z)=|\widetilde\phi_\sigma(z)|^2$ and $\overline z=\mathbb E|Z|$. The actual controller will use a stored bin of $q$.

Partition the real line into half-open bins $I_b=[b\eta,(b+1)\eta)$. For release $j$, retain the finite list of bins meeting $[r_j-3h-R,r_j+R]$ together with an outside symbol. For each channel, assign distinct nonzero codes to the accepted bins and the outside symbol. The register is cyclic with modulus larger than the largest code. On vacuum it remains at zero. During a write pulse of duration $\rho_{\rm w}$ in the detached guide, use the Hamiltonian
$$
 \dot\zeta_j(t)\sum_{a,b}d\Gamma\!\left(
       \chi_j(t-x)1_{I_b}(r_j+y)P_a\right)\otimes A_{a,b},
 \qquad \int \dot\zeta_j(t)dt=1 .
\tag{1}
$$
Here $P_a$ is the channel projector, with a similar summand for the outside symbol. The smooth compact spatial mask $\chi_j(r)$ is one on $[r_j-3h,r_j]$. Each $A_{a,b}$ is a self-adjoint logarithm of the register shift by that code, with $\|A_{a,b}\|\le\pi$. All are functions of the same cyclic shift and commute. The pointer's internal kinetic term is off during the write. For a chiral single-quantum input the mask is one, so the code is written exactly. The occupied spatial region of the guide stays inside the detector slab throughout the pulse. An auxiliary count trit advanced once per particle can flag some multiple occupations. The single-word scheme treats all releases with two or more quanta as possible failures in the estimate.

On any finite particle sector the writer is a Hermitian number-dependent pulse. Its absolute form is at most $C\rho_{\rm w}^{-1}N$. The laboratory gap per guide quantum can absorb this along with the transfer and pointer lower bounds. The step functions in (1) act on the internal pointer coordinate $y$. The spatial multiplier in $x$ is smooth. In the chiral reference the detector guide is supported where that multiplier is one. Thus the writer acts independently of the spatial coordinates on its entire reference wavefunction, including its spatial derivatives. Finite bins introduce no $\eta^{-1}$ derivative in the spatial-dispersion comparison. While the writer acts, the detached guide's spatial momentum norm is preserved in the reference and the live-guide estimate continues to hold.

## 2. Use the word without reading it

For a stored bin $b$, prepare a separate read-only offset register with a uniform position probability on $[0,\eta)$. For instance take the constant wavefunction in $L^2([0,\eta))$ with zero free Hamiltonian. Its position $v$ and the stored word define the official report $u=b\eta+v$. Every control is a multiplication operator in $v$ and block diagonal in the completed words and previous feedback outcomes. The offset is a continuous auxiliary coordinate. The stored timestamp word itself has finite dimension.

A measurable quantum instrument at this report has an isometric Kraus dilation with a fresh orthogonal outcome register and an unused environment register. Extend it to a unitary on an enlarged apparatus. For a finite or countable outcome set these dilations and extensions can be chosen measurably in the record, for example by a fixed basis and measurable completion on the unused subspace. Apply the entire family as a controlled unitary using the words and offsets, leaving their controls unchanged. The outcome register can control later coefficients in exactly the same way. These operations run unitarily throughout the feedback sequence.

Each controlled unitary can be applied in a short pulse by a bounded measurable logarithm of norm at most $\pi$. Pause the source and its internal Hamiltonian during the pulse. Then the pulse acts on the emitter and registers only and commutes with propagation on the live guide. It is equivalent to applying the controlled unitary at the end of the pause. Any prescribed interventions can likewise use coherent dilations. Use disjoint windows for pulses, absorbing their lengths into the total pause time $P_{\rm pause}$ and the maximum clock delay. Later observables of the emitter and the output count operators commute with the completed register projections when expressed in the controlled evolution. An extra copy of a completed word, or a dephasing in its basis, leaves their statistics unchanged. The same argument applies to copying any finite partition of the offset coordinate. It is enough to take the joint spectral readout of the saved words, offsets and outcome flags at the end.

Equivalence with a thought experiment that reads each word first is exact: the writer correlates the orthogonal word with the corresponding pointer alternatives, and all subsequent controlled operations preserve these sectors. The joint law of the saved record and emitter is therefore the same after either read schedule. One can copy each word into a second register that stays isolated. Tracing that register supplies exact dephasing of the accessible finite word even before a terminal read. These are scheduled Hamiltonian controls. The pulses and controller program are specified in advance.

## 3. Why the offset preserves the continuous feedback comparison

First allow any number of accepted quanta in each release and all bins. Apply one fresh offset per quantum and sort within a release by the official $u$. Keep the same source, transfer, and pointer dynamics. Conditional on a latent exit label $r$, the report is given by $q=r+Z$, its bin and the uniform offset. The kernel is
$$
 K_\eta(u\mid r)=\frac1\eta\int_{I(u)}\nu(q-r)\,dq,\qquad
 I(u)=I_{\lfloor u/\eta\rfloor}.
\tag{2}
$$
Its integral is one in $u$ for each $r$ and one in $r$ for each $u$. The second identity makes it possible to lift the immediate point instrument to the same space of hidden labels and detector slots while keeping its official report marginal unchanged.

More explicitly, when comparing amplitudes at a fixed report $u$, write $q=\eta\lfloor u/\eta\rfloor+w$ with $w\in[0,\eta)$ and $z=q-r$. In the lift, $w$ has the uniform density $1/\eta$ and $z$ the density $\nu$. The amplitude factor is the square root of the seed weight times the same pointer amplitude as in the physical expansion, including its phase, with the same release weights $w_j(r)$ from the transfers. Those release weights extend by a dummy slot outside the source range in this comparison only. Integration and summation therefore give the correct point count and feedback instrument. This lift keeps the pointer coordinate $q$ and the latent label $r$ unobserved.

In the chiral apparatus the true emission and the official feedback at a release both lie within a window around $u$ of radius at most $d+\eta+|z|$, where
$$
 d=\delta+2h+\tau+\kappa+\rho_{\rm w}+\rho_{\rm ctl}
$$
and $\rho_{\rm ctl}$ bounds the feedback pulse duration at a release. With $z,w$ fixed, the admissible reports for a true source label are contained in bins of total length at most $T+\epsilon+2\eta$. The point reports add at most $T$ to that length. The complete-history product comparison now follows the [continuous-pointer estimate](selector-finite-resolution-exit-pointer.md#2-exact-reports-with-arbitrary-measurable-feedback). Use disjoint windows around real and contracted labels and exclude the endpoint and prescribed intervention strips. For disjoint windows the operator order agrees, and shifted Hamiltonian durations cost the sum of the window radii. The exceptional volumes are bounded by the same radii, using the uniform length bound just described. In the recordwise trace estimate the squared common pointer factors average $|z|$ against $\nu$, with first moment $\overline z$. The sums over real and contracted-photon orders converge by their factorial denominators. The resulting error is $C_T(s+1)(d+\eta+\overline z)$. Both controllers evaluate their arbitrary measurable policy at the same official $u$ in the comparison. No regularity of the feedback function in its time argument enters.

## 4. Errors, memory and a support constraint

The finite-word device agrees with the unlimited read protocol until a release contains two or more particles, or a pointer lies outside the accepted list. The chiral complete-record density at fixed labels is bounded by $C_TB^{2n}$ times the scalar pointer and release weights for a suitable uniform $B$. Two real labels in the same release lie in one aperture of width $3h$. Integrating the union of these pair strips, then summing the ordered count sectors, gives probability at most $C_T h$ for any multiple release. The tail probability for a single captured pointer is at most $p_R=\Pr(|Z|>R)$ because an accepted interval is padded by $R$ beyond its latent aperture. The probability of any such tail is at most $C_Tp_R$ by that same record bound, or by the bounded expected total count. Coupling through the first exceptional release and using subnormalized branches bounds the total instrument error by $C_T(h+p_R)$, even if later behavior on a failed branch is arbitrary.

For the paused intervals, compare the chiral apparatus with the same release and control gates without pausing its emitter Hamiltonian or linear field source. The latter's coupling has norm on its reference vector bounded by $C\epsilon^{-1/2}\|(N+1)^{1/2}\Psi\|$ with uniform number expectation. Duhamel integration costs at most $C_TP_{\rm pause}(1+\epsilon^{-1/2})$. For the dispersive perturbation with the physical pulses, use the [pointer momentum estimate](selector-finite-resolution-exit-pointer.md#3-a-bound-for-the-dispersive-device) on the live and still active guides. During writing, the part of the spatial momentum norm on the detached pointer guide is preserved in the chiral reference by (1), and during later control pulses that guide can be archived. The live part continues to obey the same estimates. Thus, for $D=\delta+3h+\tau+\kappa+\rho_{\rm w}$, the final joint instrument satisfies
$$
\begin{aligned}
 \|\mathcal M_{\rm word}-\mathcal M_0\|_\diamond
 \le{}& C_T\big[(s+1)(d+\eta+\overline z)+h+p_R
                     +P_{\rm pause}(1+\epsilon^{-1/2})\big]\\
 &+\frac{C_T}{M}(\sqrt D+D)(\epsilon^{-2}+h^{-2}+\sigma^{-2}).
\end{aligned}
\tag{3}
$$
The diamond norm includes the terminal emitter and an arbitrary input reference. All estimates are uniform over the bounded feedback policies in the comparison. The pulse generators may grow as the pulse durations shrink. The energy lower bound at each finite resolution remains as stated above.

For example take $\eta=h=\epsilon$, $\delta=2\epsilon$, $\tau=\kappa=\rho_{\rm w}=h/5$, pointer width $\sigma=h$, pointer mass $m=h^{-1}$ and $M\ge h^{-5/2}$. Choose release-control pulses of length at most $h^3$ in fixed units, so their total pause time is $O_T(h^2)$. The Gaussian output width is $O(h)$. Choosing $R=\sigma_{\rm out}\sqrt{2\log(T/h)}$ gives $p_R\le2h/T$. This retains error $O_T((s+1)\epsilon)$. The number of timestamp codes at each release is at most $q_{\rm ch}(3h+2R)/\eta+O(q_{\rm ch})$ for a fixed number of count channels $q_{\rm ch}$. The matched clock scales therefore use $O(\log(1+\log(T/h)))$ bits per finite detector word, excluding the separate continuous offset and feedback outcome memory.

A purely discrete clock has a support restriction. In a nontrivial scalar Poisson comparison with continuous time law, the probability of a count whose reported time belongs to a fixed countable set is zero. A device issuing countable timestamp codes puts all of its count mass in such a set. Its total variation error for the analog record is at least its click probability. The finite word is an exact discrete record, while the in-bin offset supplies the continuous report used in (3). When only a binned record is requested, the point record can be binned too and the analog support discrepancy is absent.

**Checks.** For a unit-time scalar coherent input of rate $0.8$, I evaluated the aperture occupation means $\mu_j=0.8\int_0^1 |w_j(r)|^2 dr$ with the polynomial smoothstep profile. The probability of any release with at least two particles is $1-\prod_j e^{-\mu_j}(1+\mu_j)$. Divided by $h$, the values at $h=1/8,1/16,1/32,1/64,1/128$ were $0.27708,0.29740,0.30839,0.31412,0.31704$. The limit is $0.32$ from interior means $0.8h$. As a separate numerical check, both marginal integrals in (2) gave one to within $6\times10^{-15}$ for a Gaussian of width $0.07$, bins of width $0.04$, and the sampled observed and latent coordinates.

This construction gives persistent readable words and an operational continuous feedback limit using prescribed coherent pulses. A [positive-energy program clock](selector-autonomous-program-clock.md) subsequently implements the schedule with a time-independent Hamiltonian. Selecting a unique outcome from the unitary state remains a separate question.
