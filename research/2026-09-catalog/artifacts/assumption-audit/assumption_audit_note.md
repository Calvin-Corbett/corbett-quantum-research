# Extra reality, disturbing readers, and what a state must remember

Working research note, 5 September 2026. Calvin Corbett directed the research question and the decision to question the assumptions. The assistant carried out this literature check, derivation, and numerical verification. These are unreviewed calculations, not experimental evidence or a claimed solution of the measurement problem.

The goal remains an account of **one actual detector outcome**. This note tests two prerequisites for a candidate extension: whether its accessible records permit faster-than-light communication, and whether its proposed state description supports successive operations.

## 1. What the original selector statement does and does not assume

The reference is [selector-statement-v3.md at commit dc393a25](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/dc393a25f725a49fafa1327994c934ab77b09b57/selector-statement-v3.md). The repository's latest commit was checked before the audit. This note does not certify the statement's general reconstruction proof.

| Assumption | Consequence for this investigation |
|---|---|
| A2: ordinary quantum instruments give Born probabilities and their standard updates | Ordinary disturbing measurements are already allowed. A new single-copy response that cannot be represented by a quantum effect changes the interface, as well as readability. |
| R1: an instrument can read the realized selection label | This is weaker than reading an arbitrary property of the full pure state. Our candidate below is not a model of every R1 reader. |
| R2: inserting a reader leaves the stipulated multi-time statistics unchanged | Removing this extra condition blocks the original reconstruction argument. That alone does not make every replacement reader consistent. |
| A4: no signaling from remote intervention choices | We test one concrete spacelike signaling protocol, with its additional premises stated explicitly. |

The statement already discusses non-dilational selectors after dropping readability. It does not establish that extra physical reality is impossible. Its general setup also allows memory; adding memory alone is not a newly found escape from the whole project.

## 2. Can destroying the particle hide what the reader learned?

Assume a Bell pair

\[
|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2.
\]

Alice chooses a Z or X measurement. Standard projective conditioning gives Bob either the equal ensemble of \(|0\rangle,|1\rangle\), or the equal ensemble of \(|+\rangle,|-\rangle\). Both have average density matrix \(I/2\).

Here is the additional, nonstandard premise: Bob's reader responds to the conditional pure state selected by Alice's spacelike measurement on a chosen time slice. For a pure state with Bloch vector \(r\), set

\[
\Pr(C=1\mid r)=\frac{1-v}{2}+v r_z^2,\qquad 0\le v\le1.
\]

After producing an accessible classical bit C, the reader resets Bob's particle to the same fixed state \(\tau=|0\rangle\langle0|\), whatever the input or bit. This is deliberately destructive. It is a hypothetical extension, not a proposed ordinary quantum instrument.

For the Z ensemble, \(r_z^2=1\) for both components. For the X ensemble, it is zero for both. Consequently,

\[
\Pr(C=1\mid Z)=\frac{1+v}{2},\qquad
\Pr(C=1\mid X)=\frac{1-v}{2}.
\]

Their classical total-variation distance is exactly v. With equiprobable choices, the optimal one-use probability of guessing Alice's choice is \((1+v)/2\). At v=1 the bit reveals her choice perfectly; any fixed positive v permits statistical distinction over repeated fresh pairs.

The complete output is

\[
\Omega_b=\big[(1-p_b)|0\rangle\langle0|_C+p_b|1\rangle\langle1|_C\big]\otimes\tau.
\]

The particle outputs have trace distance zero, while the record-plus-particle outputs have trace distance v. Any subsequent trace-preserving processing that leaves this accessible record intact leaves its marginal probabilities intact. Erasing access to the bit changes what has been read.

Thus **post-read disturbance alone does not repair this particular signaling mechanism**. This conclusion does not assume nondisturbance, prove that every hidden variable must be inaccessible, or cover all possible extra physics. It depends on the stated rule connecting a spacelike conditional state to the reader.

### The A2 failure is already visible without entanglement

For an ordinary qubit effect E,

\[
\langle0|E|0\rangle+\langle1|E|1\rangle
=\operatorname{Tr}E
=\langle+|E|+\rangle+\langle-|E|-\rangle.
\]

Our proposed response gives the sums \(1+v\) and \(1-v\). Hence no such effect exists when v>0, whatever output disturbance is specified. Dropping R2 while retaining A2 for this reader would not permit it.

This is an explicit application of the established steering/nonlinearity mechanism, not a new general no-signaling theorem. [Simon, Bužek and Gisin (2001)](https://arxiv.org/abs/quant-ph/0102125) derive restrictions under a Hilbert-space and Born-probability interface. Their premises should not be replaced by the unconditional statement that every nonlinear theory signals.

## 3. A useful classification for quadratic readers

Consider any valid probability on pure qubits of the form

\[
f(r)=\alpha+b\cdot r+r^T C r,\quad |r|=1,\quad C=C^T.
\]

For an equal antipodal ensemble \(\{n,-n\}\), the linear term cancels:

\[
\overline f(n)=\alpha+n^T Cn.
\]

The largest difference between two such ensembles is therefore

\[
\boxed{\Delta=\lambda_{\max}(C)-\lambda_{\min}(C)}.
\]

The Rayleigh quotient gives the bound, and eigenvectors for the extreme eigenvalues attain it. Under the spacelike conditional-state premise of section 2, this is the accessible bit's maximal signaling contrast among these ensembles.

There is no such contrast for any axes exactly when \(C=cI\). On pure states that term is constant, so

\[
f(r)=(\alpha+c)+b\cdot r.
\]

Validity on the whole pure sphere makes this an ordinary effect \(E=(\alpha+c)I+b\cdot\sigma\), with \(0\le E\le I\). Its ordinary extension to mixed states absorbs c into the constant; one must not instead keep \(c|r|^2\) on the mixed Bloch ball and call that extension affine.

This elementary spectral calculation classifies this response family, not arbitrary nonlinear or history-dependent readers. No novelty claim is made.

## 4. A known change that escapes the spacelike example

[Kent (2005), Nonlinearity without Superluminality](https://arxiv.org/html/quant-ph/0204106v4), defines a local state using only collapse events in the reader's past light cone. The construction explicitly assumes objectively defined outcomes/collapses. It is an existing route for changing the reader's state argument while respecting relativistic signaling restrictions.

Our control implements the one-event Bell setup also discussed in [Kent (2021), Quantum State Readout, Collapses, Probes and Signals](https://arxiv.org/html/2010.11804v3), with our stochastic destructive reader. In units c=1, Alice measures at time zero a distance one away. A fresh Bob read at time 0.25 or 0.75 uses \(I/2\), independently of her choice. Both bit probabilities are then \((1-v)/2\). At time 1.25 her event is in the past light cone; its conditioned ensemble can matter, and the contrast is v. Different read times use separate experiments because the reader destroys the particle.

The code deliberately includes Alice's event too early as a corrupted control and detects the resulting contrast. This validates the stated event rule in this example; it is not a general proof of covariance, multi-event consistency, or a physical realization of the reader. The model still imports the occurrence of Alice's outcome.

## 5. Testing a richer state description under successive operations

The preceding test suggests separating two issues: the causal source of a local state, and how much information about a locally prepared ensemble future operations require. This section addresses only the latter, in one laboratory. Its preparation ensembles are actual classical random preparations, not an automatic identification of a remotely steered ensemble with local physical reality.

For a pure-state ensemble \(\mu\), consider the compact description

\[
m=\mathbb E_\mu[r],\qquad Q=\mathbb E_\mu[rr^T].
\]

It predicts every immediate quadratic reader through

\[
\mathbb E_\mu[f]=\alpha+b\cdot m+\operatorname{Tr}(CQ).
\]

Does it also predict such a reader after an ordinary selective quantum operation? An exact counterexample shows that it does not.

### Two preparations with identical retained information

Preparation O is uniform on the six Bloch vectors

\[
\pm e_x,\quad \pm e_y,\quad \pm e_z.
\]

Preparation T is uniform on

\[
\frac{(1,1,1)}{\sqrt3},\quad
\frac{(1,-1,-1)}{\sqrt3},\quad
\frac{(-1,1,-1)}{\sqrt3},\quad
\frac{(-1,-1,1)}{\sqrt3}.
\]

Both have \(m=0\) and \(Q=I/3\). These equalities include every first and second Bloch moment, not only a selected component.

Apply the successful branch of an ordinary filter

\[
K=\operatorname{diag}(1,1/\sqrt3).
\]

The other branch \(L=\operatorname{diag}(0,\sqrt{2/3})\) gives \(K^\dagger K+L^\dagger L=I\). Success is a recorded outcome. On a pure component with coordinate z,

\[
p_{\rm success}(z)=\frac{2+z}{3},\qquad
z'=\frac{z+1/2}{1+z/2}.
\]

Success has total probability 2/3 for both ensembles. Both successful ensembles have ordinary density matrix

\[
\rho'=\tfrac12(I+\tfrac12\sigma_z).
\]

Now apply our hypothetical reader at v=1, so the click probability is \((z')^2\), followed by the same reset. Bayes weighting by filter success gives

\[
\mathbb E[(z')^2\mid\mathrm{success}]
=\mathbb E_\mu\left[\frac{(z+1/2)^2}{1+z/2}\right].
\]

For O, z is +1 or -1 with probability 1/6 each, and zero with probability 2/3. Thus the expression is

\[
\frac{1.5+0.5}{6}+\frac23\frac14=\frac12.
\]

For T, z is \(\pm1/\sqrt3\) with equal probability. The expression is

\[
\frac{\frac13+\frac14-\frac16}{1-\frac1{12}}=\frac5{11}.
\]

Consequently the conditional reader probabilities differ by \(1/22\). Including the success flag, the unconditional probabilities of **success and click** are 1/3 and 10/33, a difference of 1/33. Postselection has not been treated as a free operation.

**Conclusion:** no update rule depending only on \((m,Q)\) can reproduce both these sequences under the stipulated component-wise Born filter and quadratic readout. The same initial summary would have to yield different future probabilities.

This does not show that all finite enlarged state descriptions fail. It tests this particular moment summary. In ordinary quantum mechanics the nonlinear single-copy reader is unavailable, and the two preparation procedures remain operationally indistinguishable on the qubit, including after the filter.

### One mathematical way to retain the necessary information

Keeping the whole ensemble measure avoids that local bookkeeping failure. For a Kraus branch K, let \(p_K(r)=\operatorname{Tr}(K\rho(r)K^\dagger)\), and let \(T_K(r)\) be the normalized output when \(p_K(r)>0\). Then the unnormalized posterior measure is

\[
\widetilde\mu_K(B)=\int p_K(r)\,\mathbf1\{T_K(r)\in B\}\,\mu(dr).
\]

Its total mass is the branch probability. Normalizing yields the posterior ensemble, on which a subsequent reader can be averaged. Zero-probability components contribute zero and require no normalized update.

This formula is positive and linear in the unnormalized input measure. Along with ordinary unitary pushforwards and the reader's declared output rule, it suffices to compose these single-site operations. It explains precisely what information the two-moment summary discarded.

An ensemble distribution is established mathematics, not a new number class. Related failures of moment closure already occur in [Alonso et al. (2023), Effective nonlinear Ehrenfest hybrid quantum-classical dynamics](https://link.springer.com/article/10.1140/epjp/s13360-023-04266-w). That paper analyzes moment hierarchies for a different hybrid dynamical model. Our finite filter example is an application-level test; its priority has not been established.

Most importantly, a distribution over possibilities plus a stipulated stochastic transition still does not derive the physical occurrence of one transition. The single-site construction is not a relativistic theory of an entangled universe.

## 6. Literature boundaries and the remaining physical target

| Existing work checked | Relevance and limit |
|---|---|
| [Dürr, Goldstein and Zanghì, Quantum Equilibrium and the Origin of Absolute Uncertainty (1992; arXiv 2003)](https://arxiv.org/html/quant-ph/0308039v1), especially section 11 | Bohmian mechanics already combines a wave function with an actual configuration. Under quantum equilibrium, knowledge of a subsystem configuration is constrained relative to its conditional wave function. This is not a claim that positions can never be known. |
| [Pusey, Barrett and Rudolph (2012)](https://arxiv.org/html/1111.3328v3) | Their preparation-independence argument constrains overlap between ontic distributions for distinct pure states. It does not prove the quantum state contains every physical variable. |
| [Fedida and Kent, Mixture equivalence principles and post-quantum theories of gravity (2025)](https://arxiv.org/html/2412.12288v2) | They examine extensions in which preparations with the same density matrix can become distinguishable. This directly precedes the idea that the ordinary density matrix can omit operationally relevant preparation information. |
| [Fedida and Kent, The thermodynamics of readout devices and semiclassical gravity (2026)](https://arxiv.org/html/2509.07096v2) | They challenge thermodynamic exclusions based on carrying standard information assumptions into modified theories. Section II.2 explicitly leaves the full interaction of quantum operations and readers unspecified. Their section IV.3 discusses measurement models, including an assumed random outcome selector. They do not establish every reader model as consistent. |

The last paper's published reference is Physical Review A 113, 012214 (12 January 2026), [DOI](https://doi.org/10.1103/bpwh-1pkf); its arXiv v2 is dated 12 December 2025. The HTML's later generated date is not the publication date.

These sources establish that the direction is active and that several broad ideas are already known. They do not establish novelty of our example or a unique correct extension of quantum mechanics. No claim that another author's mathematics is obviously wrong is made here.

The next physical target is an explicit detector model with an extra variable or field, a declared causal interaction law, and a definite pointer trajectory. Its probabilities and record behavior must be calculated from those rules. Simply appending “sample one outcome” to the existing calculation would assume the very step we want the model to explain. A new physical postulate is allowed, but it must be identified and do explanatory work; no theory can be derived from no premises.

Two possible interpretations of the extra structure must remain distinct. It could represent actual additional physics, as an actual configuration does in a hidden-variable model. Alternatively it could merely be better bookkeeping for our uncertainty. The ensemble-measure construction alone establishes only the latter mathematical adequacy for the stated operations.

## 7. Verification and reproducibility

Run `python3 check_disturbing_readout.py` using Python and NumPy. It writes `disturbing_readout_checks.json` beside the script.

The check computes Bell projections and partial traces rather than substituting the desired ensemble probabilities. Complex-axis steering includes the required conjugation. It covers six reader visibilities, sixteen symmetric quadratic forms with eight additional axes each, and the single-site composition counterexample.

Controls include a nonconstant ordinary quantum reader, an isotropic quadratic term, zero visibility, spacelike and timelike event inclusion, deliberate premature inclusion of a remote event, an identity filter, and an ordinary reader after the nontrivial filter. It verifies instrument completeness, posterior normalization, identical ordinary output states, and unconditional joint event rates.

All checks passed at tolerance \(2\times10^{-11}\). The largest numerical residual was \(3.3306690738754696\times10^{-16}\). The exact reasoning is given above; numerical agreement neither certifies the whole selector theorem nor tests nature.

Companion files: [assumption_audit_plain.md](assumption_audit_plain.md), [check_disturbing_readout.py](check_disturbing_readout.py), and [disturbing_readout_checks.json](disturbing_readout_checks.json).
