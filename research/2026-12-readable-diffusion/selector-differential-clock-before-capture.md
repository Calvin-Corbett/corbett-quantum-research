# Reading the differential clock before capture

A terminal meter can record the difference of two pointer positions while both positions undergo an arbitrarily large shared shift. Its bin error depends on differential noise, the spatial variation of the coupling, and the pulse duration. A reader whose entire coupling is confined in the common coordinate obeys a different bound, even if its evolution is coherent and lacks any explicit erasure step.

This follows the [finite-aperture bound for a shared reference](selector-jitter-reference-finite-aperture.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Common-mode rejection is established in differential interferometry, and continuous-variable sum gates are standard couplings between a measured quadrature and a meter. The model here is a finite discrete record written from a continuous relative coordinate. [Landini et al.](https://doi.org/10.1088/1367-2630/16/11/113074), [Yoshikawa et al.](https://doi.org/10.1103/PhysRevLett.101.250501).

## 1. A relative-coordinate meter

Use the signal and reference positions $Q_s,Q_R$. Let $X=Q_s-Q_R$ in time units and $Q_+=(Q_s+Q_R)/\sqrt2$. Following calibration, a signal time $r$ shifts $X$ by $r$ and $Q_+$ by $r/\sqrt2$. Shared motion shifts only $Q_+$. A differential shift $J_s-J_R$ instead adds directly to $X$. Take the measured position to have the law $X=r+E$, with $E$ independent of $r$. For an initial relative Gaussian of position width $s$ and independent Gaussian shift noise,
$$
 {\rm Var}(E)=s_{\rm eff}^2=s^2+{\rm Var}(J_s-J_R).
$$
In the equal-variance and correlation model this is $s^2+2\tau^2(1-\rho)$. The common marginal can have arbitrary width and can be correlated with the differential shift.

Consider $m\ge2$ consecutive target bins $I_k$ of duration $\Delta$ and a uniform latent time on their union. Fix $0<\eta<\Delta/2$. Pick a real smooth mask $f_k$ that vanishes outside $I_k$ and at its edges, lies between zero and one, and equals one at distance at least $\eta$ from the two edges, and with first and second derivatives bounded by constants times $\eta^{-1}$ and $\eta^{-2}$. The meter has a ready state $|0\rangle$ and bin states $|k\rangle$. With $A_k=i(|k\rangle\langle0|-|0\rangle\langle k|)$, use the pulse
$$
 H_{\rm tag}(t)=\dot b(t) V(X),\qquad
 V(x)=\sum_k f_k(x)A_k,\qquad b(0)=0,\quad b(T)=\pi/2 ,
                                                               \tag{1}
$$
where $b$ increases. Disjoint supports give $\|V\|\le1$ and integrated interaction norm at most $\pi/2$, independently of bin count. With the pointer fixed during the pulse, (1) sends the ready state at each $x$ to $\cos(\pi f_k(x)/2)|0\rangle+\sin(\pi f_k(x)/2)|k\rangle$ if $x\in I_k$. This follows by exponentiating each $A_k$. Ignoring the meter outcome preserves every bounded function of $X$ at this read because the selective Kraus operators are multiplication operators satisfying completeness. The [delayed position calculation](selector-differential-clock-delayed-read-disturbance.md) gives the disturbance once free evolution mixes position and momentum.

Uniform time modulo $\Delta$ remains uniform after adding independent $E$. Assigning $X$ to its bin disagrees with the latent bin with probability $\mathbb E\min(1,|E|/\Delta)$. The extra error from the guard regions has probability at most $2\eta/\Delta$. Thus the frozen pulse has total bin error, counting the ready state as an error, bounded by
$$
 e_{\rm tag}\le \mathbb E\min(1,|E|/\Delta)+2\eta/\Delta .
                                                               \tag{2}
$$
This includes positions outside the terminal bins in the original bin-assignment error. Every meter effect commutes with translation of $Q_+$. The same statement holds if the pulse also has separate translation-invariant free propagation of $Q_+$. The meter law is therefore invariant under a shared shift of any size, including during propagation and for each fixed latent time. The interaction is bounded and supported over a finite interval of $X$. Its support extends over the common coordinate. Physically it requires simultaneous access to the two private positions in a device that couples to their difference.

## 2. Required spatial variation and a finite-duration pulse

For a general frozen reader of this type let $H_t(x)$ be its meter Hamiltonian at relative position $x$ and let $\Lambda=\int_0^T\sup_x\|\partial_x H_t(x)\|\,dt$. Assume the meter starts independently of the pointers and that the separate coherent or dephased release slot has $\sup_r\|w_{\rm slot}'(r)\|\le C/h$. The norm difference of the two meter propagators at $x,x'$ is at most $\Lambda|x-x'|$ by Duhamel's formula. Couple the two position laws for latent times $r,r'$ by the same offset $E$. The trace distance of the resulting meters is at most $\Lambda|r-r'|$. It is also bounded by the total variation distance of the position laws, at most $|r-r'|/(\sqrt{2\pi}\,s_{\rm eff})$ for Gaussian $E$. Hence for $\Delta C/h\le1/2$ the bin-boundary argument gives
$$
 e_*\ \ge\ \frac{m-1}{16m}
       \min\{1,\max(s_{\rm eff},\Lambda^{-1})/\Delta\}.           \tag{3}
$$
For this bound pair opposite points at distance $u\le\min(\Delta,\max(s_{\rm eff},\Lambda^{-1}))/8$ on each side of every interior edge. The meter and slot together have trace distance at most $1/2$ for each pair. The sum of their bin errors is at least $1/2$, and the strips do not overlap. Thus a bounded integrated norm can coexist with fine timing, while the available spatial variation must grow so that $\Delta\Lambda\to\infty$ in this frozen class. The masks in (1) give that scale through $\eta=o(\Delta)$. [Helstrom](https://ntrs.nasa.gov/citations/19710027625).

For a pulse of duration $T$ with relative propagation $P_X^2/(2\mu)$, keep the same interaction in (1). Let $U_{\rm f}(t,x)=e^{-ib(t)V(x)}$ denote the frozen pulse. With constants $C_1,C_2$ independent of the number of bins, $\|\partial_x U_{\rm f}\|\le C_1/\eta$ and $\|\partial_x^2 U_{\rm f}\|\le C_2/\eta^2$. Each follows from differentiating the single rotation at $x$ and from the mask derivative bounds. The propagated pulse differs from the frozen one, on a normalized initial pointer state $\psi$ and ready meter, by vector norm at most
$$
 \epsilon_{\rm mot}
 =\frac{T}{2\mu}\left(\|P_X^2\psi\|
          +\frac{2C_1}{\eta}\|P_X\psi\|+\frac{C_2}{\eta^2}\right).
                                                               \tag{4}
$$
To see this, factor out the common-coordinate propagation and use Duhamel with $P_X^2/(2\mu)$ on the frozen solution $U_{\rm f}(t,X)(\psi\otimes|0\rangle)$. The product rule yields (4), and the vector-norm error bounds the total variation of the meter probabilities. The estimate also holds on an ancillary purification of the pointers. Translation of a prepared wavefunction leaves the momentum norms unchanged, so the same estimate applies to a mixture of unknown shifts. For a relative Gaussian of initial width $s$ the two norms are $\sqrt3/(4s^2)$ and $1/(2s)$, respectively. Equations (2) and (4) show that $s_{\rm eff},\eta=o(\Delta)$ and $T(s^{-2}+\eta^{-2})/\mu\to0$ suffice for vanishing bin error at fixed integrated action. The construction uses increasing peak interaction strength as the pulse shrinks.

## 3. What a common-coordinate-local reader can do

Assume instead that an arbitrary bounded reader interaction $H_{\rm loc}(t)$ satisfies
$$
 H_{\rm loc}(t)=H_{\rm loc}(t)\Pi_{W,t},
$$
where $\Pi_{W,t}$ projects onto an interval of common position of half-width $W$. Its center may follow a prescribed trajectory. Let $G=\int\|H_{\rm loc}(t)\|\,dt$. Between and during interactions the uncoupled propagation of the pointer commutes with common translations. Ancillary controls in this uncoupled comparison can use the independent release slot but have no pointer input. The decoder gets those meters and the slot at the end. All couplings that carry private pointer information into these outputs obey the same support rule. An unobserved Gaussian common shift of variance $\nu$ is applied before the read begins.

For every $r$, evolution with the interaction removed leaves the freely propagated common position distribution convolved with the jitter Gaussian. Its probability in any window of width $2W$ is at most $p_W=2\Phi(W/\sqrt{\nu})-1$. Here $\Phi$ is the standard normal distribution function. Apply Duhamel to a purification of the jittered input. If $\Psi_{\rm free}(t)$ is its uncoupled evolution, then
$$
 \|H_{\rm loc}(t)\Psi_{\rm free}(t)\|
   \le \|H_{\rm loc}(t)\|\sqrt{\langle\Psi_{\rm free}(t)|
                               \Pi_{W,t}|\Psi_{\rm free}(t)\rangle}
   \le \|H_{\rm loc}(t)\|\sqrt{p_W}.
$$
Consequently the output states with and without the coupling differ in trace distance by at most $G\sqrt{p_W}$, uniformly in latent time. Success with the coupling removed is at most the slot-only success. For the uniform block and smooth aperture this is at most $1/m+C\Delta/h$ by the [positive variation bound](selector-jitter-reference-finite-aperture.md#3-a-finite-window-can-erase-both-pointers). The localized reader therefore obeys
$$
 p_{\rm correct}\le
     \min\{1,\;1/m+C\Delta/h+G\sqrt{2\Phi(W/\sqrt{\nu})-1}\}.
                                                               \tag{5}
$$
Free spreading, coherent ancillary processing, and translation of the window center are allowed in this estimate. With bounded action and $W/\sqrt{\nu}\to0$ the added timing success tends to zero. The Gaussian factor also gives a necessary action scale of order $(\sqrt{\nu}/W)^{1/2}$ for a fixed improvement when $W/\sqrt{\nu}$ is small. This is a necessary bound for the specified access geometry. The relative meter in (1) works because its coupling reaches the difference even when the common position is outside that window.

## 4. Independent checks

For four bins of width $0.8$, Gaussian relative width $s=0.08$, and guard width $0.09$, I integrated the meter's frozen-rotation probabilities in two ways. I used quintic tapers and split the quadrature at the guard edges. The direct relative success was $0.85093229$ at every tested common jitter width, above the union bound $0.69521154$. For comparison, multiplying the same frozen rotation by a common-coordinate gate of half-width $0.7$ gives these successes on the meter alone. The initial common-coordinate width was $0.15$.

| Common jitter standard deviation | Relative meter | Windowed meter |
|---:|---:|---:|
| 0.2 | 0.850932 | 0.263037 |
| 1 | 0.850932 | 0.253509 |
| 5 | 0.850932 | 0.091597 |
| 20 | 0.850932 | 0.023707 |

I independently evolved the relative pointer and meter by symmetric Fourier splitting with $\mu=1$ in the same units. For durations $T=0.00005,0.0002,0.0004$, the largest tested vector deviations from the frozen pulse were $0.009917,0.039211,0.076222$. The corresponding bounds in (4) were $0.067780,0.271119,0.542239$. Across three prepared times, doubling the time steps from 96 to 192 and the Fourier grid from 4096 to 8192 changed the measured vector deviations by less than $7\times10^{-7}$. The largest measured change of the outcome law at $T=0.0004$ was below $9.1\times10^{-5}$ in total variation. The continuum limits above use the analytic estimates.
