# An autonomous program clock for terminal optical refocusing

A single moving quantum clock can run the detector, record writer and compact refocusing lenses under a time-independent semibounded Hamiltonian. The optical mass can stay at $M=h^{-7/4}$, the same scaling as for the scheduled lens. With bin width $\Delta=h^{3/4}$ and a sufficient clock mass $I\ge h^{-35/4}$, an ideal copy of the raw terminal bin counts has disturbance $O_T(h^{1/4})$ for number-preserving receivers. Here $h$ is the detector scale and $T$ is the fixed source duration.

This extends the [compact terminal lens](selector-compact-terminal-clock-lens.md) and the [autonomous program clock](selector-autonomous-program-clock.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Replacing a classical schedule with a quantum clock is established. The new comparison keeps the full detached optical state and its refocusing dynamics while charging spatial dispersion only on the guides still in use. [Malabarba, Short and Kammerlander](https://arxiv.org/abs/1412.1338), [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591).

## 1. Static apparatus and comparison program

In the laboratory, take the same clock coordinate $Q$, clock mass $I$, and mean input momentum $I$ as in the autonomous detector. The static Hamiltonian is
$$
 \mathcal H=\frac{P_Q^2}{2I}+H_{\rm F}^{\rm disp}
          +V_{\rm det}(Q)+V_{\rm lens}^{(R,\rho)}(Q).          \tag{1}
$$
$V_{\rm det}$ includes the source, coherent detector, record and feedback programs of the previous construction. Keep its smooth pulse envelopes, guarded pointer write and source pause edges, with a fixed number of prescribed interventions. After a guide's last coupling at program coordinate $a_j$, the new potential acts only on that guide. It is the nonnegative spatially truncated moving quadratic potential of the scheduled lens, with radius parameter $R=h^{1/2}$. Smooth its time envelope over a duration $\rho=h^3$ at each edge of its oscillator window. At fixed resolution the added potential is bounded by $C_{T,h}N$, and positive. The original particle-number and clock kinetic form bounds continue to give a semibounded realization. All coefficients in (1) are specified as functions of $Q$ and of apparatus coordinates. The guide carrier and free kinetic energy have their usual laboratory meanings.

Use a comparison generator $P_Q+G(Q)$ in the carrier frame. $G(u)$ contains the chiral field Hamiltonian and $V_{\rm det}(u)$. For each detached guide it turns on the residual spatial dispersion $k^2/(2M)$ by a smooth factor $\alpha_j(u)$ rising from zero to one over $[a_j,a_j+h]$. The live guide has zero residual dispersion in this comparison. For each detached guide the comparison lens uses the untruncated moving quadratic potential with its rectangular time window.

The dispersion ramp has a known lost free duration
$$
 \lambda_j=\int_{a_j}^{a_j+h}(1-\alpha_j(u))\,du,\qquad
 t_j=\frac{S-a_j-\lambda_j}{2+3\pi/2},
$$
where $S$ is the desired common program endpoint, chosen a fixed positive duration after the last write. Start the oscillator of frequency $1/t_j$ at $u=a_j+\lambda_j+t_j$ and run it for $3\pi t_j/2$. For small $h$ it starts after the ramp. Retarded free evolution up to the start has effective duration $\int\alpha_j\,du=t_j$, and the final free interval has duration $t_j$. Thus the original terminal imaging matrix is exact in the comparison, even with the finite ramp. In retarded variables it takes $X=r-r_j$ to itself and $P$ to $P+MX/t_j$. The corresponding guide phases commute with all raw terminal position-bin projections.

## 2. Compare the quantum clock in the full optical state

Prepare the clock envelope $\chi$ supported in $(-a,0)$, with $a=h^3$, before the source runs. Remove its carrier $e^{iI q}$. For the hypothetical translating clock the full state is
$$
 f_t(q)=\chi(q-t)\Phi(q),\qquad i\partial_q\Phi(q)=G(q)\Phi(q).
                                                               \tag{2}
$$
The apparatus starts in vacuum in its guide factors and the idle emitter and registers are stationary. Use $J_\eta$, a smooth convolution in $q$ of width $\eta<a$, as in the autonomous detector. Write $F(u)=H_{\rm F}^{\rm disp}+V_{\rm det}(u)+V_{\rm lens}^{(R,\rho)}(u)$ in the same carrier frame. The defect of $J_\eta f_t$ in the physical Schrödinger equation consists of
$$
 J_\eta(G(Q)-F(Q))f_t,\qquad
 [J_\eta,F(Q)]f_t,\qquad
 -\frac{P_Q^2}{2I}J_\eta f_t .                               \tag{3}
$$
This decomposition places the program commutator on the physical smooth coefficients. It requires the first derivative of $\Phi$ and does not differentiate the rectangular comparison pulse or the kinetic ramp. The two mollification endpoints cost $C\eta(\|\chi'\|_2+\sup_u\|G(u)\Phi(u)\|)$, and the last term of (3) costs $C_T/(I\eta^2)$ by the convolution norm.

For the first term of (3), the comparison omits the full spatial curvature on the live and still-writing guides and a fraction $1-\alpha_j$ of it on newly detached guides in their ramps. At most a bounded number of newly detached guides are in a ramp at each $u$. Their free residual evolutions commute with their spatial momenta during the ramp. Thus they add only $C_T h^{-3/2}$ to the active spatial kinetic norm, using the same one- and two-annihilation estimates as for the detector itself. There is no spatial kinetic defect on the fully archived guides. The resulting clock comparison cost is $C_T/(M h^{3/2})$.

On the comparison's archived guides write $\Sigma=h+1/(Mh)=O(h^{3/4})$. The spatial position moments of any fixed degree $k$ about the appropriate moving center are $O_{T,k}(\Sigma^k)$, including the many-particle norm of their sum. This follows from the [lens moment estimate](selector-compact-terminal-clock-lens.md#2-truncate-the-lens-to-a-finite-moving-region), since the ramp has total effective free time $O(h)$. The compact cutoff term therefore costs $C_T M\Sigma^2(\Sigma/R)^4=O_T(h^{3/4})$. The time-edge smoothing changes the potential only on $O(\rho)$ intervals at each edge, with norm on the comparison state bounded by $C_T M\Sigma^2$ per affected guide. In (2) each edge can influence times in an interval of length $O(\rho+a)$. With $J=O_T(h^{-1})$ guides the cost is at most $C_T J(\rho+a)M\Sigma^2=O_T(h^{7/4})$.

To control the commutator in (3), define $L_\eta(t)$ as the supremum of $\|F'(w)\Phi(s)\|$ over $s\in[t-a,t]$ and $|w-s|\le\eta$. The base detector contribution retains the bound $\int L_\eta(t)dt=O_T(h^{-4})$ of the [guarded program estimate](selector-autonomous-program-clock.md#3-the-bounds-for-the-field-and-tape-program). Indeed, the archived spatial evolutions commute with the remaining detector operators, the time derivative of the source carrier has size $O(M)$ with $M=h^{-7/4}$, and the guards still separate pointer kinetic pulses from word writes. In the lens, differentiating the moving spatial potential and its cutoff has size bounded by $C_T M|X|$ per particle. The shifted center at $w$ differs from the reference at $s$ by at most $\eta$, which is smaller than $\Sigma$. Its integrated contribution is $O_T(M\Sigma)$. Differentiating the edge envelope adds at most $C_TJ(\rho+a+\eta)M\Sigma^2/\rho=O_T(h^{-5/4})$. Both fit the same $O_T(h^{-4})$ bound. The free terms of $F$ commute with $J_\eta$.

Finally $\sup_u\|G(u)\Phi(u)\|=O_T(h^{-4})$. For the archived guides the quadratic dynamics takes the spatial momentum to a linear combination of $P$ and $MX$, with uniformly bounded coefficients in the corresponding velocity units. The archived spatial momenta therefore have scale $h^{-1}+Mh=O(h^{-1})$. The same complete-history spatial derivative estimates give $\|(N+1)\Phi\|=O_T(1)$ and $\|d\Gamma(k^\ell)\Phi\|=O_T(h^{-\ell})$ for $\ell=1,2$. In detail, each chiral real label has a bounded amplitude before its normalized pointer and release factors, the guide sums are bounded, and the squared sector estimates sum with the $1/n!$ measure. A single differentiated coordinate costs $h^{-\ell}$. Summing the $n$ terms of a momentum or number operator contributes a summable polynomial factor. The other terms in $G$ have the same envelopes as in the base detector. In particular the short coherent control has norm $O(h^{-3})$. All the estimates are uniform over the bounded feedback policies and input reference.

Duhamel with the physical unitary and (3) now bounds the full optical, apparatus and clock vector difference at any bounded terminal time by
$$
 C_T\left(\frac1{Mh^{3/2}}+
            M\Sigma^2(\Sigma/R)^4+
            J(\rho+a)M\Sigma^2+
            \eta h^{-4}+\frac1{I\eta^2}\right).              \tag{4}
$$
Choose $\eta=h^{17/4}$ and $I\ge h^{-35/4}$. Each term in (4) is then $O_T(h^{1/4})$ or smaller. These clock choices are sufficient. The proof gives no sharp clock energy threshold.

## 3. Read the raw terminal bins

At physical time $S+a$, the translating clock's program coordinate belongs to $[S,S+a]$. All oscillator windows already finished before $S$. Over this interval $\Phi(q)$ differs from $\Phi(S)$ by idle propagation. In the laboratory coordinate its generator has norm on the reference bounded by $C_T(M+h^{-1}+h^{-2}/M)=O_T(h^{-7/4})$, using the uniform particle-number and spatial momentum estimates above. Hence the extra vector error from comparing with the fixed raw position read at program time $S$ is $O_T(a h^{-7/4})=O_T(h^{5/4})$. Use bins of $S-x$ for the fixed calibration at terminal readout. A constant shift of that calibration merely changes the grid origin.

Trace out the quantum program clock and the private pointer tags. Restrict optical tests to the number sectors of the detached field. The ideal imaging phases commute with raw count pinching. The [chiral private-tag bound](selector-many-count-private-clock-records.md) gives $O_T(h/\Delta)$ for its terminal count copy. The disturbance changes by at most twice the trace distance between its two input states, so (4) gives the claimed $O_T(h^{1/4})$ at $\Delta=h^{3/4}$. This proves autonomous execution of the refocusing schedule with a prepared clock and a terminal test at a fixed elapsed laboratory time. A [finite terminal writer](selector-finite-terminal-count-writer.md) implements the raw-bin copy within the static program. A dynamical rule for selecting the readout time or copying a first-passage history remains open.

## 4. Independent checks

A phase-space calculation for three archival times verified that shortening the first free schedule by the free-propagation time lost in the ramp leaves the terminal row $(1,0)$ to within $4\times10^{-16}$. The test used a ramp with integrated activation equal to half its duration.

I also evolved a single detached guide and a moving quantum clock jointly by a standalone two-coordinate Fourier split-step calculation. In carrier coordinates it used a smoothly switched compact harmonic potential, with the switch and its spatial center both controlled by the clock. Relative to the translating-clock computation with the same potential, joint vector errors at $I=6000,12000,24000$ were $0.052690$, $0.026402$, $0.013212$. The corresponding changes in the marginal position probabilities in total variation were $0.004881$, $0.002382$, $0.001176$. Halving the time step changed these numbers by at most $3.5\times10^{-7}$. This isolates the dispersive clock correction to a single post-write lens.
