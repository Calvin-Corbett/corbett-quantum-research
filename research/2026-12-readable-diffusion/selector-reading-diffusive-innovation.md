# The initial Bell signs are not a passive copy of the diffusive innovation

In a weak quadrature collision, the fresh Bell sign is the seed of the Brownian innovation. A reader can measure that sign and reprepare the original probe, thereby restoring the entire **outgoing** record law. Preserving the joint law of the original input signs and the outgoing record is a stronger test. For private choices of weak pulse direction, no early quantum reader and recovery can reproduce that joint law. The discrepancy survives even at the level of the two continuous diffusion paths. At the level of the cell-by-cell marked record, the best possible total-variation distance tends to one.

This follows the [diffusive Bell-pointer limit](selector-diffusive-bell-traffic.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) and the [weak-count timestamp test](selector-intracollision-clock-readability.md). It concerns the original microscopic label and the future test, as in the [marked data criterion](selector-marked-choi-test.md). The current prescription is standard [Bell-type jump theory](https://arxiv.org/abs/quant-ph/0303056). The calculation below gives an exact one-cell Hellinger optimum and a separate continuous-path obstruction.

## 1. A private pulse reversal tests the original sign

Use a scalar system and a fresh pointer in $|0_Z\rangle$ in every cell of length $h$. In the $X$ configuration basis, the initial Bell sign $\xi=\pm1$ is fair. After the proposed reader's cut, the tester chooses an independent fair sign $\sigma=\pm1$ and applies the monotone pulse $e^{-i\sigma\theta Y}$ with $\theta=\lambda\sqrt h$, $\lambda>0$. The outgoing tester measures the final sign $\eta$ in the $X$ basis. The current-cell choice $\sigma$ is isolated from the reader until that endpoint outcome is recorded. Later cells may use all earlier data. Put
$$
s=\sin(2\theta),\qquad c=\cos(2\theta).
$$
Take $h$ small enough that $0<s<1$ and $c>0$.

In the original apparatus the plus-sector Born weight changes monotonically from $1/2$ to $(1+\sigma s)/2$. A minimal Bell jump can only go toward the sector $\sigma$. Its unconditional probability within the cell is $s/2$, because this is the gained Born weight. Thus
$$
P(\eta=-\xi\mid \xi=\sigma)=0,\qquad
P(\eta=-\xi\mid \xi=-\sigma)=s .
\tag{1}
$$
The initial sign is the same original label as the fresh sign in the diffusive Bell derivation. The tester records $\sigma$ and the outgoing sign; the marked target law also retains $\xi$.

Allow an arbitrary quantum operation before this private pulse, with a reported bit $\widehat\xi$ committed at the cut. The operation may read the pointer, keep quantum memory and perform outcome-dependent recovery. It may be chosen from all previous public results. Once the bit is committed, the tester acts on the outgoing pointer qubit alone. The reader cannot further modify it after learning the current sign. At any fixed past history the sent qubit conditional on $\widehat\xi$ has some density matrix, even if it is entangled with the reader's memory. Write $x_{\widehat\xi}$ and $z_{\widehat\xi}$ for its $X$ and $Z$ Bloch coordinates, and put
$$
a_{\widehat\xi}=\widehat\xi\,x_{\widehat\xi},\qquad b_{\widehat\xi}=z_{\widehat\xi}.
$$
They satisfy $a_{\widehat\xi}^2+b_{\widehat\xi}^2\le1$. Conditional on the reported label, the two flip probabilities sent to the tester are
$$
v=\tfrac12(1-ca_{\widehat\xi}-s b_{\widehat\xi})
   \quad(\sigma=\widehat\xi),\qquad
w=\tfrac12(1-ca_{\widehat\xi}+s b_{\widehat\xi})
   \quad(\sigma=-\widehat\xi).
\tag{2}
$$
This reduction allows the operation to have arbitrary memory and arbitrary recovery. Even a miscalibrated read is covered by allowing any distribution of the reported bit. An exactly calibrated sharp reader is a special case.

## 2. The exact one-cell optimum

For two probability laws use Hellinger affinity $\mathcal A(P,Q)=\sum_z\sqrt{P(z)Q(z)}$. The conditional affinity given a label, averaging the two private settings uniformly, is
$$
A(v,w)=\tfrac12\!\left[\sqrt{1-v}
            +\sqrt{(1-s)(1-w)}+\sqrt{s w}\right].
$$
Set $\beta=\arcsin s$ and $\phi=\arcsin\sqrt{s}$. The two conditional measurement axes in (2) are $(c,s)$ and $(c,-s)$ in the $(a,b)$ plane. They have angular separation $2\beta$. Let $\alpha_\pm$ be their angular distances from the resumed pointer state on a unit Bloch sphere. A mixed state's two relevant coordinates can be completed with a third coordinate to such a unit vector without changing either probability. Then $\sqrt{1-v}=\cos(\alpha_+/2)$ and $w=\sin^2(\alpha_-/2)$. The second-setting affinity is $\cos((\alpha_--2\phi)/2)$.

The angular triangle inequality gives $|\alpha_--2\beta|\le\alpha_+$ and hence
$$
\alpha_++|\alpha_--2\phi|\ge 2(\phi-\beta).
$$
The cosine is concave and decreasing on the range of the two half angles. Therefore
$$
A(v,w)\le A_h^\star=\cos\!\left(\frac{\arcsin\sqrt{s}-\arcsin s}{2}\right).
\tag{3}
$$
Equality is attained by a pure state with $(a,b)=(\sqrt{1-s},\sqrt{s})$. Its two angular errors, $\alpha_+$ and $|\alpha_--2\phi|$, are both $\phi-\beta$. The single-cell optimum is attainable with fair reported signs by a sharp $X$ read followed by the indicated preparation conditional on its reported label.

If the reader reports labels with probabilities $q_\xi$ instead, the one-cell affinity is at most $A_h^\star\sum_\xi\sqrt{q_\xi/2}\le A_h^\star$. This bound holds conditional on every past marked history. Iterating the classical conditional affinity inequality then gives, for $N=T/h$ cells,
$$
\sup_{\rm readers}\mathcal A(P_h,Q_h)=(A_h^\star)^N .
\tag{4}
$$
The lower bound for the supremum is the repeated optimal local preparation, and the upper bound allows adaptive quantum memory. Indeed, at every extension of a history the sum of square roots of the two conditional probabilities is bounded by $A_h^\star$. A prefix of zero weight can be dropped from the sum. The corresponding total-variation distance is at least $1-(A_h^\star)^N$ since $\min(p,q)\le\sqrt{pq}$. Expanding (3) gives $1-A_h^\star=s/8+O(s^{3/2})$. At fixed positive $\lambda,T$ the best affinity therefore decays as $\exp[-(\lambda T/4+o(1))/\sqrt h]$. This is an exact optimum for affinity and a lower bound for total-variation distance. The separation is on the marked data including the tested settings and the reader's purported original signs.

## 3. The obstruction persists for the accumulated diffusion

The full cell-by-cell mismatch might be attributed to resolving individual rare flips. There is a separate obstruction for the two accumulated paths themselves. Demodulate both signs using the private direction and define
$$
B^h_t=\sqrt h\sum_{k\le t/h}\sigma_k\xi_k,\qquad
Y^h_t=\sqrt h\sum_{k\le t/h}\sigma_k\eta_k .
$$
For a reader use $\widehat\xi_k$ in the first sum. Under the original law, $B^h$ is a fair sign walk. The difference $D^h=Y^h-B^h$ has per-cell increment $2\sqrt h$ with probability $s/2$ and zero otherwise, by (1). Hence $D^h$ converges uniformly in probability to $2\lambda t$ and the joint limit is $(B_t,B_t+2\lambda t)$ for a single Brownian motion $B$.

For any reader condition on the past, before the next private sign, and average its two conditional coordinates against its label distribution. Call the averages $\bar a_k,\bar b_k$. They are in the same unit disk by convexity. Equation (2) gives exactly
$$
\begin{aligned}
\mathbb E[\Delta D^h_k\mid\mathrm{past}]&=\sqrt h\,s\,\bar b_k,\\
\mathbb E[(\Delta D^h_k)^2\mid\mathrm{past}]&=2h(1-c\,\bar a_k).
\end{aligned}
\tag{5}
$$
The first coordinate controls correlation of the incoming and outgoing signs, and the second controls their weak pulse response.

Suppose the reader's accumulated pair even at time $T$ converged to the original pair. Then $D^h_T$ would converge in law to the constant $2\lambda T$. Its fourth moments are uniformly bounded: its predictable drift up to $T$ is uniformly bounded and its centered increments have size $O(\sqrt h)$ and conditional second moment $O(h)$. A bounded-increment martingale inequality or a direct fourth-moment expansion gives the bound. Hence its mean would converge to $2\lambda T$ and its variance to zero.

By (5), convergence of the mean forces $\sum_k h\,\mathbb E(1-\bar b_k)\to0$. Since the disk gives $|\bar a_k|\le\sqrt{2(1-\bar b_k)}$, this also gives $\sum_k h\,\mathbb E|\bar a_k|\to0$. The total drift tends in $L^2$ to $2\lambda T$ because its deficit is nonnegative and bounded. Yet the centered martingale part has expected quadratic variation tending to $2T$, by (5), and has mean zero. Its variance therefore tends to $2T$. The drift cannot cancel this variance. This contradicts convergence even of the terminal pair to the original joint law.

For a stationary reader with fixed averaged coordinates $(\bar a,\bar b)$, the tradeoff is explicit. The difference converges to Brownian motion with drift $2\lambda \bar b$ and variance rate $2(1-\bar a)$. At any prescribed drift fraction $\bar b$, the smallest rate is $2(1-\sqrt{1-\bar b^2})$, attained by an appropriate pure preparation conditional on the read sign. The original has drift fraction one and variance rate zero for the difference. It lies outside the attainable set.

## 4. A marginal can pass while the original marked law fails

An exact $X$ read followed by preparing a fresh $|0_Z\rangle$ restores the outgoing quantum state before the weak pulse. It gives the original distribution of the outgoing sign for each setting and therefore passes all unmarked statistics in this scalar experiment. Its readout sign and the new pointer sign are independent conditional on the setting. In (5) it has $\bar a=0,\bar b=1$, so the limiting difference has the correct mean drift and variance rate two. At the other endpoint, retaining the measured $X$ eigenstate has $\bar a=1,\bar b=0$. Its limiting difference vanishes and misses the original drift. The two repairs exhibit why testing the unmarked output alone cannot certify access to the original input signs.

The additional premise is preservation of the *marked* law under the future controls admitted by the selector. The usual innovation calculated from the outgoing record and its filter is a legitimate classical process. Recording that process supplies no physical read of the original initial configuration. The obstruction proved here uses the specified isolated future test. It does not claim an obstruction to a different source that manufactures an independent readable clock label.

## 5. Independent checks

I optimized the one-cell affinity numerically over the full Bloch disk using a one-dimensional search at fixed favorable flip probability, then compared it with (3). At $s=0.125,0.03125,0.0078125$ and $10^{-7}$, the optimized deficits divided by $s$ were $0.055650,0.085759,0.104163$ and $0.124921$. The deficits from the closed formula agreed within $2\times10^{-18}$. The numerical optimizing $b$ agreed with $\sqrt{s}$ within $3\times10^{-9}$.

For $T=1$ and $\lambda=0.6$, the exact affinity lower bounds on path total-variation distance were $0.386741,0.730580,0.958111,0.999259$ at $64,256,1024,4096$ cells. At 4,096 cells the original difference had mean $1.199930$ and variance $0.037146$. The fresh-state repair had the same mean and variance $1.999648$. The retained $X$ eigenstate repair instead had mean zero and variance $0.000352$. These moment checks independently test the failure after coarse accumulation.
