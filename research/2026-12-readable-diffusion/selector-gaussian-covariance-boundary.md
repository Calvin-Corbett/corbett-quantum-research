# The Gaussian covariance boundary and its shared-state cost

PR #11's raw Gaussian covariance table has a local moment boundary at $r=1/\sqrt2$. One normal state on a tensor product cannot realize that endpoint with exact Gaussian marginals, even for one reported window. Saturation forces the local outcome laws to be countably atomic. Below the boundary, arbitrary local POVMs obey a quantitative shared-entropy bound. One two-mode squeezed pair per window realizes the entire Gaussian table and matches the entropy growth near the endpoint up to a bounded cost per window.

## The normal-state obstruction for one window

Use the [local shared-state premise](README.md#3-the-locality-assumption-and-its-exact-threshold) with no incoming correlated resource during the measurement. Each party can use an arbitrary local POVM for each setting. The real outcomes $X_0,X_1$ at Alice and $Y_0,Y_1$ at Bob are centered and have variance one. They are joint outcomes only across sites. Define the raw covariance score
$$
\mathcal C=\mathbb E[X_0Y_0]+\mathbb E[X_0Y_1]
             +\mathbb E[X_1Y_0]-\mathbb E[X_1Y_1].
$$
The PR #11 table has $\mathcal C=4r$ and Gaussian marginals for normalized increments.

Use a simultaneous local Naimark dilation of the two POVMs at each site. One can take the original local space plus the two dilation complements and extend each setting's spectral measure on the unused complement. This gives one embedding of the normal state and one projective real-valued outcome for each setting. Purify the state, assigning the purifying space to either party as needed. Let $A_x,B_y$ be the self-adjoint multiplication by the outcomes in the enlarged model and write $\psi$ for the normalized joint vector. All four vectors $A_x\psi,B_y\psi$ have norm one. The Hilbert-space identity
$$
\left\|A_0\psi-\frac{B_0+B_1}{\sqrt2}\psi\right\|^2
+\left\|A_1\psi-\frac{B_0-B_1}{\sqrt2}\psi\right\|^2
=4-\sqrt2\,\mathcal C
$$
is the sum-of-squares form of the moment bound. Operators on different sites commute in the product spectral measure, so the cross terms are the observed raw covariances. At saturation $\mathcal C=2\sqrt2$ both differences vanish.

There is a useful rigidity fact about a normal state. Suppose $(A\otimes I)\psi=(I\otimes C)\psi$ with $A$ self-adjoint and $C$ symmetric on its relevant domain. Expand a Schmidt decomposition
$$
\psi=\sum_i\sqrt{\lambda_i}\,e_i\otimes f_i,\qquad \lambda_i>0 .
$$
Here the finite outcome second moments put each $e_i$ in the domain of the corresponding $A$, and each $f_i$ in both domains used in the linear combination $C$. This follows by taking the spectral second moment of the reduced state. Comparing coefficients and using symmetry gives
$$
\sqrt{\lambda_j}\langle e_i,A e_j\rangle
=\sqrt{\lambda_i}\langle f_j,C f_i\rangle,\qquad
\sqrt{\lambda_i}\langle e_i,A e_j\rangle
=\sqrt{\lambda_j}\langle f_j,C f_i\rangle .
$$
Thus the off-diagonal entries of $A$ vanish between unequal positive eigenvalues. The first state-transfer identity also gives zero matrix elements from a positive Schmidt sector to the kernel of the reduced state on Alice. Each positive eigenvalue of a trace-class reduced state has finite multiplicity. Its eigenspace therefore carries a finite Hermitian restriction of $A$ and a finite eigenbasis for that restriction. Together these bases span the state's support. The measured marginal is a countable atomic measure.

Apply this to each of the two saturation identities. Reversing their linear change of basis gives the same conclusion for Bob. Hence a normal tensor-product preparation at raw covariance saturation gives atomic marginals on all four settings. In particular it cannot supply the exact endpoint of the Gaussian table, even though each target setting pair has positive definite covariance. Atomic outcomes can saturate the raw bound, for example the ordinary two-level Bell construction. The obstruction is specific to a non-atomic outcome law at saturation.

## An entropy bound for many exact Gaussian windows

Let each setting's local transcript have $n$ independent centered unit Gaussian coordinates, as for nonoverlapping normalized increments of Brownian motion. Require the same raw covariance score $\mathcal C$ on each coordinate. The joint instrument can couple the windows and use coherent memory. A fixed local setting and all its local feedback define one local POVM for the full transcript. Let $S_B=-\operatorname{tr}(\rho_B\log\rho_B)$ be the entropy of Bob's part of the shared preparation, in nats. Local private memory and randomness can be incorporated into the POVM.

For coordinate $i$ take Bob's two bounded first-moment operators $B_{0,i},B_{1,i}$ after clipping the outputs symmetrically at a finite level. The operator Schwarz inequality for each POVM bounds its first-moment second moment by the classical clipped second moment, at most one. On Bob form
$$
C_{0,i}=\frac{B_{0,i}+B_{1,i}}{\sqrt2},\qquad
C_{1,i}=\frac{B_{0,i}-B_{1,i}}{\sqrt2}.
$$
A spectral measurement of $sC_{x,i}$ is a possible estimate of Alice's $X_{x,i}$, for any real scale $s$. Denote its mean-square error by $D_{x,i}$. Different estimates can use different POVMs on Bob. They do not need to be jointly measurable. Expanding the squares and adding over both settings gives
$$
\frac1{2n}\sum_{x,i}D_{x,i}
 \le 1+s^2-\frac{s\overline{\mathcal C}_{\rm clip}}{\sqrt2},
$$
where $\overline{\mathcal C}_{\rm clip}$ is the coordinate-averaged raw score using Bob's clipped outcomes. Its limit is $\mathcal C$ by the marginal second moments and Cauchy–Schwarz.

For a fixed Alice setting $x$, her independent Gaussian vector $X_x^n$ prepares on Bob a classical-quantum ensemble with average state $\rho_B$. Its mutual information with Bob is at most $S_B$ by the [Holevo bound](https://www.mathnet.ru/eng/ppi903). By the chain rule and independence of the coordinates,
$$
I(X_x^n;B)\ge\sum_i I(X_{x,i};B)
           \ge\sum_i I(X_{x,i};\widehat X_{x,i}).
$$
The second step is data processing for each chosen estimate. For a unit Gaussian source the mean-square constraint gives $I(X_{x,i};\widehat X_{x,i})\ge-\tfrac12\log D_{x,i}$. This is the [Gaussian rate–distortion bound](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf) and also follows by comparing the conditional distribution to a Gaussian of mean $\widehat X_{x,i}$ and variance $D_{x,i}$. The inequalities extend to continuous classical outcomes by finite quantizations or relative entropy. Infinite $S_B$ gives a vacuous entropy estimate and is still covered by the exact atomic obstruction.

Average the two setting bounds and use convexity of $-\log$. Optimize the scale at $s=\overline{\mathcal C}_{\rm clip}/(2\sqrt2)$ and remove the clipping. In the PR #11 family this gives
$$
\boxed{\quad
 S_B\ \ge\ \frac n2\log\frac1{1-2r^2}\quad}
$$
and the same estimate holds for Alice by symmetry. The argument combines incompatible choices of estimator through data processing, with one physical shared state throughout. It needs exact Gaussian independent local increments at each fixed setting. Approximation of the path in a weak topology alone does not guarantee these moment assumptions. The [finite-accuracy comparison](selector-approximate-gaussian-memory.md) derives robust entropy bounds from total variation by first repairing the marginals locally.

For a local resource supported on a space of dimension $d$, this gives $d\ge(1-2r^2)^{-n/2}$. For $m$ oscillator modes with total expected excitation $E$, the entropy is at most $m g(E/m)$, where $g(u)=(u+1)\log(u+1)-u\log u$, by the Gibbs variational bound. This yields
$$
m g(E/m)\ge\frac n2\log\frac1{1-2r^2}.
$$
It applies to arbitrary local POVMs and arbitrary states of those modes. A previously considered [commuting quadrature table](continuum-memory-rank.md#49-the-energy-cost-of-approaching-the-covariance-boundary) gives a different architectural constraint.

## A one-pair realization below the boundary

For each normalized window use one two-mode squeezed vacuum, shared between the sites. In $[Q,P]=i$ units its local variance is $v=\tfrac12\cosh(2s)$, and its cross covariances are $\langle Q_A Q_B\rangle=\tfrac12\sinh(2s)$ and $\langle P_A P_B\rangle=-\tfrac12\sinh(2s)$, with the mixed cross entries zero. This is the standard two-mode squeezed covariance, as used in [continuous-variable teleportation with squeezed vacuum](https://arxiv.org/abs/quant-ph/9812018).

Alice measures $Q_A$ or $P_A$. Bob measures $(Q_B-P_B)/\sqrt2$ or $(Q_B+P_B)/\sqrt2$. Divide all outcomes by $\sqrt v$. Across parties the selected quadratures commute, so each pair has a joint Gaussian law. The covariances are precisely $(r,r,r,-r)$ with $r=\tanh(2s)/\sqrt2$. The two settings at each site are separate measurement choices. Independent pairs reproduce all $n$ independent windows, and replacing increments by the corresponding shared field requires the separate infinite-resource premise of the continuum construction.

The mean local excitation per window is
$$
E_s=\sinh^2s
=\frac12\left((1-2r^2)^{-1/2}-1\right).
$$
For one local oscillator and one window the general entropy lower bound forces $E$ to grow at least on the order of $(1-2r^2)^{-1/2}$ as $r$ approaches the boundary. The single squeezed pair attains that order. Its entropy per window is $g(E_s)=\tfrac12\log[1/(1-2r^2)]+1-\log2+o(1)$, so it also matches the leading shared-entropy cost for multiple independent windows.

Standalone checks used number-basis sums at seven squeezing energies and verified the entropy estimate and the quadrature covariance. They also checked 160 random atomic mixtures of saturating Bell pairs, for which the raw bound is attained with discrete marginals. The normal-state obstruction itself follows from the Schmidt-sector argument.
