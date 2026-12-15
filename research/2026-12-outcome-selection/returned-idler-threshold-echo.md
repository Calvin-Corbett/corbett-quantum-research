# Can recovering a lost detector mode reveal an exact outcome without improving the ordinary echo?

15 December 2026 · [Matched two-port loss](matched-reservoir-threshold-record.md) · [Causal threshold receiver](causal-exact-threshold-record.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

In a balanced two-port detector, collecting a displaced mode's lost quantum reference enables conclusive path reports. The returned mode carries no path information on its own, and collecting it leaves the ideal ordinary recovery of source entanglement unchanged. This gives a control for a proposed irreversible selection at the first conclusive click. The setting changes the rate of exact reports while keeping the ordinary reversal baseline fixed.

## Route the detector correlations into the lost ports

Use the prior [correlated-reservoir detector](matched-reservoir-threshold-record.md) at equal transmissions \(1/2\) and relative squeeze phase \(\pi\). The two independent input pairs are pure two-mode squeezed states with local occupation \(n>0\). The source paths write \(\pm\alpha\) into the signal input before the beam splitters. Call the received signal and idler \(H_R,I_R\), and the reflected signal and idler \(H_L,I_L\). In units with vacuum covariance \(I_2/2\), the two outputs on either side alone have thermal marginal covariance \((n+1/2)I_4\). The cross covariance connects \(H_R\) with \(I_L\), and \(I_R\) with \(H_L\), with anomalous correlation of magnitude \(\sqrt{n(n+1)}\) in each pair. This follows by applying the balanced beam-splitter matrices to the opposite-phase input covariances. Each of those two crosswise pairs is pure. The signal displacements reside in \(H_R,H_L\), each with magnitude \(|\alpha|/\sqrt2\); the idlers have zero mean on either path.

Keep \(H_R,I_R\) and route \(I_L\) through calibrated vacuum loss with transmission \(f\) into the receiver. The reflected signal \(H_L\) remains inaccessible in every setting. The available fraction of the idler can be chosen after the source has interacted with the detector. Nothing in this switch changes the source interaction or the public clock. This uses one additional collected optical mode, a model for a controlled quantum pointer. It requires access to a purification that a natural gravity receiver may lack.

## Decode a conclusive first mark

Absorb the known phase of \(I_L\) into the receiver. The pair \(H_R\) and the collected idler is a thermal signal with a partially transmitted purification. The inverse two-mode squeeze of the [thermal receiver](thermal-reference-record.md), with \(\tanh r=\sqrt{fn/(n+1)}\), leaves a thermal mode of occupation \(n(1-f)\) and a displaced vacuum mode. The squared displacement of that vacuum mode on either source path is
\[
|\beta_f|^2=\frac{|\alpha|^2}{2}\,\frac{fn}{1+(1-f)n}.
\]
Its two pure coherent states have overlap \(r_f=e^{-2|\beta_f|^2}\). A balanced split and opposite displacements put each branch in vacuum at a different counting port. The first conclusive detector count therefore identifies a single path with symmetric probability
\[
q_f=1-r_f=1-\exp\!\left[-|\alpha|^2\,\frac{fn}{1+(1-f)n}\right].
\tag{1}
\]
This achieves the unambiguous optimum on the decoded vacuum mode. It is an attainable rate when the full receiver also has the thermal mode. The inconclusive result leaves the path ambiguous. At \(f=0\), the original two received modes are full-rank displaced thermal states, so an exact mark has zero probability for every receiver on those modes. [Genoni et al., monitoring a partial purification](https://arxiv.org/abs/1411.1435) · [Banaszek, binary coherent-state discrimination](https://arxiv.org/abs/quant-ph/9901067).

There is a second constraint near full return. For \(0<f<1\), the remaining decoded thermal factor and \(I_R\) have full support. A conclusive effect for one path has to annihilate their entire tensor product with the other path's vacuum-mode ket. Its probability on the correct input is bounded by the squared projection onto the orthogonal complement, \(1-r_f^2\). This is an upper bound even for a joint non-Gaussian receiver that uses all collected modes and an independent ancilla. At \(f=1\) the first crosswise pair is fully pure and both decoded modes can be used. Their joint overlap is \(\exp[-(2n+1)|\alpha|^2]\), so the symmetric exact probability is \(1-\exp[-(2n+1)|\alpha|^2]\). For any nonzero displacement, the best exact yield with an arbitrarily small nonzero idler loss is bounded above by \(1-e^{-2n|\alpha|^2}\), strictly below the full-return yield. This is a statement about strict error-free discrimination. Usable finite-error rates can vary continuously through that limit.

If the readout is attempted once at the noisy public threshold, let \(x\) be the normalized clock and \(|\alpha(x)|^2=\rho x/8\) as in the [causal detector](causal-exact-threshold-record.md). The probability of an exact label by clock \(X\) is
\[
Q_f(X)=\int_0^X[1-e^{-\gamma_f x}]\,[-S_L'(x)]\,dx,\qquad
\gamma_f=\frac{\rho}{8}\frac{fn}{1+(1-f)n}.
\tag{2}
\]
Here \(S_L\) is the survival of the public likelihood at thresholds \(\pm L\). With full idler return and the joint decoder, replace \(\gamma_f\) by \(\rho(2n+1)/8\). Equation (2) treats the readout pulse as short relative to the clock. For finite pulse duration, the bright port after a flag at \(x\) has mean occupation \(\gamma_f x\) in a normalized temporal mode. The probability of a first conclusive count within delay \(d\) becomes \(1-\exp[-\gamma_f x J_x(d)]\), where \(J_x(d)\) is the fraction of that mode's intensity delivered by \(d\). A laboratory-time deadline integrates this probability over flags already delivered to the receiver. The same waiting law and same conditional success apply on either input path, so the probability of a particular exact label is the conclusive probability times its Born weight. The mark can be copied to a durable register on the readout runs. A proposed **objective** outcome law assigns irreversibility at the first conclusive click. A coherent version writes the same label and waiting time before the investigator chooses whether to read or erase it.

## A fixed ordinary echo under the idler-return switch

Use a fixed complementary-mode exposure for the echo, with any public clock write disabled or coherently erased. Prepare the source entangled with an untouched reference. The only uncontrolled outputs in this model are \(H_L\) and the remainder of \(I_L\) after capture. Their conditional states factor across the two crosswise pairs. The remainder of \(I_L\) has a branch-independent marginal for every \(f\). The lost signal \(H_L\) has a fixed thermal occupation \(n\) and displacement magnitude \(|\alpha|/\sqrt2\), so the root fidelity of the complete inaccessible state is
\[
B=\exp[-|\alpha|^2/(2n+1)]
\tag{3}
\]
for every \(f\). The trace norm of the accessible cross block equals this root fidelity because the complete conditional marker states are pure. Thus the best ordinary Bell recovery on the received modes and source is \(F_{\rm rev}=(1+B)/2\), independent of how much idler was returned. A controlled alignment of the receiver states can attain the trace-norm optimum in the model. [Prior recovery identity](gravity-record-erasure-test.md) · [Banchi et al., Gaussian-state fidelity](https://arxiv.org/abs/1507.01941).

With partial return, run the same decoder and coherently write its conclusive or inconclusive marks. If an objective path projection happens on its conclusive trials, only the common inconclusive branch carries source-reference coherence. The decoded vacuum marker was pure on either branch and factored from the remaining modes. Its inconclusive amplitude has squared size \(r_f\) on both paths. The resulting optimum recovery is
\[
F_{\rm event}(f)=\frac{1+B(1-q_f)}2.
\tag{4}
\]
The full-return joint decoder obeys the same expression with its own exact probability. A source-only event upstream of the idler-return choice would give a common loss in either setting if its rate is fixed by the upstream interaction. The comparison in (4) tests the event tied to the local detector click.

For \(n=1/2\) and \(|\alpha|^2=1/4\), the example has the following predictions at fixed exposure.

| Returned idler fraction \(f\) | Exact-report probability of the specified receiver | Ordinary Bell recovery | Bell recovery if each conclusive click projects the path |
|---:|---:|---:|---:|
| 0 | 0 | 0.9412 | 0.9412 |
| 0.8 | 0.0869 | 0.9412 | 0.9029 |
| 1, joint decoder | 0.3935 | 0.9412 | 0.7676 |

In this example, any nonzero loss of the returned idler caps even an arbitrary receiver's exact yield at 0.2212. The table is based on calibrated optical parameters in the model. The irreversible hypothesis uses the physical conclusive mark of the specified detector. The statistical presence of an exact-support kernel alone cannot be used as an objective switch, as shown by the [preparation-mixing test](prepared-memory-selector.md).

## Independent controls

Interleave the three idler-return settings with the same upstream source coupling. Use definite-path calibration shots to check the mark rates and wrong-path probabilities. On separate shots sample the normally lost outputs to verify the crosswise covariance and the equality of the lost-idler states on opposite paths. Check signal leakage, capture loss, and the receiver's phase calibration independently. The ordinary gate-and-return baseline must be demonstrated with the good port still coherent. A physical extra copy of a click into an unobserved detector line would mimic an irreversible mark and must be bounded separately.

Partially purified optical monitoring and conclusive coherent-state discrimination provide precedents for components of the proposal. The crosswise lost-mode switch and protected-reference comparison are model predictions. A gravitational receiver with the required coherent access has yet to be demonstrated. [Genoni et al., partial purification model](https://arxiv.org/abs/1411.1435) · [Clarke et al., optical conclusive discrimination](https://doi.org/10.1103/PhysRevA.63.040305).

The [checker](returned_idler_threshold_echo_check.py) propagates all original modes and the extra vacuum tap, tests the conclusive support bound, and compares ordinary and projected echoes with the same leakage calibration.
