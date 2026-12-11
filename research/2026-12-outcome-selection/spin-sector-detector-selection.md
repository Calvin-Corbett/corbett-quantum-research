# Can a charge detector give a definite report while three spin states stay coherent?

Pauli spin blockade gives a physical way to create a dark detector channel. Below the accessible excited orbitals, two fermions can occupy the same dot orbital only with an antisymmetric spin state. Spin-preserving tunneling can therefore move charge for a singlet and leave all three triplet states blocked. The charge report can read this distinction without selecting a spin direction inside the triplet. A proposed additional process that makes such a selection has a testable cost in the triplet spin statistics.

## 1. The charge-writing interaction

In the ideal two-orbital truncation, denote the spatially separated states by \(S_{11},T_{11,m}\), and the lowest doubly occupied state by \(S_{02}\). A spin-invariant resonant tunnel pulse of area \(\theta\) maps

\[
|S_{11}\rangle\mapsto \cos\theta |S_{11}\rangle-i\sin\theta |S_{02}\rangle,
\qquad |T_{11,m}\rangle\mapsto |T_{11,m}\rangle.
\]

The matrix element to the charge-bright state vanishes for every triplet, at every time in this model. This is a sector selection rule, distinct from obtaining darkness by moving a frequency just below a [propagation threshold](band-edge-detector-selection.md). In the coarse spin space, reading and resetting the charge implements

\[
K_{02}=-i\sin\theta\,\Pi_S,\qquad K_{11}=\cos\theta\,\Pi_S+\Pi_T,
\]

where \(\Pi_S,\Pi_T\) project onto the singlet and triplet sectors. The two squared operator effects add to identity. For a full transfer \(\theta=\pi/2\) the ideal charge report reads total spin without resolving states inside the triplet. For a weaker pulse, an affirmative charge transfer identifies the singlet, and a blocked report can include a missed singlet. Repeating the weak pulse with a charge reset after each blocked report suppresses that singlet weight by \(\cos^{2N}\theta\) after \(N\) blocked reports, and leaves all triplet coherences intact in the ideal model.

The charge mechanism is used in quantum-dot experiments. I replayed the published normalized reflectometry traces in Fig. 5b,c of Svab et al., taking the mean over the 24 points from 610.45 to 611.30 mV in each trace as a descriptive measure of the low-field dip. In both orientations it starts at 0.1504 at zero field, rising to 0.7578 and 0.7481 at 0.7 T. The two panels share their zero-field trace. These are ensemble dispersive amplitudes, which show that the blockade signature can fill in with field, and do not give false-click probabilities or triplet coherences. Higher orbitals, magnetic gradients, spin–orbit coupling and coupling to spin-carrying reservoirs can break the ideal readout assumptions. [Dispersive blockade experiment](https://doi.org/10.1103/8jmt-m432), [Published data](https://doi.org/10.5281/zenodo.15746571), [Single-shot spin-to-charge readout](https://doi.org/10.1038/s41928-026-01654-9).

## 2. Bound a hidden choice inside the triplet

Prepare the spin-1 triplet and run the charge readout. Keep the triplet report and verify that the logical spin remains in the triplet output space. Average over joint spin rotations before the measurement and undo each rotation at the output. This averaging can be applied to a trace-decreasing accepted operation. Its success operator is then proportional to identity by rotational invariance on spin 1. Normalize by the pooled success probability to obtain the triplet channel for accepted trials. The fraction below is conditional on that report.

Suppose a fraction of those trials fully select a particular fine-grained spin state, sending only classical information about the incoming triplet across that event. This contribution is a measure-and-prepare channel after averaging and normalization. Equivalently its Choi state, obtained by applying the channel to half of a maximally entangled triplet pair, is separable. The inference assumes an untouched reference and that no other quantum system carries the triplet information around the proposed selection event. It permits later feedback and repreparation based on the classical record.

In a real Cartesian spin-1 basis the rotation on the conjugate reference is also real. The rotationally invariant Choi state splits into a scalar, an antisymmetric part and a symmetric trace-free part, with normalized weights \(p_0,p_1,p_2\) and dimensions 1, 3, 5. These are weights of the channel, distinct from spin readout counts. For a product vector \(u\otimes v\) the first two weights are

\[
p_0=|u^{\mathsf T}v|^2/3,\qquad p_1=(1-|u^\dagger v|^2)/2.
\]

The achievable separable invariant states fill the rectangle \(0\le p_0\le1/3\), \(0\le p_1\le1/2\). To see tightness, twirl four product vectors. Take identical circular vectors for \((0,0)\), identical real vectors for \((1/3,0)\), orthogonal real vectors for \((0,1/2)\), and a circular vector and its conjugate for \((1/3,1/2)\). Each twirl has the maximally mixed reference marginal and so specifies a channel. This uses the established invariant-state decomposition. [Rotationally invariant spin states](https://arxiv.org/abs/quant-ph/0506224).

If the hidden selection has weight \(f\), the contributions from its first two sectors are at most \(\min(p_0,f/3)\) and \(\min(p_1,f/2)\). All remaining noise can supply any invariant completely positive channel. The weight \(f\) fits exactly when \(\min(p_0,f/3)+\min(p_1,f/2)+p_2\ge f\). The sharp bound is

\[
f_{\rm measure\text{-}prepare}\le\min\{1,\,6p_2,\,2(p_0+p_2),\,3(p_1+p_2)/2\}.
\]

This bound includes nonprojective rank-one measurement and arbitrary classical repreparation. If the accepted fraction of the prepared triplets is \(A\), an all-trials bound treating rejected shots conservatively is \(1-A+A f_{\max}\).

## 3. A single population measurement can bound the selection

On rank-one spin observables and rank-two traceless quadratic observables the channel acts with gains \(a,b\). The three extreme channels of ranks \(0,1,2\) have gain pairs \((1,1),(1/2,-1/2),(-1/2,1/10)\). The rank-one channel has Kraus operators \(J_i/\sqrt2\), where \(J_i\) are spin-1 operators with \(\hbar=1\). Its eigenvalue on rank \(k\) is \(1-k(k+1)/4\) by the double commutator. The fully depolarizing map has weights \((1,3,5)/9\) and determines the remaining gains. [Spin channel with rotation-generator Kraus operators](https://arxiv.org/abs/1803.02572).

Prepare \(m=+1\), apply the averaged accepted channel and read \(m\) along the same axis. If the final three probabilities are \(q_+,q_0,q_-\), then \(a=q_+-q_-\) and \(b=1-3q_0\). In particular

\[
p_2=\tfrac{5}{18}(2-3a+b)=\tfrac53 q_-,\qquad
f_{\rm measure\text{-}prepare}\le10q_-.
\]

The full bound also uses \(p_1=2q_0-q_-\) and \(p_0=1-p_1-p_2\). A large rate of correct coarse triplet reports with very few flips to the opposite extreme spin is therefore incompatible with a complete fine-grained choice on most accepted runs. The conclusion is about complete selection, and leaves open partial loss of phase.

Twelve directions suffice for the average. Use the normalized icosahedral vectors \((0,\pm1,\pm\varphi)\) and their cyclic permutations, with \(\varphi=(1+\sqrt5)/2\). The projectors onto extreme spin along \(n\) are \((J_n^2\pm J_n)/2\), so the joint probability of an opposite extreme and a charge report is polynomial of degree at most four in the axis components. The twelve vectors have zero odd moments by sign symmetry, and the required even moments are \(\langle n_x^2\rangle=1/3\), \(\langle n_x^4\rangle=1/5\), and \(\langle n_x^2 n_y^2\rangle=1/15\). These match the uniform sphere. With equal prepared shots allocated to each direction, pool the joint counts and divide by the pooled number of charge reports. Averaging the separately conditioned fractions can be biased when report rates depend on the direction. Calibrate spin-readout misclassification and analyze the finite-shot upper confidence bound on \(q_-\).

## 4. Tighten the test if the proposed law is a basis projection

For a rank-one projective measurement in a basis \(\{u_i\}_{i=1}^3\), with no operation beyond retaining its selected state, the twirled weights satisfy \(p_0=1/3\) and \(0\le p_1\le4/9\). Write \(U=(u_1,u_2,u_3)\) and \(S=U^{\mathsf T}U\), a symmetric unitary. The antisymmetric part of the Choi state has \(p_1=\sum_i(1-|S_{ii}|^2)/6\). The minimum of \(\sum_i|S_{ii}|^2\) is \(1/3\). If all off-diagonals are nonzero, phases on the three columns of \(U\) can make all of them positive real. Row orthogonality then forces the three diagonal imaginary parts to be the same \(y\), so \(S=X+iyI\) with \(X\) real symmetric and \(X^2=(1-y^2)I\). In odd dimension, \(|\operatorname{Tr}X|\ge\sqrt{1-y^2}\), giving \(\sum_i|S_{ii}|^2\ge (1-y^2)/3+3y^2\). A zero off-diagonal forces another to vanish by row orthogonality, leaving a diagonal entry of unit modulus. The lower bound is attained by \(S=I-2vv^{\mathsf T}\) with \(v=(1,1,1)^{\mathsf T}/\sqrt3\) and \(U=I+(i-1)vv^{\mathsf T}\). A real measurement basis attains \(p_1=0\). Mixtures attain the entire interval.

The same weight-budget calculation yields \(f_{\rm basis}\le\min\{1,3p_0,9p_2/2,3(p_1+p_2)/2\}\), also sharp for this class. If the law measures spin along an axis, its twirled projection yields \((1/3,1/3,1/3)\), so \(f_{\rm axis}\le3\min_j p_j\). For example, a synthetic triplet channel with \((p_0,p_1,p_2)=(0.970,0.029,0.001)\) could contain at most 0.60% arbitrary measure-and-prepare events, 0.45% projective basis events, or 0.30% axis projections. These percentages are simulated examples. The calibrated charge data do not provide the needed triplet spin outcomes.

## 5. What would establish when the result became irreversible?

The population experiment tests preservation within the same triplet charge result. On separate trials prepare a coherent superposition of a singlet and one triplet state. Store the charge tag coherently, avoiding an uncontrolled sensor copy, and undo both the tag and the charge pulse. An ideal coherent write returns the original state with probability one. An actual singlet-versus-triplet projection in the interval gives a return probability of one half for the equal superposition under the same path-preserving reversal. The pair of tests distinguishes a coarse irreversible choice from a hidden fine-grained one. A spin-independent interaction with a spin-neutral record can implement the coarse charge tag because the singlet and triplet are different symmetry sectors. In the matched spatial triplet, scalar mass density gives the same record for all spin directions. A gravitational selection claim that resolves them would need a coupling to another degree of freedom or an additional record-bearing interaction beyond that scalar channel. The actual source of a single final outcome remains open.

The [checker](spin_sector_detector_check.py) replays [Fig5b.csv](https://zenodo.org/records/15746571/files/Fig5b.csv?download=1) and [Fig5c.csv](https://zenodo.org/records/15746571/files/Fig5c.csv?download=1), simulates the charge write and inverse, and verifies the rotational readout and sharp fraction bounds. Run it with Python, NumPy and SciPy and pass those two files in order.
