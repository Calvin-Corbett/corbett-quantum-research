# Collapse with memory: equation comparison and research decision

Date: 2026-09-05. Working research audit; no human review. No claim of a new physical theory or a novel theorem. No experiment or simulation performed.

## Decision

Do not pursue a search for a cleverer independent noise distribution while keeping the specific SUV equation and its fresh-start assumptions unchanged. A direct first-time-derivative check already obstructs that route. This is an elementary check of published dynamics, not a novelty claim.

Existing non-Markovian collapse constructions contain more than a colored random input: they include history-dependent evolution and a careful prescription for physical trajectories. Adopting those ingredients would reuse established work. A physically derived joint model of the device and its memory remains a possible research direction, but no particular new model or experimentally distinct prediction has passed our novelty gate.

## 1. What was compared

| Construction | Equation or section inspected | Consequence for this project |
| --- | --- | --- |
| Adler–Bassi, non-white Gaussian collapse (2007; revised 2008) | Eqs. 10, 14–18; discussion following Eq. 15 | History-dependent collapse already exists; arbitrary replacement of white noise is not their construction. |
| Tilloy–Wiseman (2021) | Eqs. 4, 9–15; footnote 2; Sec. 5 | Consistent trajectories require more than separately weighting noise at each time. Their covered family admits a Bohmian bath representation. |
| Mukherjee–van Wezel, SUV white-noise limit (published 2025) | Eqs. 8–9 and correlated-noise discussion | The proposed simple colored equation is not automatically consistent at finite correlation time. |
| Mukherjee et al., signaling analysis (2025) | Eq. 8 and applications | Short-time signaling in particular colored SUV models is already reported. |
| Piccione, non-Markovian Poissonian collapse (July 2026 preprint) | Eq. 13; Secs. VI–VII, especially discussion after Eq. 59 | A recent alternative uses finite-duration auxiliary interactions and discrete events. Initial correlations matter at short times; its effective long-time results do not establish an all-time SUV completion. |

## 2. A direct check of the simple SUV equation

This section is our algebraic cross-check, not a claim of priority. Use Eq. 8 of [Mukherjee et al.](https://arxiv.org/html/2410.08844v3), with Pauli eigenvalues explicitly fixed to +1 and −1:

\[
\frac{d|\psi_t\rangle}{dt}
=[J\langle\sigma_z\rangle_t+G\xi_t]
(\sigma_z-\langle\sigma_z\rangle_t)|\psi_t\rangle.
\]

Assumptions: fixed two-branch basis; no Hamiltonian mixing; finite nonzero correlation time; continuous noise with sufficient integrability to differentiate its mean at the start; one fixed initial noise law independent of the prepared state; constant J > 0 and G; ordinary Born readout on a distant subsystem. A switch-on comparison is conditional on the theory allowing that preparation and local control.

For an entangled initial state

\[
|\Psi_0\rangle=\sqrt p\,|+\rangle_A|0\rangle_B
+\sqrt{1-p}\,|-\rangle_A|1\rangle_B,
\]

the generator acts on A. Define p_t as the squared weight of the first branch. Normalization gives \(\langle\sigma_z\rangle=2p_t-1\), so

\[
\dot p_t=4p_t(1-p_t)[J(2p_t-1)+G\xi_t].
\]

At a deterministic initial p, with \(m=\mathbb E\xi_0\),

\[
\left.\frac{d\mathbb E p_t}{dt}\right|_{0}
=4p(1-p)[J(2p-1)+Gm].
\]

Bob's reduced population is \(\mathbb E p_t\). Keeping it unchanged for every p in (0,1) requires \(J(2p-1)+Gm=0\) for every p. No fixed m can do that for nonzero J. With zero-mean noise, p=3/4 gives initial slope 3J/8; p=1/4 gives −3J/8. Higher noise moments and its correlation shape do not enter this first derivative.

Thus changing only the noise distribution, spectrum, or correlation time cannot repair this fresh-start equation for all input states. Correct long-time frequencies do not undo a changed intermediate population.

Limits of the argument:

- It does not rule out all colored collapse models, all SUV-inspired theories, or modifications of quantum mechanics generally.
- State-dependent preparation correlations, different deterministic terms, explicit memory terms, nonconstant switch-on couplings, jumps, or singular driving fall outside the stated calculation. Their consistency must be assessed separately.
- Choosing \(m(p)=-J(2p-1)/G\) merely cancels this first derivative. It supplies neither a preparation mechanism nor an all-time proof.
- A vanishing derivative for p=1/2 is inconclusive; a theory must handle other preparations.
- We do not infer a conditional martingale law for hidden trajectories from constancy of an unconditional mean. That would require extra assumptions about accessible records.

## 3. Why the older construction is different

[Adler and Bassi](https://arxiv.org/html/0708.3624v4) use an unnormalized linear equation with a functional derivative integrated against the noise covariance. That term accounts for dependence on earlier noise. Their physical probability weighting uses the state norm. The explicit collapse argument neglects H (or uses commuting structure); it is not a blanket proof for arbitrary dynamics. They leave general measure-consistency questions open in that paper.

[Tilloy and Wiseman](https://arxiv.org/pdf/2105.06115), Sec. 3.3, explain why those time-dependent weightings alone do not define a consistent history. Their Eqs. 12–15 give a state-dependent transformation of the reference noise history, using past states to construct the present state. This does not require knowledge of future states or physically rewriting earlier records. Their bath construction realizes the covered trajectories; it does not prove that every imaginable collapse theory must be Bohmian. Generic “add memory feedback” therefore already has substantial prior art.

## 4. What the newer papers actually leave open

[Mukherjee and van Wezel](https://arxiv.org/html/2405.01077v3) explicitly leave the finite-correlation completion of their particular Eq. 9 for future work. Their white-noise limit and motivation from symmetry breaking do not supply that completion. The first-derivative check above gives a concrete reason not to spend effort varying independent regular noise alone under fresh-start assumptions.

Consensus surfaced [Piccione's July 2026 preprint](https://arxiv.org/html/2607.08955v1). It describes a different event-based construction and stresses that initial system–auxiliary correlations cannot generally be discarded at short times. Its stated effective results apply well beyond the memory timescale. This is relevant prior art, not evidence that the SUV problem is solved or that initial correlations automatically solve it.

Dec 2026 sourcing pass: the §1 table's Piccione pinpoints were checked against the full text (arXiv:2607.08955v1) and all stand — Eq. 13 defines the χ₀ initial-correlation object; §VI is "Flash Probabilities"; §VII is "Discussions and Conclusions"; Eq. 59 sits in §VII with the Markovian-limit discussion after it. The "finite-duration auxiliary interactions" are the τ_C collapse-point–qubit interactions of §II; the "initial correlations" are the generally entangled σ₀ of matter and future collapse-point qubits (§III). The gloss stands; no withdrawal.

## 5. Next research gate

The next admissible theoretical proposal must specify a physical preparation and joint evolution for device plus memory, including what is a real event and how a later intervention is represented. It must handle arbitrary entangled inputs and compare distant outcome probabilities between allowed local choices. Merely specifying an initial marginal quantum state or separately correct single-time distributions is insufficient.

Before investing in a construction, identify a precise feature that is absent from the established Gaussian/history-transformation and auxiliary-event approaches, with a measurable consequence. No such feature is established here. Do not present the first-derivative check, generic feedback, initial correlations, or a bath embedding as newly discovered physics.

## Search provenance

Consensus was callable and used this turn. Searches covered SUV finite-correlation/no-signaling models, non-Markovian trajectory consistency, and initial state-independent drift. Three relevant records were fetched before use, including Tilloy–Wiseman and Piccione. Public primary full texts were checked alongside the connector; metadata dates were not treated as publication dates automatically. One concurrently attempted Consensus query was rate-limited; a subsequent sequential query succeeded. Searches are targeted, not exhaustive, and lack of a hit is not proof of novelty.

The original readable-selector theorem and earlier detector benchmarks were not re-audited in this note.

## 6. Follow-up: preparation correlations and a local flip

### Literature decision

Preparation-dependent dynamics is established physics. Modi's [operational framework](https://arxiv.org/abs/1011.6138), published in Scientific Reports 2, 581 (2012), takes preparation operations as inputs. Ringbauer et al. [experimentally characterized initially correlated dynamics](https://doi.org/10.1103/PhysRevLett.114.090402) in 2015 using a photonic system and simulated environment; Consensus supplied this record and it was fetched. Its indexed 2014 date is not the journal publication date.

Pollock et al., [Physical Review A 97, 012127 (2018)](https://arxiv.org/html/1512.00589v3), extend this to sequences of interventions through a process tensor. Theorem 2 gives an environment representation under the stated linearity, complete-positivity, and containment assumptions. This is a benchmark within its assumptions, not a proof that all possible successor theories of quantum mechanics must obey them.

Their companion [Operational Markov Condition](https://arxiv.org/pdf/1801.09811) uses measurement and re-preparation to test memory. Observing a dependence on earlier preparation after a reset would therefore not, by itself, identify objective collapse or a new force. We will not simulate that generic test as a discovery experiment.

### Conditional rejection of a proposed repair

Candidate repair: retain the two-state equation of section 2, but choose the initial noise law as a function of the initially prepared p. For G nonzero, cancellation of the initial distant population drift requires

\[
m(p)=-\frac{J}{G}(2p-1).
\]

We now test this proposed repair against one additional intervention. This is an elementary consistency check, not an asserted novel theorem or an experiment.

Assume the same prepared joint state and noise law on every trial before Alice's choice. Allow an ideal local pulse X on A that exchanges the two eigenstates of the fixed collapse operator. The pulse leaves the noise variable and its distribution unchanged; the same collapse equation then applies. Bob's readout convention remains fixed. No pulse is applied to B. A physical pulse realization and its influence on a real noise source have not been established.

Without the pulse, Bob's probability of 0 has zero initial derivative by the proposed tuning. With the pulse, the state is

\[
\sqrt p\,|-\rangle_A|0\rangle_B+
\sqrt{1-p}\,|+\rangle_A|1\rangle_B.
\]

The new plus-branch population is q=1-p, but the noise mean is still m(p), rather than the retuned value m(1-p). Substitution into the same equation gives

\[
\dot{\mathbb E q}(0)
=4p(1-p)[J(1-2p)+Gm(p)]
=-8Jp(1-p)(2p-1).
\]

Bob's probability of 0 is now \(1-\mathbb E q\), so its initial derivative is

\[
\dot P_B(0\mid X)=8Jp(1-p)(2p-1),
\qquad \dot P_B(0\mid I)=0.
\]

For p=3/4, the difference in the two derivatives is 3J/4. Both choices start with exactly the same Bob marginal. Thus the initial-mean repair fails this allowed-operation comparison under the stated assumptions. Passing one initial-state test was insufficient.

This result concerns the proposed frozen preparation law, not arbitrary initial correlations in other models. It does not show that nature allows signaling. It shows that this combination of hypothetical dynamics and operational assumptions does. Finite pulse duration, noise disturbed by the pulse, a changing collapse basis, or changes in the deterministic response invalidate the simple comparison and must be modeled explicitly. In particular, an ideal swap of macroscopic pointer alternatives cannot be assumed experimentally available.

### Consequence for the next construction

The two rejected shortcuts are now explicit: changing only the autonomous noise law, and adjusting only its initial mean. A continuation must supply one evolution rule for the system, noise or memory, and controls. It must derive the response to pulses and preparation, instead of assigning a fresh favorable noise distribution after every choice.

A precise candidate question remains: can a physical order-parameter model generate that response while preserving outcome selection and distant statistics for its allowed interventions, and does it have an observable consequence absent from existing collapse and environment models? No construction satisfying that question has been supplied or established novel here. Generic memory, feedback, and preparation dependence remain prior art. The next work should target this missing dynamical response, not scan noise spectra or claim a generic memory experiment is a measurement-problem test.
