# The bandwidth needed for a finite clock to approach the continuum limit

Use the two equiprobable uniform kick intervals with centers $0,1$, half-width $a$ and critical generator variance cap $3(\pi/2)^2$. For a centered generator law define its scaled spectral radius $B(a)=a\sup|p|$, and let $N(a)$ count its populated generator values when that count is finite. Write $\Lambda=\log(1/a)$, $A_4=\pi^4/60$ for the four-level quartic error coefficient, and $F_*=1.5472942194\ldots$ for the [unrestricted sharp coefficient](selector-gaussian-clock-sharp-quartic-law.md).

- If $B(a)=o(\Lambda)$, the quartic error coefficient is at least $A_4$. The same lower bound holds if $N(a)=o(\Lambda)$, even with unrestricted generator radius.
- A finite clock with $B(a)=O(\Lambda)$ and $N(a)=O(\Lambda)$ can beat $A_4$ by a fixed amount. Every fixed proportional cap $B(a)\le C_0\Lambda$ leaves a strict gap above $F_*$.
- Attaining $F_*$ requires $B(a)/\Lambda\to\infty$. Every cap with that growth permits a finite clock achieving $F_*$. In particular the construction needs only $O(\Lambda L(a))$ levels for any prescribed $L(a)\to\infty$, however slowly.

All error coefficients here refer to the limit or lower limit of $e/a^4$. These are approximate readout results for the shift-only clock of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The bounded-radius analytic obstruction still excludes exact readout across a filled interval for each individual clock with bounded generator spectrum.

## Quantitative smallness of the cross-label tail

Symmetrize the centered generator law by the coherent direct sum with its reflection, preserving radius and variance. If the original law has finite $N$, the new count is at most $2N$. The two original receivers can act on their respective summands. For the lower bounds it suffices to consider sequences with $e=O(a^4)$. The [filtered witness and core concentration](selector-gaussian-clock-quartic-constant.md#concentration-at-four-momenta) give $\int_{|p|>R}p^2\,d\mu_a=O(a)$ for fixed sufficiently large $R$. Let $\tau_a$ be the pushforward of $p^2e^{ip}\,d\mu_a/a$ from $|p|>R$ to $y=ap$. Its total variation is bounded. Along a subsequence $\tau_a$ converges against continuous functions vanishing at infinity to $\tau$.

For a label function $g$ orthogonal to $1,t$, set $Q_g(y)=\mathbb E[g(T)e^{-iyT}]$ for uniform $T$ on $[-1,1]$. The normalized output $a^{-3/2}\phi_j Q_g(ap)$ has norm at most a constant times $\|g\|_2$. This follows from the tail estimate and $|Q_g(y)|\le C\|g\|_2\min\{y^2,1\}$. Its wrong-effect norm is $O(\sqrt a)\|g\|_2$. Inserting the two receiver effects therefore bounds the cross overlap by $O(\sqrt a)\|g\|_2\|k\|_2$. The part of that overlap with $|p|\le R$ is $O(a)\|g\|_2\|k\|_2$. Consequently
$$
 \left|\int \overline{Q_g(y)}Q_k(y)\,\frac{d\tau_a(y)}{y^2}\right|
 \le C_R\sqrt a\,\|g\|_2\|k\|_2.
 \tag{1}
$$

Choose a fixed even smooth probability bump and let $\eta_s$ be its dilation to support $[-s,s]$. Use tests $g,k$ that are second derivatives of this bump translated to two points in $[-1+s,1-s]$. Their norms are $O(s^{-5/2})$. Integration by parts in (1) then gives
$$
 \left|\int y^2|\widehat\eta_s(y)|^2 e^{ixy}\,d\tau_a(y)\right|
 \le C_R\sqrt a\,s^{-5},\qquad |x|\le 2-2s.
 \tag{2}
$$
A factor from the uniform label normalization has been absorbed into the constant. Equation (2) is a finite-width version of the [affine signed-tail condition](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-signed-tail-is-affine-on-the-interval-of-label-differences).

## Generator radius and continuation past the endpoints

Suppose first that the scaled spectral radius is finite. Set $f_a(x)=\widehat\tau_a''(x)$. Since $1-|\widehat\eta_s(y)|^2=O(s^2y^2)$, equation (2) gives
$$
 |f_a(x)|\le C_R\big(\sqrt a\,s^{-5}+s^2B^4\big),
 \qquad |x|\le 2-2s .
$$
For $B=O(\Lambda)$ take $s=a^{1/14}$. The bound is $O(a^{1/8})$ there. Also on the real axis $|f_a^{(n)}|\le C_R B^{n+2}$.

If $B\le C_0\Lambda$, those estimates imply $f_a\to0$ on a slightly larger fixed interval $[-2-\eta,2+\eta]$ for some $\eta>0$ depending on $C_0$. Here is a real-variable continuation estimate. Choose $c=2-\ell/2$ and use $I_0=[c-\ell,c]$ and $I=[c-\ell,c+\ell]$ for a small fixed $\ell$. For any polynomial $P_n$ of degree $n$, Lagrange interpolation at the $n+1$ equally spaced nodes of $I_0$ gives
$$
 \sup_I |P_n|\le(4e)^n\sup_{I_0}|P_n|.
$$
Indeed the numerator in each Lagrange factor is bounded by $(2\ell)^n$ and its denominator is $(\ell/n)^n j!(n-j)!$ at node $j$. For the Taylor polynomial of $f_a$ around $c$ the remainder on $I$ is at most
$$
 C_R B^2\left(\frac{eB\ell}{n+1}\right)^{n+1}.
$$
Take $n=\lfloor \alpha\Lambda\rfloor$ with $\alpha=(1/8)/(2\log(4e))$. For sufficiently small $\ell$ the multiplied remainder tends to zero, because $eC_0\ell/\alpha<1/(8e)$ can be imposed. The smallness on $I_0$ also survives the interpolation factor. The negative endpoint follows by applying the same estimate to $f_a(-x)$. One may take $\eta=\ell/2$. This argument uses only real-axis derivative bounds and an elementary polynomial estimate.

For smooth compactly supported tests the Fourier transform of the test times $y^2$ is continuous and vanishes at infinity. Thus the weak limit satisfies $\widehat\tau''=0$ in distributions throughout the larger interval. Write $\widehat\tau(x)=A+B_0 x$ there and $\gamma=-B_0/6$. In the [receiver-independent tail budget](selector-gaussian-clock-unrestricted-quartic-bracket.md#a-receiver-independent-budget-for-three-overlaps), the two endpoint evaluations now force tail variance at least $|A|+6(2+\eta)|\gamma|$. The filtered term still averages the affine transform on $[-2,2]$ and gives $A$. At critical variance the quartic lower bound becomes
$$
 F(2+\eta),\qquad
 F(L)=A_4\,\frac{(6L)^2}{(6L)^2+[4/(15r^2)](3\pi^2+36)},\qquad r=\pi/2.
$$
This is strictly above $F(2)=F_*$. In particular an asymptotically optimal family cannot have any sequence of widths along which $B/\Lambda$ stays bounded.

If $B=o(\Lambda)$, the same polynomial argument extends the smallness to any fixed real interval. Use a fixed interior interval such as $[-1,1]$, and for each prescribed larger compact interval choose the Taylor order with a sufficiently small positive prefactor of $\Lambda$. The ratio in the remainder now tends to zero on every such compact. Hence $\widehat\tau$ is affine on the entire real line. Its boundedness forces zero slope, and the quadratic-mode lower bound gives $A_4$.

## A count bound without a generator radius bound

For a finite spectrum, the left side of (2) is the absolute value of an exponential polynomial with at most $2N(a)$ terms and purely imaginary exponents. The Turán–Nazarov inequality bounds its supremum on any fixed larger interval by $(C|I|/|I_0|)^{2N(a)-1}$ times its supremum on a fixed interior subinterval $I_0$. For imaginary exponents the factor depends on the interval sizes and the number of terms. Taking $s$ fixed in (2), if $N=o(\Lambda)$ the exponential factor is $a^{-o(1)}$ and the product still tends to zero. [Nazarov, local estimates for exponential polynomials, Theorem I](https://www.mathnet.ru/php/archive.phtml?jrnid=aa&option_lang=eng&paperid=397&wshow=paper).

For every fixed $s$ the multiplier $y^2|\widehat\eta_s(y)|^2$ is continuous and vanishes at infinity. Passing to the weak limit, its product with $\tau$ has identically zero Fourier transform and is the zero measure. As $s$ decreases to zero, $\widehat\eta_s$ tends to one uniformly on every compact. Hence $\tau$ is supported at $0$ and again $\gamma=0$. This proves that any family with a fixed improvement over $A_4$ needs a number of populated levels of at least logarithmic order as $a$ shrinks, independently of how large their frequencies are.

## A finite construction at logarithmic radius

Use the [cubic tail](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-least-expensive-cubic-tail) widened to half-width $T=2+2\epsilon$. Multiply its nonnegative weights at $y$ by $\operatorname{sinc}^{n}(\epsilon y/n)$ with $n$ even. This is the Fourier transform of the convolution of $n$ uniform laws on $[-\epsilon/n,\epsilon/n]$, an even probability kernel with support in $[-\epsilon,\epsilon]$. Thus the cubic sine coefficient is preserved on $[-2,2]$ for every $n$. The scaled tail second moment is between $12$ and $6T$, the lower bound following from the endpoint constraint on the retained cubic.

Use the rounded tail and detuned core of the [sharp quartic receiver](selector-gaussian-clock-sharp-quartic-law.md#a-receiver-that-attains-all-three-costs), which before truncation gives quartic error at most $F(T)$. Its estimates are uniform over bounded $T$ near $2$ and all $n$: the tail mass and second moment stay bounded in scaled units, the polynomial is exact on the difference interval, and phase rounding changes the high output maps by $O(a^{5/2})$. For radius cap $B$ take the largest even $n\le\epsilon B/4$. When $|y|\ge B/2$, the multiplier is at most $2^{-n}$. After rounding, projecting out the populated levels with $|ap|>B$ removes probability at most $C a^3 2^{-n}$ for small $a$. If $\epsilon B\ge16\Lambda$, this is $o(a^4)$. Compressing the receiver increases the square root of the error by at most the square root of this discarded probability before normalizing the retained probe. The symmetric cutoff cannot raise variance. The sampled tail spacing stays bounded below in $y$, so at most $O(B)$ populated levels remain.

With fixed $\epsilon>0$, a sufficiently large fixed multiple of $\Lambda$ meets the radius condition and gives the strict improvement $F(T)<A_4$. When $B/\Lambda\to\infty$, choose $\epsilon\to0$ with $\epsilon B\ge16\Lambda$. Then $F(T)\to F_*$, proving sufficiency for the sharp unrestricted coefficient. This can use only $O(\Lambda L(a))$ levels for a chosen slowly diverging factor $L(a)$. The construction works with finite spectra at every width.

An independent sum took $\epsilon=\Lambda^{-1/2}$, $B=32\Lambda/\epsilon$ and $n=2\lfloor\epsilon B/8\rfloor$. At $\Lambda=8,16,32$ the computed scaled tail variance was $16.1204,14.9389,14.0908$, approaching $12$. The discarded probability divided by $a^4$ was below $10^{-48},10^{-89},10^{-168}$, respectively. Direct sine sums agreed with the retained cubic coefficients at four frequencies. The analytic tail bound and the receiver estimate give the claimed rates.
