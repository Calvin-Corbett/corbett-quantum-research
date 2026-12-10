# When a finite detector can see disturbance of a clock record

Separated clock labels create a gap in the spatial Fourier components that can reveal an ignored read. A detector with a strict bandwidth cutoff has an exact interval of free drift during which its whole reported position distribution is unchanged. A Gaussian detector has a quantitative effect instead. Its blur suppresses disturbance exponentially on the gap scale, and a finite pointer momentum budget supplies an additional factor.

This extends the [delayed read of the differential clock](selector-differential-clock-delayed-read-disturbance.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Free position is a rotated and scaled phase-space quadrature. The use of quadrature characteristic functions to access phase-space correlations is established. [Vogel and Risken](https://doi.org/10.1103/PhysRevA.40.2847).

## 1. An exact interval for a band-limited detector

Use relative position $X$ and momentum $P=-i\partial_x$, with free evolution to $X_t=X+tP/\mu$ at $t>0$. Suppose the initial state is supported on a union of separated constant-label cores $C_j$. Any two different cores are at distance at least $d>0$. An exact bin write then acts on this support by the ignored-read operation $\mathcal R(\rho)=\sum_j\Pi_j\rho\Pi_j$, where $\Pi_j$ projects onto $C_j$. Coherences across cores are allowed in the initial state. Let $m_t$ be the signed density of the free position law without the read minus that with it.

For a position Fourier frequency $k$, the Weyl operator $e^{ikX_t}$ translates the argument of a wavefunction by $tk/\mu$, with a position-dependent phase. If $|tk|/\mu<d$, it cannot link different cores. The off-diagonal terms $\Pi_i\rho\Pi_j$ for $i\ne j$ therefore give
$$
 \widehat m_t(k)=0\quad\text{for}\quad |k|<k_d,\qquad k_d=\mu d/t .
                                                               \tag{1}
$$
This is the support version of the [overlap calculation](selector-differential-clock-delayed-read-disturbance.md#1-which-delayed-position-observations-change).

Let the reported position be the true delayed position plus independent noise of density $g$. If $\widehat g(k)=0$ for $|k|>K_0$, the Fourier transform $\widehat g\,\widehat m_t$ vanishes identically for $t<\mu d/K_0$. Hence all event probabilities for this single later position report, including any final binning, agree with and without the first read. The [sequential-probe calculation](selector-sequential-clock-readout-bandwidth.md) gives a cumulative criterion under explicit limits on the measurement amplitudes. This applies even if the reachable states include superpositions across the cores. If the probability outside the union of the cores is at most $\varepsilon$, projecting the state onto that union and normalizing changes trace distance by at most $\sqrt{\varepsilon}$, by comparing input purifications. The maximum change in the blurred reported law is then at most $2\sqrt{\varepsilon}$ in this time interval.

There is a detector of finite variance with a strict cutoff. For $b>0$ take
$$
 g_b(y)=\frac{3b}{2\pi}\left(\frac{\sin(by)}{by}\right)^4.
$$
Its characteristic function is proportional to the density of the sum of four uniforms on $[-b,b]$, so it is supported on $[-4b,4b]$ and positive in the interior. The ratio of $\int u^2(\sin u/u)^4du=\pi/2$ to $\int(\sin u/u)^4du=2\pi/3$ gives $\operatorname{Var}(g_b)=3/(4b^2)$. The sinc convolution and integral identities are standard. [Abel and Kushnirevych](https://doi.org/10.1007/s00591-023-00342-5).

If two interval cores realize separation $d$, the cutoff time for $g_b$ is sharp as an assertion about all spatially supported preparations. At any larger delay, one can pick narrow translated packets with centers separated by $a>d$ and $\mu a/t<4b$. The [grating test](selector-differential-clock-delayed-read-disturbance.md#2-a-binary-future-test-with-no-coherent-echo-gate) then uses a nonzero detector Fourier component and sees a changed probability. This sharpness statement allows the required packet momentum to grow as the delay approaches the cutoff.

## 2. Gaussian blur and a finite pointer momentum budget

Let $g_\sigma$ be Gaussian noise of standard deviation $\sigma$, and assume $\operatorname{tr}(\rho P^2)\le K^2$ in the carrier frame. The ignored read on the separated cores preserves that second moment. For a finite-energy wavefunction supported on the union of the cores, restrictions to the different cores have disjoint weak derivatives, because the wavefunction vanishes between the cores and has zero Sobolev trace at their endpoints. Summing their squared derivative norms recovers the original quadratic form. The mixed-state statement follows by decomposition. Free propagation preserves the same momentum budget for both branches. In either branch the position density has a first derivative of $L^1$ norm at most $2K$, by Cauchy–Schwarz on the derivative of the squared wavefunction and then mixing. In particular $\|m_t\|_1\le2$ and $\|m_t'\|_1\le4K$.

There is a numerical constant $C$, independent of $t,d,\sigma,K$ and of the number of cores, such that the two reported distributions obey
$$
 \frac12\|g_\sigma*m_t\|_1
    \le \min\left\{1,\ C e^{-\sigma^2 k_d^2/2}\min(1,K/k_d)\right\}.
                                                               \tag{2}
$$
This bounds every later binary decision or reported bin. The small-$K/k_d$ factor can be checked with just a first moment of spatial variation. The exponential factor comes from the whole frequency gap in (1), not just a choice of a single probing frequency.

Here are the convolution estimates. For $\lambda=\sigma k_d\ge2$, put $u=\sigma k$. In this variable remove the low-frequency part of $e^{-u^2/2}$ with a smooth cutoff equal to one on $|u|\le\lambda-1/\lambda$ and zero for $|u|\ge\lambda$. The remaining multiplier $F_\lambda$ gives exactly the same convolution on $m_t$ by (1). It has
$$
 \|F_\lambda\|_2\le C\lambda^{-1/2}e^{-\lambda^2/2},
 \qquad
 \|F_\lambda'\|_2\le C\lambda^{1/2}e^{-\lambda^2/2}.
$$
Integrating $e^{-u^2}$ past $\lambda-1/\lambda$ bounds the first norm. The differentiated Gaussian and the cutoff derivative of size $O(\lambda)$ give the second. For an inverse Fourier transform $H=\mathcal F^{-1}F$, weighted Cauchy–Schwarz and Plancherel give $\|H\|_1\le C(\|F\|_2\|F'\|_2)^{1/2}$. One obtains this by optimizing the length scale in the weight $1+(x/\ell)^2$. The physical convolution kernel therefore has $L^1$ norm at most $C e^{-\lambda^2/2}$. Inverting the multiplier divided by $ik$ gives a kernel of norm at most $C k_d^{-1} e^{-\lambda^2/2}$, using $|u|\gtrsim\lambda$ on its support and the same differentiated estimates. Convolving the former kernel against $m_t$ or the latter against $m_t'$ yields the two options in (2).

For $\lambda\le2$ use the total variation bound of one for the first option. For the derivative option make a fixed smooth cutoff in $v=k/k_d$, with transition between $|v|=1/2$ and $|v|=1$. The high-pass multiplier times $e^{-\lambda^2v^2/2}/(iv)$ has uniformly bounded $L^2$ norm and first derivative in $L^2$ for $0\le\lambda\le2$. For example, the derivative of the Gaussian term after division by $v$ is bounded in $L^2$ by a constant times $\lambda^{3/2}$. Rescaling the kernel gives the same $C/k_d$ bound on the derivative option. The exponential in (2) is bounded below by $e^{-2}$ here and is included by enlarging $C$.

## 3. A finite-momentum witness above the gap

For a pair of identical translated packets at separation $a>d$, use $k=\mu a/t$. Write $\chi(k)$ for the packet position characteristic function. The grating effect $\boldsymbol 1_{\{\cos(ky)\ge0\}}$ on the reported noisy position has a probability change of exactly
$$
 \frac{|\chi(k)|}{\pi}\,|\widehat g(k)|
                                                               \tag{3}
$$
on the optimally phased superposition. The first harmonic of the grating sees the shift between packets. All higher harmonics miss both supports, so the noise multiplies only the surviving coefficient. The separated packets have radius less than $a/2$.

With finite kinetic budget $K^2$, suppose each core can accommodate a translated interval of radius $R\ge2\pi/K$ at the separation $a$. Choose a real normalized envelope $\phi$ of that support with $\|\phi'\|_2\le K/4$, for example the Dirichlet cosine. A weak interference modulation produces a packet with the required budget and
$$
 |\chi(k)|\ge \tfrac{1}{10}\min(1,K/|k|).
                                                               \tag{4}
$$
To construct it, let $f(x)$ be $\cos(kx)$ or $\sin(kx)$, whichever has $\int|\phi|^2 f^2\ge1/2$. Give $\alpha$ the sign of $\int|\phi|^2 f$ (either sign if zero), and magnitude $\tfrac14\min(1,K/|k|)$. Use the normalized wavefunction $\phi\sqrt{1+\alpha f}/\sqrt Z$ with $Z=\int|\phi|^2(1+\alpha f)$. Its expected $f$ has modulus at least $|\alpha|/[2(1+|\alpha|)]$, giving (4). Its kinetic norm is at most
$$
 \sqrt{(1+|\alpha|)/(1-|\alpha|)}\,\|\phi'\|_2
       +\frac{|\alpha k|}{2(1-|\alpha|)}< K .
$$
The two-packet superposition has the same energy because the supports are disjoint. Smooth envelopes can approximate the construction within its kinetic slack.

For Gaussian noise, (3)–(4) exhibit both the momentum factor and the Gaussian suppression at the actual packet separation $a$. The universal bound (2) uses the minimum geometric gap $d$ instead. To compare the full exponent in the two bounds requires control of how closely accessible packet centers can approach that gap. A finite RMS momentum budget still allows a small high-frequency modulation. This is why the attainable contrast as a function of $K/|k|$ can be linear even when ordinary smooth unmodulated packets lose contrast much faster.

## 4. Independent checks

I propagated two smooth packets of radius $0.17$ and separation $0.56$ by Fourier evolution with $\mu=1$. Their gap was $0.22$. With $b=2$ the exact cutoff time was $0.0275$. The table reports the total variation between the tagged and untagged later position distributions after the two modeled detector noises.

| Drift time | Strict cutoff, $K_0=8$ | Gaussian blur, $\sigma=0.25$ |
|---:|---:|---:|
| 0.020 | below $2\times10^{-17}$ | 0.0000036754 |
| 0.026 | below $2\times10^{-17}$ | 0.0001152424 |
| 0.040 | 0.0000026665 | 0.0042554710 |
| 0.060 | 0.0013462729 | 0.0315991488 |
| 0.120 | 0.0600781415 | 0.1620826901 |

The Gaussian first-harmonic contrast matched the analytically damped packet characteristic function within $6\times10^{-12}$ after enlarging the propagation box. Doubling the grid and enlarging the box changed the tabulated total variations by less than $7\times10^{-7}$. In a separate quadrature for (4), with $K=12$ and radius $2\pi/K$, the ratios $|\chi(k)|/(K/k)$ were $0.125$ at $k=48,192,768$ to the precision shown. The momentum RMS stayed below $3.19$ for those packets.
