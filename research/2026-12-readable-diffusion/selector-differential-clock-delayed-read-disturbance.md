# A position record can change a later clock read

A differential meter can record a bin while preserving the pointer's position distribution at the instant of the read. Free drift makes the next position measurement sensitive to the coherence removed by that write. An explicit binary test sees a probability change approaching $1/\pi$ after any positive drift time when sufficiently narrow cross-bin superpositions are available. A separate calculation gives the minimum momentum-variance cost of the smooth transition between two neighboring labels.

This extends the [differential clock meter](selector-differential-clock-before-capture.md) and supplies a continuous-variable future tester for the [record-memory criterion](record-memory-compatibility.md) in the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The extra condition for an ignored read to be passive concerns the states reachable at the read and the allowed later observations. The relevant interference and position-disturbance principles are established. [Englert](https://doi.org/10.1103/PhysRevLett.77.2154), [Busch, Lahti, and Werner](https://doi.org/10.1103/PhysRevLett.111.160405).

## 1. Which delayed position observations change

Let $X$ be the relative pointer position and $P=-i\partial_x$ its momentum. At the read, a measurement that leaves the pointer coordinate fixed maps a ready meter to a unit vector $u(x)$ at each $x$. The ignored read has Kraus multipliers $u_j(X)$, where $u_j$ are the components in an orthonormal meter basis. It preserves every bounded function of $X$, and multiplies the density kernel by $\langle u(y),u(x)\rangle$. After free evolution for time $t>0$ with Hamiltonian $P^2/(2\mu)$, the Heisenberg position is $X_t=X+tP/\mu$. For the position characteristic function at any real $k$, set $a=kt/\mu$. The Weyl form acts by
$$
 (e^{ikX_t}\psi)(x)=e^{ik(x+a/2)}\psi(x+a).
$$
Thus the operator norm change in that observable under the ignored read $\mathcal R$ is exactly
$$
 \bigl\|\mathcal R^*(e^{ikX_t})-e^{ikX_t}\bigr\|
       =\operatorname*{ess\,sup}_x
             |1-\langle u(x),u(x+a)\rangle|.                  \tag{1}
$$
This follows by applying the Kraus multipliers on both sides of the unitary translation. Equality of all later position distributions on all input states would require the right side to vanish for every $k$. At fixed $t>0$, this requires a constant meter vector for a continuous $u$. The same ignored operation is exactly passive on a state supported in one constant-label region or on a mixture of states supported in such regions individually.

For the real smooth tags of the preceding construction, let $L_u=\sup_x\|u'(x)\|$. Their overlap loss is exactly half the squared distance of the two meter vectors, so for future tests restricted to $|k|\le K_0$,
$$
 \bigl\|\mathcal R^*(e^{ikX_t})-e^{ikX_t}\bigr\|
    \le \min\{2, L_u^2 K_0^2 t^2/(2\mu^2)\}.
                                                               \tag{2}
$$
For a guard width $\eta$, $L_u=O(1/\eta)$. A reader with fixed future spatial bandwidth therefore has small back-action on these observables if $K_0 t/(\mu\eta)\to0$. The [finite-resolution comparison](selector-delayed-clock-finite-resolution.md) gives exact equality for core-supported states and a strictly band-limited report, along with a momentum-dependent bound for Gaussian detector noise.

## 2. A binary future test with no coherent echo gate

Choose two translated normalized wavepackets $v_L,v_R$ of support radius $b$, centered in flat cores of two different labels and separated by $a>2b$. For a chosen positive delay $t$, use $k=\mu a/t$. The only nonzero matrix element of $e^{ikX_t}$ between the two packets is then $\langle v_L,e^{ikX_t}v_R\rangle$. Its modulus $c$ is the modulus of the characteristic function of the packet's spatial density at $k$, with the center phase removed. It tends to one as $kb\to0$. Integer harmonics of the same Weyl operator with $|n|\ge2$ have vanishing matrix elements on this pair, since the shifted supports are disjoint. The diagonal matrix elements vanish for every nonzero harmonic.

Choose the relative phase so the two coherent preparations $(v_L\pm e^{i\theta}v_R)/\sqrt2$ have real expected values $\pm c/2$ for $e^{ikX_t}$. The allowed binary test is whether $\cos(kX_t)\ge0$, a single position read followed by sorting into alternating spatial intervals. The square wave $\operatorname{sgn}\cos$ has first cosine coefficient $4/\pi$. Only its first harmonic contributes to the phase contrast. For rigor one can average its partial sums using Fejér weights, which stay bounded and converge almost everywhere. Without the inserted read, the probabilities of the later positive test are $1/2\pm c/\pi$. An exact flat-core tag kills the cross term, giving probability $1/2$. Thus inserting the ignored tag changes a later position probability by $c/\pi$. The witness works for every $t>0$ by choosing the packets and the grating for that delay. No uniform bound on their preparation momentum or on the grating bandwidth is assumed.

This same physical tester gives a constraint on changing the first reader. If an arbitrary classical-output instrument identifies the two separated packets with equal-prior error at most $\epsilon\le1/2$, the [two-branch trace-distance bound](record-memory-compatibility.md#4-changing-the-reader-cannot-preserve-accessible-interference-and-reveal-the-branch) limits the post-read contrast of the two coherent inputs by $2\sqrt{\epsilon(1-\epsilon)}$. The no-read contrast here is $2c/\pi$. At least one input therefore changes the probability of this very tester by at least
$$
 \max\{0,\ c/\pi-\sqrt{\epsilon(1-\epsilon)}\}.
                                                               \tag{3}
$$
The reachability assumptions are essential. For a finite pulse the [motion estimate](selector-differential-clock-before-capture.md#2-required-spatial-variation-and-a-finite-duration-pulse) bounds the difference from the frozen tagged branch on the chosen smooth packets. The untagged branch's additional free evolution during pulse time $T$ costs at most $T\|P^2\psi\|/(2\mu)$ in vector norm. The bounded tester therefore retains the witness for sufficiently short pulses at fixed packet preparation and drift.

## 3. The minimum back-action at a bin boundary

The derivative of the meter response contains a phase choice and a change of the meter ray. The ray speed squared is
$$
 g(x)=\|u'(x)\|^2-|\langle u(x),u'(x)\rangle|^2 .
$$
A deterministic local pointer phase can choose $\langle u,u'\rangle=0$ along the line. A real unit meter vector already has this property. Here we compute the variance added in that phase convention, so it measures the cost of changing the ray. If $p(x)$ is the initial position density and the second moments exist, the ignored read leaves the mean of $P$ and the symmetric covariance of $X,P$ unchanged. It adds
$$
 \delta\operatorname{Var}(P)=\int p(x)\,g(x)\,dx,\qquad
 \delta\operatorname{Var}(X_t)=\frac{t^2}{\mu^2}\int p(x)\,g(x)\,dx .
                                                               \tag{4}
$$
For the momentum formula, expand $\sum_j\|P(u_j\psi)\|^2$ and use $\sum_j|u_j|^2=1$ and $\sum_j\overline{u_j}u_j'=0$. The same cancellation in the single-derivative forms gives the unchanged mean and symmetric covariance. Mixing gives the result for a density operator with finite moments.

Let the guard between adjacent flat cores be a length-$2\eta$ interval. Suppose the endpoint responses permit readout of the two labels with error at most $\epsilon\le1/2$ at each endpoint. Their overlap is at most $2\sqrt{\epsilon(1-\epsilon)}$ by the binary trace-distance bound. The curve of meter rays has length at least the angular distance $\arccos|\langle u_L,u_R\rangle|$. Cauchy–Schwarz gives
$$
 \int_{\rm guard}g(x)\,dx
 \ \ge\ \frac{\arccos^2\!\bigl(2\sqrt{\epsilon(1-\epsilon)}\bigr)}{2\eta}.
                                                               \tag{5}
$$
For exact labels the sharp infimum is $\pi^2/(8\eta)$. It is approached by smooth versions of a direct constant-speed rotation from $|k\rangle$ to $|k+1\rangle$. This uses the projective-state metric. [Anandan and Aharonov](https://doi.org/10.1103/PhysRevLett.65.1697).

The previous two separate bin masks pass through the ready ray between the labels. That path has length at least $\pi$ and thus infimum $\pi^2/(2\eta)$, four times the direct cost. The direct version still uses a bounded pulse with action $\pi/2$ inside the clock block. Prepare the desired unit vector $u(x)$ in the bin subspace by a rotation from the orthogonal ready state with generator $i(|u(x)\rangle\langle0|-|0\rangle\langle u(x)|)$. Its norm is one. The external ends of the block can be tapered separately.

For uniform times on $m$ consecutive bins of width $\Delta$, broadened by independent Gaussian position error of standard deviation $s_{\rm eff}$, every internal guard has density at least $[1-2\Phi(-(\Delta-\eta)/s_{\rm eff})]/(m\Delta)$, where $\Phi$ is the standard normal distribution function. For exact labels at the guard endpoints, multiplying this density bound by (5) and summing over the $m-1$ internal guards gives
$$
 \delta\operatorname{Var}(X_t)\ \ge\
 \frac{t^2}{\mu^2}\,
 \frac{(m-1)\pi^2[1-2\Phi(-(\Delta-\eta)/s_{\rm eff})]}{8m\Delta\eta}.
                                                               \tag{6}
$$
In the high-resolution regime $s_{\rm eff}=o(\Delta)$, making this added RMS width negligible compared with a bin requires $t=o(\mu\sqrt{\eta\Delta^3})$. This statement concerns the added second moment. The bounded binary witness in §2 separately measures a change in the position law.

## 4. Independent checks

I integrated the transition cost for $\eta=0.12$. The direct infimum was $10.280838$. Quintic smoothing gave $14.686911$ for the direct rotation and $58.747645$ for a path of two quintic rotations through the ready ray. Rounding a constant-speed rotation near its endpoints gave cost ratios $1.182359$, $1.040640$, and $1.007893$ relative to the direct infimum as the rounded fraction at each end shrank from $0.20$ to $0.05$ to $0.01$.

For an initial Gaussian of width $0.18$ and $\mu=1$, I propagated the tagged and untagged pointer independently by Fourier evolution. The variance increases at delays $0.05,0.1,0.2$ were $0.07741561$, $0.30966245$, and $1.23864977$. Each agreed with the integrated momentum formula (4) within $2\times10^{-8}$.

For the binary grating test I used smooth packets of support radius $0.05$, separated by $0.4$. At delays $0.025,0.08,0.18$, the simulated probability changes were $0.306764$, $0.317168$, and $0.318084$. They agreed with $c/\pi$ within $4\times10^{-7}$. Enlarging the propagation box and doubling the Fourier grid changed these estimates by less than $2\times10^{-6}$.
