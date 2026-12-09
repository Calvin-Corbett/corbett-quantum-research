# Detector response lag changes the preparation waiting exponent

The [sharp homodyne calibration result](selector-driven-pointer-delay-buffer-sharp-calibration.md) assumed that the drift of the measured current changes as soon as the pointer flips. A detector with a finite response can smooth the pointer signal before measurement noise enters. In that case even the entire analog waveform can carry much less information about a flip just before preparation.

## Model and result

Use the same delayed-report experiment. Independent Poisson clocks produce immediate and one-bin-delayed genuine flips with means $\nu$ and $\alpha>0$ per bin. The observed count is $K_i=J_i+H_{i-1}$. The task is to estimate the parity of $H_i$ at a causal preparation boundary, using observations through that bin. Time is in units of one bin. Replace the instantaneous homodyne drift by a cascade of $r\ge1$ first-order response stages,
$$
 Q_0(t)=S_t,\qquad
 \dot Q_j(t)=\lambda\,[Q_{j-1}(t)-Q_j(t)],\quad j=1,\ldots,r,
 \qquad
 dY_t=\sqrt U\,Q_r(t)\,dt+dW_t .
 \tag{1}
$$
Here $S_t=\pm1$ is the true sign, $\lambda>0$ is the response rate per bin, $0<U<\infty$ is the homodyne strength, and $W$ is independent white noise. The response states are initially bounded by one in magnitude, as they are after any bounded pointer prehistory. The reader receives the entire waveform $Y$ and the usual binned counts. Equation (1) applies the response to the signal before adding the output noise.

For fixed $\nu,\alpha,U,\lambda,r$, let $W_*(\varepsilon)$ be the optimum mean number of bins to obtain parity error at most $\varepsilon$. As $\varepsilon\downarrow0$,
$$
 \log W_*(\varepsilon)
   =\Theta\!\left(\frac{\alpha^{2r+1}}
                      {U\lambda^{2r}\varepsilon^{2r+1}}\right).
 \tag{2}
$$
One response stage changes the inverse-error power from one to three. Two stages give power five. In physical time units the expression multiplying $\varepsilon^{-(2r+1)}$ is $h^{2r+1}/(b^2\Lambda^{2r})$, where $h=\alpha/\delta$ is the delayed flip rate and $\Lambda=\lambda/\delta$ is the response rate. The result holds for fixed positive response rates as the target error goes to zero; it gives no uniform assertion for a joint infinite-bandwidth limit.

### One-stage quantum realization

A resonant, vacuum-damped cavity driven longitudinally by the qubit realizes the one-stage equation in this diagonal setting. Take the cavity operator $a$, the qubit sign operator $Z$, Hamiltonian $iE Z(a^\dagger-a)$, and output coupling $\sqrt{\kappa}\,a$ with $\kappa=2\lambda$. Two independent counted unitary-jump channels with jump operator proportional to the qubit Pauli $X$ generate the physical immediate and delayed flips; their rates are state independent. Delay the second report stream in the classical electronics. Conditional on the true jump path, the qubit is a sign trajectory and a cavity initially in a coherent state remains coherent with real amplitude $c_t$ obeying $\dot c=-\lambda c+E S_t$. The outgoing field along this path is displaced vacuum. Its aligned homodyne drift is $2\sqrt{\kappa}\,c_t$ with unit white noise. Take $Q_1=\lambda c_t/E$ and $\sqrt U=2\sqrt{\kappa}E/\lambda$ to obtain (1). The multistage equations are treated here as the specified classical signal response. [Didier, Bourassa and Blais, longitudinal drive and output signal, supplement Eqs. S3–S4](https://arxiv.org/pdf/1504.04002). [Gardiner and Collett, quantum input-output theory](https://doi.org/10.1103/PhysRevA.31.3761).

An ideal noiseless electronic low-pass filter on an existing homodyne record has a different statistical effect. If it delivers the continuous trajectory $Z_t$ under $dZ_t=-\lambda Z_t\,dt+\lambda\,dY_t$, then $Y_t-Y_0=(Z_t-Z_0)/\lambda+\int_0^t Z_s\,ds$. The entire original noisy record is recoverable by this measurable inversion. The change in (2) comes from the order of signal response and independent noise in (1).

## Lower bound from the last undetected flips

Give the decoder all immediate flips, the delayed flip prefix, the true sign at the start of a terminal window of length $w$, and the response states there. The reported total carries no new delayed flips from this window. Relative to a baseline with no further delayed flips, any candidate delayed history has response difference $\Delta Q_r$ starting from zero at the window's left edge. For local time $0\le t\le w$ repeated integration of the stable response equations gives
$$
 |\Delta Q_j(t)|\le \frac{2(\lambda t)^j}{j!},\qquad j=1,\ldots,r .
$$
For $\lambda w\le1$, the supremum and the total variation of $\Delta Q_r$ over the window are both bounded by $C_r'(\lambda w)^r$ for a constant $C_r'$ depending only on the number of stages. The variation bound follows by integrating $\dot{\Delta Q}_r=\lambda(\Delta Q_{r-1}-\Delta Q_r)$.

Let $Z_t$ be the observed current after subtracting the baseline drift in this window, with $Z_0=0$. The log likelihood ratio of a candidate path to the baseline is
$$
 \sqrt U\int_0^w \Delta Q_r(t)\,dZ_t
                 -\frac U2\int_0^w \Delta Q_r(t)^2\,dt .
$$
Integration by parts bounds the first term in absolute value by $C_r'\sqrt U(\lambda w)^r\sup_{t\le w}|Z_t|$, after absorbing a constant into $C_r'$. The second term is $O_r(U\lambda^{2r}w^{2r+1})$. On the event $\sup |Z|\le c/[\sqrt U(\lambda w)^r]$, all candidate likelihood ratios therefore lie between fixed positive constants for small $w$. The two possible pending parities have likelihood contributions from zero and one new delayed flip. Applying the ratio bounds to the whole mixture gives an oracle posterior error at least $c_r\alpha w$ on this event for small $w$.

Under any physical delayed history, $Z_t$ is a Brownian motion plus a drift integral of magnitude at most $C_r'\sqrt U\lambda^r w^{r+1}$. For small $w$ the chance of the complementary event is at most $4\exp[-c_r'/(U\lambda^{2r}w^{2r+1})]$, uniformly in the history before the bin, by Brownian reflection and the Gaussian tail. For a stopping bin, the probability of reaching such an exceptional window is at most its one-bin probability times the mean wait. Taking $w=2\varepsilon/(c_r\alpha)$ forces a rule with mean error at most $\varepsilon$ to select an exceptional window with probability at least $1/2$. This gives the lower waiting rate in (2), even with the oracle. The likelihood calculation uses the ordinary Gaussian drift relation on a finite observation window. [Ng and Tsang, continuous Gaussian likelihood](https://arxiv.org/pdf/1405.7262).

## A trigger that achieves the rate

A signed output weight can cancel the deterministic response in the mean, with a noise cost. Write $s$ for distance backward from the end of a bin. Pick a fixed terminal window $\ell$ and a nonnegative smooth cutoff $\chi$ that is one near $s=0$ and vanishes with its derivatives at $\ell$. For small $\eta>0$, let
$$
 f_\eta(s)=\chi(s)\frac{s^r}{(\eta+s)^{r+1}},\qquad
 g_\eta(s)=(1+\lambda^{-1}\partial_s)^r f_\eta(s).
$$
The weight $f_\eta$ and its first $r-1$ derivatives vanish at both ends. Since $S=(1+\lambda^{-1}\partial_t)^rQ_r$, integration by parts gives
$$
 \int g_\eta(1-t)\,dY_t
  =\sqrt U\int f_\eta(1-t)S_t\,dt+\mathcal N(0,V_\eta),\qquad
 V_\eta=\int_0^\ell g_\eta(s)^2\,ds ,
 \tag{3}
$$
where both time integrals are over the terminal window. The identity holds pathwise for the mean including the detector state carried in from previous bins. The noise is the integral of the deterministic output weight against $W$.

With $q_r(z)=z^r/(1+z)^{r+1}$, let
$$
 F_r(z)=\int_0^z q_r(u)\,du,\qquad
 C_r=\int_0^\infty (q_r^{(r)}(z))^2\,dz .
$$
Scaling $s=\eta z$ shows that the highest derivative dominates (3), with $V_\eta\sim C_r/(\lambda^{2r}\eta^{2r+1})$. All lower derivatives are smaller in norm by powers of $\eta$ for fixed $\lambda$. The coefficient is finite and positive; $C_1=2/15$ and $C_2=8/35$.

The sign reference also remains available through the lag. Use the same integration-by-parts identity with a fixed nonnegative polynomial weight vanishing to order $r$ at both bin boundaries. After correcting by the reported parity, the even-bin integrals have a nonzero mean pointing to $I=S_0(-1)^{H_0}$ and independent bounded signal plus Gaussian noise. The mean follows by multiplying the previous pending parity expectation $e^{-2\alpha}$ by the positive integral of the polynomial weight against the mean telegraph sign. Thus $O(\log(1/\varepsilon))$ such training bins suffice for reference error $O(\varepsilon^2)$, as in the [instantaneous-response reference](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-sign-reference-from-detections-before-the-trigger).

Now test even bins for zero click total and a large absolute value of the scalar in (3), using threshold
$$
 \sqrt U\int_0^\ell f_\eta(s)\,ds+\gamma V_\eta/\sqrt U,\qquad\gamma>1/2 .
$$
Use its sign for the ending pointer and the trained reference for the starting pointer, which is valid on a zero total. For a proposed sign the excess mismatch is integrated against $f_\eta$. The Gaussian tail ratio relative to a matched no-flip path is bounded by the exponential of minus $2\gamma$ times this mismatch. If the proposed sign is wrong at the endpoint, the nearest reverse flip at $s=\eta z$ contributes mismatch tending to $F_r(z)$. Beyond that flip, the path agrees with a modified path that is matched at the endpoint, exactly as in the [instantaneous endpoint trigger](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-one-edge-trigger-reaches-the-coefficient). The same matched acceptance factor occurs in the numerator and denominator. Since $F_r(z)=\log(1+z)+O(1)$, $\exp[-2\gamma F_r(z)]$ is integrable. This controls the earliest reverse-flip integral near the boundary; at fixed distance beyond the region where $\chi=1$ the wrong orientation is already suppressed by $O(\eta^{2\gamma})$. The conditional gate error and mean wait therefore satisfy
$$
 \varepsilon_\eta\sim\alpha\eta J_{r,\gamma},\qquad
 J_{r,\gamma}=\int_0^\infty e^{-2\gamma F_r(z)}\,dz,\qquad
 \log W_\eta\sim\frac{\gamma^2 C_r}{2U\lambda^{2r}\eta^{2r+1}} .
 \tag{4}
$$
The trigger gives an upper bound on the leading constant in (2), rather than identifying that constant for an arbitrary decoder. No analog coupling strength is increased; the changing signs and magnitudes of the output weight account for the detector's response and the associated noise cost. [NIST DLMF, Gaussian tail asymptotics](https://dlmf.nist.gov/7.12.E1).

## Independent checks

For a single flip with $w$ time remaining and otherwise identical paths, the exact step response differs from the held-sign baseline by $2[1-e^{-\lambda t}\sum_{k=0}^{r-1}(\lambda t)^k/k!]$ in magnitude. Its Gaussian relative entropy on the remaining interval is asymptotic to $2U\lambda^{2r}w^{2r+1}/[(r!)^2(2r+1)]$. At $\lambda=4$ and $w=0.005$, quadrature of the exact response gave ratios to this limit of $0.98514$ and $0.97805$ for one and two stages. An independent ODE calculation with three specified flip times and nonzero initial response states checked the mean identity in (3) to within $1.6\times10^{-12}$ for both cases.

Numerical gate tests used $\alpha=0.55$, $\nu=0.4$, $U=5$, $\lambda=4$, $\ell=1/2$ and $\gamma=1.6$. Wrong-orientation tail probabilities were evaluated by integrating conditional Gaussian tails on Poisson paths, with importance sampling of the nearest reverse flip. For the smallest $\eta=0.000078125$, 600,000 samples gave the following checks. The scaled log-wait estimates use the measured parity error and the separately estimated gate probability.

| Response stages $r$ | Predicted $\varepsilon_\eta/\eta$ | Simulated $\varepsilon_\eta/\eta$ | Predicted $\varepsilon_\eta^{2r+1}\log W_\eta$ | Simulated $\varepsilon_\eta^{2r+1}\log W_\eta$ |
| ---: | ---: | ---: | ---: | ---: |
| $1$ | $0.91081$ | $0.91076\pm0.00074$ | $0.00161190$ | $0.00161167$ |
| $2$ | $1.63066$ | $1.62974\pm0.00156$ | $0.00263537$ | $0.00262792$ |

The displayed uncertainties are Monte Carlo standard errors.
