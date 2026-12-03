# Late selector readout with a persistent local bath interaction

The [free outgoing-mode theorem](selector-outgoing-mode-bound.md) gives the sharp radius law even when the observation window is arbitrarily long. The same comparison holds with a bounded time-dependent bath interaction that stays in the detector region and can operate throughout the window. It also applies to input packets prepared by scattering from a localized impurity. The limiting error then depends on the outgoing scattering distribution and includes the locally retained bound-state weight.

## Detector model and limit

Use the vacuum and one-excitation apparatus model of the [late-start obstruction](selector-late-continuum-readout.md), with detector arrival at packet age $L$ and spatial region $S_R=[-R,R]$. During readout let the prescribed bath Hamiltonian in the one-excitation sector be
$$
H_{\rm b}(t)=H_0+B_L(t),\qquad
B_L(t)=P_{S_R}B_L(t)P_{S_R},\qquad
M_L=\mathop{\rm ess\,sup}_{0\le t\le T_L}\|B_L(t)\| .
$$
Here $H_0$ is the free lattice walk or the free spatial Schrödinger operator. The vacuum is stationary. The drive is self-adjoint, independent of the record and may run for the whole window $T_L>0$. The detector residual interaction $D(t)$ has the same spatial support, with local excitation storage allowed, and total action at most $A_L$. The target projects on the earlier logical code and evolves the conditional bath freely under $H_{\rm b}(t)$ to delivery.

Allow the arriving normalized occupied input $u_L$ to have a scattering decomposition
$$
u_L=e^{-iH_0L}w_{\rm out}+z_L+o(1)
$$
in Hilbert norm, with $w_{\rm out}$ a fixed outgoing free vector and $(z_L)$ a uniformly localized family. Uniform localization means $\sup_L\|(I-P_{[-r,r]})z_L\|\to0$ as $r\to\infty$. The decomposition includes a freely prepared input, with $z_L=0$, and a packet whose bound component remains near a defect.

Suppose $R/L\to v\ge0$, $R\to\infty$, $A_L>\pi$, and $\log(1+A_L+M_L)=o(L)$. The growth of $R$ is needed in the bound-component case to include all its weight asymptotically. With $E(k)$ the free dispersion and $v_g(k)=E'(k)$, put
$$
q_v=\int_{\{|v_g(k)|>v\}}|\widehat w_{\rm out}(k)|^2\,dk
$$
using the unitary Fourier measure. The outgoing vector is generally unnormalized. The infimum equal-prior label error tends to $q_v/2$ and the infimum half-diamond error for the full marked bath instrument tends to $\mathcal F(q_v)$ from the [static optimization](selector-ballistic-instrument.md#the-exact-static-optimization). There is no restriction on how fast the finite windows $T_L$ grow. In particular the total integrated bath-drive action need not be subexponential.

## Integrable protection of the outgoing component

Fix velocity windows $I$ compactly inside $\{|v_g|>v\}$ with strictly positive margin, and with positive mass for $\widehat w_{\rm out}$. From the [outgoing-mode construction](selector-outgoing-mode-bound.md#a-mode-with-exponentially-small-later-overlap-with-the-detector), take $\phi_L$ to be the Gaussian smoothing of $\widehat w_{\rm out}\mathbf1_I$ with variance $1/L$ in momentum. Choose a fixed smooth cutoff $\chi$ equal to one in a neighborhood of $I$ and supported in a slightly larger union of velocity windows, still separated from the detector speed. Form the normalized mode
$$
o_L=e^{-iH_0L}\frac{\mathcal F_k^{-1}(\chi\phi_L)}{\|\chi\phi_L\|},
$$
where $\mathcal F_k^{-1}$ is the inverse Fourier transform. The Gaussian removed by the cutoff has exponentially small $L^2$ norm, because the cutoff differs from one at positive distance from the windows. Thus the earlier exponential estimate still gives
$$
\sup_{t\ge0}\|P_{S_R}e^{-iH_0t}o_L\|\le C\sqrt{1+R}\,e^{-\kappa L}.
$$

The cutoff also makes this estimate integrable over an arbitrarily long time. At $\tau=L+t$, the Fourier phase is $kx-\tau E(k)$. On the support of $\chi$ and for $x\in S_R$, the phase derivative is at least a constant times $\tau$ in absolute value. Four integrations by parts give a pointwise bound $C L^2\tau^{-4}$. Indeed the Gaussian smoothing supplies $L^{j/2}$ as an upper bound for the $L^1$ norm of the $j$th derivative for $j\le4$, and each integration by parts gives a factor of order $\tau^{-1}$. Derivatives of the scaled phase on the fixed windows are bounded. The normalization stays bounded below by the nonzero window mass. Taking the geometric mean of this bound and the uniform exponential bound gives an integrable envelope proportional to $e^{-\kappa L/2}L\tau^{-2}$. Therefore, adjusting constants and the exponent,
$$
\sup_{t\ge0}\|P_{S_R}e^{-iH_0t}o_L\|
  +\int_0^\infty \|P_{S_R}e^{-iH_0t}o_L\|\,dt
 \le C\sqrt{1+R}\,e^{-\kappa L}.
$$

Let $U_{\rm b}(t)$ be the propagator of the prescribed driven bath from detector arrival. Duhamel's formula with the **free mode** on the forcing side gives
$$
\|(U_{\rm b}(t)-e^{-iH_0t})o_L\|
 \le M_L\int_0^t\|P_{S_R}e^{-iH_0s}o_L\|\,ds .
$$
The bound is controlled by the time spent by the outgoing amplitude in the driven region. It does not contain $M_LT_L$. Consequently $\sup_{0\le t\le T_L}\|P_{S_R}U_{\rm b}(t)o_L\|\le C(1+M_L)\sqrt{1+R}e^{-\kappa L}$.

In the **driven bath interaction picture** the ideal return operation is the static marked instrument on the earlier code. Replace the detector interaction-picture generator by its compression to the complement of $o_L$. The resulting comparison acts only on the other modes and leaves $o_L$ untouched. Its difference from the actual marked map in half diamond distance is at most
$$
2 A_L C(1+M_L)\sqrt{1+R}\,e^{-\kappa L},
$$
which vanishes uniformly in window length under the action and drive assumptions. This comparison includes references and also bounds the change of report probabilities. The overlap weight $|\langle o_L,u_L\rangle|^2$ tends to the selected outgoing window mass. The norm remainder gives a vanishing contribution, and the overlap with $z_L$ vanishes by its uniform spatial localization and the outgoing estimate at arrival. The static lower bounds then apply with that window mass. Exhausting the velocities beyond $v$ and using continuity of $\mathcal F$ gives the stated lower limits.

For the upper bounds, choose the normalized local portion of $u_L$, using the inner lattice interval to allow for incident bonds or an arbitrarily close smooth compactly supported mode on the line. The lattice velocity law and the [free spatial propagation argument](selector-outgoing-mode-bound.md#matching-upper-bounds-at-arrival) give local weight tending to $1-q_v$. The localized component is retained because $R\to\infty$. The outgoing velocity distributions have no atom at the radial threshold, in both dispersions. The [controlled local gauge pulse](selector-ballistic-instrument.md#achieving-the-static-comparison-while-the-bath-moves) implements the desired static instrument with $H_{\rm b}(t)$ in place of $H_0$ in the conjugation, so the delivered bath follows the prescribed drive. The added drive-conjugation term has action at most $2M_L\tau$ on a pulse of duration $\tau$. Choose a positive pulse duration within the window small enough to meet the given allowance $A_L>\pi$. There is no separate cap on the pulse peak. This attains the matching upper limits.

## A single lattice impurity

Take $H_*=H_0+\lambda|0\rangle\langle0|$ for the preparation, with real $\lambda\ne0$ and hopping magnitude $g>0$, starting from $|0\rangle$. The same impurity can stay active during readout, or be replaced there by another supported drive. The [trace-class wave-operator theorem](https://www.jstage.jst.go.jp/article/pjab1945/33/5/33_5_260/_article) supplies the outgoing asymptote $w_{\rm out}$ for the continuous part and intertwines its free energy distribution with the original spectral measure.

For this seed the energy measure follows from the local resolvent,
$$
\langle0|(z-H_*)^{-1}|0\rangle
 =\frac{1}{\sqrt{z^2-4g^2}-\lambda},
$$
using the square-root branch asymptotic to $z$ at infinity. This is the rank-one resolvent identity with the elementary free lattice integral. The spectral measure has a bound-state atom at $\operatorname{sgn}(\lambda)\sqrt{\lambda^2+4g^2}$ with weight $b=|\lambda|/\sqrt{\lambda^2+4g^2}$ and an absolutely continuous part on the band with density
$$
\rho_\lambda(E)=
  \frac{1}{\pi}\frac{\sqrt{4g^2-E^2}}{\lambda^2+4g^2-E^2},
  \qquad |E|<2g.
$$
The resolvent has a continuous imaginary boundary value on the open band, and the band endpoints have no atoms for $\lambda\ne0$. The remaining mass is exhausted by the single pole. The bound state is exponentially localized, as follows from the free difference equation away from site zero at an energy outside the band. This verifies the required preparation decomposition for this example.

The magnitude of free group velocity at energy $E$ is $\sqrt{4g^2-E^2}$. For $0\le v<2g$ the tail is the integral of $\rho_\lambda$ over $|E|<\sqrt{4g^2-v^2}$. Set $\theta=\arccos(v/(2g))$. Integrating with $E=2g\sin\theta'$ gives the closed form
$$
q_v=\frac2\pi\big[\theta-b\arctan(b\tan\theta)\big].
$$
At $v=0$ use the limiting value $q_0=1-b$, and at $v\ge2g$ the tail is zero. The bound-state weight contributes to the part which can be captured locally, even at sublinear growing radius. At $g=1$, $\lambda=1.5$, $v=1$ the tail is approximately $0.359319$, giving a limiting equal-prior label error of about $0.179660$.

Standalone calculations checked the closed impurity tail against spectral quadrature at 42 settings, and finite-chain propagation from site zero approached the stated tail. A separate time-dependent finite-chain calculation verified the driven gauge endpoint with a maximum residual below $5.3\times10^{-13}$. The proof applies to spatially confined excitation-preserving drives. A background that interacts with the outgoing packet outside the detector region, or returns it to the region, requires a separate estimate.

The [exterior-echo construction](selector-exterior-echo-readout.md) shows how a drive outside the detector can return wave amplitudes and gives a matching readout bound in terms of the exterior drive's reach.
