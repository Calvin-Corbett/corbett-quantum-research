# Can a distant detector make an exact choice when its threshold fires?

14 December 2026 · [Matched-noise threshold experiment](noise-routing-threshold-echo.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A distant detector cannot turn every noisy confidence flag into a sharp path outcome while preserving its public record and the source's unread interference. There is a causal alternative in a Gaussian pointer receiver. Keep the complementary signal in a quantum memory and use it to test the path when the flag appears. Some flags then lead to exact Born labels and others remain inconclusive. A single accumulated mode suffices for this receiver. Objective irreversibility at the conclusive event is a separate premise with a reversal test.

## The constraint from preserving the public record

After the source has coupled to the detector, write the ideal path-preserving joint state as
\[
\alpha|+\rangle|e_+\rangle+\beta|-\rangle|e_-\rangle .
\]
The source can include an untouched reference. The detector is now remote. Let \(P_z\) be the projector for a public record bin \(z\), \(p_j(z)=\|P_z e_j\|^2\), and \(c(z)=\langle e_-|P_z|e_+\rangle\). A continuous record can be treated with bins and then densities in the calibrated limit. The new recording operation is required to refine this public observable. The sum of its detector effects for bin \(z\) must still be \(P_z\), so changes in the readout cannot quietly replace the public measurement. This preserves the unread source block within each bin and therefore preserves the entire source marginal.

Suppose the detector marks an exact outcome for a common fraction \(q(z)\) of the trials in bin \(z\) on each definite input. Exact here means a conclusive public extension that has zero probability on the wrong input. The two conclusive contributions have no source cross term. On the surviving contribution the positive two-path block has diagonal \( (1-q(z))p_j(z)\) in the normalization where the input amplitudes are divided out. Its off-diagonal must carry all of \(c(z)\), giving
\[
\boxed{\quad q(z)\le 1-\frac{|c(z)|}{\sqrt{p_+(z)p_-(z)}} \quad}\tag{1}
\]
for bins of positive probability on both inputs. This allows arbitrary operations on the surviving detector state. It does not assume that doing nothing on a no-flag history is the only option.

When the remote detector has coherent access to both pure states \(P_z|e_j\rangle\), this bound is attained by symmetric unambiguous state discrimination of the two normalized states in that bin. A local isometry maps them to \(\sqrt{1-r}\,|j\rangle+\sqrt r\,|?\rangle\), where the three markers are orthogonal and \(r=|c(z)|/\sqrt{p_+(z)p_-(z)}\). A known phase aligns their overlap before the isometry. The Gram matrix is preserved, so there is a unitary dilation. The inconclusive branch retains the entire required source off-diagonal. A receiver with inaccessible degrees of freedom can do worse. If one calibrates only the probabilities of the public stream, a weaker necessary bound is \(\int q(z)\sqrt{p_+(z)p_-(z)}\,dz\le\int\sqrt{p_+(z)p_-(z)}\,dz-|\langle e_-|e_+\rangle|\), from triangle inequality and positivity of the surviving bins. The sharper binwise bound uses the stipulation that the same public observable is being refined. [Chefles and Barnett, two-state separation](https://arxiv.org/abs/quant-ph/9808018).

## A local Gaussian receiver attaining the bound

Use a pure Gaussian pointer implementation of the [added-noise stream](noise-routing-threshold-echo.md). In each time cell, the source writes a real mean \(\pm A\,dm/2\) into a Gaussian pointer \(dY\) of variance \(\sigma^2 dm\). An independent pure Gaussian input \(dW\) has mean zero and variance \(\rho\sigma^2 dm\), with \(\rho>0\). The states have real Gaussian amplitudes in their coordinate bases. Switch to
\[
dZ=dY+dW,\qquad dH=dY-\frac{dZ}{1+\rho}.
\]
Upon rescaling to equal vacuum variances this is an orthogonal two-mode mixing. In the physical units shown, \(Z\) has variance \((1+\rho)\sigma^2 dm\) and drift \(\pm A\,dm/2\), while \(H\) has variance \(\rho\sigma^2 dm/(1+\rho)\) and drift \(\pm A\rho\,dm/[2(1+\rho)]\). Their covariance vanishes. For the stipulated pure real Gaussian amplitudes, the transformed state is a product of coherent pointer states on each definite input, so measuring \(Z\) leaves the complementary \(H\) state pure. The commuting record from the chiral model motivates these Gaussian statistics. The product pointer implementation is an explicit apparatus model, and its accessibility must be checked for any actual gravitational field receiver.

Set \(x=A^2m/[2(1+\rho)\sigma^2]\). The complete \(Z\) prefix determines the likelihood, and the overlap between the two \(H\) states from that same prefix is
\[
r(x)=e^{-\rho x/4}.
\tag{2}
\]
For each Gaussian cell the overlap is \(\exp[-(\text{difference in means})^2/(8\,\text{variance})]\). Multiplying over cells gives (2). The raw signal \(Y\) without injected noise leaves no complementary \(H\) signal, and an exact local mark then has zero yield under the specified public observable. Measuring the complementary mode classically in its coordinate basis also gives only overlapping densities.

The detector can keep \(H\) in one mode. Normalize each cell so the vacuum variance is one and its displacement is proportional to \(\pm\sqrt{dm}\). Before the next cell let the memory displacement be proportional to \(\pm\sqrt{m_{\rm old}}\). A passive two-mode rotation with coefficients \(\sqrt{m_{\rm old}/(m_{\rm old}+dm)}\) and \(\sqrt{dm/(m_{\rm old}+dm)}\) combines the displacements into \(\pm\sqrt{m_{\rm old}+dm}\). The orthogonal output is a branch-independent vacuum. This construction uses only past cells and one quantum memory mode. The sequence gives the corresponding likelihood and overlap in the continuum limit as the cell width goes to zero.

At the first crossing of the public log likelihood \(\pm L\), attempt unambiguous discrimination of the stored \(H\) mode once. It succeeds with probability \(1-e^{-\rho x/4}\) on either branch at that crossing time, and supplies the exact label as an orthogonal detector mark. On inconclusive trials keep the ambiguous status. The no-signalling mechanism is ordinary locality. The detector's unread instrument is trace-preserving on its own modes, and the surviving branch carries the original source overlap. No source operation is applied at a spacelike separation. This is a causal realization of a probabilistic exact report. Treating the conclusive marker as a physically irreversible selection requires an event postulate beyond the coherent isometry.

## Timing, exact labels and a numerical comparison

In the normalized clock \(x\), the public log likelihood under either definite path is \(\pm x+\sqrt2\,B_x\), with \(B_x\) a standard Brownian motion. Let \(\tau\) be its first hitting time of \(\pm L\) and \(S_L\) the [drifted survival law](noise-routing-threshold-echo.md). The fraction of trials with a completed exact event by clock \(x\) is
\[
Q(x)=\int_0^x(1-e^{-\rho v/4})(-S_L'(v))\,dv.
\tag{3}
\]
The distribution of \(\tau\) is the same on the two definite inputs. At any deadline the completed exact labels therefore have joint probabilities \(Q(x)|\alpha|^2\) and \(Q(x)|\beta|^2\). The discrimination succeeds with equal probability on the two alternatives at each crossing time. The conditional distribution of the exact labels given the *sign* of the noisy threshold follows the corresponding posterior.

The Laplace transform of \(\tau\) starting at zero is \(\cosh(L/2)/\cosh(L\sqrt{1/4+\gamma})\) at parameter \(\gamma\). Solve \(f''+f'=\gamma f\) with \(f(\pm L)=1\) on the positive-drift branch to obtain it. If the signal is held until one attempt, the total exact label probability is
\[
Q(\infty)=1-\frac{\cosh(L/2)}{\cosh(L\sqrt{1+\rho}/2)} .
\tag{4}
\]
At 99% confidence, \(\rho=1\) and unnoised clock \(u_0=(1+\rho)x=3.80\), about **12.74%** of trials cross by the deadline. About **3.92%** of all trials give a conclusive path mark at or before that time. With the hold extended indefinitely, **61.06%** give a conclusive mark under the specified one-attempt rule. At \(\rho=0.02\) and the same unnoised clock, only **1.85%** of flags even at the deadline could be made exact locally under (1), and the total conclusive probability by then is **0.60%**. The variance and the full public likelihood law can be held fixed while choosing whether the complementary mode is available for this last test.

## What an erasure experiment would measure

Calibrate the noisy clock and mark yield on separate preparations of definite paths, including all inconclusive trials. Verify that adding or bypassing the complementary-state test leaves the public readout probabilities and unconditioned remote source fringe unchanged. Independently calibrate the overlap of the two memory states and the error of declaring the wrong path. The observed local source fringe before any classical result arrives provides a separate check of the causal model. Optical discrimination of two nonorthogonal states with three outcomes is experimentally established. That result does not establish this threshold clock or a gravitational outcome. [Clarke et al., optical unambiguous discrimination](https://doi.org/10.1103/PhysRevA.63.040305).

For a second run, implement the threshold and final three-way test as coherent writes, retain all memory and flags, and apply the [inverse circuit with a protected reference and a ready return check](noise-routing-threshold-echo.md). In ordinary unitary evolution the ideal return-weighted fringe is \(1\). An objective projection that acts only at a conclusive path marker of the same circuit gives \(\mathcal W=[1-Q(x)]^2\), since the surviving branch return amplitude is \(1-Q(x)\) on either path. The earlier rule that projects on every confidence flag with its specified survivor map gives \(S_L(x)^2\) and fails the spacelike test. For the \(\rho=1\) example the three ideal values are \(1\), \(0.9231\) and \(0.7615\). The normalization uses every trial, with failed apparatus returns contributing zero.

Match the source coupling, public statistics and gate count between the two settings, and check ordinary leakage with a comparator sham and an independent memory reversal. The directional quantum memory, its availability as a pure mode, and the objective status of the final mark are distinct assumptions. A direct gravitational implementation and a measurement of the proposed contrast remain open.

The [checker](causal_exact_threshold_record_check.py) tests the Gaussian split and mode accumulation, constructs the local conclusive effects, and checks the clock-integrated and echo predictions.
