# Exterior echoes can return a selector label to a small detector

The [outgoing-mode limit](selector-outgoing-mode-bound.md) applies to a late fixed-region detector when the bath outside that region keeps propagating freely. The [driven-bath extension](selector-driven-scattering-readout.md) allows a local drive that stays in the detector region. A drive that reaches out to the spreading excitation can change the result. Here two explicit exterior controls return a selected velocity band to the detector. The resulting optimal label and full marked-instrument errors have a sharp limit.

## Geometry and sharp cost

Let a normalized packet $w$ propagate freely for age $L$ before detector arrival, so the occupied input at arrival is $u_L=U_0(L)w$. The detector stays in $[-R_L,R_L]$ during each run, with $R_L\to\infty$ and $R_L/L\to0$. A prescribed exterior drive reaches radius $M_L$, where $M_L/L\to v_{\rm e}\ge0$. It leaves the detector core undriven. It uses action of order $L$ and is independent of the input and measurement. The observation window includes the echo and a positive time afterward for detector operations. The desired output is the marked instrument on the code at arrival, with bath delivery under the prescribed echo background.

Write $\mu_w$ for the normalized free group-velocity law in the initial vector $w$, and set
$$
p_{\rm e}=\mu_w\{|v_g|\le v_{\rm e}\},\qquad q_{\rm e}=1-p_{\rm e}.
$$
In both constructions below, the packet's weight in the detector region at the echo tends to $p_{\rm e}$. This delivers a sharp late-readout cost. With detector action $A_L>\pi$ satisfying $\log(1+A_L)=o(L)$, the optimal equal-prior label error tends to $q_{\rm e}/2$, and the optimal full marked-instrument error tends to $\mathcal F(q_{\rm e})$, the [static half-diamond optimum](selector-ballistic-instrument.md#the-exact-static-optimization). The lower bound includes detectors acting throughout the echo and any additional waiting.

We use the free position projection $P_M$ onto $[-M,M]$. The ballistic free evolution gives strong operator limits
$$
U_0(\pm L)P_{M_L}U_0(\mp L)\ \longrightarrow\
Q_{\rm e}=\mathbf1_{\{|v_g|\le v_{\rm e}\}} .
$$
For example, conjugating $\exp(i\xi X/L)$ in momentum space produces translations by $\xi/L$ and phase differences that converge to the corresponding velocity multiplier. Strong convergence of these characteristic unitaries gives spectral projection convergence at thresholds with no velocity atoms. The absolute-value cutoff makes the two time directions give the same projector. This is the [free lattice velocity limit](https://arxiv.org/abs/quant-ph/0409042) and its free spatial counterpart, for which $X(L)/L=X/L+P/m$.

## A lattice echo with unchanged hopping inside the detector

Let $H_0=g(S+S^*)$ on the infinite line and let $Z|x\rangle=(-1)^x|x\rangle$, so $ZH_0Z=-H_0$. Global use of this sign change is the usual lattice time-reversal mechanism, as in [Sørensen's optical lattice echo](https://arxiv.org/abs/quant-ph/0609202). For the finite-range construction take $J_L=Z$ on the annulus $R_L+1<|x|\le M_L$ and $J_L=I$ elsewhere. During the first $L$ time units after arrival use
$$
H_{{\rm echo},L}=J_L H_0 J_L .
$$
It changes signs of hopping amplitudes only on the annulus and its joining bonds. Hopping inside the detector and its immediate boundary is unchanged. The perturbation is supported in $[-M_L-1,M_L+1]$, has norm at most $4|g|$, and is removed after time $L$.

The state at the end of the echo is $J_LU_0(L)J_LU_0(L)w$. For the inner $J_L$, replacing it by $ZP_{M_L}+I-P_{M_L}$ has vanishing error on $u_L$. Their difference lies in the sublinear core, whose weight at arrival tends to zero. Before the outer $J_L$, the two terms are then
$$
U_0(L)P_{M_L}U_0(-L)Zw,\qquad
U_0(L)(I-P_{M_L})U_0(L)w .
$$
The first tends in norm to the fixed vector $Q_{\rm e}Zw$. The second is $U_0(2L)(I-Q_{\rm e})w+o(1)$ and has vanishing weight in the sublinear detector. The outer $J_L$ preserves all position probabilities. Since $Z$ shifts momentum by $\pi$ and reverses the sign of velocity, it commutes with $Q_{\rm e}$. Consequently the limiting captured weight is $\|Q_{\rm e}w\|^2=p_{\rm e}$.

For the initial site state the captured fraction is
$$
p_{\rm e}=\frac2\pi\arcsin\!\left(\min\{1,v_{\rm e}/(2|g|)\}\right).
$$
With $v_{\rm e}\ge2|g|$ and an initially localized site state, the echo approaches a complete return even with a fixed detector containing that site and the incident bonds. In that case the omitted core still has vanishing arriving weight, and $Q_{\rm e}Zw$ is just the original site state up to phase.

## A spatial-continuum echo with a finite-aperture phase

For $H_0=P^2/(2m)$ on the spatial line consider a phase multiplication at arrival. Its full-space ideal form is $C_L^{-2}=\exp(-imX^2/L)$ with $C_L=\exp(imX^2/(2L))$. The free integral kernel gives $U_0(L)=e^{-i\pi/4}C_L\mathscr F_{m/L}C_L$, where the scaled Fourier transform $\mathscr F_{m/L}$ squares to parity $\Pi$. Thus
$$
U_0(L)\,C_L^{-2}\,U_0(L)=-i e^{imX^2/L}\Pi.
$$
This is the quadratic phase imaging identity used in [matter-wave time lenses](https://arxiv.org/abs/2009.05078).

Apply the phase only for $R_L<|x|\le M_L$. Replacing this mask by the full aperture $|x|\le M_L$ in the analysis changes the input vector by at most twice its vanishing core norm. After a further free time $L$, the two contributions with that replacement are
$$
\big(U_0(L)P_{M_L}U_0(-L)\big)\big(-i e^{imX^2/L}\Pi w\big),
\qquad
U_0(L)(I-P_{M_L})U_0(L)w.
$$
The first tends to $-iQ_{\rm e}\Pi w$ in norm and the second propagates the unreturned part outward. Since parity preserves speed, the detector captures weight $p_{\rm e}$. For a real centered Gaussian of position variance $\sigma^2$, the velocity variance is $1/(4m^2\sigma^2)$ and $p_{\rm e}=\operatorname{erf}(\sqrt2\,m\sigma v_{\rm e})$.

The mask can be implemented by bounded multiplication for each finite $L$. Set $\phi_L(x)=m x^2/L$ on the annulus and zero elsewhere, and use potential $\phi_L/\epsilon_L$ for a short time $\epsilon_L>0$ with the kinetic term still active. For each $L$, $e^{-i(\epsilon_L H_0+\phi_L)}$ tends strongly to $e^{-i\phi_L}$ as $\epsilon_L\downarrow0$, by the interaction-picture expansion for the bounded $\phi_L$. Choose $\epsilon_L$ to make the error on the known arriving packet vanish with $L$, then propagate freely for another $L$. The drive action is at most $mM_L^2/L=O(L)$ for finite reach speed. This construction can require a growing peak strength, and the stated allowance is on total action.

## Why the aperture sets an optimum

For either model, an outgoing free mode made from velocities strictly larger than $v_{\rm e}$ has exponentially small overlap with the entire driven region at every later time. Apply the [outgoing construction](selector-outgoing-mode-bound.md#a-mode-with-exponentially-small-later-overlap-with-the-detector) with spatial radius $M_L+O(1)$, and select compact velocity windows outside the aperture speed. The echo background is supported there and has total action $O(L)$. Duhamel's estimate, with the free mode on the forcing side, bounds its change under the entire echo by that action times the exponentially small overlap. Thus the protected mode continues to have exponentially small overlap with the detector under the prescribed echo background, uniformly in the rest of the window.

In the driven-bath interaction picture, compressing the detector generator to leave this mode alone gives a marked-channel comparison with half-diamond error tending to zero. The code's overlap with this mode tends to the selected window mass. The comparison has static label and full-instrument lower bounds at that mass. Exhausting the velocities larger than $v_{\rm e}$ obtains $q_{\rm e}/2$ and $\mathcal F(q_{\rm e})$. For the upper bounds, wait for the echo, choose the local part of the returned mode, and implement the [local instrument pulse](selector-ballistic-instrument.md#achieving-the-static-comparison-while-the-bath-moves) in the remaining window. This attains the bounds in the limit while preserving the specified final free bath transport and reference. Applying the mark to the transported code after the echo is equivalent to marking at arrival and then applying the prescribed background evolution.

For example a lattice reversal reaching half the maximum group speed returns asymptotically one third of a site-origin packet. The limiting equal-prior label error in a sublinear detector region is then $1/3$. Reversal reaching the whole ballistic support reduces the limiting error to zero. The spatial range of the exterior drive thus controls how much of the earlier mark can be recovered by waiting.

Standalone lattice propagation on open chains and Fourier calculations on the spatial line tested partial and full apertures at increasing ages. In the lattice test at age 768, a drive reaching speed $2.3$ for hopping $g=1$ gave captured weight about $0.979$ with an untouched detector core. For a continuum Gaussian with $m=\sigma=1$ and reach speed $0.6$, the captured weight at age 192 was about $0.737$, approaching the analytic value $0.7699$. The proof concerns engineered sign reversal and quadratic phase control, with their stated spatial reach. Arbitrary external interactions can have different returning components.
