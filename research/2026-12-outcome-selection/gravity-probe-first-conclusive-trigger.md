# Can a gravity probe supply a conclusive first trigger?

A [gravity-correlated probe](gravity-record-erasure-test.md) can carry different quantum states for two mass paths. A candidate trigger is absorption in a receiver port that is exactly dark for the opposite path. This gives one error-free source mark with the Born frequencies if the probe remains coherent and a counter click is taken as an actual event. **Making each weak probe record physically classical before it reaches the receiver destroys exact source selection in this model. It can increase the apparent click rate while making the two labels equally likely in the rapid-probe limit.**

## 1. Turn the coherent path signal into a physical trigger channel

Write $P_0,P_1$ for the two mass-path projections. Use a nondemolition interaction that takes the fresh probe into $|e_j\rangle$ when the mass is on path $j$. This is a controlled phase imprint in the [two-mass geometry](gravity-record-erasure-test.md#4-a-gravitational-interaction-that-could-imprint-the-test-record). Put the known branch phases into the analysis convention so that $\langle e_0|e_1\rangle=s$ is real with $0<s<1$.

A lossless receiver with three outputs can implement

$$
|e_0\rangle\longmapsto\sqrt{1-s}|0_{\rm out}\rangle+\sqrt{s}|?_{\rm out}\rangle,\qquad
|e_1\rangle\longmapsto\sqrt{1-s}|1_{\rm out}\rangle+\sqrt{s}|?_{\rm out}\rangle .
$$

The map preserves the Gram matrix of the inputs and extends to a unitary with an extra mode. Each labelled port is dark for the opposite input. Counting the output routes one quantum to exactly one of two conclusive counters or to a separately detected inconclusive counter. This is the symmetric Ivanovic–Dieks–Peres receiver, already demonstrated with light. A receiver for the gravitationally responsive degree of freedom of a massive probe remains an apparatus proposal. [Clarke et al., three-output optical discrimination](https://arxiv.org/abs/quant-ph/0007063). [Bose et al., the proposed gravitational phase imprint](https://arxiv.org/abs/1707.06050).

Applied to the source, the three Kraus operators are $\sqrt{1-s}P_0,\sqrt{1-s}P_1,\sqrt{s}I$. The success calibration treats both pure paths symmetrically. With arbitrary input weights $w_j=\operatorname{tr}(P_j\rho)$, fresh probes and an active stop at the first conclusive count give

$$
\Pr(N>n)=s^n,\qquad
\Pr(N=n,J=j)=s^{n-1}(1-s)w_j.
$$

The first conclusive count occurs almost surely at a finite trial and fixes one mass label. Its final frequency is $w_j$. The inconclusive receiver result preserves even the coherence of the source with an isolated reference, after correction for the known phases. An actual absorbing counter and a classical latch could make the output accessible. The ordinary unitary description predicts the same statistics when these counters are read. Taking the absorption itself to be one real event supplies the premise about actual outcomes. The phase imprint and receiver establish which microscopic channels can carry a conclusive result.

## 2. A finite physical interaction time matters

In a static geometry with differential probe phase rate $\omega>0$, $s(\tau)=|\cos(\omega\tau/2)|$ for a hold of duration $\tau$. Consider only fresh, independent probes with this fixed coupling scale, coherently interrogated at most up to the first orthogonality time $\pi/\omega$. Ignore switching and readout overhead in the following lower limits.

With $n$ equal fresh probes over a fixed total exposure $T$, the probability of any conclusive mark is

$$
1-\cos^n\big(\omega T/(2n)\big)
=\frac{\omega^2 T^2}{8n}+O(n^{-2}) .
$$

In the arbitrarily rapid reset limit the event rate goes to zero. A finite Markov rate from this reset construction requires a different coupling scaling or memory that accumulates the interaction. For total exposure $T\le\pi/\omega$, a single uninterrupted probe is optimal for success by that deadline among partitions into independent interrogations. The product of the cosine survival factors is at least the cosine of the total angle, using $\cos(x+y)\le\cos x\cos y$ in the first quadrant. This is a consequence of the same short-time quadratic behavior that appears in repeated quantum interventions. [Facchi and Pascazio, quadratic survival and repeated interventions](https://arxiv.org/abs/quant-ph/0006094).

There is also an exact mean-exposure result when each hold is capped at $\tau_c\le\pi/\omega$. Repeating $\tau_c$ minimizes the mean among sequences that stop at the first conclusive count and eventually succeed. To see it, let $p_i=1-\cos(\omega\tau_i/2)$ and $S_{i-1}$ be survival to trial $i$. The ratio $p_i/\tau_i$ grows up to the first orthogonality time since $1-\cos x=\int_0^x\sin y\,dy\le x\sin x$ there. Therefore $\sum_i S_{i-1}\tau_i\ge(\tau_c/p_c)\sum_i S_{i-1}p_i=\tau_c/p_c$, with equality for the fixed maximum hold. This uses the freedom to keep one probe coherent for the full allowed hold. Correlated probes and coherent joint control across holds are outside this calculation.

## 3. An objective probe mark can spoil the conclusive source trigger

Use the real symmetric basis of the [erasure proposal](gravity-record-erasure-test.md#3-same-ordinary-record-different-recovered-coherence), with $|e_0\rangle=(\sqrt{p},\sqrt{1-p})$ and $|e_1\rangle=(\sqrt{1-p},\sqrt{p})$, so $s=2\sqrt{p(1-p)}$. The fixed receiver uses conclusive effects

$$
M_0=\frac{|e_1^\perp\rangle\langle e_1^\perp|}{1+s},\qquad
M_1=\frac{|e_0^\perp\rangle\langle e_0^\perp|}{1+s},\qquad
M_?=I-M_0-M_1 .
$$

Test two models for an uncollected objective probe event. Each event occurs by readout with probability $q$, and the post-event probe state is pinched in its event basis when the event label is unavailable to the receiver. The real event, its prescribed basis, and its waiting law are assumptions. If it occurs in the calibrated record basis, the two branch probe states become

$$
\rho_j^{E}=(1-q)|e_j\rangle\langle e_j|+q\,\Delta_Z(|e_j\rangle\langle e_j|).
$$

Their determinants are $p(1-p)(2q-q^2)>0$ for $q>0$. If the event instead projects the physical probe path during the static phase imprint, each ideal branch has equal amplitude in those underlying paths. Pinching then replaces the probe by $I/2$ in the event component, including after the calibration rotation. Both states again have full support. A positive receiver effect that has zero probability on a full-support state must vanish. This forbids an exact source label using the retained probe alone. It also forbids a zero-error event from any finite number of independent probes of these full-support types, because their joint states under either source hypothesis are full rank. Access to additional marks, correlated resources or a probe whose response retains an exclusive support can change this conclusion. [Rudolph, Spekkens and Turner, the support criterion for mixed probes](https://arxiv.org/abs/quant-ph/0303071).

For the fixed ideal receiver the candidate predictions are

| Process before the receiver | Wrong port probability for a definite source path | Any labelled port probability |
|---|---:|---:|
| Coherent probe | $0$ | $1-s$ |
| Physical mark in calibrated record basis | $qs^2/[2(1+s)]$ | $1-s+qs^2/(1+s)$ |
| Physical mark in underlying probe path basis | $q/[2(1+s)]$ | $1-s+qs^2/(1+s)$ |

The expressions follow by taking traces with $M_0$ and $M_1$. The two physical event models give exactly the same waiting statistics with this receiver and different wrong-port probabilities. For $s=1/2$ and $q=0.4$, both yield a labelled count on $56.67\%$ of rounds. Among those counts, $5.88\%$ claim the wrong path in the first model and $23.53\%$ in the second. An ideal coherent receiver counts on $50\%$ of rounds, all in the correct port for a definite path. These are numerical examples of the models.

An instructive limit takes $q(\tau)=1-e^{-\kappa\tau}$ with $\kappa>0$ for an independent candidate event within each fresh probe. At bounded $\omega$ and small $\tau$, the labelled probability is $\kappa\tau/2+O(\tau^2)$ but the wrong-port probability is $\kappa\tau/4+O(\tau^2)$ in either basis. As $\tau\to0$, the first labelled count has rate $\kappa/2$ and its labels tend to equal odds, even on a definite source path. The label-independent waiting time can look like the proposed Poisson trigger while the source-selection mechanism fails. If the receiver's two label frequencies are to be Born frequencies for arbitrary input weights, such counts require a physical reason for rejecting their wrong-port component.

## 4. Test the source coherence directly

With a balanced entangled input on the reference and source, and for the calibrated-record basis model, the conditional state of that pair after an inconclusive count has unchanged populations. Its normalized off-diagonal element is reduced by

$$
r_?=\frac{s-q s/(1+s)}{s-q s^2/(1+s)} .
$$

The numerator is $\operatorname{tr}\left[M_?((1-q)|e_0\rangle\langle e_1|+q\Delta_Z(|e_0\rangle\langle e_1|))\right]$. The denominator is the inconclusive probability, equal for the two definite source paths. In a coherent round $r_?=1$. A sequence of $n$ identical independent inconclusive rounds gives $r_?^n$ and Bell fidelity $(1+r_?^n)/2$ in this ideal branch-preserving model. For the illustration above the single-round fidelity is $0.92308$. This checks the claim that the trigger has not yet committed the source by comparing the survived coherence with the receiver count.

A proposed experiment would measure the wrong-port calibration using each definite source input, compare tagged inconclusive counts with reference coherence, and monitor population loss including the probe and the counters. Keep the inconclusive port explicit so ordinary collection failure does not appear as inconclusiveness. An optical analog can test the predicted statistics under calibrated phase noise. For a gravity implementation, independently constrain ordinary probe dephasing and source-reference leakage using the [matched coherence controls](gravity-erasure-leakage-controls.md). Ordinary nonselective probe dephasing with the same basis and strength yields the same predictions as the uncollected objective event. The identifiable distinction requires those controls or coherent access to the degrees of freedom carrying the putative extra mark.

**Checks.** Direct complex matrix calculations for 120 seeded combinations of $s,q$ and source weights verified the count and reference-state predictions to $1.3\times10^{-14}$ absolute error. All sampled pinched probe states were full rank. Random hold partitions checked the deadline inequality, and a bounded numerical optimization checked the mean-exposure optimum for four caps. These are model calculations. Optical receiver feasibility has experimental support, and the proposed gravitational implementation remains untested.
