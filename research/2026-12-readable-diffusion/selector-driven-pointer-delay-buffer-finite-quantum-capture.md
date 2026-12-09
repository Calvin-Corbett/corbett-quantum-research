# Finite optical capture changes the parity calibration power

The [coherent-output photon receiver](selector-driven-pointer-delay-buffer-quantum-receiver.md) assumes access to a normalized optical mode in a shrinking terminal window. A fixed cap on the receiver's coupling to that field costs another power of inverse error. A separate readout latency creates an exact error floor if it hides the last part of the clock trajectory.

## Receiver and waiting law

Keep the diagonal pointer, delayed clock of rate $\alpha>0$ per bin, count reports $K_n=J_n+H_{n-1}$, and the fixed vacuum-output response cascade. In bin time the raw field conditional on the sign path is coherent with amplitude $b(t)=\sqrt U Q_r(t)/2$, where $Q_0=S$ and $\dot Q_j=\lambda_j(Q_{j-1}-Q_j)$ for $r$ fixed response stages. Write $P=\prod_j\lambda_j$, with empty product one, and $k=2r+1$.

The receiver collects this field through a passive linear optical network with fresh vacuum or known coherent initial modes. At time $t$ the coupling vector from the raw field has squared norm at most $\kappa$. The reflected or transmitted raw channel is private. Accessible fields can include taps fed through the receiving modes, and the receiver can measure those fields and its stored modes by the deadline. The network settings in a bin may use earlier records and are fixed within that bin apart from the prescribed time dependence. Downstream measurements can be arbitrary quantum measurements. The rate cap is on the interface, with no direct scattering of the raw field into a monitored port. Within the cap one can program the amplitude and phase of the input coupling. This model includes a tunable single receiving oscillator. [Gough, Gohm and Yanagisawa, passive linear quantum networks](https://arxiv.org/abs/0807.2338). [Yamamoto and James, passive optical memory](https://arxiv.org/abs/1403.1698).

For zero latency and target error $\varepsilon$, the optimal mean wait in this class satisfies
$$
 W_\kappa(\varepsilon)
  =\Theta\!\left(\frac{1}{\varepsilon^k\min\{1,\kappa\varepsilon\}}\right).
 \tag{1}
$$
The bounds are uniform for positive caps that can vary with $\varepsilon$; constants depend on the fixed response and clock parameters. With fixed $\kappa>0$, the exponent is $2r+2$. Keeping the unrestricted waiting order $2r+1$ requires $\kappa\varepsilon$ bounded away from zero and that condition suffices.

Suppose the interface is blind during the last $\tau$ of each tested bin, with $0\le\tau\le1/2$, while $K_n$ is available normally at the boundary. Set
$$
 p_\tau=\frac{1-e^{-2\alpha\tau}}2,\qquad
 e_\tau=\frac{\varepsilon-p_\tau}{1-2p_\tau}.
 \tag{2}
$$
For $\varepsilon>p_\tau$ the same law holds with $e_\tau$ in place of $\varepsilon$. At $\varepsilon\le p_\tau$ there is no finite-mean rule achieving the target. The extra conditioning resources in the lower bound do not expose the unreported delayed flips in the blind interval.

## Lower bound with a bounded optical interface

Fix the true history up to the last $s$ of a bin's accessible optical interval and reveal all immediate flips in that bin. The count report does not reveal the fresh delayed flips in the last $s$ of accessible light. Compare any two histories that agree on the revealed prefix. At elapsed time $t$ in that window their difference in raw coherent amplitude is at most $\sqrt U P t^r/r!$. This follows by convolving the difference of the two signs with the positive response kernel; for $r=0$ it is the direct bound. The resulting squared $L^2$ norm is at most $UP^2s^k/[(r!)^2 k]$.

For a general passive interface, let $\ell(t)$ be its raw-field coupling vector and let $A(t)$ be the internal generator. For an input difference $\Delta b$, the displacement difference of internal modes solves $\dot z=A(t)z-\ell(t)\Delta b(t)$. It starts at zero at the revealed prefix. An internal displacement $v$ injected at time $t$ excites a vector in the later accessible tap fields and the final stored modes of norm at most $\|v\|$. This follows from the passive energy identity: the decay of the autonomous internal norm squared is the total emitted flux, including the inaccessible ports. Duhamel's formula and the triangle inequality in the output one-particle space therefore give
$$
 \|\Delta b_{\rm acc}\|_2
     \le \int_0^s \|\ell(t)\|\,|\Delta b(t)|\,dt
     \le\frac{\sqrt{\kappa U}\,P}{r!(r+1)}s^{r+1}.
$$
As a second bound, the total accessible map contracts the raw $L^2$ input difference. In the driven energy identity the internal norm plus all output flux is bounded by the input energy, where the unmonitored raw output includes its direct term. Combining the two inequalities gives
$$
 d_s^2:=\frac{UP^2s^k}{(r!)^2}
       \min\!\left\{\frac1k,\frac{\kappa s}{(r+1)^2}\right\},
 \qquad \|\Delta b_{\rm acc}\|_2^2\le d_s^2 .
 \tag{3}
$$
Coherent vectors can be phased so that their distance is at most the norm of their displacement difference. For any positive effect $E\le I$, the corresponding square roots of probabilities differ by at most $d_s$, by the triangle inequality for $E^{1/2}|\psi\rangle$. Receiver ancillas and earlier quantum memory conditioned on the common past do not change this bound. The finite optical interface is passive on the conditioned coherent fields, even if the subsequent measurement is adaptive or collective.

Let $A_n,B_n$ be the probabilities of a correct and wrong first stop in bin $n$ for the accessible-prefix parity. As in the [unrestricted-output proof](selector-driven-pointer-delay-buffer-quantum-receiver.md#a-bound-for-every-quantum-receiver), the smaller remaining parity probability is $m(s)=(1-e^{-2\alpha s})/2$. Comparing the postselected probabilities in the two parities and averaging over the common prefix gives
$$
 B_n\ge m(s)\left(\sqrt{A_n}-\sqrt2 d_s\right)_+^2.
 \tag{4}
$$
For completeness, for each guess separately and fixed prefix the square root of its acceptance probability on an opposite path is at least the square root of the conditional correct-stop mass for that guess minus $d_s$. Taking the $L^2$ norm over the two guesses and the prefixes gives (4).

Take $N=\lceil4W\rceil$ for a rule of finite mean wait $W$. A prefix error at most $e\le1/4$ implies $\sum_{n\le N}A_n\ge1/2$. Applying the same $L^2$ reverse triangle inequality across the $N$ bins gives
$$
 e\ \ge\ m(s)\left(\frac1{\sqrt2}-\sqrt{2N}\,d_s\right)_+^2.
$$
Choose $s$ proportional to $e$ so $m(s)\ge8e$; this fits inside the accessible interval for small enough $e$. It follows that $Nd_s^2$ is bounded below by a positive constant. Using (3) proves the lower side of (1) uniformly in $\kappa$. Equation (4) also rules out a finite conclusive exact read of the accessible-prefix parity by taking $s$ sufficiently small whenever $A_n>0$.

## Attainment with one receiving oscillator

In the last $s$ of accessible light, choose a normalized real temporal mode $f_s$ from the [positive occupation-weight construction](selector-driven-pointer-delay-buffer-multiphoton-mixedness.md#a-temporal-mode-with-bounded-amplitude-on-every-flip-path). This removes all unknown homogeneous transients. It gives a coherent amplitude $\pm a_s$ on a constant sign with $a_s^2\asymp s^k$, and $|\beta_s|\le a_s$ on every sign path. If $w_s$ is the rescaled beta density on this window and $L=\prod_j(\partial_t+\lambda_j)$, the mode is proportional to $L^\dagger w_s$. The fixed polynomial and rate assumptions give $\|f_s\|_\infty\le C_f s^{-1/2}$.

A vacuum oscillator can store a fraction $\xi$ of the mode energy exactly by taking input power coupling
$$
 K(t)=\frac{\xi |f_s(t)|^2}
             {1-\xi\int_t^s |f_s(v)|^2\,dv},
 \tag{5}
$$
and choosing the phase of the coupling so the signed coefficient has the phase of $f_s$. Solving the scalar oscillator equation gives final signal coefficient $\sqrt\xi f_s(t)$ for the input at time $t$. The unused part is vacuum. Taking $\xi=\min\{1/2,\kappa s/(2 C_f^2)\}$ makes $K(t)\le\kappa$ and $\xi\asymp\min\{1,\kappa s\}$. The uncapped exact-pulse formula is the same input-output construction used for shaped photon absorption. The partial energy capture here keeps the denominator away from zero at the initial time. [Nurdin, James and Yamamoto, tunable absorption of arbitrary temporal wave packets](https://arxiv.org/abs/1609.05643).

Perform the two-arm displaced photon test on the stored mode with displacements calibrated at amplitudes $\pm\sqrt\xi\,a_s$. With no flip its acceptance probability is $1-e^{-2\xi a_s^2}\asymp\xi s^k$, and its accepted sign is correct. For any flip path the chance of acceptance is also $O(\xi s^k)$, from the bound on the mode amplitude. On candidate bins with $K_n=0$, delayed flips in the window have probability $O(\alpha s)$. Thus the accepted accessible-prefix sign error is $O(s)$.

The [sign-reference training](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-sign-reference-from-detections-before-the-trigger) uses earlier even bins and a fixed response-compensated smooth mode inside the first half of the bin. It fits before any cutoff $\tau\le1/2$. The same oscillator stores a fraction of order $\min\{1,\kappa\}$ of that fixed mode, and a homodyne measurement of the stored oscillator gives the required sign estimate with Gaussian variance of order $1/\min\{1,\kappa\}$ after rescaling. Uniform boundedness of the occupation part gives reference error $o(e)$ in $O(\log(1/e)/\min\{1,\kappa\})$ training bins. This is negligible compared with (1) at target prefix error $e$. Test alternate bins with $K_n=0$, choose $s$ a sufficiently small constant times $e$, and use the sign reference and the public running parity to infer the accessible-prefix parity. The no-flip acceptance bound gives mean wait of order $1/(\xi s^k)$, proving attainment.

## Effect of an inaccessible terminal interval

The hidden count in the last $\tau$ is independent of the optical field already accessible at the cutoff, of $K_n$, and of the private receiver outcomes and stopping decision. Its odd-parity probability is $p_\tau$. Thus for each accepted bin the error on the parity at the decision boundary equals
$$
 p_\tau+(1-2p_\tau)e
$$
when the error on the parity at the optical cutoff is $e$. This identity also holds after averaging over the selected bin. The public running sign identity can be used at the cutoff when $K_n=0$, since there are no same-bin immediate flips on those candidates. For the lower bound on all rules, revealing the immediate path within the candidate bin still leaves the delayed blind count independent. Solving for the permitted prefix error gives (2). If the target equals $p_\tau$, the prefix parity would need an exact conclusive decision, excluded by (4) at every positive accessible duration here. A small blind interval costs $p_\tau\sim\alpha\tau$ irrespective of the capture rate.

## Best no-flip amplitude for one weakly coupled mode

At $\kappa s\to0$, there is also a sharp amplitude constant for a single receiving oscillator whose stored mode exactly eliminates the unknown transient. The largest absolute no-flip coherent amplitude in that class is
$$
 a_{\rm cap}
  \sim \frac{\sqrt U\,P}{2r!\,4^r}\sqrt\kappa\,s^{r+1}.
 \tag{6}
$$
The statement concerns mode amplitude. It does not specify an optimal waiting prefactor.

A captured impulse response $g(t)$ to the scalar oscillator has $|g(t)|\le\sqrt\kappa$. In rescaled time $x=t/s$ the transient space tends to the polynomials of degree less than $r$: normalized fundamental solutions with specified derivatives at zero satisfy $s^{-j}v_j(sx)\to x^j/j!$ uniformly. The constant input response after subtracting the homogeneous solution with the same initial traces has leading term $Ps^r x^r/r!$. The leading optimization for $g(sx)/\sqrt\kappa$ is therefore
$$
 \sup\left\{\int_0^1 q(x)x^r\,dx:
     |q|\le1,\ \int_0^1q(x)x^j\,dx=0\ (0\le j<r)\right\}=4^{-r}.
$$
For complex profiles a phase rotation and the real part suffice. The sign of the shifted second-kind Chebyshev polynomial $U_r(2x-1)$ supplies the optimum. It is orthogonal in this sign sense to lower powers: under $2x-1=\cos\theta$, the sign becomes the sign of $\sin[(r+1)\theta]$, whose sine harmonics are all multiples of $r+1$, while a lower polynomial times $\sin\theta$ uses only frequencies at most $r$. The monic shifted polynomial has $L^1(0,1)$ norm $4^{-r}$ by integrating $|\sin[(r+1)\theta]|/2$. Subtracting its lower powers gives the matching upper bound. [Foucart and Lasserre, minimum-$L^1$ monic Chebyshev polynomials](https://foucart.github.io/publi/ChebPolyFGS_v4.pdf).

For the exact finite-$s$ constraints one can subtract the projection of this sign profile onto the rescaled homogeneous basis. Its uniform size is $O(s)$ since the basis Gram matrix is uniformly invertible and the limiting moments vanish. Rescaling by $1+O(s)$ retains $|q_s|\le1$ while enforcing the exact moments. Conversely the exact moments imply the lower polynomial moments are $O(s)$, giving the same leading upper bound. To realize the corrected profile, use the captured kernel $g(sx)=\sqrt{\kappa(1-\kappa s)}\,q_s(x)$ for small $\kappa s$. The oscillator formula with $K(t)=|g(t)|^2/[1-\int_t^s|g(v)|^2dv]$ yields this kernel and obeys the cap. This proves (6), including $r=0$ with no transient constraints.

## Independent checks

Numerical integration of the controlled oscillator checked (5) for a two-stage cascade and for a separate nonpolynomial test wave. At $s=0.0025$ and $\kappa=2$, the programmed capture fraction was $0.000500000857$ and the peak rate was $1.00050025$. At the same window and $\kappa=2000$, the fraction was $0.5$ and the peak rate was $1999.99657$. The final amplitudes matched the intended optical-mode integrals to ten reported digits in both cases.

A separate bounded linear program on a midpoint grid imposed the actual exponential-polynomial transient constraints. The following are normalized no-flip integrals at equal stage rates $2.4$ and $s=0.0025$, with the factor $Ps^r/r!$ divided out.

| Stages $r$ | Normalized integral | Limit $4^{-r}$ |
|---:|---:|---:|
| 1 | 0.249999602 | 0.250000000 |
| 2 | 0.062499926 | 0.062500000 |
| 3 | 0.015624979 | 0.015625000 |
| 4 | 0.003906263 | 0.003906250 |

For $\alpha=0.6$ and $\tau=0.04$, the blind-interval error floor is $0.023433106$. A target of $0.03$ then allows an accessible-prefix error of only $0.006889792$.
