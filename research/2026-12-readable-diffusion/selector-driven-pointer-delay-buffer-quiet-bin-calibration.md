# Rare quiet bins can restore polynomial parity calibration

A fixed positive mixed noise floor forces [exponential calibration waiting](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md). A fluctuating detector can have positive mixed noise in every bin and still allow polynomial waiting. In the white Gaussian model below, the deciding condition is whether sufficiently quiet bins occur at least as often as a power of the noise threshold.

## Model and criterion

Keep the diagonal pointer with immediate and delayed Poisson rates $\nu$ and $\alpha>0$ per bin, count report $K_i=J_i+H_{i-1}$, and fixed response cascade of $r$ stages. Set $k=2r+1$. Given the sign trajectory, the signal field has quadrature mean $(\sqrt U Q_r(t),0)$, with vacuum covariance units. In bin $i$, add independent real Gaussian displacement noise in the signal quadrature, with white variance $V_i$. Thus the covariance per real temporal mode in bin $i$ is $\operatorname{diag}(1+V_i,1)$. The $V_i$ are independent identically distributed, independent of the clocks, and bounded above. Conditional on the sign path and the variance sequence, fields on disjoint windows factorize. Write $F(x)=\Pr(V_i\le x)$. The first comparison gives the receiver a classical variance tag when a bin starts. Later constructions read or bypass the tag. Selecting optical data on a classical estimate of the channel has precedents in fluctuating optical links. The calculation here concerns a waiting law for hidden terminal parity. [Usenko et al., selection on a measured fading channel](https://arxiv.org/abs/1208.4307).

There are constants $c,d,C>0$ depending only on the fixed clocks and signal response such that, for sufficiently small $\varepsilon$ and any $x\ge C\varepsilon^k$, even with variance tags,
$$
 W(\varepsilon)\ \ge\
 c\min\left\{\frac{\varepsilon^{-k}}{F(x)},
                   \exp\!\left(\frac{d x}{\varepsilon^k}\right)\right\}.
 \tag{1}
$$
A positive fixed lower noise floor is the case $F(x)=0$ at some fixed $x>0$. In contrast, if $F(x)\ge c_0x^\beta$ for all small $x>0$ and some finite $\beta\ge0$, then polynomial waiting is possible. This condition on $F$ is also necessary for any fixed polynomial bound as $\varepsilon\downarrow0$. In particular, retaining the vacuum order $W=\Theta(\varepsilon^{-k})$ requires a positive atom at $V_i=0$, and that atom suffices. Arbitrarily small positive noise alone can give a larger polynomial power.

For example, if $F(x)\sim C_0x^\beta$ with $\beta>0$, the bounds give
$$
 W(\varepsilon)\gtrsim
  \frac{\varepsilon^{-k(1+\beta)}}{[\log(1/\varepsilon)]^\beta},
 \qquad
 W(\varepsilon)=O\!\left(\varepsilon^{-kj-\beta(k+1/j)}\right)
 \quad\text{for each fixed integer }j\ge1.
 \tag{2}
$$
The second bound uses exactly $j$ photons in the conclusive arm. One can choose the best integer $j$ for the given tail. These estimates leave a gap in the optimal polynomial exponent. Very thin tails give stronger lower bounds. For instance $F(x)\le e^{-c_0/x^\beta}$ with $\beta>0$ implies $\log W=\Omega(\varepsilon^{-k\beta/(1+\beta)})$ by choosing $x$ of order $\varepsilon^{k/(1+\beta)}$ in (1).

## Lower bound for any causal quantum receiver

For a fixed receiver, let $A_i(v)$ and $B_i(v)$ be the probabilities of first stopping in bin $i$ correctly and incorrectly, conditional on its tag $V_i=v$. Previous optical records, training and private randomness are part of the receiver. The tag is independent of the pointer history. Conditioning on earlier tags too, the noisy field can be generated causally from the corresponding vacuum field by independent classical displacements. The [all-receiver bound from the vacuum calculation](selector-driven-pointer-delay-buffer-quantum-receiver.md#a-bound-for-every-quantum-receiver) applies uniformly, and convexity gives after averaging earlier tags
$$
 B_i(v)\ge c_1 A_i(v)^{1+1/k}.
 \tag{3}
$$
Any pure coherent-field experiment that simulates the noisy output with tags also offers at least as much readout information. In particular the [finite-time obstruction to a conclusive zero-error answer](selector-driven-pointer-delay-buffer-quantum-receiver.md#a-bound-for-every-quantum-receiver) continues to hold.

For the high-noise bins use a second, different constraint. Reveal the pointer history up to the last $s$ of bin $i$, and all immediate flips in that bin. The fresh delayed clock still has both parities with probabilities at least $m(s)=(1-e^{-2\alpha s})/2\ge c_\alpha s$ for $s\le1$, where $c_\alpha=\alpha e^{-2\alpha}$. Conditional on $v>0$, the final output can be generated from a classical Gaussian record with mean $\sqrt U Q_r$ and noise variance $v$, using the [vacuum packet and displacement representation](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md#a-gaussian-record-that-can-simulate-any-receiver). For two late paths the squared difference of the classical drift is bounded by $4D^2s^k$ in $L^2$, with $D=\sqrt U\prod_\ell\lambda_\ell/(r!\sqrt{k})$. Earlier optical records have the same conditional state for that pair of paths. Thus the receiver's first-stop effect in this bin is a randomized test of the final classical record for purposes of this comparison.

The log likelihood between the two final records has mean $M/2$ and variance $M$ under the numerator law, where $M\le4D^2 s^k/v$. If this upper bound is at most one, its probability of exceeding one is at most $\exp[-v/(32D^2s^k)]$. An event of probability $p$ under the numerator law has probability at least $e^{-1}(p-\exp[-v/(32D^2s^k)])$ under the other. This follows by restricting its likelihood integral to log likelihood at most one. Averaging over opposite histories and then over the revealed prefix gives
$$
 B_i(v)\ge e^{-1}m(s)
       \left[A_i(v)-2e^{-v/(32D^2s^k)}\right].
 \tag{4}
$$
The factor two accounts for the two possible guesses. [Cameron and Martin, translations of Wiener integrals](https://www.jstor.org/stable/1969276).

Let $W$ be the mean wait of the rule and $N=\lceil4W\rceil$. Its correct stop probability in the first $N$ bins is at least $1/2$ at total error at most $\varepsilon\le1/4$. Either at least $1/4$ of this probability comes from tags $v\le x$, or at least $1/4$ comes from tags $v>x$. In the first case, integrate (3) over $v\le x$ and sum over bins. Jensen's inequality on a set of mass $NF(x)$ gives $\varepsilon\ge c_1\,4^{-(1+1/k)}[NF(x)]^{-1/k}$. In the second case, set $s=8e\varepsilon/c_\alpha$. For small $\varepsilon$ and $x\ge4D^2s^k$ one can use (4), with $e^{-1}m(s)\ge8\varepsilon$. Summing gives $N\exp[-x/(32D^2s^k)]\ge1/16$. Since $N\le5W$ for $W\ge1$, the two cases prove (1).

If $W=O(\varepsilon^{-p})$, choose $x$ equal to a sufficiently large constant times $\varepsilon^k\log(1/\varepsilon)$ so that the exponential term in (1) exceeds that waiting bound. Then $F(x)\gtrsim\varepsilon^{p-k}$. This is a necessary lower power bound on $F$ because $x(\varepsilon)$ runs through every sufficiently small positive value, and any exponent strictly larger than $(p-k)/k$ absorbs the logarithm. When $p=k$, it implies $F(0)>0$ by right continuity. Conversely, a tagged bin with $v=0$ can use the vacuum trigger. A polynomial lower bound on $F$ suffices even without an atom by using the receiver below.

## Selection using the variance or a continuum pilot

Use alternate candidate bins with $K_i=0$, and a terminal window $s=\kappa\varepsilon$ with $\kappa$ small and fixed. The [transient-removing mode](selector-driven-pointer-delay-buffer-multiphoton-mixedness.md#a-temporal-mode-with-bounded-amplitude-on-every-flip-path) gives real signal amplitude $\pm a_s$ on constant signs and $|\beta_s|\le a_s$ on all paths, with $a_s^2\asymp s^k$. In its two-arm receiver, accept exactly $j$ photons in one arm and vacuum in the other. For fixed $j$, the hit probability on a constant sign is at least $c_j a_s^{2j}$ for bounded $v$. The false probability on a constant sign is at most $C_j v^j$, by the count moment in its nominally nulled arm. On every path the acceptance probability is at most $C_j(a_s^{2j}+v^j)$. These facts follow directly from the [displaced Gaussian count formula](selector-driven-pointer-delay-buffer-multiphoton-mixedness.md#exact-probabilities-for-the-photon-requirement).

With tags, accept only bins of variance at most $x_j=c_j'\varepsilon^{k+1/j}$ with sufficiently small constant $c_j'>0$. The false-to-hit ratio on no-flip paths is then $O(v^j/s^{kj})$ with a constant small enough to meet the error budget. The probability of a final-window flip is $O(\alpha s)$, and the uniform acceptance bound controls its weight even after postselection. Train the running sign reference in earlier even bins by the [homodyne procedure](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-sign-reference-from-detections-before-the-trigger) with a fixed smooth response-compensated weight. The variance is uniformly bounded, so Gaussian noise conditional on the tags is uniformly sub-Gaussian and the training reaches $o(\varepsilon)$ error in $O(\log(1/\varepsilon))$ bins. The no-flip hit and quiet tag give a per-candidate probability bounded below by $c\, s^{kj}F(x_j)$. Hence $W=O(\varepsilon^{-kj}/F(x_j))$. This proves sufficiency of a power tail and the upper side of (2).

In the ideal continuum the exact tag can be recovered causally from a fixed early homodyne interval of duration $T$. Its record has bounded drift and noise amplitude $\sqrt{1+V_i}$, so
$$
 [Y]_T=(1+V_i)T
$$
almost surely. For example, squared increments along the usual nested dyadic partitions converge to this quadratic variation. The drift gives no contribution. The prefix measurement leaves the disjoint terminal field available. This is an exact noise-variance read in the white continuum, and it uses arbitrarily fine homodyne resolution. [Föllmer, pathwise quadratic variation](https://www.numdam.org/item/?id=SPS_1981__15__143_0).

## A finite photon-counting pilot with no tag

On a fixed early interval use $M$ orthonormal real temporal modes and require all of them to give vacuum. The signal means $\beta_\ell$ in coherent amplitude units obey $\sum_\ell|\beta_\ell|^2\le UT/4$ by Bessel's inequality and $|Q_r|\le1$. Conditional on the path and variance $v$, each mode is coherent with independent Gaussian amplitude displacement of variance $v/4$. The probability of passing the pilot is exactly
$$
 \left(1+\frac v2\right)^{-M/2}
  \exp\left[-\frac{\sum_{\ell=1}^M|\beta_\ell|^2}{1+v/2}\right].
 \tag{5}
$$
The last factor is between $e^{-UT/4}$ and one uniformly in $M$. Thus the vacuum pilot weights variance $v$ by $h(v)^M$ up to fixed factors, with $h(v)=(1+v/2)^{-1/2}$. It does not require knowing the pilot drift or explicitly estimating $v$.

For $F(x)\sim C_0x^\beta$ with $\beta>0$, set $B_j(M)=\mathbb E[V^j h(V)^M]$. Then
$$
 B_j(M)\sim C_0\beta\,\Gamma(\beta+j)(4/M)^{\beta+j},
 \qquad j\ge0.
 \tag{6}
$$
Indeed, rescaling $v=y/M$ gives the limiting Stieltjes measure $C_0\beta y^{\beta-1}\,dy$ after multiplication by $M^\beta$, and $h(y/M)^M\to e^{-y/4}$. The upper power bound on $F$ near zero and the exponential kernel control the rescaled tail; for any fixed $v$ bounded away from zero the contribution is exponentially small. The terminal photon-count receiver is applied only after a passed pilot. Given the path and tag, the two optical windows have independent noise. Clock independence and the path-uniform bounds on the pilot and trigger give
$$
 \Pr(\text{accept})\ \gtrsim\ a_s^{2j} B_0(M),\qquad
 \Pr(\text{wrong}\mid\text{accept})
 \ \lesssim\ s+\frac{B_j(M)}{a_s^{2j}B_0(M)}
$$
before the sign-reference contribution. In the error estimate, flip histories contribute at most $O(s)[a_s^{2j}B_0(M)+B_j(M)]$ to the numerator. This uses a uniform bound in the earlier path and does not assume that passing the pilot is independent of that path.

Choose $M$ a sufficiently large constant times $\varepsilon^{-(k+1/j)}$ and $s=\kappa\varepsilon$. The additional error term is $O(M^{-j}/s^{kj})$, which permits the error target by adjusting the constants. By (6), the mean wait has the same power as the tagged receiver in (2), using finitely many modes in every bin. The number used grows with the desired accuracy.

There is a pilot mode-count comparison even in a simpler known-displacement experiment. Remove a known drift and test vacuum noise against variance $v=x$, using $M$ such modes. The overlap of the noisy state with the multimode vacuum is $(1+x/2)^{-M/2}$. A measurement of whether every mode is vacuum gives advantage in outcome total variation $1-(1+x/2)^{-M/2}$. For any quantum measurement the total variation is at most $\sqrt{1-(1+x/2)^{-M/2}}$, from the pure-state fidelity bound. Thus constant discrimination in this pilot problem needs and can attain $M$ of order $1/x$. In contrast, for homodyne on $M$ such known-mean modes the relative entropy between Gaussian variances $1$ and $1+x$ is $M[x-\log(1+x)]/2=O(Mx^2)$ in the direction from $1+x$ to $1$. Pinsker's inequality then requires order $x^{-2}$ homodyne samples for constant discrimination, and the sample variance attains that order. These mode counts concern the two-variance pilot problem. [Fuchs and van de Graaf, fidelity and trace distance](https://arxiv.org/abs/quant-ph/9712042).

## Independent checks

For $F(v)=v^\beta$ on $[0,1]$, quadrature of (5) and the exact terminal Poisson probabilities checked (6) and the accepted-no-flip false-to-hit ratio. At $\varepsilon=10^{-7}$, zero pilot drift, and $M=\lceil\varepsilon^{-(k+1/j)}\rceil$, the following ratios divide the numerical quantities by their analytic small-error limits. The false-to-hit ratio itself is divided by its predicted leading multiple of $\varepsilon$.

| Tail $\beta$ | Stages $r$ | Photons $j$ | Pilot pass ratio | No-flip hit ratio conditional on the pilot | False-to-hit ratio |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1 | 1.0000000 | 1.0000000 | 0.9999999 |
| 3 | 0 | 2 | 1.0000000 | 1.0056956 | 0.9943366 |
| 1.5 | 1 | 2 | 1.0000000 | 1.0059342 | 0.9941009 |

Separately, a homodyne increment simulation with bounded nonconstant drift and variance excess $0.035$ gave quadratic-variation estimate means $0.03472$, $0.03523$, and $0.03589$ at $256$, $1024$, and $4096$ samples. The standard deviations were $0.09078$, $0.04529$, and $0.02225$, close to the Gaussian variance-estimation predictions $0.09148$, $0.04574$, and $0.02287$. With $M=\lceil4/x\rceil$ vacuum pilot modes the discrimination advantages at $x=0.02,0.004,0.0008$ were $0.63029,0.63175,0.63205$, approaching $1-e^{-1}$.
