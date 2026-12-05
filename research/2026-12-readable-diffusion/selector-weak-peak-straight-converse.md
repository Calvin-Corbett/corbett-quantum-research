# The cube-root peak scale for a straight driven detector

A fixed-radius detector sweeping at constant speed cannot achieve vanishing full readout error with peak $\kappa_L=o(L^{-1/3})$. The bound allows arbitrary time-dependent meter couplings and classical feedback on the controls while the trajectory is fixed. Combined with the [driven construction](selector-driven-shrinking-peak.md), this gives the sharp exponent $1/3$ for straight sweeps. The proof also controls record-conditioned paths with a limited number of straight legs.

## Model and bounds

Use the free spatial Schrödinger bath, a fixed radius $R$, a fixed normalized smooth seed $w$ with velocity support compact in $(0,b)$, and observation time $T_L=(\Gamma-1)L$. In particular $w\in L^1$. As in the [neutral model](selector-finite-radius-feedback.md#microscopic-model-and-result), the difference from vacuum coupling is a bounded position multiplier supported inside the detector tube. Its norm is at most $2\kappa/R$ in the balanced case and $\kappa/R$ in the stationary-vacuum case. Apparatus record operations are bath-independent. Couplings and the sizes of the meter and record tree may vary with age.

Let $N_L$ bound the number of straight legs on every history of a piecewise affine detector. The changes of speed can be conditioned on records, and different histories can change speed at different times. At fixed $R$, for small $\kappa=\kappa_L$, the full half-diamond error obeys
$$
\Delta_L\ge \frac12\left[1-C\left(\sqrt{\kappa N_L}
                                      +\sqrt{L\kappa^3}\right)\right]_+ .
\tag{1}
$$
The constant depends on the fixed seed, mass, radius and deadline. In particular, when $\kappa N_L\to0$ and $L\kappa^3\to0$ the label alone becomes asymptotically uninformative, and the full error has lower limit at least $1/2$. For a single straight path at speed $b$, the $\sqrt\kappa$ term in (1) can be replaced by $\kappa$. The driven upper construction uses that path and succeeds if $\kappa_L L^{1/3}\to\infty$ with strict geometric time slack. These results do not determine the error at every fixed scaled peak $\kappa_L L^{1/3}$.

## A free spatial estimate in a straight detector frame

In the Galilean frame of a straight leg the free generator is $H_0=P^2/(2m)$ and the active detector tube is the fixed interval $[-R,R]$. Write $W$ for multiplication by its indicator. Use an even smooth Fourier multiplier $\zeta_\delta(P)$ with $\zeta_\delta(p)=\zeta(p/\delta)$, $\zeta=0$ on $|p|\le1$, $\zeta=1$ on $|p|\ge2$, and $0\le\zeta\le1$. For $0<\delta\le1$,
$$
\begin{aligned}
\|W(1-\zeta_\delta(P))\|_{2\to2}&\le C\sqrt{\delta},\\
\|W e^{-itH_0}\zeta_\delta(P)u\|_{L^2(\mathbb R_t;L^2_x)}&\le C\delta^{-1/2}\|u\|_2,\\
\left\|W\int_0^t e^{-i(t-s)H_0}\zeta_\delta(P)W f(s)\,ds\right\|_{L^2(0,T;L^2_x)}
   &\le \frac C\delta\|f\|_{L^2(0,T;L^2_x)} .
\end{aligned}
\tag{2}
$$
The first estimate follows from the squared Hilbert–Schmidt norm of the spatial window followed by a multiplier supported in a momentum interval of width $O(\delta)$. For the second, apply time Plancherel separately to positive and negative momenta at each position. The Jacobian is $m/|p|$ on each sign and is bounded by $m/\delta$ on the high-frequency support. Integrate over the window and add the two sign estimates. All three inequalities tensor with the identity on the meter. For the relation between the uniform resolvent and the retarded estimate in the last line, see [D'Ancona's treatment of supersmoothing](https://arxiv.org/abs/1403.2537).

Here the needed uniform resolvent bound has a direct proof. The kernel before applying both windows is
$$
\frac{1}{2\pi}\int_{\mathbb R}
 \frac{e^{ip(x-y)}\zeta(p/\delta)}{p^2/(2m)-E-i\sigma}\,dp,\qquad \sigma>0.
$$
For $E\le0$ it is absolutely bounded by $C/\delta$ using the high-momentum support. For $E>0$ let $p_0=\sqrt{2mE}$. Subtract and add $\zeta(p_0/\delta)$ in the numerator. The term with constant numerator is a multiple of the full resolvent whose kernel has modulus at most $m/|\sqrt{2m(E+i\sigma)}|$. Its coefficient vanishes at $p_0\le\delta$. In the remainder, the even cutoff cancels the real poles at $p=\pm p_0$. Scaling the integral gives the absolute bound
$$
\frac C\delta \int_0^\infty
 \frac{|\zeta(q)-\zeta(a)|}{|q^2-a^2|}\,dq,\qquad a=p_0/\delta.
$$
This integral is uniformly bounded. For $a\le1/2$ or $a\ge3$ the cutoff separates its variation from the pole. For $1/2\le a\le3$ the Lipschitz bound cancels $|q-a|$ on a fixed compact interval, and the exterior tail is integrable. With both windows the kernel bound gives operator norm at most $C/\delta$. Apply time Plancherel to the exponentially damped retarded propagator with input extended by zero. Removing the damping on any finite time interval proves the last line of (2).

## Controlling residence with time-dependent coupling

First consider a single straight tube. Purify any apparatus records by retaining their registers and implement their common operations by meter unitaries on an enlarged space. Remove the apparatus-only evolution used on vacuum, including those record isometries, in a common meter frame. The physical occupied state now satisfies
$$
i\partial_t \psi=(H_0+V(t))\psi,\qquad
V(t)=W V(t) W,\qquad \|V(t)\|\le C\kappa .
$$
The potential can depend arbitrarily on time and on recorded outcomes within this geometry. The common meter frame changes its matrix by conjugation and preserves the fixed tube and the norm. On the free comparison the apparatus is constant in this frame. Let $A=\|W\psi\|_{L^2(0,T_L;L^2)}$. Insert Duhamel in the high-frequency part and bound the low-frequency part directly by the first estimate in (2). For a normalized input,
$$
A\le C\delta^{-1/2}+C\sqrt{\delta T_L}
                    +C(\kappa/\delta)A .
\tag{3}
$$
The first term is the free high-frequency evolution. If the input has momentum separated from zero in the detector frame, it is $O(1)$ by the same time-Plancherel argument. Choose $\delta=A_0\kappa$ with a large fixed $A_0$ and absorb the last term. Near-zero relative momentum can contribute to residence for long times, but its local density on the fixed tube is proportional to the width of that momentum sector.

The same argument controls a branched piecewise affine path. Start a block at every change of speed or initial branch entrance. It follows the fixed straight line chosen there through all descendant histories until each history exits that line. Extend an exited history in the block by free evolution on its own orthogonal record sector, with coupling switched off. This extension preserves the occupied state of every live history. All live histories of a block use the same Galilean frame and fixed window. The block meter frame removes its record operations and common vacuum evolution. Its projection onto live histories may depend on laboratory time but acts only on the meter. It commutes with the spatial window and the momentum cutoffs.

Apply (3) on each block with three modifications. The first term is multiplied by the norm of the entrance state. The low-frequency term uses the time integral of the live probability on that block in place of $T_L$. The retarded source is already zero on exited histories, so its bound uses the window norm of the live state alone. The retarded output can be restricted to live histories after taking the estimate. If $A_j$ is the live window norm of block $j$, this gives after absorption
$$
A_j^2\le C\left(\delta^{-1}\|\psi_j^{\rm in}\|^2+
      \delta\int \|\psi_j^{\rm live}(t)\|^2\,dt\right).
$$
The sum of entrance weights is the expected number of visited blocks under the actual occupied history law, at most $N_L$. The sum of live-time weights is at most $T_L$, since every active history lies in one block. Early stops can also be padded with decoupled motion in the final leg. Consequently the total actual-state tube norm obeys
$$
A_{\rm actual}^2=\sum_j A_j^2\le C(N_L/\kappa+\kappa L).
\tag{4}
$$
No count of records or of possible block choices appears. For a single sweep at speed $b$, the input momenta in that frame are separated from zero, so the stronger bound $C(1+\kappa L)$ follows from (3).

## The returned coherence gives the lower bound

The reference occupied evolution is the free packet tensored with the very same apparatus evolution as vacuum, on every record history. In laboratory coordinates its probability in any tube of radius $R$ is at most $C/L$ by the free Schrödinger kernel and $\|w\|_1$. Summing the vacuum record weights and integrating over $T_L$ bounds its total tube norm by a constant, including when its possible trajectories differ across records.

Let $\Psi_{\rm free}$ and $\Psi_{\rm actual}$ be the two final occupied dilations, with the same input. Express the difference of their overlap from one by Duhamel, using the free evolution on the testing side. In each history the interaction is supported in its own tube. Cauchy–Schwarz in space, record and time thus gives
$$
|1-\langle\Psi_{\rm free},\Psi_{\rm actual}\rangle|
 \le C\kappa A_{\rm actual}
 \le C\left(\sqrt{\kappa N_L}+\sqrt{L\kappa^3}\right).
$$
Common record isometries preserve the overlap at splits. If the path is the straight sweep at speed $b$, use the stronger actual-state bound to get $C(\kappa+\sqrt{L\kappa^3})$.

On the balanced input superposition of vacuum and occupation, the unmarked output retains vacuum-to-free-packet coherence equal to one half of this overlap. The ideal marked readout, with its mark ignored, kills that term. The norm-one off-diagonal bath observable in those two modes gives (1), with the phase chosen to test the modulus of the overlap. When the bound makes the overlap tend to one, the occupied dilation also approaches the free product comparison. Its label statistics therefore approach the vacuum statistics. This proves the label assertion as well.

The free resolvent estimate was checked with closed-form diagonal kernels at 210 complex energies and direct quadrature comparisons at 90 of them. A separate probability check on 180 finite trees with asynchronous switches verified the entrance-count and live-time identities. The lower bound itself is analytic.

For unrestricted trajectories with too many changes of speed to use (4), the [general feedback bound](selector-driven-shrinking-peak.md#a-necessary-scale-for-any-feedback-tree) still excludes peaks $o(L^{-1/2})$. The [causal moving-window comparison](selector-weak-peak-unrestricted-converse.md) closes the exponent gap for unrestricted classical steering as well.
