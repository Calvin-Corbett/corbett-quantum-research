# Readout when both the homodyne current and click record are binned

A detector that stores one homodyne integral and one click total per bin loses information about the initial state even when its integrated signal has negligible Gaussian noise. One real flip and two real flips can give the same occupation fraction in a bin, including when its ending state is known. With both channels binned, the bin width must go to zero in units of the mean time between detected clicks to permit asymptotically error-free readout in this model.

## Model and result

Use the symmetric diagonal qubit of the [false-click calculation](selector-driven-pointer-false-counts.md). The preparations are equally likely and the pointer is $S_t=\pm1$. Every genuine flip produces an unmarked click at rate $j$, and independent false clicks arrive at rate $d$. Write $\nu=j+d$ and hold the genuine fraction $r=j/\nu$ fixed in $(0,1)$. The homodyne observation obeys $dY_t=bS_t\,dt+dW_t$. The accessible record consists of the click total and the increment of $Y$ in each aligned time bin of width $\delta$, starting at preparation. These are direct classical postprocessings of the diagonal quantum measurement record. The calculation uses diagonal pointer dynamics throughout.

In units with homodyne drift magnitude one, the bin width is $U=b^2\delta$, the total click rate is $\epsilon=\nu/b^2$, and the expected number of clicks per bin is $\lambda=\epsilon U=\nu\delta$. Write $V$ for the rescaled average homodyne drift in the first bin. Conditional on the pointer path, $V=U^{-1}\int_0^U S_t\,dt+U^{-1/2}Z$ with $Z$ standard normal and independent of the clicks. Let $e_\infty$ be the minimum equal-prior error from the entire accessible record.

For $U\to\infty$ and $\lambda\to0$,
$$
 e_\infty=\frac r2\lambda\sqrt{\frac{\log U}{U}}
       +\frac{\lambda^2}{2}C_2(r)
       +o\left(\lambda\sqrt{\frac{\log U}{U}}+\lambda^2\right),
 \qquad
 C_2(r)=
 \begin{cases}
 r^2, & 0<r\le \tfrac12,\\
 (1-r)(3r-1), & \tfrac12<r<1.
 \end{cases}
 \tag{1}
$$
The first term is also $(r/2)\epsilon\sqrt{U\log U}$. Over the same joint limit the [click-only binning calculation](selector-driven-pointer-binned-click-timing.md) with a full homodyne waveform gives $(r/2)\epsilon\log U$. The two contributions in (1) have comparable size when $\lambda$ is of order $\sqrt{\log U/U}$. The two-click term can dominate even when multiple clicks in a bin are rare.

More generally, as $\epsilon\to0$, the error tends to zero if and only if $\lambda\to0$. If $\lambda\to\lambda_0\in(0,\infty)$, then
$$
 \liminf e_\infty\ \ge\ \frac{e^{-\lambda_0}\lambda_0^2}{2}C_2(r)>0 .
 \tag{2}
$$
If $\lambda\to\infty$, then $e_\infty\to1/2$. This gives an acquisition condition for the limiting projective readout of these two preparations. For example, increasing $b$ at fixed $j,d,\delta>0$ makes the homodyne average arbitrarily precise while leaving the positive lower bound (2).

## The first-bin overlaps

Give the decoder the true pointer at the end of the first bin and the ordinary observations through that bin. From the ending pointer it can generate all future data with fresh flip, background, and Gaussian noise. The extra information can only lower its error. Conditional on $K=n$ total clicks, the number $m$ of genuine flips has probability $q_m=\binom nm r^m(1-r)^{n-m}$. For an ending pointer of $+1$, the even $m$ components have initial pointer $+1$ and the odd $m$ components have initial pointer $-1$. Let $R_n$ be the integrated minimum of the two mixtures for this ending sign, with the probabilities $q_m$ as their weights. The negative ending sign gives an equal reflected overlap, canceling the equal-prior factor $1/2$. In particular,
$$
 e_\infty\ge \Pr(K=1)R_1+\Pr(K=2)R_2 .
 \tag{3}
$$

For $K=1$ and ending pointer $+1$, put $a=\sqrt U$ and $x=(1-V)a$. With a false click, $x$ is standard normal. With a genuine click, its mean is uniform on $[0,2a]$ since the genuine time is uniform in the bin. Thus, using the standard normal density $\varphi$ and distribution function $\Phi$,
$$
 g_a(x)=\frac{\Phi(x)-\Phi(x-2a)}{2a},
 \qquad
 R_1=\int_{\mathbb R}\min\{(1-r)\varphi(x),rg_a(x)\}\,dx .
 \tag{4}
$$
For large $U$, set $s_U^2=\log U+2\log[2(1-r)/(r\sqrt{2\pi})]$ and take $s_U>0$. The ratio $g_a/\varphi$ is increasing because it is the uniform average of $\exp(xt-t^2/2)$ over $0\le t\le2a$. The unique density crossing $c$ satisfies
$$
 c^2=s_U^2-2\log[\Phi(c)-\Phi(c-2a)] .
$$
For large $U$ it lies between $s_U$ and $2s_U$, by comparing the densities at these arguments. The normal tail bound on that interval gives $c-s_U=O_r(1/(a s_U^2))$. Integrating the uniform mixture up to $c$ gives $r[c+O_r(1/(a s_U^2))]/(2a)$. The remaining Gaussian integral is $r[1/c+O_r(c^{-3})]/(2a)$, from the crossing equation and the Gaussian tail expansion by integration by parts. Hence
$$
 R_1=\frac{r}{2\sqrt U}\left(s_U+\frac1{s_U}+O_r(s_U^{-3})\right)
       \ \sim\ \frac r2\sqrt{\frac{\log U}{U}} .
 \tag{5}
$$

For $K=2$ and ending pointer $+1$, consider the noiseless fraction $z$ of the bin spent at $+1$. Conditional on $m$ actual flips, their times are the order statistics of $m$ independent uniforms. The lengths between them, normalized by the bin width, have a uniform distribution on the simplex. With $m=0$ the fraction is the atom $z=1$, with $m=1$ it is uniform, and with $m=2$ it is the sum of the first and last lengths with density $2z$. These are the conditional occupation laws of the symmetric telegraph process in normalized coordinates. [Cinque and Orsingher, conditional telegraph distributions](https://arxiv.org/abs/2003.04044).

The $m=0$ atom has vanishing overlap with the bounded odd-component density after Gaussian smoothing. To see this, split its contribution inside and outside a fixed small neighborhood of $z=1$, take the noise to zero, and then shrink the neighborhood. Each continuous component converges in $L^1$ under this smoothing. Consequently
$$
 R_2\ \longrightarrow\ \int_0^1 \min\big\{2r^2 z,\ 2r(1-r)\big\}\,dz=C_2(r).
 \tag{6}
$$
A nonzero overlap persists over the range $0<z<1$. Each such $z$ can come from opposite preparations with the same observed total and ending sign.

## Recovering the ending sign from the actual record

Suppose first that the first bin is empty. Classify using the sum of the homodyne increments in the empty prefix ending just before the first occupied bin. If there are $k\ge1$ empty bins, the sign error is $\Phi(-\sqrt{kU})$. Including the probability of each prefix gives error at most $(1-e^{-\lambda})\sum_{k\ge1}\Phi(-\sqrt{kU})=O(\lambda e^{-U/2})$ as $U\to\infty$.

If the first bin is occupied and the second is empty, estimate the first bin's ending sign from the sign of the second bin average. If the second bin has one click and the third is empty, estimate the sign at the end of the second bin from the third bin average. Then reverse this sign to infer the first bin's ending sign if $|V_2|<1-U^{-1/4}$, where $V_2$ is the second bin average. With one genuine flip the noiseless $V_2$ is uniform on $[-1,1]$, giving error $O(U^{-1/4})$ for this flip test. With a false click the noiseless $|V_2|$ is one, and the error of declaring a flip is bounded by a Gaussian tail at $U^{1/4}$. The remaining second- and third-bin layouts have probability $O(\lambda^2)$. Uniformly in the first bin data, the ending-sign error is bounded by
$$
 \Phi(-\sqrt U)+O(\lambda U^{-1/4}+\lambda^2).
$$
Using the Bayes rule of (3) with this sign estimate costs at most that bound times the probability the first bin is occupied. If $K\ge3$ in the first bin, the decoder can guess at cost $O(\lambda^3)$ in total. All of these extra errors are $o(\lambda\sqrt{\log U/U}+\lambda^2)$ in the stated joint limit. Substituting the Poisson probabilities and (5)–(6) into (3) gives (1).

For bounded $U$ and $\epsilon\to0$, guessing when the first bin is occupied and using the empty-prefix rule otherwise gives an $O(\epsilon)$ upper bound. Indeed $\Pr(K\ge1)\le\epsilon U$ and the monotone Gaussian tail sum is at most $U^{-1}\int_0^\infty\Phi(-\sqrt t)\,dt=1/(2U)$. Together with (1), this gives vanishing error throughout the regime $\lambda\to0$.

## Dense bins

The first-bin bound (3) using $K=2$ proves (2). When $\lambda$ diverges, give the decoder both the true noiseless occupation fraction and the ending pointer. The Gaussian average and future data can both be generated from this augmented record.

Conditional on $K=n$ and ending pointer $+1$, group the simplex spacings by sign. The fraction $z$ has law $P_k=\mathrm{Beta}(k+1,k)$ with $m=2k$ genuine flips for $k\ge1$, and law $Q_k=\mathrm{Beta}(k+1,k+1)$ with $m=2k+1$. Take $P_0$ to be the atom at one. For $k\ge1$, the density ratio $dQ_k/dP_k=(2k+1)(1-z)/k$ has mean one and variance $1/(2k)$ under $P_k$. Cauchy–Schwarz gives $\mathrm{TV}(P_k,Q_k)\le1/(2\sqrt{2k})$. The conditional total variation between the two preparations, including their ending signs, is bounded by
$$
 \sum_k |q_{2k}-q_{2k+1}|+2\sum_k q_{2k+1}\,\mathrm{TV}(P_k,Q_k).
 \tag{7}
$$
Here missing $q_m$ are zero and the reflected ending sign gives the same unnormalized mixture difference. The first sum is at most twice the maximum binomial mass by unimodality, and that mass is $O_r(n^{-1/2})$ by Stirling's formula. In the second sum the probability of $m<nr/2$ is $O_r(n^{-1})$ by Chebyshev; on the complementary range, $k$ is of order $n$ for large $n$. Thus the variation in (7) is $O_r(n^{-1/2})$. As $\lambda\to\infty$, $K$ goes to infinity in probability, so the averaged total variation goes to zero. Even this augmented record gives error $1/2-o(1)$. The subsequence alternatives of a positive finite limit or divergence of $\lambda$ establish necessity of $\lambda\to0$.

## Checks and prior work

Direct Gaussian quadrature at $U=10^6$ gives the conditional errors below. The approximation for $R_1$ uses both displayed terms in (5). A separate integration of the noiseless beta mixtures at $n=1024$ gives $\sqrt{n}\,\mathrm{TV}=0.79837$ at $r=1/4$ and $0.46064$ at $r=3/4$, consistent with the bound (7).

| $r$ | $R_1$ | $R_1$ divided by the two-term approximation | $R_2$ | $C_2(r)$ |
| --- | ---: | ---: | ---: | ---: |
| $1/4$ | 0.00052305 | 0.99670 | 0.06301460 | 0.06250 |
| $1/2$ | 0.00097805 | 0.99567 | 0.25000165 | 0.25000 |
| $3/4$ | 0.00135726 | 0.99408 | 0.31250014 | 0.31250 |

Prior qubit readout studies compare boxcar averages with time-resolved likelihoods for relaxation or for pulses with random onset. The result here is quantifies joint binning of a homodyne signal and a count channel with genuine flips and background clicks. It uses the occupation overlap even when the ending state is supplied. [Gambetta et al., continuous QND readout](https://arxiv.org/abs/cond-mat/0701078). [D’Anjou and Coish, single-shot readout postprocessing](https://arxiv.org/abs/1311.2979). [Myerson et al., time-resolved photon counts](https://arxiv.org/abs/0802.1684).
