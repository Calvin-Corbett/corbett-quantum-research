# Can one classical bit unlock quantum information in a force probe?

15 December 2026 · [Source replacement limit](replacement-force-transfer-bound.md) · [In-flight trigger clock](flight-time-source-projection.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md)

A path-preserving force cannot transfer an unknown source state if the source is simply discarded. One complementary source measurement changes the experiment. Its classical bit lets a receiver use the coherence already shared with the probe. The success and fidelity limits are exact for a two-state force probe, including ordinary phase loss and a noisy bit. An earlier sharp choice of the original mass path leaves the force-probe calibration unchanged and reduces the recoverable fidelity.

## Make the force interaction and the extra bit explicit

Prepare the source \(A\) entangled with an isolated reference \(R\). Its paths \(j=0,1\) have different mass profiles. The two-path probe starts in \(\lvert+\rangle_M\). Use a calibrated diagonal interaction \(H=\hbar gZ_AZ_M\) for time \(T\) after removing single-path phases. In a Newtonian two-configuration model \(4\hbar g=E_{00}+E_{11}-E_{01}-E_{10}\) for the four interaction energies. The ordinary evolution leaves the source paths in place and gives pure probe states \(\lvert e_j\rangle=e^{-i(-1)^jgT Z_M}\lvert+\rangle_M\). The modulus of their overlap is \(s=|\cos(2gT)|\). More generally use the independently calibrated overlap of the two pure collected states. Compensate a known phase so the overlap is real and nonnegative. This is an ideal coherent-force model. Entangling phases from mass-dependent energies are proposed in gravitational entanglement tests. [Bose et al.](https://arxiv.org/abs/1707.06050).

Instead of immediately discarding \(A\), measure it in the complementary \(X\) basis and send its outcome bit to the receiver by a causal channel. Discard the source after that read. For an unknown input, before propagation noise the conditional operator from that input to \(M\) is
\[
\frac{1}{\sqrt2}\bigl(\lvert e_0\rangle\langle0\rvert +(-1)^x\lvert e_1\rangle\langle1\rvert\bigr),\qquad x=0,1.
\tag{1}
\]
The receiver can correct the sign associated with the bit. For the protected Bell input without an earlier physical event, each bit is equally likely. This is a one-bit teleportation circuit with a nonorthogonal intermediate encoding. This class of circuits and perfect conclusive teleportation with partially entangled states are established. The receiver below includes acceptance and calibrated loss to test a force-record model. [Zhou, Leung and Chuang, one-bit teleportation](https://arxiv.org/abs/quant-ph/0002039) · [Mor and Horodecki, conclusive teleportation](https://arxiv.org/abs/quant-ph/9906039).

The source measurement has an actual public result in this circuit, in the complementary basis. It does not purport to report a pre-existing mass path. A competing force-trigger rule projects the original path with \(P_j=\lvert j\rangle\langle j\rvert\) before the complementary measurement. An independent first-event intensity \(\lambda(t)\) is one explicit specification, with no-event probability \(\exp[-\int_0^T\lambda(t)dt]\) and operators \(\sqrt{\lambda(t)}P_j\). Paths are stationary during the interaction, so the normalized no-event branch weights stay the same and the eventual jump sign follows the input Born weights. An early latch can store that sign and use it as the source of a causal force record. The objective projection and the choice of rate are assumptions. A coherent controlled write can instead retain the two alternatives through the hold. For definite-path calibrations, the two accounts use the same \(e_j\) and give the same complementary bit probabilities.

## Optimal accepted fidelity with loss and a noisy bit

Allow the write to leave an inaccessible pure state \(\lvert u_j\rangle\) on path \(j\), factored from the collected pure probe state for each path. Independently calibrate their overlap modulus \(u=|\langle u_1|u_0\rangle|\). Let the bit error probability be \(\beta\le1/2\), independent of the write. A known deterministic phase is compensated. In the limiting model with a branch-independent early projection fraction \(r\), the off-diagonal factor is then
\[
d=(1-r)u(1-2\beta),\qquad p=(1+d)/2 .
\tag{2}
\]
Indeed, histories with an early sharp choice have no reference cross term, tracing the uncollected state multiplies the remaining term by its overlap, and an incorrect complementary bit reverses its sign. Without use of the bit the factor is zero. If an objective event also alters the write or the bit channel, (2) needs a separate instrument model.

Let \(\lambda_\pm=(1\pm s)/2\). After using the received bit to set the correction frame, the protected reference and the probe span a pair of Schmidt bases. Their conditional state equals a mixture of
\[
\lvert v\rangle=\sqrt{\lambda_+}\lvert00\rangle+\sqrt{\lambda_-}\lvert11\rangle,
\qquad (X_R\otimes I)\lvert v\rangle,
\]
with probabilities \(p,1-p\). The complementary phase flip on the reference becomes \(X_R\) in this Schmidt basis. The receiver does not act on the reference. Let \(q>0\) be the all-trial acceptance and \(F_{\rm acc}\) the accepted overlap with the original Bell state on \(R\) and the decoded probe. The exact optimum over all local accepted recovery maps on \(M\) is
\[
F_{\rm acc}^{\max}(q)=p C(q),\qquad
C(q)=
\begin{cases}
1,&q\le 2\lambda_-,\\
\tfrac12+\sqrt{\lambda_-(q-\lambda_-)}/q,&q>2\lambda_- .
\end{cases}
\tag{3}
\]
This includes the limits of identical probe states \(s=1\) and orthogonal states \(s=0\).

To prove (3), twirl the accepted map by simultaneous \(Z\) in its input and output Schmidt bases. The Bell overlap and acceptance are unchanged, since the input mixture is invariant under \(Z_R Z_M\) and the target under \(Z_R Z_{\rm out}\). The twirl allows diagonal and antidiagonal Kraus operators. Diagonal operators contribute to the Bell witness through the weight \(p\). Antidiagonal operators contribute through \(1-p\). Multiplying every antidiagonal Kraus operator on its output by \(X\) keeps its acceptance and transfers its contribution to the weight \(p\ge1-p\). An optimum can therefore use only diagonal operators. If the total accepted Schmidt weights are \(x\le\lambda_+\) and \(y\le\lambda_-\), \(x+y=q\), Cauchy–Schwarz bounds the unnormalized Bell overlap by \(p(q+2\sqrt{xy})/2\). A real diagonal filter attains equality. Choose \(y=\min(q/2,\lambda_-)\). The unnormalized optimum \(q F_{\rm acc}^{\max}(q)\) is concave in \(q\), so splitting acceptance differently between two equally likely received bits cannot improve it. Equal filters in the corrected frames attain the formula. Summed over the two complementary outcomes the acceptance effect is \(qI\) on the unknown input, because the off-diagonal terms of the two sign choices in (1) cancel and the two held-path acceptances are equal.

For a coherent write with ideal bit and complete collection, an exact transfer is possible with acceptance up to \(1-s\). In the weak-force limit this is \(2(gT)^2+O((gT)^4)\). Once the transfer succeeds, a later receiver measurement can produce the Born distribution in any chosen basis of the transferred qubit. The classical bit tells the receiver how to correct a sign. Its transmission is part of the apparatus, and its timing does not allow any recovery before causal receipt. The path-change bound for bare source replacement assumed no such complementary readout of the outgoing source.

## Test an early choice at fixed force calibration

In a dimensionless benchmark use \(gT=\pi/12\), \(u=0.92\), \(\beta=0.02\) and \(q=0.30\). The loss-free exact-transfer ceiling is \(0.133975\); at the higher acceptance \(C(q)=0.916452\). With calibrated losses and no early choice the optimum is **0.862931**. A compulsory early sharp choice gives **0.458226** at the same acceptance even with the best allowed decoder. Observing \(F_{\rm acc}=0.83\) in this example would bound \(r\) by **8.14%**, using (2)–(3), if those independent calibrations and the specified noise model hold. Preserve all rejection flags in the analysis. A noisy bit alone degrades recovery even if the force carrier is entirely coherent.

Calibrate the force phase and inaccessible record overlap independently on held paths. Interleave matched held-source, randomized-bit and no-force tests. A branch-dependent change in the probe state or correlated bit errors can invalidate the simple factorization. A late classical reconstruction of the known input cannot recreate its entanglement with \(R\). A coherent carrier arriving after a real complementary source record can do so. Quantum state transfer has been demonstrated in microwave systems, which provide a possible analog. No actual gravitational transfer or new laboratory result is assumed for this test. [Kurpiers et al., microwave state transfer](https://doi.org/10.1038/s41586-018-0195-y).

The [checker](one_bit_force_recovery_check.py) verifies the accepted fidelity against independent channel optimization and checks the causal bit, held-path calibrations and early-projection benchmark.
