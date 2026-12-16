# Can a path-dependent gravitational click give a definite position?

16 December 2026 · [Smooth gravity and independent sharp events](gravity-sharp-event-spatial-bound.md) · [Protected-reference erasure](gravity-record-erasure-test.md) · [Finite exact-declaration bounds](causal-outcome-deadlines.md)

If the unread source channel is the Gaussian-smoothed Diósi–Penrose dephasing channel on a continuous line of held positions, no compatible finite-time quantum instrument can produce a readable mark that is always correct about which side of a position split the source occupies. The click may depend on the path and the full history. It may use arbitrarily complicated auxiliary dynamics. The obstruction comes from the analytic overlap fixed by the unread channel. This strengthens the earlier bound on independent Poisson projection events. Exact marks remain possible on a fixed finite list, with a small calculable success probability for nearby alternatives.

## What counts as an event in this test

Hold distinguishable paths with fixed translated mass profiles. Use a common apparatus and settings for every path and every superposition, with populations preserved in this basis. A proposed actual event writes a stable mark before a finite deadline. Consider one coarse event \(A\), such as “a left-side choice was recorded by time \(T\).” Its operational mark must have probability zero on a definite path lying in the excluded region. The candidate may produce inconclusive or late runs, and its click probability on allowed paths can differ between paths. For an exact label \(i\) on a finite grid, its probability from a superposition with weights \(p_i\) is \(p_i\) times its held-path success probability. Eventual certain and exact labeling on every definite path would therefore give the Born frequencies. This test imposes no fixed event rate or specific timing law.

Assume the map conditioned on any coarse set of reported marks is completely positive and the sum over marks is the calibrated unread channel. This is the usual operational instrument requirement when the source can be tested with an isolated reference. It covers feedback or non-Markovian memory within the apparatus as long as the same overall channel is preserved at the deadline. The premise is about an actual recorded choice with perfect held-path consistency. A hidden event that never yields such a mark makes a different claim.

## The unread channel fixes the possible records

Write the held coordinate \(x\) in units of the effective Gaussian smoothing length \(R_0\). Define a dimensionless hold \(\tau=TGM^2/(\sqrt\pi\hbar R_0)\). In the fixed-shape, stationary two-density approximation, the multiplier of the source coherence between held coordinates \(x,y\) is

\[
K_\tau(x-y)=\exp[-\tau(1-\varphi(x-y))],\qquad
\varphi(s)=\int_0^1 e^{-u^2s^2/4}\,du . \tag{1}
\]

The integral equals \(\sqrt\pi\operatorname{erf}(|s|/2)/|s|\) for \(s\ne0\). This is the Gaussian Newton-kernel rate from [Bahrami, Smirne and Bassi, equations (19)–(21)](https://arxiv.org/pdf/1408.6460). We remove deterministic relative phases. The model concerns the held branch channel, with motion and transfer between paths neglected.

For any finite list of paths, the unread channel is entrywise multiplication by their Gram matrix \(K\). The map for the event \(A\) is multiplication by a second Gram matrix \(K_A\) satisfying \(0\preceq K_A\preceq K\). To see this, divide the channel's Kraus operators into the two reported events \(A\) and its complement. Preservation of every pure definite path makes each Kraus operator diagonal in the held basis. The two positive Gram matrices therefore sum to \(K\). If \(K(x,y)=\langle e_x,e_y\rangle\), form the bounded positive quadratic form \(K_A\) on linear combinations of the vectors \(e_x\). Positivity and domination make it well-defined even when those vectors are dependent. The form is represented by a positive contraction \(E_A\), so

\[
K_A(x,y)=\langle e_x,E_A e_y\rangle,\qquad
p_A(x)=\|E_A^{1/2}e_x\|^2 . \tag{2}
\]

The same argument applies on a countable dense set of paths when a common instrument is compatible across all finite restrictions. It does not require an uncountable orthonormal basis. Equation (2) is the path-preserving case of the representation of a subchannel by an environment effect. The effect need not be a physical measurement of the particular environment used to represent \(K\). [Raginsky, Radon–Nikodym derivatives of quantum operations](https://arxiv.org/abs/math-ph/0303056).

## An exact noisy mark cannot have a boundary

The function \(\varphi\) in (1) is the characteristic function of a random variable \(J\) which, given \(U=u\) uniform on \([0,1]\), is Gaussian with mean zero and variance \(u^2/2\). Sum a Poisson-distributed number of independent copies of \(J\), with mean count \(\tau\), and call the sum \(Z\). The characteristic function of \(Z\) is \(K_\tau\). Thus we may use the Gram vectors \(e_x(q)=e^{iqx}\) in the space of square-integrable functions of \(Z\). The Poisson count is a representation of the unread channel. It does not identify a physical branch-selecting event.

For every real \(a\), the moment-generating function of \(J\) is \(\int_0^1 e^{a^2u^2/4}du\), which is finite. The compound sum has finite exponential moments of all real orders too. In particular \(\mathbb E[e^{a|Z|}]<\infty\) for finite positive \(a\). It follows that \(z\mapsto e_z\) is an entire Hilbert-space-valued function. On each compact set in the complex plane, its derivatives are controlled in square norm by these exponential moments. Extend \(E_A\) by zero off the closed span of the real-path Gram vectors if necessary.

Suppose the mark is impossible on all held paths in an excluded real interval, or on a sequence of excluded positions with a finite accumulation point. Equation (2) says \(E_A^{1/2}e_x=0\) at each excluded position. The scalar product of this vector-valued analytic function with any fixed vector vanishes on those positions. The identity theorem forces each such scalar function to vanish everywhere. Consequently \(p_A(x)=0\) for every held path. The same conclusion follows for the complementary exact mark if it also excludes a real interval.

An exactly correct continuous position label would supply such coarse marks for any fixed interior split. Their zero probabilities rule out an exact position record by that deadline. Taking a countable union over increasing deadlines rules out a finite first occurrence with a persistent exact record if (1) and the instrument premise hold at each deadline. This excludes a path-dependent sharp click with an accessible exact record in the specified channel. It allows gradual position evidence, a finite spatial candidate list, or a later apparatus that changes the unread channel. The unread map alone also admits a stochastic phase representation that never produces a path choice.

## Finite held positions and imperfect marks

Take one allowed coordinate \(x\) and a finite list \(y_1,\dots,y_n\) of excluded coordinates. For exact zero-error reporting on those excluded inputs, the largest possible probability on \(x\) is

\[
p_{\max}(x)=\operatorname{dist}\big(e_x,\operatorname{span}\{e_{y_j}\}\big)^2
=1-k^\dagger K_Y^{-1}k ,\quad k_j=K_\tau(y_j-x) . \tag{3}
\]

The last expression applies when the excluded Gram matrix \(K_Y\) is invertible. The orthogonal projection onto the complement attains this one-mark bound in the model, with an inconclusive outcome on all other trials. This gives a mathematical candidate for a heralded, exact finite-grid event. It requires physical access to a receiver which implements the Gram-space projection. Interpreting its conclusive mark as actual and irreversible is an additional premise. Finite-set unambiguous discrimination is established, including optical implementations. [Chefles](https://arxiv.org/abs/quant-ph/9807022) · [Becerra et al.](https://www.nature.com/articles/ncomms3028).

For imperfect records suppose \(p_A(y_j)\le\epsilon_j\). Any coefficients \(b_j\) give the robust bound

\[
\sqrt{p_A(x)}\le\left\|e_x-\sum_j b_j e_{y_j}\right\|
 + \sum_j |b_j|\sqrt{\epsilon_j}. \tag{4}
\]

This follows by applying the contraction \(E_A^{1/2}\) and using the triangle inequality. The squared norm in (4) is a combination of measured Gram entries. One can fit the coefficients on separate calibration data and use simultaneous bounds for the validation entries and false-mark probabilities. Setting \(x=0\), \(y_j=jd\) and \(b_j=(-1)^{j+1}{n\choose j}\) makes the first term the norm of \((1-e^{iqd})^n\). This is at most \(d^n\sqrt{\mathbb E Z^{2n}}\) for small as well as large \(d>0\). Hence a record excluding several closely spaced alternatives becomes difficult rapidly even before taking the continuum limit.

At \(\tau=1\), use the allowed coordinate \(0\) and consecutively exclude \(0.2\), \(0.4\), and \(0.6\). The exact ceilings from (3) drop from **0.66247%** with one excluded position to **0.03179%** with two and **0.002270%** with three. With three excluded positions, the simpler stencil in (4) gives **0.004329%** for perfect rejection. With each false-mark probability bounded by \(10^{-8}\), the same stencil gives **0.00530%**. These are calculated values for the pinned Gaussian channel at unit normalized hold. A branch can give conclusive exact labels in this finite model with low calibrated probability. A two-path calibration alone misses the extra restrictions.

## Experiment and attribution

Keep a protected reference and measure the unread multi-path coherences in the same held configuration and control program that could write the mark. Independently record the mark probabilities on the held profiles, including all inconclusive runs. Opening an already prepared external register only at the end leaves the joint source and reference state unchanged when the reading is ignored. Measuring the Gram matrix in a different interaction program would not certify (2) for this mark.

In separate matched controls, reverse the accessible force pointer or read its complementary quadrature and correct the known phase. Compare with deliberately discarded probe output and a logged exact latch as ordinary leakage and sharp-mark controls. The erasure arm measures which loss was reversible. Use the unreversed arm's Gram entries in the instrument bound whenever physically undoing the pointer also deletes its prospective mark. Any report above the bound rules out the combination of the calibrated channel and the claimed error rate. Attributing a discrepancy to gravity requires independently bounded non-gravitational coupling and population transfer. The proposed gravity experiment has not been run here. The underground radiation constraint addresses particular versions of Diósi–Penrose dynamics and provides no recorded path events. [Donadi et al.](https://arxiv.org/abs/2111.13490).

The [checker](gravity_exact_record_analytic_bound_check.py) verifies the compound-Poisson representation against the integral kernel, tests the finite-grid and false-mark bounds using explicit effects, and reproduces the benchmarks.
