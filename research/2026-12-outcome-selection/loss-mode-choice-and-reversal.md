# Does an emitted detector excitation already choose a path?

16 December 2026 · [Monitored loss receiver](monitored-loss-force-selector.md) · [Number-state force marks](fock-force-path-selector.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

The emitted mode of the one-quantum force detector can carry an exact path record on some trials. Counting its excitations leaves the path coherence fully recoverable in the same ideal apparatus. At 50% probe transmission, the best error-free read of the emitted mode identifies a path on 19.72% of trials in the worked example. Choosing the readout after emission tests whether that opportunity to read a path was already an objective choice before the readout.

## Read the emitted mode as a possible selector

Start the mechanical probe in \(|1\rangle\), displace it by \(\pm a\) on the two held source paths, and then use the vacuum loss dilation of the [monitored receiver](monitored-loss-force-selector.md). The retained probe intensity transmission is \(\eta\), and the emitted intensity fraction is \(\ell=1-\eta\). Take \(0<\eta<1\) and \(a>0\) real in a calibrated phase frame. The emitted mode by itself has the states

\[
\rho_\pm=D(\pm\sqrt\ell a)
       (\eta|0\rangle\langle0|+\ell|1\rangle\langle1|)
       D(\pm\sqrt\ell a)^\dagger . \tag{1}
\]

Let \(d=2\sqrt\ell a\) and \(x=d^2\). On each path the support is a displaced span of the first two number states. Any exact positive effect for label \(+\) must annihilate the support on path \(-\), and vice versa. This is the usual support condition for unambiguous discrimination. The proposed event is a conclusive result of this emitted-mode test, followed by a stable latch. Applying the norm-square rule at that result supplies the actual mark in the model. An objective event earlier in the emission itself is a separate hypothesis. [Rudolph, Spekkens and Turner](https://arxiv.org/abs/quant-ph/0303071).

A one-sided test undoes the rival displacement and accepts an occupation higher than one. The rival has exactly zero probability of that count. The probability on the correct path is

\[
s=1-e^{-x}\big[1+(1-2\ell)x+\ell x^2\big]. \tag{2}
\]

The subtracted term is the sum of the two occupied number probabilities in the rival frame, computed with the \(0,1\) matrix elements of \(D(d)\). The test attains the projection onto the complement of the rival support, so \(s\) is also an upper bound for any exact effect of that label. Choosing the test target at random gives a balanced conclusive fraction \(s/2\) on either path. With the input force difference held at \(2a=1\), \(x=\ell\), and \(s=\tfrac52\ell^2+O(\ell^3)\). Thus this emitted-mode exact record has a success fraction of order \(\ell^2\) for small loss, even though one excitation can reach the emitted mode with probability of order \(\ell\).

There is a slightly stronger constructive lower bound. Compress both states to the four-dimensional sum of their supports. The two displaced spans have trivial intersection for \(d>0\). In the position representation, a vector in both spans would require a linear polynomial times one shifted Gaussian to equal a linear polynomial times the other, which is impossible for a nonzero vector. The maximum overlap of the two support subspaces is the largest singular value \(k_{\max}\) of

\[
K=e^{-x/2}\begin{pmatrix}1&-d\\d&1-x\end{pmatrix} . \tag{3}
\]

The complementary two-dimensional subspaces within the same four-dimensional space have the same overlap. This follows by resolving the two principal-angle planes, each spanned by one vector from each support. The sum of their complementary projectors has operator norm \(1+k_{\max}\). Taking the two scaled complementary projectors as conclusive effects, with the residual effect inconclusive, gives \(q=s/(1+k_{\max})\). In particular the optimal balanced rate lies between this value and \(s\). The equal rates ensure that the eventual conclusive label probabilities are the original Born weights. This receiver requires a calibrated measurement basis, including a phase reference for the displacements. [Bergou, Feldman and Hillery, subspace discrimination](https://arxiv.org/abs/quant-ph/0602093).

## Solve the balanced-loss case and predict the reversal

At \(\eta=\ell=1/2\), each state is the identity on its own support divided by two. Write the singular values of (3) as \(k_1,k_2\). The two principal-angle planes are orthogonal. In each plane one has two alternatives of equal weight and pure overlap \(k_i\), so the optimal symmetric exact success is \(1-k_i\). To see optimality, removing coherence between the two planes alters neither state and can be done before any receiver. The classical plane label is independent of the source path. The two elementary pure-state upper bounds then apply separately, and an exact read in each plane attains their average. Summing gives

\[
q_{\max}=1-\frac{k_1+k_2}{2}
         =1-e^{-x/2}\sqrt{1+x^2/4}. \tag{4}
\]

The last equality uses the squared Frobenius norm and determinant of (3). At \(2a=1\), \(x=1/2\), giving \(q_{\max}=\mathbf{19.723\%}\). The conclusive outcomes have probabilities \(q_{\max}p_+\) and \(q_{\max}p_-\) for initial path weights \(p_+,p_-\). The remaining outcomes need no path declaration. Repeating with fresh probes under the same held-path calibration gives survival \((1-q_{\max})^n\) through \(n\) attempts. The exact mark is generated at the chosen emitted-mode measurement. Treating it as physically irreversible is the event postulate. [Bergou, Feldman and Hillery](https://doi.org/10.1103/PhysRevA.73.032107).

Use a source entangled with a protected reference. After the same force write and emission, choose between two operations while the emitted mode is still accessible. The first operation reads its conclusive path effects. The second counts its excitations and uses the result to undo the ordinary change of the retained probe. In the second operation the loss-count probabilities are identical on the two paths. Conditional on each complete count, the remaining two path amplitudes have the same relative magnitudes as at preparation. Coherently controlled source-side operations can return the retained probe to ready with the phases aligned. Ordinary coherent dynamics then allow unit Bell fidelity on every count history, including nonzero counts. This is the [count-conditioned reversal](monitored-loss-force-selector.md). [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025).

For a competing law, posit that upon emission a fraction \(r\) of runs already underwent a sharp projection onto the original path, before the choice of analyzer. On those runs the isolated reference is separable from all accessible source-side degrees of freedom. No deterministic source-side correction can achieve more than half Bell fidelity on such a run. Hence in the count-and-recover arm the all-trial fidelity satisfies \(F\le1-r/2\). The explicit rule that emission already picks a path on the full fraction that the later optimal analyzer could report would therefore impose **90.14%** as an upper bound in the balanced example. A measured all-trial fidelity above that bound after controls rejects that proposed early rate. A different smaller early rate is bounded by the same formula. The test compares the two analyzer settings after a fixed earlier interaction and uses the local recovery and classical number record together. [Experimental delayed-choice erasure](https://arxiv.org/abs/quant-ph/9903047).

Calibrate the force and the two emitted supports separately, confirm the balance of exact report probabilities on held paths, and retain all rejected outcomes in the recovery score. Use force-off, injected ordinary probe loss and a deliberately imposed early path projection as controls. The gravity version would need coherent access to the corresponding emitted mode and a separately resolved gravitational drive. The calculation shows that the mode can be used to make a record later. It does not establish an actual choice at emission or a gravitational outcome law. The proposed gravity experiment remains unrun. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](loss_mode_choice_and_reversal_check.py) verifies the one-label bound, the principal-angle receiver and balanced optimum, and the weak-emission and all-trial benchmarks.
