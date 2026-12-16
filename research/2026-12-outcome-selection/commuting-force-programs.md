# What can unequal force probes reveal about a choice at the click?

16 December 2026 · [Hidden detector setting](hidden-setting-force-click.md) · [Noisy program recovery](noisy-program-force-recovery.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md)

For two unequal force probes, a shared entangled setting can preserve a source state through an exclusive click. It cannot raise the exclusive click rate above the classical-setting bound if either detector's two path-dependent success effects commute. A separate test on silent trials distinguishes a program whose phase was lost before the click from an objective projection acting only at successful clicks, even when their accepted states are identical.

## Which click effects can a physical local filter implement?

Use two product force probes, prepared conditionally on a definitely held source path. At site \(i\) the two pure input waves \(e_{i0},e_{i1}\) have real overlap \(s_i\) after a phase calibration. The independently prepared auxiliary program can be entangled between sites. The two local yes/no operations run before either site can receive the other's flag. Denote the two effective success operators on the local program by \(E_{i0},E_{i1}\). Require a success under path 0 and a success under path 1 to occupy orthogonal output subspaces at that site, for every program vector in its support. This is an exact logical encoder, with a coarse flag that can leave its label unread.

The necessary and sufficient local condition is \(E_{ij}\succeq0\) and
\[
\begin{pmatrix}
I-E_{i0} & s_i I\\
s_i I & I-E_{i1}
\end{pmatrix}\succeq0 .
\tag{1}
\]
The block matrix is the inner-product matrix of the two linear failure maps. The orthogonal successful maps contribute only \(E_{i0},E_{i1}\) to the diagonal blocks of the full input inner-product matrix. Conversely choose successful maps \(\lvert j\rangle\sqrt{E_{ij}}\), and take the columns of the positive square root in (1) for the failure maps. The full map preserves inner products on the two program-labeled probe spans. This gives a unitary dilation. In particular \(E_{ij}\le d_i I\), where \(d_i=1-s_i^2\), by testing the scalar matrix on the same normalized program vector in both branches. This extends the two-state overlap argument to a program space. [Chefles, Jozsa and Winter, Gram matrices and physical transformations](https://arxiv.org/abs/quant-ph/0307227).

## Commuting effects at one site suffice for a classical click table

Suppose \(E_{A0},E_{A1}\) commute on the program support. Measure their common spectral decomposition hypothetically. Its outcome \(\ell\) is a classical setting independent of the source. Conditional on \(\ell\), site \(A\)'s two success probabilities are eigenvalues of \(E_{A0},E_{A1}\) on that block. Site \(B\) has the conditional reduced program state from this decomposition of the original shared state. Its two success probabilities are expectations of \(E_{B0},E_{B1}\) on that state. Products of local effects reproduce both flag distributions for each definite input, regardless of whether the two effects at \(B\) commute. Taking expectations of (1) gives the physical classical probability constraints on each conditional pair. This constructs a classical program with the same held-path flag table. For a protected Bell source with the reference unread, the table is the average of the two held-path distributions. The construction concerns the flag probabilities, while the original quantum program may have recoverable phase between blocks. [Beckman et al., causal and localizable operations](https://arxiv.org/abs/quant-ph/0102043).

With zero double flags, the previous [classical setting bound](hidden-setting-force-click.md) then gives the sharp yield ceiling
\[
Q_c=\max\bigl(1-s_A,1-s_B,(d_A+d_B)/2\bigr) .
\tag{2}
\]
Both sites' effects must be noncommuting to exceed it under these assumptions. The model with a coherent shared role bit attains the split-setting rate while retaining the original phase. In particular it does not violate (2). Entanglement can improve recovery even when it supplies no gain in early flag yield.

There is also an unrestricted upper bound \(Q_g=1-s_A s_B\) on the average any-yes rate. All nonempty flag patterns have at least one orthogonal local success output, so only global failure can carry the input overlap \(s_A s_B\). Cauchy–Schwarz on the two global failure vectors gives the bound. With zero doubles and \(0<s_A<s_B<1\), there is a strict gap even for a noncommuting program. Define \(\Delta=s_B^2-s_A s_B>0\). Then
\[
Q_g-Q\ \ge\ \frac{(Q_g-(1-s_A))\Delta^2}{\Delta^2+2d_B} .
\tag{3}
\]
For the proof, purify the initial program into a vector \(\omega\), keeping any purifying registers idle. The two global failure vectors \(f_0,f_1\) obey \(\|f_0-f_1\|^2=2(Q_g-Q)\). Multiplying this difference by the adjoints of the local failure maps on either path gives a vector with norm at most \(\sqrt{2(Q_g-Q)}\). Its magnitude is that of \([ (I-E_{Aj})\otimes(I-E_{Bj})-s_A s_B I]\omega\). On the support where \(E_{Bj}\) is positive the effect \(E_{Aj}\) vanishes on \(\omega\), by the zero-double condition. The bracket there has eigenvalues at least \(\Delta\), since \(E_{Bj}\le d_B I\). The probability weight of this support is at most \(2(Q_g-Q)/\Delta^2\), so the weaker site can click with probability at most \(2d_B(Q_g-Q)/\Delta^2\). The stronger site's average success is at most \(1-s_A\) by the scalar arithmetic–geometric mean bound in (1). Combining them gives (3).

For \(s_A=0.60,s_B=0.80\), the sharp commuting-program ceiling is **0.50** and (3) bounds any exclusive quantum program by **0.51588**, below the joint-interaction ceiling of **0.52**. The exact noncommuting optimum for unequal probes remains open here.

To include small calibration errors, let \(\bar E_{A1}\) be the pinching of \(E_{A1}\) in the spectral blocks of \(E_{A0}\) and let \(\delta_A=\|E_{A1}-\bar E_{A1}\|\). Pinching preserves (1). Let \(D_j\) be the measured double rate on held path \(j\). This replacement changes the path-1 any-yes rate by at most \(\delta_A\) and its double rate by at most \(d_B\delta_A\), by the tensor-product effects. It leaves path 0 unchanged. In the resulting classical model one can discard the weaker prospective flag on each path and setting to make them exclusive. The lost any-yes probability per setting is at most the square root of its double probability. The adjusted success pairs still satisfy the scalar constraint from (1). Jensen's inequality and (2) therefore give the original average any-yes bound
\[
Q\le Q_c+\tfrac12\bigl(\delta_A+\sqrt{D_0}+\sqrt{D_1+d_B\delta_A}\bigr) .
\tag{4}
\]
The corresponding expression with the sites exchanged also holds. For a qubit program with two distinct eigenvalues of \(E_{A0}\) separated by \(\Delta\), the same calibration is \(\delta_A=\|[E_{A0},E_{A1}]\|/\Delta\). Zero doubles and \(\delta_A=0.001\) in the numerical example imply \(Q\le0.50999\). The pinched model in this proof is a comparison of flag statistics. It imposes no physical intervention on actual trials.

## Use the silent trials to time loss of the program phase

Use the coherent split setting \((\lvert00\rangle+\lvert11\rangle)/\sqrt2\), with the two roles controlled by the two local program bits. Site \(A\) tests path \(b\) on its program bit \(b\), and site \(B\) tests path \(1-b\). Local tests map the target probe to \(\sqrt{d_i}\lvert\mathrm{yes}\rangle+s_i\lvert\mathrm{no}\rangle\), and the other probe to \(\lvert\mathrm{no}\rangle\). The one-sided operators preserve the required input inner products. On a single flag the recipient's program bit encodes the old path. A projection of that bit would give a sharp Born outcome. Its sign may be copied into a local latch. For input weights \(p_j\), the joint probability of site \(i\) and that sign is \(d_i p_j/2\). This path projection is an extra dynamical step. The controlled filter by itself supplies only the site flag. With ordinary coherent control and the complementary erasure, the original qubit is recoverable.

Compare an independent program dephasing factor \(\nu\) just before the two flags with an irreversible logical projection at a successful flag. On every accepted branch of the split circuit the two original paths correspond to the two program values. Full earlier dephasing and full later projection therefore give identical accepted states and identical flag probabilities, even when all surviving program qubits are available for the accepted tomography. Silent held-path trials give another comparison. With the source pinned on path 0 and both sites silent, the program has diagonal weights proportional to \(s_A^2,s_B^2\) and cross term proportional to \(\nu s_A s_B\). Its normalized parity is
\[
\mathbb E[X_A X_B\mid \mathrm{no,no},j=0]
=\frac{2\nu s_A s_B}{s_A^2+s_B^2} .
\tag{5}
\]
Here \(X_A,X_B\) are complementary program measurements with the calibrated phase. Pinning path 1 interchanges the diagonal weights. A law that projects only at a yes does not act on these silent trials. Thus for the example, full earlier program dephasing and full projection only at the flag both give accepted Bell fidelity **0.50**. They give silent-trial parity **0** and **0.96**, respectively. The coherent benchmark gives silent parity **0.96** and accepted fidelity **1**. All three give raw flag probabilities **0.32** at \(A\), **0.18** at \(B\), and zero doubles.

If a common early program phase factor applies to both flag outcomes, silent-trial parity calibrates that factor in the working apparatus. A separate calibrated ordinary accepted-branch overlap \(u\) and an independent projected fraction \(r\) give accepted Bell coherence \(2F-1=(1-r)u\nu\). Ordinary phase loss specific to accepted trials can imitate the projection, so it requires an independent control. Interleave held-path and protected-reference trials, deliberately vary the program phase while holding its populations fixed, and retain all raw flags and silent results. The force implementation and this combined control have not been demonstrated.

The [checker](commuting_force_programs_check.py) constructs the local Gram dilations, verifies the classical flag reduction and its perturbation bound, and compares the silent and accepted states of the two event models.
