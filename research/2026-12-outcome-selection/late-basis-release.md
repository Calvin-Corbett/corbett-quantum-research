# What must a detector keep quantum until a late basis choice?

**Result.** A single excitation shared by two rails can be released at a recorded time while preserving an unknown qubit, including its entanglement with an untouched reference. The sharp cumulative probability of doing so is the smallest eigenvalue of the collected-waveform Gram matrix. A causal linear receiver attains the ideal law even when the two release envelopes differ. In contrast, a classical record made before the basis choice cannot supply exact answers in every basis. A simple single-rail decay also cannot identify a superposition-basis outcome from the emitted mode at any finite partial release.

## 1. Separate the time of arrival from the basis choice

Prepare a qubit in one of two rails with a fixed total of one excitation. Use orthogonal logical states \(|0_L\rangle,|1_L\rangle\). Let \(F(t):\mathbb C^2\to\mathbb C^m\) be the calibrated one-photon amplitude matrix of the accessible emitted modes. Before the basis choice, a normalized code vector \(z\) produces the one-photon wave \(F(t)z\) and a remaining branch in which no photon has reached the receiver. The single-excitation assumption and the initial vacuum of the collected ports make those contributions orthogonal when the accessible field's photon number is checked. The code uses a common source ground after emission, with no hidden tag of the rail. A loss channel that instead carries which-rail information must be included in the receiver or accounted for separately.

The aim is a basis-independent release flag with cumulative probability \(q(t)\), timed before the chosen logical measurement. When the flag occurs, the released photon must support the original qubit and its entanglement. With a flag that only checks total occupation, a later projective measurement \(P_{j|x}\) in any basis \(x\) therefore has joint input effect \(q(t)P_{j|x}\). This preserves the full Born law on accepted runs for every input. It supplies a physical arrival record without resolving the phase or logical rail. Coherent transfer in microwave hardware and rail-occupation erasure checks are established ingredients. [Kurpiers et al., microwave state transfer](https://doi.org/10.1038/s41586-018-0195-y) [Dual-rail erasure check](https://www.nature.com/articles/s41534-024-00944-4) [Delayed choice with a quantum memory](https://www.nature.com/articles/s41534-020-00301-1)

The corresponding *single-rail* encoding \(|0\rangle,|1\rangle\) in vacuum and one excitation has a different exact-readout property. With partial emission fraction \(0<\eta<1\) the isometry of the source and emitted mode is
\[
 |0\rangle\mapsto|0,0\rangle,\qquad
 |1\rangle\mapsto\sqrt{1-\eta}|1,0\rangle+\sqrt{\eta}|0,1\rangle.
\]
After tracing the source, the emitted state on input \(a|0\rangle+b|1\rangle\) has determinant \(\eta(1-\eta)|b|^4\). Both eigenstates of a basis that mixes vacuum and one photon have \(b\ne0\), so both emitted states have full support on the two-dimensional accessible field. A nonzero effect that never occurs on the wrong input is impossible there. This applies to readout of the emitted mode alone, even with a phase reference at the receiver. Access to the retained source or to a different encoding changes the setting. [Support and exact discrimination of mixed states](https://doi.org/10.1103/PhysRevA.68.010301)

## 2. The exact earliest quantum release law

Let \(B_t z=F(\cdot)z\) restricted to \([0,t]\). Its Gram matrix is
\[
 G(t)=B_t^\dagger B_t=\int_0^t F(s)^\dagger F(s)\,ds,\qquad G(t)\le I.
\tag{1}
\]
A success that coherently restores the logical amplitude with equal probability on every input is a contraction on the captured photon, so at any deadline \(q(t)I\preceq G(t)\). This can also be seen by choosing the input \(z\) that has the smallest probability of occupying the captured field. At a fixed \(t\), the inverse on the two collected waveforms, scaled by \(\sqrt{q}\), reaches the bound \(q=\lambda_{\min}G(t)\). A rank deficiency gives zero universal success at that time. The requirement of coherent state recovery is stronger than fitting the two populations in a single fixed basis.

Let \(q\) be nondecreasing and absolutely continuous, with \(q(0)=0\) and \(q(t)I\preceq G(t)\). On a finite reporting grid, retain unresolved past amplitudes as columns \(V\) with Gram \(G-qI\). The next incoming slice adds its amplitude on a direct sum with the stored amplitudes because there is only one photon. For a release increment \(\Delta q\), map this combined column space isometrically to
\[
 \begin{pmatrix}\sqrt{\Delta q}\,I\\ V_{\rm next}\end{pmatrix},\qquad
 V_{\rm next}^\dagger V_{\rm next}=G_{\rm next}-q_{\rm next}I .
\tag{2}
\]
The equality of input and output Grams follows from (1). A passive one-photon isometry with vacuum ports extends the map off the input span. Thus the desired earliest cumulative release \(\lambda_{\min}G(t)\) is feasible at every finite set of deadlines with one causal receiver. It is nondecreasing because \(G\) increases in positive order, and is absolutely continuous on finite horizons for an integrable \(F^\dagger F\).

There is also an exact ideal continuum channel for this waveform conversion. Let \(Bz=F(\cdot)z\) on the full input interval and \(Hz=\sqrt{\dot q(\cdot)}z\) on the desired two-rail output interval. On a finite grid, implement (2), representing each released state in its interval mode proportional to \(\sqrt{\dot q}\). This gives a single-particle contraction \(C_k\) with \(C_kB=H\), causal at all grid endpoints. The interval output may use the entire interval's inputs, so causality within that interval is not asserted for \(C_k\). Along nested grids with a dense union, take a weak operator limit \(C\) on the separable input and output spaces. It still has norm at most one and \(CB=H\). For every grid endpoint \(t\) the relation
\[
 P_t^{\rm out}\, C(I-P_t^{\rm in})=0
\tag{3}
\]
survives the limit. Strong continuity of the time projections gives it at every \(t\). This is one causal linear conversion law on the whole waveform. The vacuum dilation at the level of the accessible output adds independent annihilation modes with coefficient \(\sqrt{I-CC^\dagger}\). The commutator then has coefficient \(CC^\dagger+(I-CC^\dagger)=I\). An output test function supported before \(t\) depends only on input modes before \(t\) and the corresponding vacuum ancillary modes. Thus the channel is causal on the collected field. The argument allows ideal distributed quantum storage and variable optical controls. It supplies neither a bounded finite-mode Hamiltonian for every waveform nor a claim about strictly local spacetime algebras. [Causal contractions and their extensions](https://mtns.math.nd.edu/papers/2447_2.pdf) [Earlier causal record construction](exact-causal-record.md)

## 3. What the early classical record cannot do

Suppose the apparatus keeps only an early classical result \(\ell\) with input POVM effect \(M_\ell\). Late selection of basis \(x\) can only assign labels or abstain by processing \(\ell\). If an accepted result implements a scaled rank-one effect \(q_xP_{j|x}\) exactly, every positive contribution \(M_\ell\) to that effect must have support in its one-dimensional range. One nonzero \(M_\ell\) cannot contribute to exact labels in two bases that share no projector. For \(k\) pairwise distinct qubit bases, under a maximally mixed input the acceptable probability in each basis is therefore bounded by
\[
 \sum_{x=1}^k q_x\le1.
\tag{4}
\]
This is attainable classically by randomly choosing a basis in advance, measuring it, and accepting only when the later request matches that choice. A quantum release with common \(q>0\) allows a larger sum as soon as \(kq>1\). For all possible bases there is no positive common exact success using an early classical record alone. Related delayed-basis bounds are studied as state discrimination with post-measurement information. [Ballester, Wehner and Winter](https://arxiv.org/abs/quant-ph/0608014) [Measurement incompatibility with late information](https://doi.org/10.1103/PhysRevA.98.012126)

For a practical two-basis test let \(q_X,q_Z\) be the *total* declaration probabilities averaged over balanced eigenstate preparations in the requested basis, and let \(e_X,e_Z\) be the *unconditional* probabilities of a wrong declaration per trial in each setting. The basis bit must arrive after the early record has been made, and the average input state must be \(I/2\) in each basis without leaking the basis through other controls. The early-classical-record restriction gives the sharp error tradeoff
\[
 q_X+q_Z\ \le\ 1+\frac{2(e_X+e_Z)}{2-\sqrt2}.
\tag{5}
\]
To derive it, let an early effect normalized by its trace have Bloch vector \(\mathbf r_\ell\), and let \(m_X,m_Z\in[0,1]\) be the later acceptance probabilities for that record. The two error contributions per unit probability of the record, after optimizing the label signs, sum to at least \(\min(m_X,m_Z)(2-|r_X|-|r_Z|)/2\). This is at least \(\min(m_X,m_Z)(2-\sqrt2)/2\). Meanwhile the acceptance excess over one is at most \(\min(m_X,m_Z)\). Average the inequality using probability \(\operatorname{tr}M_\ell/2\). Measuring a bisector between \(X\) and \(Z\) and always declaring saturates it at \(q_X+q_Z=2\). Randomize between that and the exact basis-matching strategy to saturate the intervening range. The bound tests a classical-only memory with quantum preparation statistics. It does not apply to an extra quantum system hidden alongside the classical register.

## 5. Unequal lifetimes make the memory requirement measurable

For orthogonal rails that emit exponential waves at rates \(\lambda_f>\lambda_s\), the optimal cumulative release is \(1-e^{-\lambda_s t}\). A receiver restricted to instantaneous, memoryless passive optics can only transmit at the smaller of the two instantaneous intensities \(f_j(t)=\lambda_j e^{-\lambda_jt}\). In each time slice a contraction mapping the two rails into equally weighted output modes cannot exceed the smaller singular value squared of the diagonal amplitude matrix. It attains the bound by attenuating the stronger rail and sending the excess to a separate port. Thus, with \(t_\times=\log(\lambda_f/\lambda_s)/(\lambda_f-\lambda_s)\),
\[
 q_{\rm direct}(\infty)=\int_0^\infty\min(f_f,f_s)\,dt
                    =1-e^{-\lambda_s t_\times}+e^{-\lambda_f t_\times}.
\tag{6}
\]
A device attaining the full \(q(\infty)=1\) has to retain and retime early excess light. At startup its stored norm squared would be \(G_f(t)-q(t)=(\lambda_f-\lambda_s)t+O(t^2)\) if there is no other output. A finite initially empty memory with bounded passive coupling and bounded input instead has stored amplitude \(O(t)\). The discrepancy explains why the ideal optimum may need a propagating buffer or a singular coupling at startup. Equal release rates have no such envelope mismatch and allow direct, label-blind release. [Time-dependent single-photon capture](https://arxiv.org/abs/1609.05643)

De Graaf et al. report cavity lifetimes of \(347\,\mu\mathrm s\) and \(109\,\mu\mathrm s\). If engineered collected ports had those time constants, the direct optimum would be \(0.59642\), with an envelope crossover at \(184.03\,\mu\mathrm s\). The published lifetimes characterize their own device's loss. They do not establish coherent collection of that lost light or the predicted efficiency. A test would first calibrate the two collected waveforms, trigger on total occupation, and randomly choose the logical basis after that flag. Record conclusive and wrong labels for each basis with unchanged trial totals. The measurement distinguishes release of a still-quantum excitation from a claim that a classical early result already contains the outcome in any requested basis. [de Graaf et al.](https://doi.org/10.1038/s41534-024-00944-4)

This specifies what the detector must retain before a freely chosen later measurement and a physical channel that can retain it. The law that makes one outcome actual when the final basis is measured still requires independent evidence.

Run [the numerical check](late_basis_release_check.py) with Python, NumPy, and SciPy. It tests 236 classical-error, emission-rank, causal-routing, and memoryless-envelope cases.
