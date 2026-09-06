# A continuous-time extension of the locality counterexample

**A flagged channel with an exact noise threshold and a one-use witness at every positive time**

Calvin Corbett's Selector Problem research programme | 4 September 2026

**Status: derived here with an explicit proof and reproducible checks; not independently reviewed; literature novelty not established.** Calvin directed the extension. The assistant supplied the construction, derivation, literature comparison, code, and this note. The starting framework and prior project direction are Calvin's. The PR channel, quantum correlation bound, channel-locality definitions, and semigroup methods are established tools.

## 1. What advances

The existing project shows that no-signalling and readable records do not by themselves force quantum-local implementation of a selection event. Earlier work outside the repository snapshot already Poissonized the PR channel. Simply writing a continuous-time jump equation would therefore repeat completed work.

This note adds a particular construction with retained input registers and observable event markers. Its averaged evolution is nonlocalizable at **every positive time**, with a direct Bell witness using the channel once and retaining every run. It has an exact threshold under isotropic noise. The result concerns quantum-local implementability, meaning local operations with arbitrary previously shared quantum entanglement and no communication (LOSE).

The conclusion is an obstruction: continuity in time, a bounded Markov generator, complete positivity, and two-way no-signalling do not suffice to impose LOSE implementability. It is not a claim that nature admits PR correlations. The extra input and pointer registers are part of this counterexample; the result is not proved for the original two-qubit channel without them.

## 2. Proposition and definitions

At each site take a two-dimensional input register and a three-dimensional pointer. The pointer basis is blank, bit 0, bit 1. Thus the local working space has dimension six and the joint space dimension 36. Write the local spaces as $A=X_A R_A$ and $B=X_B R_B$.

For visibility $0\leq v\leq1$, define the isotropic PR distribution

$$P_v(ab\mid xy)=\frac{1+v(-1)^{a+b+xy}}{4}.$$

Here $x,y,a,b$ are bits. At $v=1$, the outputs satisfy $a\oplus b=xy$ with unbiased individual outputs. At $v=0$, the outputs are independent fair bits. Both one-site marginals are $1/2$ for every $v$ and every setting.

Define the channel $\mathcal E_v$ by measuring both local input registers in the computational basis, retaining the values $x,y$, discarding both old pointers, and writing new pointer bits $a,b$ with probability $P_v(ab\mid xy)$. This is a global mathematical channel; its description does not assert a local implementation.

**Proposition.** For every $\gamma>0$, this channel generates a norm-continuous CPTP semigroup

$$\mathcal L_v=\gamma(\mathcal E_v-\mathrm{id}),\qquad T_t=e^{t\mathcal L_v}.$$

For all $t\geq0$, $T_t$ is completely two-way no-signalling. For every $t>0$,

$$T_t\ \mathrm{is\ LOSE}\quad\Longleftrightarrow\quad v\leq\frac{1}{\sqrt2}.$$

Above the threshold, the channel is separated from even the closure of LOSE by a positive diamond-distance bound. Its trajectory description can carry causal classical records of the specified event outcomes. The bounded working system evolves in continuous time; an indefinitely retained record stream is not claimed to fit in a fixed finite memory.

## 3. Channel proof

### 3.1 Complete positivity and trace preservation

Use $r,s$ for the old pointer values, each in the three-element pointer basis. A Kraus family is

$$K_{xyabrs}=\sqrt{P_v(ab\mid xy)}\,|x,a;y,b\rangle\langle x,r;y,s|.$$

The output pointer labels $a,b$ here denote their nonblank basis states. Summing $K^\dagger K$ over $a,b$ gives the projector onto each input basis vector, since the probabilities sum to one. Summing over $x,y,r,s$ gives the identity. Thus $\mathcal E_v$ is CPTP on all operators and extends by tensoring with the identity to arbitrary reference systems. This is more than a check on classical basis preparations.

### 3.2 Exact no-signalling, including coherent inputs

Define the one-site CPTP map

$$\mathcal e(\sigma)=\sum_x\operatorname{Tr}[(|x\rangle\langle x|\otimes I_R)\sigma]\,|x\rangle\langle x|\otimes\omega,$$

where $\omega$ is the equal mixture of the two nonblank pointer states. The uniform marginals of $P_v$ imply the operator identities

$$\operatorname{Tr}_B\mathcal E_v=\mathcal e_A\operatorname{Tr}_B,\qquad\operatorname{Tr}_A\mathcal E_v=\mathcal e_B\operatorname{Tr}_A.$$

These hold for every input operator. Tensoring either identity with an arbitrary reference identity preserves it, establishing the complete version. Consequently the local reductions of $T_t$ are also autonomous channels. The claim is setting-independence; it is not inferred merely from one measured marginal being uniform.

### 3.3 Why repeated jumps do not wash out the witness

The input registers retain $x,y$. A second application simply redraws pointer bits from the same distribution, regardless of the preceding pointer values. Therefore

$$\mathcal E_v^2=\mathcal E_v.$$

The exponential consequently has the exact form

$$T_t=q_t\,\mathrm{id}+(1-q_t)\mathcal E_v,\qquad q_t=e^{-\gamma t}.$$

Both terms are CPTP and no-signalling. Idempotence gives $T_sT_t=T_{s+t}$ and $T_0=\mathrm{id}$. The finite-dimensional generator is bounded. With jump operators $L_j=\sqrt\gamma K_j$, the Lindblad expression is

$$\sum_j L_j\rho L_j^\dagger-\frac12\{\sum_jL_j^\dagger L_j,\rho\}=\gamma(\mathcal E_v(\rho)-\rho).$$

Thus this is a genuine time-homogeneous quantum dynamical semigroup. No limiting discretization or numerical exponential is required for the proof.

## 4. One channel use, all runs retained

Give Alice and Bob a previously shared Bell pair in spectator registers $Q_A,Q_B$, untouched by $T_t$. This is an allowed resource when testing LOSE implementability. They choose settings $x,y$ independently of that pair and the event clock, initialize their input registers accordingly, and initialize both pointers blank.

After one use of $T_t$, each party uses a local rule: if their pointer contains a bit, report that bit; if it remains blank, measure their half of the spectator Bell pair. Alice uses $A_0=Z$, $A_1=X$; Bob uses

$$B_0=(Z+X)/\sqrt2,\qquad B_1=(Z-X)/\sqrt2.$$

For the Bell state $(|00\rangle+|11\rangle)/\sqrt2$, these measurements give the standard CHSH value $2\sqrt2$. Every run produces two output bits. No run is dropped, no event-conditioned subset is used, and neither party needs the other party's marker.

On the initialized inputs, both markers are blank in the identity branch and both contain bits in the event branch. Thus the full unconditioned probability distribution is the mixture of the Bell distribution and $P_v$, with weights $q_t$ and $1-q_t$. Its CHSH value is exactly

$$S_v(t)=2\sqrt2\,q_t+4v(1-q_t).$$

Equivalently,

$$S_v(t)-2\sqrt2=(1-e^{-\gamma t})(4v-2\sqrt2).$$

For $v>1/\sqrt2$ this is strictly positive for every $t>0$. If $T_t$ had a LOSE implementation, combining it with the spectator Bell pair and the local preparation/readout would still give an ordinary quantum Bell experiment. Tsirelson's bound would then require $S\leq2\sqrt2$. This contradiction proves nonlocalizability, including exclusion from its closure. The use of shared entanglement in channel tests is established machinery, particularly Proposition 1(ii) of [3].

For the ideal event ($v=1$) and event probability $p=0.001$, the score is $2.829598697621$, compared with the quantum ceiling $2.828427124746$. The gap is small but strictly nonzero in the mathematical model.

## 5. The converse and quantitative bounds

### 5.1 Exact implementation below the threshold

For $v\leq1/\sqrt2$, each party locally measures and retains their input value, discards the old pointer, and uses the following shared-randomness protocol. With probability $v\sqrt2$, measure a fresh shared Bell pair using the settings above; otherwise independently output fair bits. The resulting probability for every $a,b,x,y$ is precisely $P_v(ab\mid xy)$.

Writing those outputs to the pointers implements $\mathcal E_v$ by LOSE. This realizes the whole channel, including its input dephasing and discarded pointers, not just one table of probabilities. Mixing this implementation with doing nothing, using a shared coin of bias $q_t$, implements $T_t$. This proves the converse and includes equality at the threshold.

### 5.2 Distance from identity and from LOSE

Use the normalized diamond distance $D_\diamond(\Phi,\Psi)=\|\Phi-\Psi\|_\diamond/2$. A blank-pointer input makes the identity output and event output orthogonal. Together with the general bound that two channels have diamond norm distance at most two, this proves

$$D_\diamond(T_t,\mathrm{id})=1-e^{-\gamma t}=p.$$

So these nonlocalizable channels can be arbitrarily close to identity. This does not give a uniform, finite experimental gap at arbitrarily short time.

For the fixed four-setting readout, changing a channel by normalized diamond distance $\delta$ changes each correlator by at most $2\delta$ and their CHSH sum by at most $8\delta$. Hence for $v>1/\sqrt2$,

$$\inf_{\Lambda\in\overline{\mathrm{LOSE}}}D_\diamond(T_t,\Lambda)\geq\frac{p(4v-2\sqrt2)}{8}.$$

At any fixed positive time there is therefore a nonzero robustness margin. It vanishes as $t$ tends to zero.

### 5.3 Imperfect fallback changes detection, not the mathematical theorem

If the no-event Bell experiment achieves only $S_0<2\sqrt2$, the same witness exceeds the quantum ceiling only when

$$p>\frac{2\sqrt2-S_0}{4v-S_0},\qquad 4v>2\sqrt2.$$

The arbitrary-small-time certificate therefore relies on an ideal quantum-bound-saturating fallback. This condition is explicit; no claim of effortless laboratory detection follows.

## 6. Trajectories, records, and the original axioms

A rate-$\gamma$ Poisson clock supplies event times independently of initial states and intervention choices. At each event apply the instrument with outcomes $(x,y,a,b)$ obtained by grouping the Kraus operators over the discarded-pointer indices $r,s$. On an arbitrary reference-entangled state, use that CP subchannel tensored with the reference identity and normalize by its trace. Between events the working state is unchanged unless an intervention occurs.

This specifies continuations after arbitrary finite causal sequences of quantum interventions. It also covers locally finite, nonanticipating schedules: on each finite time interval there are almost surely finitely many Poisson events. The claim does not cover an infinite accumulation of interventions in finite time. The state is allowed to be a density operator; purity of a larger unobserved environment is not an extra selection label in this construction.

At each jump, copy the local classical outcomes $(x,a)$ and $(y,b)$ into passive local logs. Post-jump output blocks already have definite values for these labels, so copying them and later reading the logs changes no working-system block or later statistics. Together the distributed logs identify the selected instrument outcome. Neither party is granted access to the other party's log. Event times are causally recorded as they occur, with no future information used by a reader.

The marginal instrument for local result $(x,a)$ has probability weight $1/2$ times the local input-$x$ block, independently of the remote setting or outcome. Thus the no-signalling proof holds for local record transcripts as well as for the working-state average. Composition with local adaptive instruments preserves this property. The shared clock is independent of choices and cannot itself encode a message.

This gives an explicit readable instrument model in the operational sense used here: free choices, reference-stable continuations, Born-rule interventions, no backward dependence, and autonomous local marginals. It does not establish that nature satisfies the project's R2 assumption, nor does it repair any missing premise in Claim 1's general reconstruction. Reading an arbitrary disturbed active pointer at an arbitrary time is not asserted to be nondemolition; the guaranteed readers act on the specified passive records.

## 7. Why the broad existence claim is not a novelty claim

There is an elementary general argument behind part of this result. Let $\mathcal F$ be a norm-closed, convex, composition-stable set of channels containing identity. For an idempotent channel $\mathcal E$, and $0\leq q<1$, set $\Phi=q\,\mathrm{id}+(1-q)\mathcal E$. Then

$$\Phi^n=q^n\,\mathrm{id}+(1-q^n)\mathcal E\longrightarrow\mathcal E.$$

Consequently $\Phi\in\mathcal F$ if and only if $\mathcal E\in\mathcal F$: the forward direction uses repeated composition and closure; the reverse direction uses convexity. Take $\mathcal F$ to be the closure of LOSE. This explains why an idempotent channel outside that set stays outside when arbitrarily diluted with identity. It does not by itself supply a one-use correlation witness.

The concrete contribution of this note is the retained-input, three-level-pointer construction; the explicit one-use unconditioned CHSH calculation; the matching noisy-family implementation; and the quantitative distance bound. These are a derived extension beyond the prior work retrieved for this task. They are assembled from standard methods and may be straightforward or already known to specialists.

A targeted literature check followed the foundational BGNP/Piani papers into semicausal-semigroup work [2] and shared-entanglement channel tests [3], including the latter's linked decoherence follow-up. It did not establish priority for this exact package. The correct status remains **PROVED HERE IN THE DECLARED MODEL / NOVELTY NOT ESTABLISHED**. Computer checks are supporting evidence, not an independent proof referee.

## 8. Verification and limits

The companion script ran successfully: **19/19 checks passed**. Exact rational arithmetic verifies CPTP endpoint structure, all affine-family idempotence coefficients, and both marginal channel identities on all 1,296 matrix units, including coherences. An independent numerical implementation applies the actual channel to a Bell-pair spectator and computes the local POVM probabilities; its maximum score discrepancy over 16 cases was $1.34\times10^{-15}$ or less.

The negative controls detect a trace-preservation error, a trace-preserving non-CP map, a CPTP signalling channel, overwritten inputs that destroy idempotence, and a local-parity substitute that removes the claimed superquantum witness. A further control replaces the Bell fallback with constant outputs: at event probability 0.001 the score falls to 2.002, demonstrating why the actual readout matters. All errors and environments are recorded in verification_results.json.

The all-$t$ statements follow from the algebraic proof, not sampled times. The proof of the noise threshold's local side is analytic; its numerical checks do not certify a continuous parameter range by themselves. No Lean or other proof assistant was used.

**What remains open:** relativistic covariance; unbounded generators and field degrees of freedom; a continuous sample-path or diffusive selector version; the conditioned-dilation versus Bohmian-representation gap; and whether any of this describes physical reality. A bounded jump semigroup does not close those questions. No fundamental value of $\gamma$ is derived.

## References and provenance

[0] Calvin Corbett, The Selector Problem, Working Statement v3 and OPEN-ITEMS.md. Repository snapshot dc393a25f725a49fafa1327994c934ab77b09b57, 19 August 2026. Prior conversation retrieval additionally identified an August 19 Poissonized PR construction outside that snapshot; that earlier step is not claimed here.

https://github.com/Calvin-Corbett/corbett-quantum-research/tree/dc393a25f725a49fafa1327994c934ab77b09b57

[1] D. Beckman, D. Gottesman, M. A. Nielsen, J. Preskill, Causal and localizable quantum operations, Physical Review A 64, 052309 (2001), especially Section VI.B. Source of the original causal/nonlocalizable PR-channel obstruction. Also M. Piani, M. Horodecki, P. Horodecki, R. Horodecki, On quantum non-signalling boxes, arXiv:quant-ph/0505110. These works establish the background definitions and channel constructions, not a new result attributed to this note.

https://arxiv.org/abs/quant-ph/0102043

https://arxiv.org/abs/quant-ph/0505110

[2] M. Hasenoehrl and M. C. Caro, Quantum and classical dynamical semigroups of superchannels and semicausal channels, Journal of Mathematical Physics 63, 072204 (2022). Theorem V.6 supplies a general semicausal-generator characterization. The present generator is an elementary explicitly checked example, not a replacement for that theory.

https://arxiv.org/abs/2109.03847

[3] A. Rico, M. Bermejo Moran, F. Shahbeigi, K. Zyczkowski, Certifying nonlocal properties of noisy quantum operations, Quantum 9, 1807 (2025), Section 3.1, Proposition 1(ii)-(iii). Explicit source for LOSE channels plus shared-entanglement/local tests yielding quantum correlations, and for no-signalling under those tests. Its references connect to the authors' Channel nonlocality under decoherence, arXiv:2408.10317. No exact-priority conclusion was drawn from this bounded citation check.

https://quantum-journal.org/papers/q-2025-07-22-1807/

https://arxiv.org/abs/2408.10317
