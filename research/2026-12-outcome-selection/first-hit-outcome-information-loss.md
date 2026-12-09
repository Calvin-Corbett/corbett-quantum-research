# A first position hit can permanently hide the initial outcome

The [moving-pointer calculation](moving-pointer-localization-tails.md) shows why a finite sequence of compact position hits cannot exactly eliminate either branch. The stronger question is whether the whole future sequence can eventually decide the label. In the same free model it cannot do so reliably on every run. The first hit already leaves nonorthogonal pointer states under the two labels, even when its time and location are recorded. This produces a positive lower bound on the mean label error for the entire future record.

## A lower bound that survives arbitrarily many later hits

Keep the same orthogonal stable label, with prior weights $p,1-p$, $0<p<1$. On the two label alternatives prepare normalized compact pointer packets $\psi_0,\psi_1$. They may have disjoint supports. The pointer evolves freely until the first spontaneous hit. Its waiting time $\tau$ has density $\lambda e^{-\lambda\tau}$, independent of the label, because the normalized hit amplitude satisfies $\int f^2=1$. The hit amplitude $f$ is real, compactly supported and nonzero. The operation at recorded position $y$ retains the unnormalized pointer vector
$$
 a_y=f(Q-y)U_\tau\psi_0,\qquad
 b_y=f(Q-y)U_\tau\psi_1
$$
under the two alternatives. This is the classical time-and-location flag with the pointer still retained. Before the first hit the pointer evolves by the stipulated Hamiltonian. After the first hit we will even allow an optimal quantum measurement on the pointer, with no direct access to the label or a coherent copy of the hit apparatus. This uses the standard spontaneous hit law as a candidate. [Tumulka, GRW point processes](https://arxiv.org/abs/0711.0035).

For a fixed $\tau$, set
$$
 s_\tau(y)=\langle a_y,b_y\rangle,\qquad
 R_y=p\|a_y\|^2+(1-p)\|b_y\|^2,\qquad
 I(\tau)=\int |s_\tau(y)|\,dy .
$$
Here $I$ is the root fidelity of the two time-conditioned, location-flagged pointer states. The least binary error when the location and the remaining pointer are available is
$$
 e_{\rm post}(\tau)=\frac12\int
 \left[R_y-\sqrt{R_y^2-4p(1-p)|s_\tau(y)|^2}\,\right]dy
 \ \ge\ p(1-p)I(\tau)^2 .
 \tag{1}
$$
The equality follows by evaluating the trace norm of the difference of two subnormalized pure states for each location. For the lower bound, rationalize the integrand, then apply Cauchy–Schwarz with $\int R_y\,dy=1$. [Helstrom, binary quantum detection](https://ntrs.nasa.gov/citations/19710027625). [Fuchs and van de Graaf, fidelity and distinguishability](https://arxiv.org/abs/quant-ph/9712042).

This fidelity is strictly positive for each fixed $\tau>0$. Write $w=f^2$ and
$$
 h_\tau(x)=\overline{(U_\tau\psi_0)(x)}(U_\tau\psi_1)(x).
$$
Then $s_\tau$ is the convolution of $h_\tau$ with the reflected $w$. The free propagation of compact packets makes both wavefunctions entire in position and nonzero almost everywhere on the real axis. The conjugated factor extends by conjugating its value at $\bar z$. The product is entire and belongs to $L^1$ on the real axis. Compactness of $w$ therefore also makes $s_\tau$ real analytic. It cannot be identically zero: the Fourier transform of the compact $w$ is a nonzero entire function with discrete real zeros. If the convolution vanished, the continuous Fourier transform of $h_\tau$ would vanish on a dense set, and therefore everywhere. That would contradict $h_\tau\ne0$. Hence $s_\tau(y)\ne0$ for almost every $y$. The same strict-positivity result applies to harmonic propagation for gaps away from integer half periods; the wait density gives those exceptions probability zero. [Hegerfeldt, free spreading](https://arxiv.org/abs/quant-ph/9809030).

Every continuation of the position-hit dynamics sends this flagged pointer to later data by the same quantum instruments under both branches. It cannot improve on an optimal measurement of the complete flagged state at the first hit. This includes decision rules using the infinite position record: its event probabilities can be approximated by tests on finite prefixes, so the trace-distance bound carries over. Averaging (1) over $\tau$ yields a strictly positive error floor for every positive finite $\lambda$. In the original pure superposition the observed mark law is a mixture of the two calibrated branch laws because the label states are orthogonal. Its branch weight is the corresponding posterior martingale. If the posterior converged to $0$ or $1$ with probability one as the record grew, its mean minimum label error would go to zero. The floor rules this out. It does not require that the label already have a selected value in the initial superposition.

For a control, turn off the pointer motion with initially disjoint supports. Multiplication by $f(Q-y)$ then preserves the disjointness, so all $s_\tau(y)$ vanish and the post-hit pointer-plus-flag state allows perfect binary discrimination. With motion, the undisturbed pre-hit packets would also remain orthogonal by unitarity. It is the position hit with its classical flag that can discard the distinction between them.

## Delayed hits on translated packets approach a random guess

Take $\psi_0(x)=\psi(x)$ and $\psi_1(x)=\psi(x-d)$, with nonzero displacement $d$. Use $\sigma_\psi=\|x\psi\|_2$ and $\sigma_f=\|xf\|_2$ about the indicated centers. At time $\tau$ put $\eta=\hbar\tau/M$. Define $F_\eta$ to be the unitary Fourier transform of $e^{ix^2/(2\eta)}\psi(x)$ and use the free propagation formula
$$
 (U_\tau\psi)(x)=\eta^{-1/2}e^{ix^2/(2\eta)-i\pi/4}F_\eta(x/\eta).
$$
The translated packet is the same freely propagated waveform shifted by $d$. Within a small position window around the hit mark $y$, its relative phase is nearly a constant. That constant has no observable effect on the remaining pointer conditioned on $y$. This is the position-to-momentum far-field scaling of free expansion used in time-of-flight experiments. [Gerbier et al., far-field and finite flight times](https://arxiv.org/abs/0808.2212).

Let $D(\tau)$ be the trace distance between the two complete flagged pointer states, at equal prior weights. Multiply $b_y$ by the phase $e^{id y/\eta-id^2/(2\eta)}$, which leaves that flagged density operator unchanged. The $L^2(dy\,dx)$ distance from $a_y$ is bounded by
$$
 \left\|F_\eta(\cdot-d/\eta)-F_\eta\right\|_2
  +\left[\int f(z)^2|e^{-idz/\eta}-1|^2\,dz\right]^{1/2}
 \le \frac{|d|(\sigma_\psi+\sigma_f)}{\eta}.
$$
The translation bound uses $\|F_\eta'\|_2=\|x\psi\|_2$. The second uses the phase difference across the hit window. Applying the trace-norm triangle inequality to the two rank-one operators at each $y$, and then Cauchy–Schwarz, gives
$$
 D(\tau)\le\min\{1,C/\tau\},\qquad
 C=\frac{M|d|}{\hbar}(\sigma_\psi+\sigma_f).
 \tag{2}
$$
For unequal priors the minimum error is at least $p_{\min}[1-D(\tau)]$, where $p_{\min}=\min(p,1-p)$. This follows by taking the heavier hypothesis as the common part in the binary trace-norm formula. In particular, using only the first-hit times $\tau\ge2C$ gives the explicit bound on any future reader's average error
$$
 e_{\rm future}\ \ge\ \frac{p_{\min}}{2}\,e^{-2\lambda C}.
 \tag{3}
$$
When $\lambda C$ tends to zero at fixed packet and hit shape, the mean of $D(\tau)$ tends to zero by (2). Even the optimal experiment that sees the first hit and immediately measures the remaining pointer then tends to the prior-only error $p_{\min}$. The initially disjoint packets can be almost completely indistinguishable after a sufficiently late hit.

## Leading coefficients in the symmetric free model

For real even $\psi$ and even $f$, set $F=\widehat\psi$, which is real on the wavenumber axis. The root-fidelity defect and the trace distance have the leading far-field laws
$$
 \begin{aligned}
 1-I(\tau) &=
  \frac{d^2}{2\eta^2}(\sigma_\psi^2+\sigma_f^2)
       +o(\eta^{-2}),\\
 D(\tau) &=
  \frac{|d|}{\eta}\int |F(k)|
       \sqrt{F'(k)^2+\sigma_f^2 F(k)^2}\,dk
       +o(\eta^{-1}).
 \end{aligned}
 \tag{4}
$$
To verify them, use $k=y/\eta$, $z=x-y$, and remove the common position phases. After accounting for the Jacobian $dy=\eta\,dk$, the two vectors at fixed $k$ in $L^2(f(z)^2dz)$ become
$$
 u_\eta=F_\eta(k+z/\eta),\qquad
 v_\eta=e^{-idz/\eta}F_\eta(k+(z-d)/\eta).
$$
They converge to the common vector $F(k)$, and their scaled difference converges in the full $L^2(dk\, f(z)^2 dz)$ space to $V=-dF'(k)-idzF(k)$. This uses strong $H^1$ convergence of $F_\eta$ to $F$, the translation derivative, and bounded $z$ on the support of $f$. The corresponding pointwise limits also hold by differentiating the Fourier integral of the compact packet.

For almost all $k$ the vector $F(k)$ is nonzero. The term $\operatorname{Im}\langle F,V\rangle$ vanishes because $F,F'$ are real and the hit profile has zero mean. To second order the best phase alignment of the two vectors can remove only the component along $iF$, so the pointwise leading squared phase-aligned distance is $\eta^{-2}\|V\|^2$. Integrating half that distance gives $1-I$. For the trace distance, half the trace norm of the two pure-state operators is
$$
 \frac12\sqrt{(\|u_\eta\|^2+\|v_\eta\|^2)^2
                  -4|\langle u_\eta,v_\eta\rangle|^2}.
$$
Its first-order coefficient is $\sqrt{\|F\|^2\|V\|^2-(\operatorname{Im}\langle F,V\rangle)^2}$. Integrating gives the second equation in (4). The squared-distance integrand is bounded by half the squared norm of the unaligned difference. The trace integrand is bounded by half the sum of the norms times the unaligned difference norm. Their scaled bounds converge in $L^1$ by the stated strong $L^2$ limits, justifying integration of the expansions.

For equal priors, the exact first-hit benchmark is $e_{\rm post}(\tau)=(1-D(\tau))/2$. If the wait is exponential and $A$ is the time coefficient in $D(\tau)\sim A/\tau$ from (4), then
$$
 \mathbb E[D(\tau)]\ \sim\ A\lambda\log[1/(\lambda C)]
 \quad(\lambda\downarrow0)
$$
with the other parameters fixed. Integrate the large-time term $A/\tau$ against $\lambda e^{-\lambda\tau}$ above any fixed large cutoff. The integral below that cutoff is $O(\lambda)$ and the precision of the tail approximation can be made arbitrarily good by raising the cutoff. This controls the optimal post-hit readout in a regime where some first hits occur early but most occur in the far field.

## Independent checks

For a cosine packet of half width $1$, its translate by $d=3$, and a cosine hit profile of half width $0.25$, the two initial packets have disjoint supports. Direct quadrature of the Fresnel-corrected Fourier amplitudes and the flagged overlaps gave the following results. The leading trace coefficient was also evaluated from the limiting Fourier integral.

| $\eta$ | $\eta^2(1-I)$ | $\eta D$ |
|---:|---:|---:|
| 5 | 0.5967343188 | 0.8565970991 |
| 20 | 0.6190311788 | 0.8639980273 |
| 80 | 0.6234596186 | 0.8644665824 |
| 160 | 0.6241023165 | 0.8644894895 |
| Predicted limit | 0.6248661814 | 0.8644978750 |

Direct diagonalization of the rank-two weighted pointer difference at sampled mark positions independently agreed with the trace formula to $10^{-12}$. At $\eta=160$, the optimum first-hit error with balanced priors is about $0.49730$ even with the remaining pointer. In the same preparation the no-motion control has orthogonal pointer supports and zero error if the pointer is accessible.

The calculation locates a failure of position-only selection for an initially readable encoding: free evolution moves the distinguishing information into phase across position windows, and an actual location hit can remove access to that phase. A candidate that still yields a record of the original outcome needs dynamics that preserve the encoding or another physical record that survives this information loss.
