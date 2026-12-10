# When an unobserved shift erases private clock resolution

An unobserved Gaussian shift of the private pointer imposes a resolution limit even when the release slots remain coherent. In the smooth periodic detector, reliable bin readout requires both the pointer's intrinsic width and the standard deviation of the shift to be small compared with the bin width. In the opposite, fine-bin regime, a slot-resolved position reader retains a calculable fraction of the pure-pointer quantum timing gain. When the unobserved shift dominates, the leading coefficient is the same for any optimal receiver of the dephased slot and the noisy pointer.

This extends the [quantum timing bound](selector-quantum-timing-resolution-bound.md) and [periodic private receiver](selector-periodic-release-slot-coherence-gain.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The jitter model is a random displacement along the readout quadrature with the displacement value withheld from the receiver. A subsequent [shared-reference calculation](selector-jitter-reference-momentum-threshold.md) gives the resolution threshold when the receiver can also observe a pointer affected by the same jitter. Random displacements are standard additive noise channels. [Holevo and Werner](https://doi.org/10.1103/PhysRevA.63.032312).

## 1. The condition for high-fidelity bins

Let $r$ be the latent time and $h$ the release spacing. After the known slot-dependent calibration has been undone, the state of the coherent slot and pointer has the product form
$$
 |w(r)\rangle\langle w(r)|\otimes\rho_r,\qquad
 \rho_r=\int g_\tau(y-r)\,|\phi_y\rangle\langle\phi_y|\,dy .
$$
Here $g_\tau$ is a centered Gaussian density of standard deviation $\tau$, $\phi_y$ is the translated pure Gaussian pointer of position width $\sigma$, and $\rho_r=|\phi_r\rangle\langle\phi_r|$ at $\tau=0$. Dephasing or partially dephasing the slot is a channel on this state. At fixed smooth normalized aperture, $\|w'(r)\|\le C/h$ for a fixed $C$. More generally the estimates below need $\Delta\sup_r\|w'(r)\|\to0$, where $\Delta$ is the physical target bin width.

Consider a uniform time on a block of $N\ge2$ complete consecutive bins. Write $M=\max(\sigma,\tau)$. The minimum average bin error $e_*$ of any private quantum receiver obeys, when $\Delta\sup_r\|w'(r)\|\le1/2$,
$$
 \frac{N-1}{8N}\min\{1,M/\Delta\}
       \le e_*
       \le \mathbb E\min\{1,|\xi|/\Delta\},
 \qquad \xi\sim{\cal N}(0,\sigma^2+\tau^2).                    \tag{1}
$$
The upper bound follows by measuring the calibrated pointer position and using its bin. For each displacement $\xi$, the proportion of a bin shifted into an incorrect bin is $\min\{1,|\xi|/\Delta\}$.

For the lower bound, the trace distance between two pointer states is bounded by the distance of the underlying pure translations, at most $|r-r'|/(2\sigma)$, since the jitter channel is contractive. It is also bounded by the total variation of the two shifted $g_\tau$ distributions, at most $|r-r'|/(\sqrt{2\pi}\tau)$ for $\tau>0$. The latter follows by first revealing $y$ and then preparing $\phi_y$, which cannot improve distinguishability. The slot contributes at most $|r-r'|\sup_r\|w'(r)\|$ to trace distance by the product-state triangle inequality. Pair points a distance $u$ on opposite sides of each interior bin edge for $0<u<\min(\Delta,M)/4$. Their separation is at most both $M/2$ and $\Delta/2$. Using the tighter of the two pointer bounds, plus the slot bound, gives total trace distance at most $1/2$. The sum of bin errors at each pair is therefore at least $1/2$ by binary discrimination. The paired strips are disjoint and integrating them with the uniform prior gives (1). The same lower bound holds after any fixed slot-dephasing channel. [Helstrom](https://ntrs.nasa.gov/citations/19710027625).

The upper bound is at most $\sqrt{2/\pi}\sqrt{\sigma^2+\tau^2}/\Delta$. Thus $e_*\to0$ in this regime exactly when $M/\Delta\to0$. The shift width is an independent requirement on high-fidelity timing even with access to the coherent private slot.

## 2. The exact coefficient of a slot and position reader

For the fine-bin problem let $s$ be the effective position width in units of $h$ and $v=1/(2s)$. Measure the slot label and subtract its known center from the pointer observation. The period-one conditional likelihood for a given slot is $\cos^2\vartheta(|x|)g_s(y-x)$, with $|x|\le1$ measured from that slot center. Here $\vartheta$ is the monotone symmetric transfer angle and $\vartheta(0)=0$. Optimizing the posterior bin at each observed $y$ and taking the fine-bin limit gives the bulk coefficient
$$
 C(s)=\int_{\mathbb R}\max_{|x|\le1}
               \{\cos^2\vartheta(|x|)g_s(y-x)\}\,dy.
                                                               \tag{2}
$$
To see the limit, the best posterior bin contributes the largest likelihood integral over a bin. With the bin width divided out, the largest bin average converges to the maximum of the continuous likelihood. The pointwise convergence is uniform over the relative grid offsets by continuity on the compact time interval. For each slot, the supremum has the integrable upper bound $\sup_{|x|\le1}g_s(y-x)$, permitting the limit under the integral. Translation symmetry gives this result per period, with end-of-block slots disappearing from the bulk coefficient.

For $Z$ standard normal, put $F(u)=\max_{0\le x\le1}\{2ux-\vartheta(x)^2\}$. Equation (2) has the useful uniform expansion
$$
 C(s)=1+\mathbb E F(v|Z|)+O(v^2)\qquad (v\downarrow0).
                                                               \tag{3}
$$
Factoring $g_s(y)$ from (2) and using reflection gives the exponential of the maximum of $2v|Z|x-2v^2x^2+2\log\cos\vartheta(x)$. That maximum lies between zero and $F(v|Z|)$, using $2\log\cos\theta\le-\theta^2$. At a maximizer of $F(v|Z|)$, $\vartheta(x)^2\le2v|Z|$. For $2v|Z|\le1/4$, evaluating the logarithmic maximum there gives an error at most $2v^2+O(v^2 Z^2)$, using the quartic remainder in $2\log\cos\theta$. Exponentiating introduces another $O(v^2 Z^2)$ on that region. The omitted Gaussian tails are bounded by integrating $e^{2v|Z|}$ on $2v|Z|>1/4$ and are smaller than every fixed power of $v$. The estimate (3) follows with constants independent of the taper in this class.

For $\vartheta(x)\sim A x^p$ near zero, $p>2$, write
$$
 m=\frac{2p}{2p-1},\qquad
 K=(2-1/p)(pA^2)^{-1/(2p-1)}.
$$
Positivity of the angle away from zero and the small-$x$ maximization give $F(u)\sim K u^m$, and $F(u)\le C_0 u^m$ globally by combining this asymptotic with $F(u)\le2u$. Then
$$
 C(s)=1+K\,\mathbb E|Z|^m\,v^m+o(v^m),\qquad
 \mathbb E|Z|^m=\frac{2^{m/2}\Gamma((m+1)/2)}{\sqrt{\pi}}.
                                                               \tag{4}
$$
For comparison a [pure quantum pointer and a dephased slot](selector-broad-pointer-slot-scaling.md#1-the-asymptotic-statement) give $1+Kv^m+o(v^m)$ at the same intrinsic width. The position reader attains the fraction $\mathbb E|Z|^m$ of this improvement, strictly below one by concavity of $t^{m/2}$. For the quintic taper ($p=3$, $A=5\pi$), the fraction is $0.81354904$ and the position coefficient of $v^{6/5}$ is $0.36170981$.

There is a corresponding formula for the [held smooth taper](selector-held-slot-short-switch-scaling.md). If $a$ is its hold half-width, $w=1-2a$ is its fixed switching fraction, $\eta=vw$ and $L=\log(1/\eta)$, (3) and the flat-ramp scalar asymptotic give
$$
 C(s)=1+2av\mu+
 \frac{4\eta\mu}{L}
 \left[1-\frac{2\log L+c_1+1-\kappa}{L}+o(L^{-1})\right],
 \quad
 \mu=\sqrt{2/\pi},\quad c_1=2+\log(\pi^2/16),\quad
 \kappa=\frac{\log 2-\gamma_{\rm E}}{2}.
                                                               \tag{5}
$$
Indeed, $F(vz)=2avz+\Phi_1(\eta z)$ for small $vz$, where $\Phi_1$ is the switch-only scalar maximum. Its logarithmic denominator is $L-\log z$. Expanding on $e^{-L/2}\le z\le e^{L/2}$ and averaging introduces $\mathbb E[|Z|\log|Z|]/\mu=\kappa$ at second order. All remainders integrate by the finite moments of $|Z|\,|\log|Z||^j$ for fixed $j$. The excluded small-$z$ region contributes $O(\eta e^{-L})$ by $0\le\Phi_1(\eta z)\le 2\eta z$, and the large-$z$ tail is smaller. Thus even the leading hold contribution loses the fraction $1-\mu$ on changing from quantum reception to position readout. The expansion uses a fixed hold and switch fraction; the $O(v^2)$ remainder in (3) is then smaller than $\eta/L^2$.

## 3. A bound on every receiver of the dephased slot and the noisy pointer

Let $f_{\rm jit}(\sigma,\tau)$ be the optimal fine-bin coefficient when the receiver has the dephased slot and the mixed pointer $\rho_r$. For $\tau>0$,
$$
 C\bigl(\sqrt{\sigma^2+\tau^2}/h\bigr)
      \le f_{\rm jit}(\sigma,\tau)
      \le C(\tau/h).                                           \tag{6}
$$
The lower bound is realized by position measurement. For the upper bound, supply the noisy classical shift $y$ to the receiver along with the release slot. The quantum pointer conditional on $y$ is $\phi_y$, independent of the latent time. Every POVM on the mixed pointer therefore induces a randomized decision rule on $(y,\mathrm{slot})$. Optimizing the latter is exactly the problem in (2) with width $\tau/h$. This proof applies at every bin width before the fine-bin limit. The pure-pointer quantum coefficient at width $\sigma$ is another upper bound by channel contractivity.

When $\tau/\sigma\to\infty$ and $\tau/h\to\infty$, the two excesses above one in (6) are asymptotically equal for a power-onset taper. In particular for the quintic ramp,
$$
 f_{\rm jit}(\sigma,\tau)-1\sim
       0.3617098061\,[h/(2\tau)]^{6/5}.
$$
This identifies the leading all-POVM limit for a noise-dominated private clock with a classical release label. The finite-bin obstruction in §1 allows arbitrary coherent access to the slot.

## 4. Independent numerical checks

I integrated the exact Gaussian likelihood envelope in (2) after solving for its maximizing offset at each quadrature point. For the quintic taper the excesses divided by $K v^{6/5}$ at $v=2^{-6},2^{-16},2^{-28}$ were $0.883849$, $0.828817$ and $0.816347$, approaching the value $0.813549$ in (4). Doubling the Gaussian quadrature nodes from 48 to 96 per integration panel shifted these ratios by less than $2\times10^{-15}$.

For the flat taper with $a=1/4$, the normalized excess above $1+2av\mu$ in units of $4\eta\mu/L$ was $0.761864$, $0.911899$ and $0.971540$ at $L=32,128,512$. I separately evaluated the scalar expression using logarithmic root solves to avoid underflow. This reproduced the normalized value at $L=512$ and gave second-order residuals $0.280918$, $0.136722$ and $0.084294$ at $L=1024,4096,16384$, trending toward $\kappa=0.057966$ in (5). The residual here is $L$ times the normalized excess minus $L$, plus $2\log L+c_1+1$.

As a separate mixed-state check, I projected the jittered Gaussian onto 12 and 16 Hermite modes, integrated the random shifts by Gauss–Hermite quadrature, and tested the finite discrimination problem on 33 latent offsets for the quintic slot with $\sigma/h=\tau/h=8$. The feasible projected receiver and padded trace majorant at 12 modes gave approximately $[1.010007190,1.010007199]$. The analogous 16-mode bracket was approximately $[1.010007579,1.010007614]$. Both sat between the corresponding sampled position value $1.009218210$ and revealed-shift value $1.014206862$. These are checks on the sampled, compressed problems. The continuum receiver bounds use the exact comparison (6).
