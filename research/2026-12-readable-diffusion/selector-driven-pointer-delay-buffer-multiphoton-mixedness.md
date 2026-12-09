# Several-photon readout tolerates more Gaussian mixedness

The [single-photon receiver](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md#mixedness-that-decreases-with-target-error) retains the vacuum waiting power when the mixed noise falls sufficiently fast with the target error. Requiring several photons extends that polynomial regime to every power strictly above the critical noise power. At the critical power, a receiver with a growing photon requirement and a widening terminal window achieves a subexponential wait.

## Waiting bounds

Keep the same diagonal pointer, immediate and delayed Poisson clocks of rates $\nu$ and $\alpha$ per bin, and count reports $K_n=J_n+H_{n-1}$. Let $r$ be the number of fixed-rate response stages and $k=2r+1$. Use the white Gaussian output of the [mixedness calculation](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md#output-model-and-result). After removing the pure squeeze, a normalized real temporal mode is coherent conditional on independent real Gaussian displacement of variance $\sigma^2=bv/4$ in its coherent amplitude. Here $v=(\det V-1)/b$ is the mixed variance of that calculation, and the quadrature variance $b$ is bounded above and away from zero. The signal strength $U$, clock rates, and response rates are fixed.

- If $v=O(\varepsilon^{k+\delta})$ for $\delta>0$, a fixed $j$-photon requirement with $j\delta>1$ gives $W=O(\varepsilon^{-kj})$.
- If $v\ge c\varepsilon^{k-\delta}$ for $c>0$ and $\delta>0$, the [uniform bound for all quantum receivers](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md#mixedness-that-decreases-with-target-error) gives $\log W=\Omega(\varepsilon^{-\delta})$.
- If $v=O(\varepsilon^k)$, write $L_\varepsilon=\log(1/\varepsilon)$. The construction below gives $\log W=O(L_\varepsilon^2)$ for direct output, and $\log W=O(L_\varepsilon^2/\log L_\varepsilon)$ with one or more response stages. These are achievable bounds. The optimal rate at the critical power remains open.

## A temporal mode with bounded amplitude on every flip path

Write $P=\prod_{\ell=1}^r\lambda_\ell$ and $\mathcal L=\prod_{\ell=1}^r(\partial_t+\lambda_\ell)$. The response satisfies $\mathcal LQ_r=P S$ for the actual sign path $S$. In a window of length $s$ ending at the decision boundary, choose
$$
 \phi_r(x)=\frac{x^r(1-x)^r}{\mathrm B(r+1,r+1)},\quad
 w_s(t)=\frac{\phi_r(t/s)}s,\quad
 f_s(t)=\frac{\mathcal L^\dagger w_s(t)}
              {\|\mathcal L^\dagger w_s\|_2},\qquad 0<t<s .
$$
For $r=0$ the empty operator gives the constant unit mode. For $r\ge1$, the boundary terms vanish by the zero traces of $w_s$ through derivative order $r-1$. Integration by parts thus removes unknown cavity transients. The signal amplitude in the normalized output mode, after undoing the squeeze, is
$$
 \beta=a_s\int_0^s w_s(t)S(t)\,dt,\qquad
 a_s=\frac{\sqrt{bU}\,P}{2\|\mathcal L^\dagger w_s\|_2}
  \ \sim\
  \frac{\sqrt{bU}\,P}{2r!\binom{2r}{r}\sqrt{k}}\ s^{k/2}.
 \tag{1}
$$
The norm constant follows by rescaling and applying the Rodrigues formula to $\phi_r^{(r)}$. This mode has the same leading amplitude as the [transient projection](selector-driven-pointer-delay-buffer-quantum-receiver.md#photon-counting-in-a-mode-that-removes-the-cavity-transient). Here its nonnegative occupation weight gives $|\beta|\le a_s$ for every path, which controls rare large-count outcomes. A positive-to-negative flip at fractional time $x$ gives $\beta/a_s=2I_x(r+1,r+1)-1$ exactly, with $I_x$ the beta distribution function. [NIST DLMF, Legendre normalization and Rodrigues formulas](https://dlmf.nist.gov/18).

## Exact probabilities for the photon requirement

Use the two-arm displaced receiver. Split the mode equally, displace the two arms by opposite amplitudes $a_s/\sqrt2$, and accept exactly $j\ge1$ photons in one arm and zero in the other. Guess the sign that would make the other arm vacuum. Displaced photon counting for coherent signals is established. Here the ideal number-resolving measurement is applied to a continuum mode with a fluctuating signal and Gaussian noise. [Banaszek, coherent-state receiver](https://arxiv.org/abs/quant-ph/9901067). [Wittmann et al., photon-number-resolving coherent-state discrimination](https://arxiv.org/abs/0905.2496).

Write $a=a_s$ and let $Z$ be the real Gaussian displacement of variance $\sigma^2$. Conditional on $Z$, the counts are independent Poisson variables with means $(\beta+Z\pm a)^2/2$. Set $F=1+2\sigma^2$, $\tau^2=\sigma^2/F$, and $M_{2j}(x,\tau)=\mathbb E(x+\tau G)^{2j}$ for standard normal $G$. Completing the square gives the label probabilities
$$
 p_\pm(\beta)=\frac{\exp[-a^2-\beta^2/F]}{\sqrt F}\,
           \frac{M_{2j}(a\pm\beta/F,\tau)}{2^j j!}.
 \tag{2}
$$
This is the Gaussian average of the two conditional Poisson probabilities, including the requirement that the other arm is empty. [Marian and Marian, photon-number statistics of squeezed thermal states](https://doi.org/10.1103/PhysRevA.47.4474).

Define $p_{\rm hit}=p_+(a)$ and $p_{\rm false}=p_-(a)$. The corresponding values for a constant negative sign swap labels. Even Gaussian moments have positive power coefficients, so each $p_\pm(\beta)\le e^{a^2}p_{\rm hit}$ for $|\beta|\le a$. This bound holds for arbitrary $j$ and for all multi-flip histories. If $j$ is fixed and $v/s^k\to0$, (2) yields
$$
 p_{\rm hit}\sim\frac{(2a^2)^j}{j!},\qquad
 \frac{p_{\rm false}}{p_{\rm hit}}
   \sim (2j-1)!!\left(\frac{\sigma^2}{4a^2}\right)^j
 \tag{3}
$$
along positive $v$. For $v=0$ the false probability is zero. A fresh terminal window has flip probability $O(\alpha s)$. With $s$ a small constant times $\varepsilon$, (3) makes the false-to-hit ratio $o(\varepsilon)$ when $j\delta>1$, and the uniform acceptance bound makes wrong decisions on flip paths $O(s)$ conditional on acceptance. The no-flip hit probability gives the stated waiting power.

For stopping, test alternate bins with $K_n=0$. The no-immediate-flip check and its probability $e^{-(\nu+\alpha)}$ are the same as in the [vacuum receiver](selector-driven-pointer-delay-buffer-quantum-receiver.md#error-and-waiting-time-of-this-receiver). Its earlier homodyne training gives the sign reference with error $o(\varepsilon)$ in $O(\log(1/\varepsilon))$ bins because the needed quadrature variance stays bounded. Removing the transients and treating both signs symmetrically make the conditional acceptance probabilities independent of earlier sign and cavity states. The no-flip hit gives a lower bound proportional to $p_{\rm hit}$ for every fresh tested bin. Thus the mean wait is at most a constant times $1/p_{\rm hit}$ plus the training time. The same all-path bound gives an upper bound proportional to $p_{\rm hit}$ for the per-bin acceptance.

## Growing the photon requirement at the critical power

For positive noise write
$$
 H_j(z)=\frac{M_{2j}(z,1)}{M_{2j}(0,1)}
       =\sum_{\ell=0}^j\frac{2^\ell j!}{(j-\ell)!(2\ell)!}\,z^{2\ell}
       \ \le\ \cosh(\sqrt{2j}\,z),\quad z\ge0.
 \tag{4}
$$
In (2) the normalized bright and false arguments for a constant positive sign are $z_+=(a+a/F)/\tau$ and $z_-=(a-a/F)/\tau$. For a wrong answer on a one-flip path from positive to negative, the argument is $u(x)z_+$, where
$$
 1-u(x)=\frac{2}{F+1}\,[1-I_x(r+1,r+1)] .
$$
Consequently the wrong probability on that path divided by $p_{\rm hit}$ is at most $e^{a^2}H_j(u(x)z_+)/H_j(z_+)$. The beta weight gives $1-u(x)\ge c_r(1-x)^{r+1}$ uniformly at small noise and $0\le x\le1$.

A useful bound on this moment ratio holds whenever $z^2\ge q j$ for fixed $q>0$. Normalize the terms in (4) to obtain a probability on $\ell$. Consecutive terms have ratio
$$
 \frac{2(j-\ell)z^2}{(2\ell+1)(2\ell+2)} .
$$
Choose $\eta=c\min(1,\sqrt q)$ with a sufficiently small numerical $c>0$. For large $j$ this ratio is at least two up to $\ell=\lfloor2\eta j\rfloor$. Summing the lower terms and comparing to the term at $\lfloor2\eta j\rfloor$ bounds the probability of $\ell<\eta j$ by $C e^{-c'\eta j}$. Taking the expectation of $u^{2\ell}$ under these probabilities gives, for $0\le u\le1$,
$$
 \frac{H_j(uz)}{H_j(z)}
 \le e^{-2\eta j(1-u)}+C e^{-c'\eta j}.
 \tag{5}
$$
Given one flip, its time is uniform. Integrating (5) yields an average wrong-hit ratio at most $C_r(\eta j)^{-1/(r+1)}$. With at least two flips the contribution relative to $p_{\rm hit}$ is $O(s^2)$ by the uniform bound from (2). Thus the accepted error, before the small reference contribution, is bounded by a constant times
$$
 \frac{p_{\rm false}}{p_{\rm hit}}+\alpha s(\eta j)^{-1/(r+1)}+s^2.
 \tag{6}
$$

Take
$$
 s=\kappa\varepsilon j^{1/(r+1)}
$$
with fixed small $\kappa>0$. Under $v\le C\varepsilon^k$, (1) gives $z_+^2\gtrsim \kappa^k j^{k/(r+1)}$. Zero noise can use the simpler vacuum receiver. For $r\ge1$ the ratio $z_+^2/j$ grows at least as a constant times $j^{r/(r+1)}$, so (5) eventually holds with a fixed $\eta$ independent of $\kappa$. The middle term in (6) can be made smaller than a prescribed fraction of $\varepsilon$ by taking $\kappa$ small. The false argument satisfies $z_-=O(a\sigma)$, so $H_j(z_-)=1+o(1)$ for the photon requirements below. Meanwhile its bright denominator obeys
$$
 H_j(z_+)\ \ge\ \frac{z_+^{2j}}{(2j-1)!!}
              \ \ge\ \left(\frac{z_+^2}{2j}\right)^j.
$$
Hence $p_{\rm false}/p_{\rm hit}\le \exp[-(r/(r+1))j\log j+O(j)]$. Choose $j\sim J L_\varepsilon/\log L_\varepsilon$ with $J>(r+1)/r$. The false and multiple-flip terms in (6) are then $o(\varepsilon)$. Since $p_{\rm hit}\ge c\,a^{2j}/(2^j j!)$ by (2),
$$
 \limsup_{\varepsilon\downarrow0}
 \frac{\log W\,\log L_\varepsilon}{L_\varepsilon^2}
 \ \le\ \frac{k(r+1)}{r}\qquad(r\ge1)
$$
for the optimal choice of such a receiver. This is an upper bound on the optimal quantum wait as well.

For $r=0$, $z_+^2\gtrsim\kappa j$ and one can use $\eta$ proportional to $\sqrt{\kappa}$ at small $\kappa$. The term $s(\eta j)^{-1}$ in (6) is then $O(\sqrt\kappa\,\varepsilon)$. For the false-to-bright ratio, apply (5) at $u=z_-/z_+\to0$. The ratio is at most $C e^{-c_\kappa j}$. A sufficiently large constant times $L_\varepsilon$ photons makes this $o(\varepsilon)$. The same lower bound on $p_{\rm hit}$ gives $\log W=O(L_\varepsilon^2)$.

## Keeping the terminal window proportional to the error

The widening of the window is consequential. If $s=\kappa\varepsilon$, $v\sim V_* \varepsilon^k$ with $V_*>0$, and $b$ is fixed, then $z_+\to z_*>0$. Any fixed $j$ leaves a nonzero false fraction. For a growing $j$,
$$
 \frac{\log H_j(z_+)}{\sqrt{2j}}\longrightarrow z_* .
$$
The upper bound follows from (4). For the lower bound, the Gaussian moment can be written as $H_j(z)=e^{-z^2/2}\mathbb E[\cosh(zR)]$ with $R^2$ chi-square of $2j+1$ degrees of freedom. Concentration of $R/\sqrt{2j}$ near one supplies the lower bound. Also $\log H_j(z_-)/\sqrt{2j}\to0$ by (4). Thus the least $j$ bringing the no-flip false-to-hit ratio to a fixed positive multiple of $\varepsilon$ satisfies $j\sim L_\varepsilon^2/(2z_*^2)$. Since the no-flip fraction of all hits is bounded below, this photon scaling is necessary for this fixed-window receiver. With small $\kappa$ it is sufficient by the uniform acceptance bound on all flip paths, which gives $O(s)$ accepted error from flips. The exact hit formula is
$$
 p_{\rm hit}=\frac{e^{-a^2-a^2/F}}{\sqrt F}\,
           \tau^{2j}\frac{\binom{2j}{j}}{4^j}H_j(z_+).
$$
Here $\tau^2\asymp\varepsilon^k$, so the fixed-window receiver has $\log W\sim k L_\varepsilon^3/(2z_*^2)$ with that choice of $j$. The wider window instead admits more one-flip paths while the higher photon test suppresses all but flips close to the endpoint.

## Independent checks

Independent Gauss–Hermite quadrature of the joint Poisson outcomes for $r=0,1,2$ and photon requirements through $32$ agreed with (2) to $2\times10^{-11}$ in log probability. The positive moment polynomial in (4) also agreed with the raw Gaussian moment recurrence through $j=999$ to $2\times10^{-9}$ in log moment.

With one stage of rate $2.4$, $b=U=1$, and fixed window $s=\varepsilon/10$, take $\sigma^2=a_s^2$, so $z_*\!=2$. At $L_\varepsilon=20,50,100$ the first photon requirements bringing the no-flip false-to-hit ratio below $\varepsilon$ were $59,334,1293$. Their ratios to $L_\varepsilon^2$ were $0.1475,0.1336,0.1293$, approaching $1/8$. The corresponding values of $-\log p_{\rm hit}/L_\varepsilon^3$ were $0.5069,0.4246,0.3995$, approaching $3/8$.

With the widened window, $L_\varepsilon=80$, and the noise variance fixed at the value for the unwidened baseline window, the following are exact-count calculations. The one-flip error ratio integrates the wrong-label probability over a uniform flip position and divides by $p_{\rm hit}$. Its last column includes the factor from (5).

| Response stages | Photons needed for $p_{\rm false}/p_{\rm hit}\le\varepsilon$ | One-flip error ratio times $j^{1/(r+1)}$ |
|---:|---:|---:|
| 0 | 40 | 0.67496 |
| 1 | 24 | 0.38883 |
| 2 | 22 | 0.36087 |
