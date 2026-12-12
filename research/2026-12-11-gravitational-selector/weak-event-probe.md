# Can a weak meter reveal the earlier event?

11 December 2026, Chicago · [Coherent-choice setup](coherent-choice.md) · [Code](scripts/weak_event_probe.py) · [Output](results/stdout/weak_event_probe.txt)

**A weak path measurement can preserve perfect interference in the choice register. Its reading does not establish access to the hypothetical event.** For the sharp X marker, two nonzero probe strengths rule out an unchanged event calibration with independent copying errors in the ideal circuit. This test needs no numerical assumption about the accuracy of the earlier event. If copying errors may correlate with the subsequent outcomes, explicit probability models survive. At sufficiently small strength the very same data even allow zero correlation between the event and the meter.

These are synthetic and analytic results within the stated model. The instrument is ordinary quantum mechanics. The unobserved event is an additional hypothesis. No physical measurement, origin of a single outcome, or claim of priority.

## 1. Which information goes into the meter?

Use the [previous experiment](coherent-choice.md) with the signal and marker in $(|00\rangle+|11\rangle)/\sqrt2$. The candidate event E is a sign after marking. Choose the probe strength freely after that point. Before choosing the later analyzer, write a sign W to a fresh meter by a controlled rotation. For signal Z value $j=\pm1$ its amplitudes in the W basis are $\sqrt{(1+w k j)/2}$ for $w=\pm1$, $0\le k\le1$. Read W and keep the record. This operation preserves Z populations. The path calibration and the remaining signal-marker coherence are

$$
 P(W=j\mid j)=(1+k)/2,\qquad u=\sqrt{1-k^2}.
$$

The calibration concerns Z inputs or a later Z check. It does not assume the superposition already had a path. Degenerate logical registers permit the rotation inside a fixed energy and particle-number sector. There is no model of autonomous switching or reset.

Use a marker sign r with Bloch vector $a x+bz$, taking x along a selected transverse axis. The two designs are $(a,b)=(1/3,1/2)$ for one setting of the original triangle, and $(1,0)$ for the sharp X variant. Measure S in direction n with sign s, using the previous transpose convention. Directly evaluating the three-register state gives

$$
 P(w,r,s|n)=\tfrac18\left[1+wr k b+ws k n_z+rs\,m\cdot n\right],
 \qquad m=u a x+bz .
 \tag{1}
$$

The two diagonal path terms give the constant and Z correlations. The product of the path amplitudes at either w is $u/2$, giving the reduced transverse term. All trials count. At $k=0.1$, a Z check agrees with W on 55% of trials and $u=0.99498744$.

**Control versus signal.** The [two aligned arms](coherent-choice.md#1-what-is-in-superposition) apply the same residual map for each s on any input, including the meter and its reference. A meter written on S before the choice therefore leaves the aligned choice pair in its original Bell state in the ideal model. Its visibility is one and W has no correlation with the later arm bit U. A meter written instead on U has $\langle WU\rangle=k$ and reduces the visibility to u. The second instrument records the choice itself. It cannot establish the first event. A copy of either meter can be kept. The distinction is which alternatives it distinguishes.

## 2. A test with visible signs

Let $h=\langle Es_Z\rangle$ be the proposed correlation with a later Z check, with the sign convention chosen so $h>0$. The value used in the previous notes was $25/27$. The simple reader hypothesis has two parts.

1. At each strength the joint E,r distribution is independent of the late signal setting. A Z check has the stated h. We allow the rest of the hidden response to change when probing changes the state.
2. W is a noisy copy with a constant gain $\lambda\in[0,1]$ at this strength. Its error is independent of the marker and later signal result conditional on E. Thus $P(w|e,r,s,n)=(1+w e\lambda)/2$. This is a substantive restriction even if the physical meter operates earlier in time.

Write $K=\langle W s_Z\rangle=\lambda h$. For each of two late settings $n_+,n_-$ define the averaged and signed correlations

$$
 C=\tfrac12(\langle Ws\rangle_++\langle Ws\rangle_-),\qquad
 G=\tfrac12(\langle rs\rangle_+-\langle rs\rangle_-).
$$

For binary signs $s(E\pm r)\le1\pm Er$ on each trial. Average the plus inequality in the first setting and the minus inequality in the second. The two Er means cancel. Substituting the copy law gives

$$
 \boxed{h C-K(1-G)\le0.} \tag{2}
$$

Only the corresponding moment equalities are needed. This argument has no conditional qubit premise and imposes no joint value on incompatible S tests. An uncorrelated fair coin with $K=0$ supplies no test. An unreliable hidden calibration, leakage about the late setting, or a copying error correlated with the disturbance can invalidate the interpretation.

### Exact boundary for the circuit

For $0<k\le h$, set $n_\pm=(hz\pm m)/L_\pm$, with $L_\pm=|hz\pm m|$. A vanishing numerator can be given any unit direction. Equation (1) gives $K=k$ and the maximum left side of (2), over directions, is

$$
 k\left[(L_++L_-)/2-1\right].
$$

This follows by maximizing the two dot products separately. A positive value rules out the hypothesis. The exact condition for feasibility over the entire projective signal menu is
$$
 k\le h\le \sqrt{1-\frac{a^2 u^2}{1-b^2}} .
 \tag{3}
$$

For necessity use $k=\lambda h$ and square the norm sum bound $L_++L_-\le2$ for these Bloch vectors. For sufficiency the following hidden table works for every n,

$$
 P(e,r,s|n)=\tfrac18[1+er\,h b+es\,h n_z+rs\,m\cdot n].
$$

Its nonnegativity is exactly $L_\pm\le1\pm hb$, which follows from (3). Apply the copy channel with $\lambda=k/h$ to obtain (1). The same E,W law works across marker settings. This is a probability construction for the open tests. It does not put a new passive instrument into the full coherent circuit.

At $h=25/27$ the original marker excludes the reader for $0<k<1/\sqrt{27}$, then the transverse signal becomes too small for this test up through $k=h$. The sharp X marker excludes it for **every** $0<k<h$. For $k>h$ even the Z calibration would require gain above one. In particular the sharp-marker margin at $k=0.1$ is 0.03591684 versus 0.00019080 for the original marker. The ideal signed margin for X peaks near $k=0.5531$, so making the probe as weak as possible is a poor way to accumulate evidence. For small k the margin scales linearly and the reduction of u quadratically.

## 3. Removing the assumed numerical accuracy

For the sharp X marker, (3) reduces to $k\le h\le k$. At each nonzero strength an independent reader can fit this circuit only by setting $h=k$ and $\lambda=1$. That is the trivial identification of the proposed sign with the actual pointer. Two distinct strengths cannot do this with one invariant h.

A direct, finite test does not require fitting h. Randomly interleave two strengths. Take the tilted settings at strength 1 and Z calibration samples at both strengths. If h is the same at both, $K_2\le h$ and (2) give, for $C_1\ge0$,

$$
 \boxed{K_2 C_1-K_1(1-G_1)\le0.} \tag{4}
$$

For $C_1<0$ it holds directly with nonnegative gains. In ideal X data choose $n_\pm=(k_2 z\pm u_1 x)/\sqrt{k_2^2+u_1^2}$ from preset design parameters. Equation (4) has left side

$$
 k_1\left(\sqrt{k_2^2+u_1^2}-1\right),
$$

positive whenever $0<k_1<k_2\le1$. This conclusion is about an invariant correlation with the Z check. The existence of one earlier sign alone does not guarantee that correlation is protected. At $k_1=0.4,k_2=0.9$ the simulated margin is 0.11380930. If a separate channel attenuates the transverse correlation, use the measured G. With the same functional form and optimized directions one needs $K_2^2+u_{\rm eff}^2>1$. The algebra is the established orthogonal-qubit compatibility boundary. Here the two parameters belong to different probe strengths and are connected only by the proposed common calibration.

### All-trial statistical check

A conservative prospective test of (4) uses three independent runs per block. From a random equiprobable tilted setting $T=\pm1$ at strength 1 take $W,r,s$. From fresh Z runs at strengths 1 and 2 take the sign products $J_1,J_2$. Score

$$
 B=J_2 W s+J_1(T r s-1).
$$

Its mean is the left side of (4), and $|B|\le3$. For (2) replace $J_2$ by the constant h and the radius by $1+h$. For a preselected target margin M, rejecting at sample mean above $M/2$ bounds each one-sided error by 5% for null mean at most zero versus alternative mean at least M with $N\ge8R^2\log(20)/M^2$ independent blocks of radius R, by [Hoeffding's inequality](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-2.pdf). Rounded up, (4) takes 16,653 blocks or 49,959 runs at 0.4 and 0.9 in the ideal design. At 0.1 and 0.6 it takes 822,941 blocks. These are conservative sufficient counts for the specified independent model, not an experimental sensitivity estimate. Use predetermined directions, no selection on outcomes and no fitted stopping rule. Drift between runs can break the product argument. Missing outputs require a declared assignment rule and a fresh calibration of the hypotheses.


## 4. Counterexample when reader errors can be correlated

Keep the sharp X marker, $h=25/27$, $0\le k\le h$. Keep (1) and the hidden table
$$
 P(e,r,s|n)=\tfrac18[1+es f(n)+rs\,u n_x],
 \quad f(n)=\operatorname{clip}(h n_z,-1+\gamma|n_x|,1-\gamma|n_x|).
$$

Test two continuations of the [earlier scalar model](coherent-choice.md). In the first, $\gamma=u$ adjusts its clipping to the weakened transverse term. In the second, $\gamma=1$ keeps the original E,s response exactly fixed even as the observed r,s correlation changes. Both tables are positive and both retain the Z calibration. Drop only the demand that W's error be independent of later outcomes conditional on E. Ask for **one common earlier distribution** of E,W across all n, with $\ell=\langle EW\rangle$.

At fixed r,s the conditional means of E and W are $sf(n)/(1+rs\,u n_x)$ and $sk n_z/(1+rs\,u n_x)$ whenever the cell has positive mass. For two binary signs with means A,B the allowed correlation is $[|A+B|-1,1-|A-B|]$. Average the conditional intervals over the four cells. Zero-mass cells contribute zero. The possible correlations at n are exactly

$$
 |f(n)+k n_z|-1 \le \ell \le 1-|f(n)-k n_z| .
$$

Intersect these intervals across n. For any point in the intersection, mix the two endpoint couplings using the same fraction in each r,s cell at a given n. This preserves the E,W distribution for all n. The simultaneous sign-flip symmetry also keeps r unbiased conditional on E,W. One can sample the common E,W first and then draw r,s by conditioning the constructed table on that pair. The construction is causal for these open settings. It supplies no physical reason to choose a particular coupling.

The exact intervals are

| Hidden response | Minimum correlation | Maximum correlation |
|---|---:|---:|
| Adjusted to the actual meter | $h+k-1$ | $1-h+k$ |
| Original E,s response held fixed | $h+k-1$ | $1-\max(h-k,\sqrt{1+k^2}-1)$ |

For both, Z attains the largest absolute sum. For the adjusted rule $k|n_z|+u|n_x|\le1$ ensures the clipped magnitude stays between $k|n_z|$ and $h|n_z|$. For the fixed rule the largest positive difference on the upper hemisphere is $h-k$. In the other direction maximize $k n_z+|n_x|-1$ and retain the larger absolute extremum. This proves the table for the continuous sphere. The fixed interval becomes empty above $k=2407/3024$. Its nominal gain $\ell=k/h$ already stops fitting above $k\simeq0.714086$.

Three consequences clarify what has and has not been learned.

* **Zero information is possible.** At $k=0.05$ both intervals include zero. Since both signs are unbiased, E and W can be statistically independent. They can also be positively correlated in another hidden assignment with identical visible data.
* **Some predictive information can be forced conditionally.** At $k=0.1$, if E really has the assumed Z calibration, the interval is $[0.025926,0.174074]$. The meter and E then agree between 51.30% and 58.70% of the time. Even this lower bound follows just from their common Z correlations. A common cause would suffice. It does not demonstrate that W physically read E.
* **Average accuracy can be misleading.** Both strengths 0.1 and 0.6 permit $\ell=k/h$ even with the original E,s response held fixed. The meter then has exactly the stipulated average agreement conditional on E, yet its errors depend on subsequent outcomes in the joint law. Equations (2) and (4) fail. For example, with the adjusted rule the mismatch between the measured $\langle Ws\rangle$ and $(k/h)\langle Es\rangle$ reaches $(k/h)(\sqrt{h^2+u^2}-1)$ at the optimized tilt. Earlier timing by itself cannot guarantee independent errors.

These are open-run tables. They do not bypass the [entangled-reference obstruction](coherent-choice.md#4-independent-reference-test) if one also requires the hidden event to preserve the calibrated arm predictions and conditional no signaling there. In the actual aligned circuit the meter can be included in the herald record. Its own arm bias stays zero. Replacing E by W in the earlier chain would therefore yield no such contradiction.

## 5. Evidence, attribution and next question

The standard weak-measurement quality tradeoff is discussed by [Silva et al.](https://arxiv.org/abs/1408.2272). [Busch and Heinosaari](https://arxiv.org/abs/0706.1415) and [Heinosaari et al.](https://arxiv.org/abs/1710.00878) cover qubit compatibility and channels. [Pusey](https://arxiv.org/abs/1409.1535) and [Kunjwal, Lostaglio and Pusey](https://arxiv.org/abs/1812.06940) study different weak-measurement contextuality tests involving anomalous weak values. Here every trial is kept. [Halliwell](https://arxiv.org/abs/1901.03410) discusses non-invasiveness in temporal tests. [Stuart et al.](https://arxiv.org/abs/1105.0133) test additional predictive power in a different Bell setting. Binary coupling techniques are standard, including [Dzhafarov and Kujala](https://arxiv.org/abs/1604.04799). Neither the underlying compatibility inequality nor the binary probability bounds are claimed as new.

Run `OPENBLAS_NUM_THREADS=1 python scripts/weak_event_probe.py` from this directory. The existing archive wildcard includes it. [Recorded stdout](results/stdout/weak_event_probe.txt) gives the versions and seed. The script checks 80 explicit state calculations, nine matched meter strengths on both the signal and control, both symbolic thresholds, 56 feasibility programs over unrestricted hidden tables at the test directions, 40 extremal coupling programs, continuous-form coupling examples sampled over 1,500 directions each and four trial designs with 2,000 simulations apiece. The boundary uses a polar decomposition even when a map loses rank, and uses the algebraic X limit $h=k$ to avoid subtractive roundoff. The analytical arguments supply the continuum results. This pass ran only its fresh standalone script. No independent review.

**Open question.** Can a separate intervention certify any limit on the correlation between a meter error and a later outcome without assuming access to E? A useful stress test is a pair of independently prepared probes with a delayed choice of which record to uncompute. Their independence before interacting need not make their errors independent given E. First construct an ordinary common-signal control with the same retained records. If it reproduces every accessible statistic, the extra sign still has no operational identification.
