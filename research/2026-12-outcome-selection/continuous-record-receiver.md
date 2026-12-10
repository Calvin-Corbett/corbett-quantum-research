# Can one physical receiver follow a continuous outcome schedule?

**Result.** In the coherent-field model, one causal receiver can follow an entire continuously specified schedule of exact declarations while the remaining state has constant rank. The receiver coherently scatters part of the incident field into dedicated label channels and couples the rest to a finite quantum memory. Scattering is essential to the construction at some rank-deficient schedules. A receiver restricted to cancelling every incoming field in memory can require divergent coupling at startup even though a scattering receiver achieves the same declaration law with finite controls.

## 1. The continuum question

Take \(n\) orthogonal, fixed source sectors with prior weights \(p_i>0\). The outgoing signal is a Markov coherent field with amplitude vector \(\ell_i(t)\) conditional on sector \(i\). Use the canonical coherent-state phases. Put \(G_{ij}(t)=\sqrt{p_i p_j}\langle E_i(t)|E_j(t)\rangle\) for the Gram matrix of the weighted field states up to time \(t\). This is the transpose of the source density matrix in the real-positive initial amplitude convention. The overlap law is
\[
 \dot G_{ij}=\left(\ell_i^\dagger\ell_j-\tfrac12[\|\ell_i\|^2+\|\ell_j\|^2]\right)G_{ij}.
\tag{1}
\]
An exact declaration of \(i\) is an output with zero probability for every other sector and a record that persists. Let \(f_i(t)\) be the cumulative probability of this declaration. As in the [finite-deadline calculation](causal-outcome-deadlines.md), a necessary condition is \(X(t)=G(t)-\operatorname{diag} f(t)\succeq0\) with \(f_i\) nondecreasing. A receiver should keep an unresolved memory vector \(v_i(t)\) for each sector, with \(v_i^\dagger v_j=X_{ij}\).

On a closed time interval assume \(X\) and \(f\) are continuously differentiable, \(\ell_i\) bounded and continuous, and \(X\) of constant rank \(r\) with its nonzero eigenvalues bounded away from zero. Use an \(r\)-dimensional active memory and one terminal state. A differentiable factor \(V\) with columns \(v_i\) and \(V^\dagger V=X\) exists in the active memory. For example, move a differentiable orthonormal frame along the range of \(X\) and use the positive square root in that frame. A fixed-rank positive interval also allows a piecewise smooth construction with bounded one-sided derivatives. This model uses a coherent input–output field and a controlled receiver. It specifies the new physical resource relative to a bare averaged dephasing channel.

## 2. Route exact records and keep the rest in memory

Treat the incoming single-excitation amplitudes as a matrix \(A\) with columns \(A_i=\ell_i\otimes v_i\), extending \(\ell_i\) with vacuum entries for the \(n\) extra label ports. Let \(W_i=\sqrt{\dot f_i}\,|i\rangle_{\rm port}\otimes|\mathrm{terminal}\rangle\) be the desired outgoing one-photon amplitude. Set \(D=\operatorname{diag}\|\ell_i\|^2\). Differentiating \(X\) gives
\[
 \dot X=A^\dagger A-W^\dagger W-\tfrac12(DX+XD).
\tag{2}
\]
For \(K=\ker V\), the compression of \(\dot X\) to \(K\) is zero. This follows by differentiating \(V^\dagger V\). Hence \(A|_K\) and \(W|_K\) have identical Gram matrices. There is a unitary scattering operation \(S\) on the field ports and physical memory together satisfying \(S A u=Wu\) for \(u\in K\): first map the two column spans isometrically, then complete both to orthonormal bases. The terminal state supplies orthogonal record ports through the field and the receiver stops after a count. If a frame is needed only measurably in time, a deterministic basis completion suffices and \(S\) is bounded as a unitary.

Use the input–output coupling column \(L\) and active-memory Hamiltonian \(H\), in units \(\hbar=1\):
\[
 \begin{aligned}
 L&=(W-SA)V^+,\\
 Z&=\dot V+\tfrac12 VD+\tfrac12 L^\dagger L V+L^\dagger S A,\\
 H&=i ZV^+ .
 \end{aligned}
\tag{3}
\]
Here \(V^+\) is the right Moore–Penrose inverse, and \(L\) acts as zero on the terminal state. Because \(W-SA\) annihilates \(K\), the one-photon outputs satisfy \(LV+SA=W\) on every branch. Equation (2) implies \(V^\dagger Z+Z^\dagger V=0\) by substituting \(W=LV+SA\) and \(S^\dagger S=I\). This forces \(Z\) to annihilate \(K\), since \(V^\dagger\) is injective on the active memory. Thus \(H\) is Hermitian and \(-iHV=Z\).

For a coherent input \(\ell_i\), the no-count drift on a branch is
\[
 \dot v_i=\left(-iH-\tfrac12L^\dagger L-\tfrac12\|\ell_i\|^2\right)v_i
                              -L^\dagger S A_i.
\tag{4}
\]
One may see it by adding the incoming coherent amplitude \(S\ell_i\) to the jump column and including the corresponding coherent-drive Hamiltonian \(\operatorname{Im}(L^\dagger S\ell_i)\). Equivalently it is the vacuum matrix element from the outgoing side of one infinitesimal input–output interaction. Equations (3) and (4) give the specified \(V(t)\) with no count so far. All one-photon amplitudes are in \(W\), so each count has the intended label and probability density \(\dot f_i\) on the calibrated input. There is no remaining branch-dependent output on the unresolved histories in this construction. The coefficients are bounded on the stated constant-rank interval because \(V^+\), \(\dot V\), \(W\) and \(A\) are bounded, as is \(S\). This is a causal Markov input–output realization, using the field only after it leaves the source and a time-dependent interaction known from the calibration. [Gough and James on quantum input–output networks](https://arxiv.org/abs/0804.3442) [Coherent-input quantum filtering](https://arxiv.org/abs/1303.0578)

At full rank the kernel condition is vacuous and one can take \(S=I\). At deficient rank it can force a physical routing of incident amplitudes into label outputs even if a drive on the memory cannot supply those amplitudes. A rank-one balanced binary schedule with coherent amplitudes \(\pm a\) and \(f_i(t)=\tfrac12(1-e^{-2a^2t})\) satisfies the constant-rank hypothesis from \(t=0\). Its construction redistributes the signal directly into the mark ports. This is consistent with the existing two-port receiver that attains the sharp binary deadline curve.

## 3. A positive-rank-gap approximation across changes of rank

Suppose \(f(0)=0\), the target \(f\) is smooth with bounded derivatives, and the \(n\) incident coherent histories are pairwise distinct on each prefix of positive length. Their Gram matrix \(G(t)\) is strictly positive there. Finitely many distinct coherent states are linearly independent: one can choose a Bargmann direction along which their exponential parameters are distinct, and differentiate those exponential functions at the origin to obtain an invertible Vandermonde matrix. For a small \(t_0>0\), buffer the past field and use a coherent isometry at \(t_0\) to put the \(n\) possible states into finite memory. This step is a receiver resource, as in the finite-deadline construction. It keeps the past field available coherently and introduces no declaration.

From \(t_0\) onward choose the modified cumulative schedule \(g_i(t)=(1-\epsilon)[f_i(t)-f_i(t_0)]\) with \(0<\epsilon<1\), and keep \(g_i=0\) before \(t_0\). Then
\[
 G-\operatorname{diag}g
   =\epsilon G+(1-\epsilon)X+(1-\epsilon)\operatorname{diag}f(t_0)
   \succeq\epsilon G .
\]
It follows that (3) implements \(g\) with bounded coefficients on any fixed finite interval starting at \(t_0\). Its pointwise and uniform cumulative error obeys \(0\le f_i-g_i\le\epsilon p_i+(1-\epsilon)f_i(t_0)\). Delay and slack therefore give an arbitrarily close controlled approximation of the ideal schedule. The [adapted continuum record law](exact-causal-record.md) gives exact probabilities across rank changes, and shows why growing rank can force unresolved information outside a bounded vacuum-output memory. If some field histories coincide until later, the distinct-prefix premise also has to be revisited at that split.

The rank-two three-branch compromise in the earlier note provides an exact boundary example. On its two deadlines set the unresolved side weights \(x=0.193181304032\) constant and the center weight \(2b(t)^2/[x+c(t)]\), where \(b,c\) are the calibrated coherences in that note. Keep this prescription between the deadlines. Its Gram factor can be written with columns \((b/u,0)^{\mathsf T},(u,v)^{\mathsf T},(u,-v)^{\mathsf T}\), where \(u=\sqrt{(x+c)/2}\) and \(v=\sqrt{(x-c)/2}\). The center weight decreases and the side weights stay fixed, so every mark rate is nonnegative. It has constant rank two on that interval. Equations (3)–(4) now attain the previously discrete minimax compromise continuously through the interval. Prepare the prescribed unresolved memory at the first deadline using the earlier finite-deadline isometry, including any declarations there. Achievability of the interval still does not make the incompatible individually optimal deadlines compatible.

## 4. A test for a receiver that can only store the field

For comparison restrict the controller to no scattering between the incoming signal and label ports. On unresolved trajectories, cancelling the incoming signal then requires its emission operator \(R\) to satisfy \(R v_i=-\ell_i v_i\) in each signal channel. At a rank loss this is possible only if the kernel of \(V\) is invariant under every diagonal matrix of branch amplitudes. For pairwise distinct simultaneous amplitude vectors and nonzero unresolved weights, a nonzero kernel violates that condition: a common invariant subspace of this diagonal family is spanned by a subset of the coordinate vectors. A coordinate vector in the kernel would mean its branch has zero unresolved norm.

The same restriction imposes a finite startup time even with full rank just after the start. For binary amplitudes \(\pm a\), let \(q\) be the magnitude of the overlap of the normalized unresolved memory states. Choose their relative phase so the overlap is positive. In the normalized sum and difference directions \(R\) exchanges these directions with reciprocal factors times \(a\), giving \(\|R\|\ge a\sqrt{(1+q)/(1-q)}\). For a before-mark buffer \(q=e^{-\Gamma t}\) with \(\Gamma=2a^2\), the coupling diverges as \(t^{-1/2}\) at zero. A ceiling \(K>a\) on this signal coupling requires
\[
 t\ \ge\ \frac1{\Gamma}\log\frac{K^2+a^2}{K^2-a^2}
\tag{5}
\]
before exact cancellation can start. Initial declarations only increase \(q\) in this comparison because they lower the diagonal weights without lowering the remaining cross overlap. Similar startup singularities occur in exact absorption of a traveling single photon, though the present condition concerns nonorthogonal branch vectors. [Nurdin, James and Yamamoto](https://arxiv.org/abs/1609.05643)

Equation (5) is an architecture-specific test; direct coherent routing can bypass that limit, as the constant-rank examples show. The new physical ingredients are a controlled scattering interaction, coherent access to the outgoing signal, and local mark ports. The model supplies a continuous causal mechanism for **making a record** once a detector measurement is specified. It leaves a fundamental rule making one such record objectively actual to be established.

Run [the numerical check](continuous_record_receiver_check.py) with Python, NumPy, and SciPy. It verifies 212 cases including complex full-rank drives, the binary rank-one start, the rank-two three-branch compromise, and direct integration of its no-count equation.
