# A record-conditioned hold that breaks the ray approximation

The ray approximation for the finite Schrödinger detector can fail uniformly below the $L^{3/4}$ radius scale, even when $R_L/\sqrt L\to\infty$. A detector first reads a scanning qubit to select a narrow velocity interval. It then follows that interval and applies a local force pulse whose net impulse is zero. The kinetic term accumulates a relative meter phase of order one. The independent-ray model predicts zero phase. The difference survives in the final binary mark after the steering record is discarded.

## Model and claim

Use the [position-diagonal neutral detector on the Schrödinger line](selector-finite-radius-feedback.md). Set mass and speed cap to one, choose a fixed log-age deadline $\log 3$, and take any fixed peak coefficient $\kappa>0$. Suppose
$$
R=R_L,\qquad R/\sqrt L\longrightarrow\infty,\qquad
R/L^{3/4}\le C_*<\infty .
$$
There is a fixed smooth occupied velocity amplitude $a$ supported in a compact positive band strictly below speed one, and a family of admissible classical feedback protocols, for which the microscopic and ray mark probabilities on the occupied input differ by a positive constant in the limit. All interactions have zero vacuum generator, peak norm at most $\kappa/R$, and first two spatial derivative bounds of order $R^{-2}$ and $R^{-3}$. The one-particle wavefunction never leaves the occupied sector. This supplies a converse on the radius scale for uniform comparison over protocols and complements the [large-radius upper bound](selector-finite-radius-feedback.md).

## Scanning into narrow velocity intervals

Write $s=t/L$, $\tau=L+t$ and $\epsilon=R/L$. Choose $a\in C_c^\infty((0,1/2))$ normalized and positive on a neighborhood of $[1/4,3/10]$. While no click has occurred, follow the fastest path $x(t)=t$. Pick centers $v_j$ in this interval spaced by $\epsilon$. At $t_j=Lv_j/(1-v_j)$ the detector center meets the ray $v_j$. Apply a meter rotation over $|t-t_j|\le R/16$. Its generator is
$$
\frac{\eta}{R}\,h\!\left(\frac{t-t_j}{R}\right)
 \chi\!\left(\frac{x/\tau-v_j}{\epsilon}\right)Y ,
$$
where $Y$ is a qubit Pauli matrix, $h$ is nonnegative, smooth and supported in $[-1/16,1/16]$, and $\chi$ is smooth, equals one near zero and is supported in $[-1/16,1/16]$. Take both cutoffs bounded by one and choose $\eta\le\kappa$ with rotation angle $\theta=\eta\int h$ strictly between zero and $\pi/2$. The support stays inside the actual tube since $\tau\le 2L$ and the displacement from the center ray during a pulse is at most $R/16$. The pulses are disjoint in time and the velocity windows are disjoint.

At the end of each pulse measure the scanning qubit in its computational basis. Declare a click on result one. On result zero use a fresh qubit in state zero for the next pulse. In the ray model the first-click state in branch $j$, up to a fixed phase, is
$$
a_j(v)=a(v)\sin\!\left(\theta\chi((v-v_j)/\epsilon)\right).
$$
Earlier pulses are zero on that window. The total click weight $p_L=\sum_j\|a_j\|_2^2$ tends by a Riemann sum to
$$
p_*=\int_{1/4}^{3/10}|a(v)|^2\,dv
       \int_{\mathbb R}\sin^2(\theta\chi(z))\,dz>0.
$$

After a click, stop applying scan pulses. The detector is ahead of the selected ray by $O(R)$ at the click. Pausing for $O(R)$ lets that ray catch up. Then follow $x(t)=\tau v_j$ until the common start of the hold at $t=L$. These moves obey the speed cap. The no-click branch waits with coupling off once all scan pulses have finished.

The microscopic scan output at $t=L$ is close in norm to the ray output with all histories retained. To apply the [contact-time comparison](selector-contact-time-ray-comparison.md#derivatives-controlled-by-contact-on-each-history), use the straight path $x(t)=t$ on every branch during the scan comparison. Only the unclicked branch uses a coupling, so this change in the bookkeeping path does not change any of the microscopic or ray maps before the hold. At time $L$ all the active scan rays have had $O(R)$ contact with the straight tube. More generally the straight path has a slope bounded away from zero in log-age ray coordinates during this finite horizon, so the contact estimate is uniform. The comparison error including the free chirp is $O(L/R^2+1/L)$. The scanner time and tube margin are fixed independently of the number of scan steps.

## A local force pulse with a surviving phase

Consider a clicked branch and initialize a second meter in $(|0\rangle+|1\rangle)/\sqrt2$. In the hold interval $1\le s\le2$, couple only to its state one. Choose a real smooth function $K(s)$ supported in $(1,2)$, with
$$
K\not\equiv0,\qquad \int_1^2\frac{K(s)}{(1+s)^2}\,ds=0 .
$$
Two disjoint smooth bumps of opposite sign with matched weighted area suffice. Use $k=K'$, choose a fixed $\lambda_0>0$, and set $\lambda_L=\lambda_0 R^2/L^{3/2}$. On arm one the occupied interaction is
$$
V_j(t,x)=\frac{\lambda_L}{R^2}\frac{k(s)}{1+s}
 (x-\tau v_j)\,\zeta((x-\tau v_j)/R),
$$
where $\zeta$ is a smooth cutoff supported in $[-1,1]$ and equal to one on $[-1/2,1/2]$. Arm zero and the vacuum use zero potential. Since $\lambda_L\le \lambda_0 C_*^2$, a fixed sufficiently small $\lambda_0$ fits the peak and spatial derivative bounds on every history. On the support of $a_j$ the cutoff is one for the entire hold. The remaining velocity-linear potential integrates to zero there because $K(1)=K(2)=0$. Thus the ray model returns the meter to its initial plus state.

For the microscopic comparison first remove $\zeta$. In the [exact velocity equation](selector-finite-radius-feedback.md#uniform-comparison-in-velocity-coordinates), write $P=-i\partial_v$. The linear force term is $F'(t)(v-v_j)$ with $F(t)=\lambda_0\sqrt L\,K(s)$. Multiplying by $e^{-iF(t)(v-v_j)}$ in the velocity representation moves the kinetic generator to $(P-F(t))^2/(2\tau^2)$. Its components commute at different times. The solution on arm one is
$$
e^{-iF(t)(v-v_j)}e^{-i A(t)P^2+i B(t)P-i C(t)}a_j,\qquad
 A(t)=\int_L^t\frac{du}{2(L+u)^2},\quad
 B(t)=\int_L^t\frac{F(u)}{(L+u)^2}\,du,\quad
 C(t)=\int_L^t\frac{F(u)^2}{2(L+u)^2}\,du .
$$
This is the linear-force propagator factorization, in this case with a time-dependent kinetic coefficient. For the corresponding Stark factorization see [Kawamoto](https://arxiv.org/abs/1705.09514) and for a related force-dependent interferometer phase see [Zimmermann et al.](https://arxiv.org/abs/1609.02337).

At $t=2L$, both $F$ and $B$ vanish by construction. Arm zero is $e^{-iA(2L)P^2}a_j$, while arm one differs just by the phase $e^{-iC_{\rm h}}$, with
$$
C_{\rm h}=\frac{\lambda_0^2}{2}\int_1^2\frac{K(s)^2}{(1+s)^2}\,ds .
$$
Choose the positive $\lambda_0$ small enough that $0<C_{\rm h}\le\pi$. The phase is independent of $L$ and of which ray was selected.

## Restoring the tube cutoff

The finite-width localization error tends to zero on the whole clicked output. To see this, rescale each clicked wavefunction using $z=(v-v_j)/\epsilon$ and $b_j(z)=\sqrt\epsilon\,a_j(v_j+\epsilon z)$. Each $b_j$ is supported on $|z|\le1/16$. Its derivatives of every fixed order have norm $O(\sqrt\epsilon)$ uniformly in $j$, and the same is true after multiplication by $z$.

In the rescaled coordinate the translation in the linear-force solution has size $O(|B(t)|/\epsilon)=O(\sqrt L/R)=o(1)$. The dispersive time is $A(t)/\epsilon^2=O(\sigma_L)$ with $\sigma_L=L/R^2\to0$. The unpropagated translated bump stays strictly within the cutoff core. In fact the exceptional region where $\zeta((1+s)z)\ne1$ satisfies $|z|>1/6$. The weighted norm of the propagated bump there is $O(\sigma_L\sqrt\epsilon)$, with weight $1+|z|$. For a direct bound subtract the unpropagated bump and write the difference as the integral of $e^{-iuP_z^2}P_z^2b_j$ for $0\le u\le A(t)/\epsilon^2$. The identity $z e^{-iuP_z^2}=e^{-iuP_z^2}(z+2uP_z)$ bounds that weighted norm using the second and third derivatives of $b_j$. Translation and multiplication by the force phase keep the bound after a constant factor.

The difference between the cutoff and linear potentials on this tail is bounded by a factor $O(\lambda_L/R)$ times the weighted norm. The click records are orthogonal, and there are $O(1/\epsilon)$ of them, so their combined tail bound is $O(\sigma_L)$. Duhamel over the length-$L$ hold gives a norm discrepancy of order
$$
\frac{\lambda_L L}{R}\,\sigma_L=O(\sqrt L/R)=o(1).
$$
The microscopic state at the start of the hold may be replaced by the ray scanner state in this argument at its already established norm error, since the subsequent branched evolution is an isometry.

## The observable separation

Output mark one on a clicked branch precisely when the second meter is found in the minus state. On a branch without a scan click output zero. The ray one probability is exactly zero. The microscopic probability tends to $p_*\sin^2(C_{\rm h}/2)>0$. Testing this outcome on the occupied input gives at least this separation in the limiting half-diamond distance between the marked channels. Apparatus records need only store the selected scan window internally. The readout survives discarding that window.

The result identifies an effect of steering specifically on the approximation: a scan tags narrow rays before the long conditional holds, and a coherent meter then records the kinetic phase within each held ray. The scan itself reveals velocity. In this radius regime, the [returned-wavepacket comparison](selector-returned-packet-deadline.md) proves that the high-fidelity deadline remains the same as for a prescribed sweep.

Standalone split-step checks with a phase of $\pi$ gave a conditional one probability of $0.9890$ at $R/\sqrt L=8$ and $0.99999996$ at $R/\sqrt L=16$. A separate Riemann sum check recovered the aggregate scan weight when the velocity grid was refined. The branchwise comparison and the positive total mark gap follow from the analytic estimates above.
