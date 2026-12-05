# When an early quantum record can be repaired at a fixed public channel

A small dependence of a proposed early label on a later input can be repaired without changing the underlying quantum channel, if the environment's response to the input is well conditioned. The repair works for continuous outcomes and bounds the complete record-and-output instrument with an entangled reference. The relevant singular value is that of the complementary channel's adjoint after removing input-independent effects.

For families with uniformly populated minimal environments, a uniform bound on that positive singular value is also necessary for uniform repair. An ordinary amplitude-damping channel shows why environment population matters. Its unweighted singular value tends to zero in the weak-damping limit, yet its complete marked instrument still has a uniform linear repair bound.

This follows the [approximate continuum reconstruction](selector-approximate-record-reconstruction.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11), which gave an obstruction when the public channel must be held fixed. The setting here is a single cut with an arbitrary later quantum input. The channel can include any retained output that is tested at this cut. The correspondence between fixed-channel marked decompositions and environment POVMs is the completely positive Radon–Nikodym theorem. [Raginsky](https://arxiv.org/abs/math-ph/0303056).

## 1. A quantitative positive repair at one cut

Let $\Lambda$ be a finite-dimensional channel with minimal Stinespring isometry $V:A\to B\otimes E$. Write $d=\dim A$ and $\tau=I_A/d$. An environment POVM $M$ gives a marked instrument
$$
\mathcal J_D(\rho)=\operatorname{tr}_E[(I_B\otimes M(D))V\rho V^\dagger]
$$
for any reported event $D$. Define $\Phi(X)=V^\dagger(I_B\otimes X)V$. An exact early label satisfies $\Phi(M(D))=p(D)I_A$ for every event $D$. Its joint weight with any untouched reference is then $p(D)$ times the original reference state, regardless of the later input. Equivalently, the corrected instrument can sample $D$ from its own probability law before the input and use the corresponding conditional channel afterward. This is a realization of the operation statistics. It does not assert that the original environment measurement was physically available early.

Measure the birth-time defect by
$$
\varepsilon=\sup_{\rho\in\mathsf D(A)}
    \operatorname{TV}\bigl(p_\rho,p_\tau\bigr),\qquad
p_\rho(D)=\operatorname{tr}[\rho\Phi(M(D))].
$$
The probability comparison is around the maximally mixed input. The largest difference over pairs of inputs is bounded above by $2\varepsilon$ and below by $\varepsilon$.

On Hermitian matrices use the real Hilbert–Schmidt inner product. Define the traceless response map
$$
\mathcal T(X)=\Phi(X)-\frac{\operatorname{tr}\Phi(X)}{d}I_A .
$$
Its kernel contains $I_E$ and consists of all environment effects with input-independent probabilities. Let $s$ be the smallest nonzero singular value of $\mathcal T$ and $\mathcal T^+$ its Moore–Penrose inverse. If $\mathcal T=0$, every label is already early. Otherwise, choose the finite dominating measure $\mu(D)=\operatorname{tr}M(D)/\dim E$ on the outcome space. The POVM has a positive density $m(z)$ with respect to $\mu$ and $\int m(z)d\mu(z)=I_E$. This notation includes discrete POVMs.

Remove the input-dependent component by setting
$$
D(z)=\mathcal T^+\mathcal T(m(z)),\qquad
d(z)=\max(0,\lambda_{\max}(D(z))),\qquad
\Delta=\int d(z)\,d\mu(z).
$$
The matrix $m(z)-D(z)$ lies in the kernel, but it can have negative eigenvalues. Add the scalar correction and normalize:
$$
\widetilde m(z)=\frac{m(z)-D(z)+d(z)I_E}{1+\Delta}.
\tag{1}
$$
Each corrected density is positive and in the kernel. Since $\int D=0$, their integral is exactly the identity. Thus $\widetilde m$ is a POVM defining an exactly early label for the very same public channel. Positivity follows also from writing $d(z)I_E-D(z)\ge0$. For $\Delta>0$, the corrected POVM is the convex mixture of the old POVM and the POVM with density $(d I_E-D)/\Delta$. Consequently the complete classical–quantum instrument obeys
$$
\|\mathcal J-\widetilde{\mathcal J}\|_{\diamond}
 \le \frac{2\Delta}{1+\Delta}.
\tag{2}
$$
Here the norm tests the joint mark and output on arbitrary inputs with a reference, with trace-norm convention. The bound is independent of the number of labels and holds also for continuous densities. For $\Delta=0$ the correction vanishes.

To relate $\Delta$ to preparation tests, take any orthonormal Hilbert–Schmidt basis $F_i$ of the traceless Hermitian input matrices. Each has operator norm at most one. The states $(I_A+F_i)/d$ are legitimate preparations. Since $\operatorname{tr}F_i=0$, their tested probability differences give
$$
\int|\operatorname{tr}[F_i\mathcal T(m(z))]|\,d\mu(z)\le 2d\varepsilon.
$$
The Hilbert–Schmidt norm is bounded by the sum of the absolute coefficients in this basis, and $\|\mathcal T^+\|_{2\to2}=1/s$. It follows that
$$
\Delta\le \frac{2d(d^2-1)}{s}\,\varepsilon.
\tag{3}
$$
Thus a finite preparation calibration bounds the full marked repair, including output states. A uniform lower bound on $s$ makes the repair continuous over any bounded input dimension, with no dependence on a discretization of the mark space.

## 2. When the gap matters

Let $\sigma_E=\Lambda^c(\tau)$ and $r=\lambda_{\min}(\sigma_E)>0$ on the minimal environment. Positivity is strict by minimality. This is the reduced environment state in the pure Stinespring output for a normalized maximally entangled input. For two effects with difference $X$, the corresponding difference of their output blocks on that input is isometrically equivalent to $\sqrt{\sigma_E}X^{\mathsf T}\sqrt{\sigma_E}$, in its Schmidt bases. In particular, the block trace norm is at least $r\|X\|_1$. This follows by multiplying on both sides by $\sigma_E^{-1/2}$ and using the trace-norm ideal property.

Choose a unit Hilbert–Schmidt right singular vector $H$ for $s$, orthogonal to $\ker\mathcal T$. In particular $\|H\|_\infty\le1$ and $\operatorname{tr}H=0$. For $0<t\le1$, the two effects $M_\pm=(I_E\pm tH)/2$ form a legitimate measurement and have defect at most $ts/2$. If $\widetilde M_\pm$ are any exactly early effects for the same channel, then $\|M_+-\widetilde M_+\|_2\ge t/2$ by taking its inner product with $H$. The two opposite differences appear on distinct reported mark blocks. The entangled-input test therefore gives
$$
\|\mathcal J-\widetilde{\mathcal J}\|_\diamond\ge rt .
\tag{4}
$$
The constant $r$ measures whether those environment directions have appreciable population under a common input test.

Equations (2)–(4) characterize uniform stability for families with bounded input dimension and $r$ uniformly bounded below. If the positive singular values have a uniform lower bound, every family of marks with defects tending to zero admits fixed-channel repair with error tending to zero. If a sequence of nonzero smallest singular values tends to zero, the binary construction with $t=1$ gives vanishing probability defects and a nonvanishing obstruction. Channels with zero response map have nothing to repair. Along a gapped family, (4) also shows the inverse-gap dependence at arbitrarily small defects by sending $t$ to zero.

For the [previous dephasing-to-preparation control](selector-approximate-record-reconstruction.md#2-why-preserving-the-public-channel-exactly-is-a-stronger-demand), the complementary channel in its $+,-$ basis multiplies off-diagonals by $\kappa$ and keeps the diagonals, so $s=\kappa$ and $\sigma_E=I/2$. A binary read with effects $(I\pm tX_E)/2$ in that basis has defect exactly $t\kappa/2$. The complement is invertible, so every exactly early effect is scalar. On input $|+\rangle$, a final output test can distinguish the two conditional output vectors associated with the sharp $X_E$ read. They have weights $(1+\kappa)/2,(1-\kappa)/2$. The softened mark agrees with that bit with probability $(1+t)/2$. Minimizing over independent replacement labels gives marked total-variation distance $t(1-\kappa)/2$. This is an explicit inverse-gap lower bound with arbitrarily accurate probability calibration.

## 3. Two diagnostics for weak responses

**A rarely populated environment direction can be harmless.** Consider the qubit amplitude-damping channel of strength $\gamma$, with Kraus operators $K_0=|0\rangle\langle0|+\sqrt{1-\gamma}|1\rangle\langle1|$ and $K_1=\sqrt\gamma\,|0\rangle\langle1|$. Here $s=\gamma$ and $r=\gamma/2$ for $0<\gamma<1$. An environment density with entries $(a(z),b(z);b(z)^*,d(z))$ can be repaired directly by $a(z)I_E$. This is a positive normalized POVM of exactly early effects. For any system-reference input the marked change is bounded in integrated trace norm by
$$
\int\left[\gamma|d(z)-a(z)|+2\sqrt\gamma\,|b(z)|\right]\,d\mu(z).
$$
This follows by expanding the Stinespring expression in $K_0,K_1$. Testing the $Z=+1$, $X=+1$ and $Y=+1$ inputs against $\tau$ bounds the three corresponding integrals by $4\varepsilon$, $2\varepsilon$ and $2\varepsilon$, respectively, with the last two bounding $\int\sqrt\gamma|\operatorname{Re}b|$ and $\int\sqrt\gamma|\operatorname{Im}b|$. Thus the repair costs at most $12\varepsilon$ uniformly in $\gamma$. The weakly populated environment component that has a small singular value also has a small weight in the marked output. An unweighted gap is a sufficient condition here and is unnecessary in this family.

**A parallel input test and an adaptive tester can see different gaps.** Take $k$ copies of the complementary off-diagonal attenuation control with parameter $\kappa$, at one batch input. Read the product environment effect $(I\pm tX_E^{\otimes k})/2$. The birth defect relative to the maximally mixed batch input is $t\kappa^k/2$, and the complementary response has smallest positive singular value $\kappa^k$. The complement is invertible. On input $|+\rangle^{\otimes k}$ the future output can reveal the parity of the corresponding $k$ sharp environment bits. The same independent-label calculation gives total-variation repair cost at least $t(1-\kappa^k)/2$ on that joint tester. Thus weak batch dependence can be exponentially small while a complete late joint measurement remains informative.

Now let the tester interleave inputs and observe each intermediate output. It can send $|+\rangle$ in the first $k-1$ uses and measure the orthogonal outputs that reveal their environment bits. In the last use it sends the $X$ eigenstate whose sign equals the already learned parity. The conditional mean of the last sharp bit is then $\kappa$ times that parity, and the final mean parity is $\kappa$. The late soft mark therefore differs from a fair bit by $t\kappa/2$, independently of $k$. The early-label test at an actual continuum cut has to specify which future controls and earlier tester outcomes it includes. Batch tests alone can understate the defect when adaptive control is available.

## 4. Independent checks

For a random minimal qubit-to-qubit isometry with three environment dimensions I tested a rank-one projective environment POVM. Subtracting the response made the least eigenvalue of the uncorrected density $-0.142592$. The repair gave minimum eigenvalue $0.043317$ and traceless-response residual below $1.7\times10^{-16}$. The flagged Choi-state trace change was $1.001245$ against the bound $1.026621$ from (2). The smallest positive singular value in that test was $0.785496$.

For the off-diagonal attenuation control I used $t=\kappa$, with $\kappa=0.2,0.05,0.0125,0.003125$. The ratios of the fixed-channel repair lower bound to the preparation defect were $4,19,79,319$, showing the inverse-gap growth even while both errors tend to zero. In the batch parity control at $\kappa=0.4,t=0.6$, direct summation gave birth defects $0.048,0.00768,0.000196608$ for $k=2,4,8$, while the adaptive tester gives $0.12$ throughout.
