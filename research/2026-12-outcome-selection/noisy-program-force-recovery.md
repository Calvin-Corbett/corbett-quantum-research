# How much quantum program coherence can an exclusive force click preserve?

16 December 2026 · [Hidden detector setting](hidden-setting-force-click.md) · [Spacelike force flags](parallel-force-clicks.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md)

The exclusive flag rate can stay fixed as the shared detector program is made imbalanced or loses its phase. The recovery test has a sharp acceptance-dependent fidelity limit in this case. Selecting fewer runs can repair a known population imbalance. It cannot repair an actual loss of phase. A separate bound shows that the coherent-program circuit already gives the maximum exclusive flag yield for two equally strong probes in the stated class.

## Maximum flag yield at equal probe strength

At each site take two pure conditional force states with overlap \(s\), and an auxiliary local program independent of the source. The programs may share a finite-dimensional entangled state. A local yes must encode the two possible paths into orthogonal output subspaces, as in the [spacelike flag setup](parallel-force-clicks.md). Here allow the success effect on the local program to depend on the path. Write it \(E_{ij}\) for site \(i\) and path \(j\). For any local pure program vector, orthogonal success outputs require
\[
s^2\le (1-\langle E_{i0}\rangle)(1-\langle E_{i1}\rangle).
\]
Each failure probability is at most one, so \(E_{ij}\le d I\) with \(d=1-s^2\). This allows the one-sided filter whose success on the other path vanishes. [Chefles and Barnett, two-state separation](https://arxiv.org/abs/quant-ph/9808018).

For a fixed prepared path \(j\), the two effects \(E_{Aj}/d,E_{Bj}/d\) define simultaneous binary measurements on the auxiliary state. If the original local yes rates are \(p_{A|j},p_{B|j}\) and the double rate is \(D_j\), the probability of at least one yes in the rescaled measurements is \((p_{A|j}+p_{B|j})/d-D_j/d^2\le1\). Hence the original any-yes rate is at most \(d+(1-d)D_j/d\) when \(d>0\). Averaging gives the same bound for the balanced held-path preparation or the Bell calibration. With zero doubles the optimum is at most \(d\). The coherent split setting of the previous note attains \(d\). At \(s=1\) there is no flag. This argument does not require equality of the two program effects. It uses product force states on each path and the local orthogonal-encoding requirement. The rescaling bounds the flag law and need not simulate the subsequent recovery.

## Vary the program while keeping the entire flag table fixed

Prepare the two program bits in the family
\[
\rho_P=\eta\lvert00\rangle\langle00\rvert+(1-\eta)\lvert11\rangle\langle11\rvert
+\xi\lvert00\rangle\langle11\rvert+\bar\xi\lvert11\rangle\langle00\rvert,
\qquad |\xi|\le\sqrt{\eta(1-\eta)}.
\tag{1}
\]
Use an independently chosen fair classical bit \(\ell\), known at both sites from the common past. A local program value \(b\) makes site \(A\) test path \(b\oplus\ell\) and site \(B\) test the opposite path. A one-sided test maps the target force state to \(\sqrt{d_i}\lvert\mathrm{yes}\rangle+s_i\lvert\mathrm{no}\rangle\), and the other state to \(\lvert\mathrm{no}\rangle\), with \(d_i=1-s_i^2\). The program value itself is preserved by the controlled operation. Each detector reads only its yes/no flag. With the program in the span of \(00,11\), there is no joint yes. Averaging the two known values of \(\ell\) gives yes probabilities \(d_A/2,d_B/2\) on each source path, independently of \(\eta\) and \(\xi\). The same table holds for the protected Bell input. The public random mask balances the early flag. Its value is retained for the later correction.

On a flagged Bell trial, conditional on the site and \(\ell\), each original path is tied to one value of the two program bits. The gate, by design, has left no additional probe record within that flag branch. Known label exchanges put the conditional reference–program state in the logical span of \(\lvert000\rangle,\lvert111\rangle\). Its two populations are the diagonal values of (1), possibly interchanged, and its cross term has modulus \(|\xi|\). A known phase from the complementary source read can be corrected. The other site measures its program in the complementary basis and sends the phase correction. This yields a two-qubit state with the same two populations and cross term between \(\lvert00\rangle\) and \(\lvert11\rangle\) on the reference and the winning program qubit.

## Exact recovery for any accepted fraction of the flags

Let \(q>0\) be the fraction of exclusive flags kept by the later decoder, including any deliberate filtering failures in its denominator. Define \(m=\min(\eta,1-\eta)\) and \(g=|\xi|/\sqrt{\eta(1-\eta)}\) for \(0<\eta<1\). The maximum conditional Bell fidelity is
\[
F_{\rm acc}^{\max}(q)=\frac12+g\frac{\sqrt{y(q-y)}}{q},
\qquad y=\min(q/2,m).
\tag{2}
\]
For \(\eta=0,1\) there is no cross term and the maximum is one half. To prove (2), consider any accepted recovery operation on the probe and program side, leaving the reference untouched. This even allows joint quantum processing once the flags have been produced. If the two logical input branches are accepted with probabilities \(a_0,a_1\le1\), their accepted diagonal weights are \(x_0=\eta a_0\), \(x_1=(1-\eta)a_1\) in one corrected frame, with \(x_0+x_1=q\). The Bell overlap before dividing by \(q\) gets at most \(q/2\) from the diagonal terms. Complete positivity bounds its extra contribution by \(|\xi|\sqrt{a_0a_1}=g\sqrt{x_0x_1}\). This follows by Cauchy–Schwarz on the accepted Kraus amplitudes for the two branches. Maximizing their product with a fixed sum gives the smaller weight \(y\) in (2). The unnormalized optimum is concave in \(q\), so averaging different acceptances across sites or mask settings cannot improve it at fixed total acceptance. The local complementary read and a positive diagonal filter on the winning program attain the bound.

With a pure program, the filter can balance the two components and preserve an unknown input perfectly up to conditional acceptance \(2m\). This is single-copy entanglement concentration in the click branch. With \(g<1\), the absolute fidelity limit is \((1+g)/2\) even at arbitrarily small acceptance. Randomizing the known mask gives the attained decoder overall acceptance \(d_i q/2\) at site \(i\) for every input. The accepted path populations are the original Born weights. The off-diagonal term of the returned qubit is multiplied by \(2g\sqrt{y(q-y)}/q\), so a later complementary-basis read can see the remaining loss while the path data stay matched. [Bennett et al., concentration by local filtering](https://arxiv.org/abs/quant-ph/9511030) · [Vidal, single-copy pure-state transformations](https://arxiv.org/abs/quant-ph/9902033).

## Separate ordinary program loss from an actual choice at the flag

One candidate physical law projects the flagged program qubit onto its logical path at the instant of a local yes, independently with probability \(r\). Because the other site's flag cannot be yes in that branch, no time ordering of remote successes is needed. The projection selects a recorded path with the conditional Born weights in its current frame. After averaging the mask, the joint all-trial probability of site \(i\), a sharp event and path \(j\) is \(r d_i p_j/2\) for input weights \(p_j\). A local latch can copy that value into a force record for later causal propagation. This objective projection is the extra physical postulate. The click statistics are unchanged if the phase is instead retained. Independently bounded ordinary phase loss \(u\) and the assumed event fraction replace \(g\) in (2) by \((1-r)u g\) in this model.

For example, set \(s_A=s_B=0.80\), \(\eta=0.20\), \(g=0.90\) and \(u=1\). Raw exclusive flags occur on **36%** of trials for every program in (1), split equally between sites. At \(q=0.50\), so final acceptance is \(18\%\) of all trials, the best fidelity with no additional choice is **0.94091**. Measuring **0.90** or better would bound the stipulated early event fraction by **9.28%** under the calibrated assumptions. A compulsory early projection predicts at most one half. No filtering policy can raise a classical program's coherence from zero. These are calculated benchmarks.

Independently measure \(\eta\) and \(\xi\) of the shared program and its phase loss during the matched hold. Interleave deliberate program imbalance, deliberate phase loss, and withholding the helper bit without changing the force interaction or flag times. Record raw doubles and all losses before receiver-side filtering. Check that no discarded probe carries a hidden path tag on accepted runs. A protected reference rules out treating a newly prepared qubit as the recovered source. The program and decoder define a circuit or optical test. A gravitational realization and its loss controls remain proposed.

The [checker](noisy_program_force_recovery_check.py) verifies the state transfer on the full flag circuit, optimizes arbitrary accepted decoders independently, and checks the finite-coincidence limit.
