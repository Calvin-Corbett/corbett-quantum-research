# Does the bright state of a bistable detector choose its phase?

**Result.** A latch can report that a resonator is bright while its two opposite phases remain in a coherent superposition. A published two-photon experiment saw interference during formation of the two bright phase states. In a new proposed test, an actual coarse brightness bit can remain recorded while entanglement with a protected reference is recovered. The calculation gives the joint recovery probability and the missed-photon loss that the test can tolerate.

## 1. Which physical interaction can read the phase?

A driven resonator with engineered two-photon loss can be described in an ideal rotating-frame model by a jump proportional to \(a^2-\alpha^2\), where \(a\) annihilates a stored photon. The two coherent states \(|+\alpha\rangle\) and \(|-\alpha\rangle\) have the same photon-number distribution and both are dark for this jump. Their span also contains even and odd photon-number superpositions. With two-photon drive and loss, the parity \(\Pi=(-1)^{a^\dagger a}\) changes \(a\) to \(-a\) while leaving all the stipulated even interactions invariant. A prepared phase pair related by \(\Pi\) therefore gives identical pair-output histories. This follows by commuting \(\Pi\) through the joint evolution with the bath and tracing the oscillator. Measuring the brightness through a number-dependent effect also gives identical probabilities for the two phases. An ordinary phase-sensitive receiver requires a phase reference and access to an output that changes with the sign, such as an emitted field linear in \(a\). Photon counting of that field alone does not reveal the sign of a coherent amplitude. [Leghtas et al.](https://doi.org/10.1126/science.aaa2085) [Stabilized cat qubits](https://arxiv.org/abs/1907.11729)

Leghtas et al. pumped a superconducting resonator from vacuum for \(7\,\mu\mathrm{s}\) and reported negative Wigner fringes, mean photon number \(2.4\), and parity \(0.42\). At that time the ensemble cannot be entirely a mixture of definite coherent states: such mixtures have a nonnegative Wigner function everywhere. A more specific comparator assumes any already selected trial has state \(|\pm\alpha\rangle\) with \(|\alpha|^2=2.4\) at the readout, whose parity is \(e^{-4.8}\) for either phase. If the other trials have parity at most one, the reported parity bounds the selected fraction by
\[
 p_{\rm phase}\le\frac{1-0.42}{1-e^{-4.8}}\simeq0.585.
\tag{1}
\]
This point bound uses the specified matched coherent-state comparator. The measured ensemble mean alone does not establish the conditional amplitude on already selected trials. The Wigner negativity test against a mixture of coherent phases does not require matching that amplitude. The data concern formation of the resonator states without a separately saved brightness latch. [Published observation and Supplementary Figure S7](https://arxiv.org/abs/1412.4633)

A phase localization check can avoid assuming exactly coherent selected states. Let \(P_+\) and \(P_-\) project onto the two signs of the phase quadrature. Parity interchanges these subspaces. If each selected output is concentrated on its assigned half with wrong-half probability at most \(\epsilon\le 1/2\), its parity absolute value is at most \(2\sqrt{\epsilon(1-\epsilon)}\). For a pure state use Cauchy–Schwarz on the two components, then use concavity for mixtures. Measuring parity and calibrating this localization gives the same form of bound as (1) with \(e^{-4.8}\) replaced by \(2\sqrt{\epsilon(1-\epsilon)}\). For exactly localized states the chosen half contributes zero parity. The bound concerns a model in which a selection makes the local pointer state definite.

## 2. Keep the brightness record and test the two phases

Prepare the balanced joint state
\[
 \lvert\Psi\rangle=\frac{\lvert0\rangle_R\lvert+\alpha\rangle+
                             \lvert1\rangle_R\lvert-\alpha\rangle}{\sqrt2}
\]
using a protected qubit \(R\). It needs no correction for normalization because the reference tags are orthogonal. Use an ideal nondemolition latch for the single bit \(B=(n\ge k)\). Model it first by one Kraus operator \(P_k=\sum_{n\ge k}|n\rangle\langle n|\) for a bright result. This requires an actual physical link that writes the coarse bit while avoiding separate records of \(n\). Calibrate the latter condition or keep the emitted record modes for recovery. With \(N=|\alpha|^2\), define the ordinary and alternating Poisson tails
\[
 T_k=\sum_{n\ge k} e^{-N}\frac{N^n}{n!},\qquad
 A_k=\sum_{n\ge k}(-1)^n e^{-N}\frac{N^n}{n!}.
\]
The two projected coherent states have squared norm \(T_k\) and inner product \(A_k\). Thus \(B\) has probability \(T_k\), the conditional overlap of the phase pointers is \(A_k/T_k\), and the pure conditional state has concurrence
\[
 C_B=\sqrt{1-(A_k/T_k)^2}.
\tag{2}
\]
A local filter on the oscillator can turn the two projected vectors into orthogonal tags with equal joint weight while keeping \(B\). The Gram matrix has eigenvalues \(T_k\pm A_k\); the greatest equal weight for the contraction is its smaller eigenvalue. This gives a joint probability \(T_k-|A_k|\) for producing a Bell pair and retaining the bright bit. It also follows from the smaller Schmidt coefficient of the pure conditional state. [Optimal probabilistic conversion of pure bipartite states](https://doi.org/10.1103/PhysRevLett.83.1046)

A second instrument can measure the exact \(n\) and report only the same bit \(B\). It gives identical public statistics on every input. Each hidden number outcome leaves a product of the number state and a reference state, so forgetting those outcomes leaves a separable state. A sharp earlier phase declaration of the same tagged alternatives also makes the reference–oscillator state separable. Under subsequent local filtering, such states cannot yield a Bell pair. This is the phase-code counterpart of the [threshold test for displaced number states](optical-gain-and-threshold-choice.md).

For \(k=\lceil N\rceil\), the alternating tail satisfies \(|A_k|\le e^{-N}N^k/k!\) because the terms from \(k\) onward are decreasing. More precisely, the ratio of \(A_k\) to its signed first term is \(k\int_0^1 e^{-Nt}(1-t)^{k-1}\,dt\). Expanding the exponential gives the successive terms via the beta integral. Scaling \(t\) by \(1/N\) shows that the ratio tends to \(1/2\). Since \(T_k\to1/2\) and the first Poisson term is asymptotic to \(1/\sqrt{2\pi N}\), one gets \(1-C_B\sim1/(4\pi N)\) and joint Bell recovery tends to \(1/2\). At \(N=100,\ k=100\), the ideal bright probability is \(0.51330\), concurrence is \(0.999242\), and the joint Bell recovery probability is \(0.49332\).

## 3. Use the photon loss to distinguish phase disturbance from a declaration

Suppose ordinary vacuum loss of the stored field acts before the threshold. With intensity transmission \(\eta\), the two branches leave surviving oscillator amplitudes \(\pm\sqrt{\eta}\alpha\) and loss field amplitudes \(\pm\sqrt{1-\eta}\alpha\). If a fraction \(\xi\) of the loss field is collected in an ideal photon counter, \(j\) registered photons give the relative sign \((-1)^j\) and no path-dependent count likelihood. Correct the sign on the reference or keep it as a known phase in the final analysis. The unmeasured part has overlap
\[
 z=\exp[-2(1-\xi)(1-\eta)N].
\tag{3}
\]
The threshold and filter can still be computed using the surviving mean \(\eta N\). The normalized state after a successful filter is a Bell pair dephased by \(z\), with Bell fidelity \((1+z)/2\). The filter success involves only the two branch diagonals and the local mapping to orthogonal output tags; the loss overlap only sets the surviving off-diagonal term. In the ideal record condition \(\xi=1\), the loss photons can be counted and their entire relative sign undone even while both the photon record and bright bit are kept. To maintain a fixed nonzero fraction of the coherence at large \(N\), the missed intensity fraction \((1-\xi)(1-\eta)\) must be of order \(1/N\) or smaller.

For data, let \(Y\) be the measured joint fraction with the brightness bit and a successful local filter, and \(F_{\rm Bell}\) the calibrated Bell fidelity within that subset. A mixture decomposition with phase-selected runs that remain separable after local controls has at least \(Y[2F_{\rm Bell}-1]_+\) unselected weight across all trials, since separable states overlap the target Bell state by at most \(1/2\). The candidate phase-selected weight in the bright ensemble is therefore at most \(T_k-Y[2F_{\rm Bell}-1]_+\), using the measured bright probability in place of \(T_k\) for nonideal data. This is weighted by success and does not infer the behavior of rejected trials from a normalized accepted state.

A phase-sensitive measurement of the emitted field can write a distinguishable sign record. Number counting of the same ideal field instead yields the known phase correction. Comparing these detector settings while retaining \(B\) would discriminate a phase that has already become permanent from one still available for interference. The bright latch itself supplies the amplitude bit in either case. The subsequent mechanism that makes a single phase actual is left open.

Run [the numerical check](bistable_phase_latch_check.py) with Python, NumPy, and SciPy. It verifies 223 threshold, loss, parity, and large-amplitude cases.
