# Which exact continuum records require more than a bounded memory?

**Result.** In the coherent-field model, positivity and monotonicity are sufficient for an exact causal first-declaration probability law on every time interval. The proof gives one adapted measurement on the field, with a common outcome law for all choices of reporting times. A bounded receiver that leaves every unreported field slice in vacuum has a stronger restriction. It cannot make a new direction of its unresolved Gram matrix grow linearly from zero. A beam splitter gives an exact continuous counterexample to that restriction by leaving the new information in a travelling field.

## 1. Assemble one law from finite deadlines

Use stable orthogonal source alternatives with strictly positive weights \(p_i\), and weighted coherent field histories \(v_i(t)=\sqrt{p_i}|E_i[0,t]\rangle\). Let \(G(t)_{ij}=\langle v_i(t),v_j(t)\rangle\). The field factors into intervals, so Gram matrices of additional slices act by entrywise multiplication on the overlaps. Fix a finite horizon \(T\) and finite \(n\). For each label take a nondecreasing, right-continuous \(f_i:[0,T]\to[0,p_i]\) with \(f_i(0)=0\). Suppose
\[
 X(t)=G(t)-\operatorname{diag}f(t)\succeq0\qquad(0\le t\le T).
\tag{1}
\]
There may be jumps at deterministic deadlines. The functions \(f_i\) are the unconditional probabilities of a first, exact declaration of \(i\) by \(t\).

On every finite grid of deadlines the [finite-memory isometry construction](causal-outcome-deadlines.md) realizes these weights. It induces cumulative positive operators \(E_i(t)\) on the input field, \(E_i(t)\in{\cal A}_t={\cal B}({\cal F}_{[0,t]})\otimes I_{(t,T]}\). They are increasing in \(t\), their sum is at most identity, and the relevant probabilities obey
\[
 \langle v_j(T), E_i(t) v_j(T)\rangle = \delta_{ij} f_i(t).
\tag{2}
\]
The prefix probabilities equal the full-vector expression because the future coherent factor is normalized. The operator condition, stronger than inequalities tested only on those branch vectors, is inherited from the finite causal instrument.

Choose a countable dense grid in \([0,T]\) that includes 0 and \(T\). Realize its growing finite restrictions. The unit ball of bounded operators on the separable field space is compact in the weak operator topology, and a diagonal subsequence gives a limit at every listed time and label. Positivity, ordering, the sum bound, membership in the prefix algebra, and (2) hold in the limits. For a general \(t<T\), take the strong right limit along decreasing grid times. A decreasing bounded family of positive operators has that strong limit. It belongs to \({\cal A}_t\): the commutants of the algebras \({\cal A}_s\) for \(s>t\) generate the future algebra after \(t\). Indeed future Weyl operators obtained by cutting their test functions at \(s\) converge strongly to those cut at \(t\), and the Weyl operators generate the corresponding Fock factors. This gives \(\bigcap_{s>t}{\cal A}_s={\cal A}_t\). The right-continuity of \(f_i\) transfers (2) to every time. Keep the grid operator at \(T\).

By scalar integration of the increasing right-continuous operator family, with polarization for off-diagonal matrix elements, there is one positive-operator-valued measure (POVM) on first declaration times and labels. Its interval effects are \(E_i(t)-E_i(s)\) for \((s,t]\), with the action on \(t=0\) given by \(E_i(0)\) and the final unresolved effect \(I-\sum_i E_i(T)\). Each label effect up to time \(t\) belongs to that past algebra. Equation (2) gives the exact target law on all branch inputs. Positivity also implies that a label effect annihilates the wrong branch vectors, so an instrument with these effects on the emitted field projects the source into the declared sector upon that record. These are adapted **measurement effects**, with no requirement that they form a projection-valued stopping time on the original field Hilbert space. [Fock-space stopping times](https://arxiv.org/abs/1311.4871)

## 2. Use the same measurement on any finite reporting partition

The construction is consistent operationally for a receiver that retains the accessible past field. Put \(N_s=\sqrt{I-\sum_i E_i(s)}\). At the next reporting time \(t>s\), act on the retained field and new slice. The conditional operations \(K_i\) for a new mark and \(K_0\) for continued silence can be chosen by
\[
 K_i N_s=\sqrt{E_i(t)-E_i(s)},\qquad K_0N_s=N_t .
\tag{3}
\]
All operators are in the \(t\)-prefix algebra, with the earlier ones extended by identity on the new slice. The factorizations are bounded. On the range of \(N_s\), define the \(K\)'s by (3), use the effect inequalities to extend by continuity, and note that the sum of squared output norms equals the input norm on that range:
\[
 \sum_i [E_i(t)-E_i(s)]+N_t^2=N_s^2.
\]
A complement of the reachable support can be filled by an extra no-mark operation. This is the contraction factorization underlying the Douglas lemma. The no-mark Kraus operator accumulated from the start is \(N_t\); an interval mark has the specified increment effect. Thus every finite reporting partition measures restrictions of the **same** POVM. The proof establishes an exact adapted continuous outcome law, with an online realization at any finite resolution. It does not assert that the coarser and finer controls produce identical conditional states at times that were not read, or give a single laboratory Hamiltonian valid in the continuous limit. [Douglas, operator factorization](https://home.agh.edu.pl/~rudol/Operat/DouglasFactorizationLemma.pdf)

This separates an existence question from a control question. All effects here refer to the ideal Fock time-prefix factor of a collected field. A receiver confined to a bounded relativistic spacetime region can have a different available algebra. Exact label probabilities in this idealization should be tested against the separate [local-field restriction](local-field-dark-port.md).

## 3. A rank increase can require outgoing unresolved information

Consider the [bounded Markov receiver](continuous-record-receiver.md) that places all unreported information in its active memory and leaves its outgoing field in vacuum until the next exact label count. Allow coherent scattering and any bounded local controls. In the no-count trajectory on a finite interval with bounded incident amplitudes, its unresolved memory matrix \(V(t)\) has bounded drift, \(\|V(t_0+h)-V(t_0)\|\le B h\) for some finite \(B\) and short \(h\ge0\). This follows from the bounded vacuum-output drift coefficients in that receiver model. Embed into the same physical memory space on the two sides of a rank change. For any unit vector \(u\in\ker X(t_0)=\ker V(t_0)\), the required Gram matrix satisfies
\[
 u^\dagger X(t_0+h)u=\|V(t_0+h)u\|^2\le B^2 h^2 .
\tag{4}
\]
Thus a strictly positive first derivative on the unresolved kernel is impossible for that architecture. This restriction holds even with the scattering resource of the constant-rank receiver. A cusp \(V(t_0+h)u\) proportional to \(\sqrt h\) would require an unbounded drift bound as the start is approached.

If the controller instead lets uncounted fields leave, write \(B_{\rm out}\sqrt h\) for their branch-dependent one-photon amplitude matrix just after \(t_0\), starting from a common outgoing vacuum and a memory Gram \(X(t_0)\). In a bounded input–output model the zero-photon memory increment is \(O(h)\), and the one-photon part is orthogonal to it. On \(K=\ker V(t_0)\), the leading contribution to the unresolved Gram is then
\[
 P_K\dot X(t_0^+)P_K =
          (B_{\rm out}P_K)^\dagger (B_{\rm out}P_K).
\tag{5}
\]
Equation (5) concerns the full surviving state including those fresh, unrecorded modes. It identifies the branch-dependent amplitudes that have to leave the bounded active memory at the start of a linear rank increase. If a different apparatus had additional correlated storage already present at \(t_0\), start the accounting with its full memory and field state.

## 4. An explicit exact optical process at a rank change

Use equally weighted binary branches with field amplitudes \(\pm a\) and dephasing rate \(\Gamma=2a^2\). Tap a fixed intensity fraction \(0<\theta<1\) into the ordinary symmetric unambiguous count receiver, which splits it again and nulls one phase in each count arm. Leave the remaining fraction \(1-\theta\) in a separate propagating mode. The exact mark rate is \(\theta\Gamma\) for either branch, so
\[
 f_i(t)=\frac{1-e^{-\theta\Gamma t}}{2},\quad
 X_{ii}(t)=\frac{e^{-\theta\Gamma t}}{2},\quad
 X_{12}(t)=\frac{e^{-\Gamma t}}{2}.
\tag{6}
\]
On silent trials, the reason for the last equality is that the untouched stream still has overlap \(e^{-(1-\theta)\Gamma t}\). The common no-mark survival contributes \(e^{-\theta\Gamma t}\). The new Gram eigenvalue is \((e^{-\theta\Gamma t}-e^{-\Gamma t})/2\), with initial slope \((1-\theta)\Gamma/2\). On the binary difference direction, the unused output amplitude has precisely this squared norm per unit time, verifying (5). Even a 50% tap of a source with \(\Gamma=1\) in fixed time units creates a Gram slope of \(0.25\) in the newly distinguishable direction. Keeping all of that direction in a bounded vacuum-output memory would violate (4).

The exact same schedule is therefore physically realizable in the ideal optical model with an uncounted travel mode, despite failing the bounded memory-only requirement. If \(\theta=1\), there is no unused phase amplitude on silent trials, and the exact binary Gram stays rank one. The rank-changing example separates what determines the observable record law from where the unresolved information must go. It supplies a continuous mechanism for distributing a record. A two-port test can calibrate the tapped count hazard, then collect the untapped mode on silent trials and compare its phase overlap with the independently determined \(e^{-(1-\theta)\Gamma t}\). The existence of these inequivalent receiver designs leaves the law that makes an outcome objectively actual to be determined.

Run [the numerical check](exact_causal_record_check.py) with Python, NumPy, and SciPy. It verifies 176 finite-restriction, boundary, and optical-splitting cases. The common adapted POVM and its rank-growth obstruction follow from the arguments above.
