# Lit survey D: what the two-mass gravity-mediated entanglement (BMV / GIE / GME) test proves, by definition of "classical"

Survey date: 2026-12-02.

**How this was sourced.** Every arXiv ID was checked against the arXiv API (title, authors, journal-ref). Full PDFs were downloaded from arxiv.org/pdf/<id> and converted to text with `pdftotext`. All quotes below were copied from that extracted text. Page numbers are PDF pages of the arXiv version named; section numbers are given where the paper has them.

- Short PRL-style papers have no section numbers, so only the page is given.
- Math symbols the PDF-to-text step dropped are marked [sym].
- Spelling errors in the originals are kept (e.g. BMV's "Operatons").
- "Full text" means the full arXiv PDF was read for the passages cited. It does not mean every page was studied.

**ID / metadata corrections to the brief**
- Kent & Pitalúa-García is **arXiv:2109.02616**. The ID in the brief, 2109.09813, is an unrelated power-systems paper.
- Fragkos–Kopp–Pikovski's actual title is "On inference of **quantization** from gravitationally induced entanglement" (arXiv:2206.00558, AVS Quantum Sci. 4, 045601 (2022)).
- Lami–Pedernales–Plenio's title is "Testing the **quantum nature** of gravity without entanglement" (arXiv:2302.03075, PRX 14, 021022 (2024)).
- Christodoulou et al. is arXiv:2202.03368. The arXiv record carries **no journal-ref**. "PRL 130, 100202 (2023)" comes from the brief and was not confirmed here.
- Anastopoulos & Hu, arXiv:1804.11315: **v2 was removed by arXiv administrators**. The arXiv comment reads: "This version has been removed by arXiv administrators because the submission contained work over which the submitters do not have copyright". v1 is still downloadable and was read.
- Oppenheim et al., Nat. Commun. 14, 7910 (2023) = arXiv:2203.01982. Only **v1 (Mar 2022)** is on arXiv. The published Nat. Commun. text was not fetched and may differ.
- Ma et al. "Limits on inference of gravitational entanglement" = arXiv:2111.00936, PRR 4, 013024 (2022). It analyses the Carney–Müller–Taylor **atom–oscillator** scheme, not the two-mass BMV scheme.
- Hidaka, Iso, Shimada = arXiv:2205.08403 ("Complementarity and causal propagation of decoherence by measurement in relativistic quantum field theories"). The record has no journal-ref.
- **Could not source:**
  - a 2021 Anastopoulos & Hu paper titled "Gravitational entanglement and the quantum nature of gravity" (arXiv author+title search found none);
  - "Hanif, Das, Bose et al. 2024" (not searched further, because the brief was too vague to verify).
- **2025–2026 papers found and read** (all full text unless noted):
  - Trillo & Navascués, arXiv:2411.02287, PRD 111, L121101 (2025).
  - Aziz & Howl, "Classical theories of gravity produce entanglement", arXiv:2510.19714 (v3, 1 Jul 2026). Nature 646, 813–817 (2025), per the reference lists of the two replies below.
  - Marletto & Vedral, arXiv:2510.19969 (reply to Aziz & Howl).
  - Marletto, Oppenheim, Vedral & Wilson, arXiv:2511.07348 (reply to Aziz & Howl).
  - Di Biagio, Howl, Brukner, Rovelli & Christodoulou, "Circuit locality from relativistic locality in scalar field mediated entanglement", arXiv:2305.05645 (v4; PDF footer says "Accepted in Quantum 2026-03-03").
- **Cited in the papers above but NOT fetched by me (so nothing here is quoted from them):**
  - Marletto & Vedral, Rev. Mod. Phys. 97, 015006 (2025);
  - Diósi, arXiv:2511.00852;
  - Oppenheim & Weller-Davies, arXiv:2302.07283;
  - Weller-Davies, Nature 646, 809 (2025) (News & Views).

---

## 1. Bose, Mazumdar, Morley, Ulbricht, Toroš, Paternostro, Geraci, Barker, Kim, Milburn — "A Spin Entanglement Witness for Quantum Gravity", PRL 119, 240401 (2017), arXiv:1707.06050 (full text, v1)

**(a) Definition of classical mediator.** There is no formal definition. "Classical" is operationalised as "can only supply a classical-communication channel" in the LOCC sense (p. 2):
> "any external fields (including the gravitational fields of other masses) acting on the test masses can only make local operations (LO) on their states, while a classical gravitational field propagating between the masses can only give a classical communication (CC) channel between them. These LOCC processes cannot entangle the states of the masses."

**(b) Locality / mediation assumption** (p. 2):
> "Our proposal relies on a simple assumption: the gravitational interaction between two masses is mediated by a gravitational field (in other words, it is not a direct interaction-at-a-distance). Once we make this assumption, we use a central principle of quantum information theory: entanglement between two systems cannot be created by Local Operatons and Classical Communication (LOCC)"

Implicitly, the LOCC theorem is a quantum-theory result, so the field is treated inside quantum theory. Marletto & Vedral 2017 and 2020 point this out explicitly (see §2).

**(c) What observed entanglement proves** (p. 2):
> "Thus it immediately follows that if the mutual gravitational interaction entangles the state of two masses, then the mediating gravitational field is necessarily quantum mechanical in nature."

Also, p. 2: "Witnessing this entanglement between the spatial states of the masses then suffices to prove that a quantum field must have mediated the entanglement between them as a classical field cannot entangle the states of spatially separated objects."

The abstract adds that the entanglement "is shown to certify the presence of non-zero off-diagonal terms in the coherent state basis" of the field modes. That is a claim made within linearised quantum gravity.

**(d) Loopholes admitted.** The only loophole is the assumption stated in (b): mediation rather than direct interaction-at-a-distance. Non-gravitational couplings (Casimir–Polder) are handled experimentally through the separation distance. I found no further foundational caveat in the text.

---

## 2. Marletto & Vedral — "Gravitationally-induced entanglement between two massive particles is sufficient evidence of quantum effects in gravity", PRL 119, 240402 (2017), arXiv:1707.06036 (full text, v2)

**(a) Definition of "classical"** (p. 2):
> "Suppose that C is "classical", by which we mean that C has only a single observable T. This notion of classicality is information-theoretic [21, 22] and sharply differs from other existing ones – e.g. the field being in a coherent state, or its being a decoherent channel [28]."

The converse notion, also p. 2: "This is precisely what one means by the field being "quantum": it must have at least two noncommuting observables."

The proof itself uses density operators, with C a bit: "the most general form of a state of Qi ⊗ C is ρ = 1/4 (I + r·q(i) + s_z q_z(C) + t·q(i) q_z(C))". The text calls this state "separable".

**(b) Locality assumption** (p. 2):
> "The only assumption here is that the interactions must be local – namely, there cannot be any action at a distance between Q1 and Q2 – and that Q1 interacts with C only, and so does Q2."

Also, p. 2–3: "It is of course always possible to generate entanglement between Q1 and Q2 by using a classical system C as the control of a controlled unitary on Q1 Q2 … However, generating that entangled state would require Q1 and Q2 to interact directly with one another, which violates our locality assumption."

They explicitly decline to rely on the LOCC theorem (p. 3): "it would not be possible to apply, in this context, well-known results of quantum information theory, such as the fact that Local Operations and Classical Communication cannot increase the entanglement … This is because those results assume that all the systems involved obey quantum theory."

**(c) What observed entanglement proves** (p. 2):
> "if Q1 and Q2 are found in an entangled state and if that entanglement has been mediated by the interaction with C, C must have itself at least another observable complementary to T."

For gravity (p. 3): "the entanglement between Q1 Q2 is an indirect witness of non-classicality of gravity – i.e., of the non-commutativity of the observables on the gravitational field."

**(d) Loopholes admitted.**
- Closed timelike curves (p. 3): "Note that we have, for present purposes, ignored the possibility of using non-local features of the geometry of spacetime, such as closed time-like curves [24]. It is not excluded that by allowing such features one might be able to establish entanglement nonetheless via local interactions with C."
- Non-gravitational interactions (p. 4): "There could be other sources of interaction between the masses that would lead to entanglement – for example the Van der Waals forces or other electromagnetic interactions. If they were much stronger than gravity, we could not conclude anything about the quantisation of gravity."

---

## 2b. Marletto & Vedral — "Witnessing non-classicality beyond quantum theory", PRD 102, 086012 (2020), arXiv:2003.07974 (full text, v3)

**(a) Definitions** (constructor theory of information, pp. 3–4):
- *Information medium*: "a substrate with a set of attributes X, called information variable, with the property that" copying (eq. 4) and permutation (eq. 5) tasks are possible.
- *Superinformation medium* (p. 4): "an information medium with at least two information observables, X and Z, such that their union is not an information variable."
- *Non-classical* (p. 4): "By a substrate being non-classical we shall mean an information medium M, with maximal information observable T, that has a variable V, disjoint from T and with the same cardinality as T, with these properties:"
  1. "There exists a superinformation medium S1 and a distinguishable variable E = {ej} of the joint substrate S1 ⊕ M, whose attributes ej = {(sj, vj)} are sets of ordered pairs of states, where vj is a state belonging to some attribute in V and sj is a state of S1;"
  2. "The union of V with T is not a distinguishable variable;"
  3. "The task of distinguishing the variable E = {ej} is possible by measuring incompatible observables of a composite superinformation medium including S1, but impossible by measuring observables of S1 only."
- The informal gloss (p. 1): "By non-classical we mean, informally, that the mediator M must have at least two variables that cannot be measured to arbitrarily high accuracy simultaneously (i.e. by the same measuring system)."
- So "classical" here means an information medium with only a single maximal information observable T, and none of the additional variable V above.

**(b) Locality / mediation assumption** (p. 3):
> "Principle 1. Locality. The state of a substrate is a description of it that satisfies two properties: 1) Any attribute of a substrate, at any given time t, is a fixed function of the substrate's state; 2) Any state of a composite substrate S1 ⊕ S2 is an ordered pair of states (s1, s2) of S1 and S2, with the property that if a task is performed on S1 only, then the state of the substrate S2 is not changed thereby."

Further assumptions:
- Principle 2, interoperability (p. 3).
- QA and QB are qubits (superinformation media).
- The same constructor implements the measure task T_M and the entangling task T_E (p. 5).
- "we assume that TE is performed without QA and QB interacting directly. By the Principle of Locality, it must be performed in at least two steps; the first only involving QA and M, the second only M and QB." (p. 5)

**(c) Theorem / what observed entanglement proves** (p. 4):
> "Theorem 1. If M can entangle QA and QB, by locally interacting with each, then M is non-classical."

Scope claim (p. 6): "It ensures that if entanglement is observed, then all classical models for gravity, obeying our general principles, are ruled out."

They also claim (p. 6): "collapse models, which would predict M to be in a statistical mixture of the observable T, are incompatible with observing entanglement."

**(d) Caveats admitted.**
- Non-classical is weaker than quantum. Page 6: "Note also that M, although capable of working as a faithful channel for creating entanglement between the two qubits, may not have the full repertoire of operations such as preparation and measurement as a superinformation medium, let alone as a qubit."
- Locality principle (p. 6): "The principle of locality in the form discussed here is also satisfied by both quantum theory and general relativity." Note that its quantum-theory version uses Heisenberg-picture "q-numbered" descriptors, not density operators (p. 3).

## 2c. Marletto & Vedral 2025 reply — "Classical Gravity Cannot Mediate Entanglement by Local Means", arXiv:2510.19969 (full text, v1, 2 pp.)

- **Reaffirmed criterion** (p. 1): the Aziz–Howl model "violat[es] one of the conditions of the GIE protocol"; their Hamiltonian "permits a non-local, direct interaction between the masses". It "does not constitute a counterexample … because it violates the no-direct-interaction rule of the GIE protocol."
- **Key technical point** (p. 1): a local field Hamiltonian H = ω a†a + κ n1(a + a†) + κ n2(a + a†) is diagonalised by a shift ("a → a + (κ/ω)(n1+n2)" [sym]). This yields a direct n1·n2 term. "We have produced a non-local Hamiltonian (2), coupling the two masses directly, out of a local one (1) by applying a non-local diagonalizing transformation".
- **Informal definition used** (p. 1–2): "a classical field (by definition of being classical) cannot be perturbed quantum mechanically in two different locations … if locality is to be satisfied."
- **Conclusion** (p. 2): "Being able to observe entanglement between two masses mediated locally through gravity is a witness of the quantum nature of the gravitational field".

## 2d. Marletto, Oppenheim, Vedral & Wilson — "Classical gravity cannot mediate entanglement", arXiv:2511.07348 (full text, v1)

- **Definition of "mediate" (sharpened)** (p. 3): "Indeed one can always engineer models where a classical field manipulates interacting quantum systems into becoming entangled. … In such cases, the classical system does not mediate the entanglement."
- **Conclusion** (p. 4): "Moreover, any cnumbered field (including classical gravity) that modulates the interaction does not mediate the entanglement. Detecting GME therefore remains an unambiguous witness of quantum effects in gravity."
- **On consistent classical–quantum dynamics** (p. 4): "the most general consistent form of quantum fields interacting with classical fields has been derived10–12, and explicitly shown to not generate entanglement via the classical field13." Reference 13 is Oppenheim & Weller-Davies, arXiv:2302.07283, which I did not fetch.
- **Loophole admitted** (p. 4): "the fact that classical fields do not mediate entanglement does not preclude the generation of entanglement through other quantum mechanisms, including exotic ones such as via correlated environmental noise which appear in decoherence models16;17". Reference 17 is Trillo & Navascués.
- **Ambiguity admitted** (p. 3): "the question of whether the "classical Newtonian interaction" can generate entanglement is an ambiguous one, which explains why it is so contested. When it arises from a classical theory of gravity it cannot generate entanglement."

---

## 3. Galley, Giacomini & Selby — "A no-go theorem on the nature of the gravitational field beyond quantum theory", Quantum 6, 779 (2022), arXiv:2012.01441 (full text, v7)

**(a) Definition of classical** (§2, p. 3):
> "Definition 1 (Classicality). A system is classical if 1. the state space is a simplex, i.e., the space of probability distributions {p(x), x ∈ X}, with X being the sample space; 2. the effect space is a hypercube, given by the functions X → [0, 1]. Together with 1. these form the kinematics of the classical system. 3. it composes with the standard tensor product rule with other systems (composition)."

The property the proof uses (§2, p. 3): classical systems "admit of a resolution of the identity transformation". That is "a consequence of the fact that classical systems can (at least in principle) be characterised by non-disturbing measurements."

**(b) Mediation / locality assumption** (§3, p. 5):
> "Condition 2. In condition 2, by mediator we mean that A and B do not interact directly, but only via G. In a circuit diagram notation this means that the circuit decomposes into a sequence of transformations on AG and BG."

- The field may be split into G_A, G_B, G_R, which are local to A, local to B, and remainder respectively (eq. 2).
- Spacelike separation (p. 5): "the theorem does not require that A and B are space-like separated, since it requires only that G mediates the interaction. However, a concrete experimental test of the theorem would require the local operations on A and B to be performed at space-like distances to enforce and verify Condition 2."
- Initial conditions (Theorem 1, p. 4): A, B "initially in a separable state", G "in a product state", and "A and B only interact gravitationally".

**(c) Theorem / conclusion** (§3, p. 4):
> "Theorem 1. … Then the following statements are incompatible: 1. The gravitational field G is able to generate entanglement; 2. A and B interact via the mediator G; 3. G is classical."

- Rephrased in App. A: "Theorem 2 (Rephrased). In any GPT, interactions between any two systems, A and B, which are mediated by classical systems, G, cannot generate entanglement."
- Discussion (§5, p. 8): "if gravity-induced entanglement between two masses is detected in an interferometric experiment, then either gravity is not a mediator of the interaction or it has to be non-classical. We have also shown that non-classicality of gravity does not necessarily imply that it is quantum".

**(d) Loopholes / violations admitted.**
- Violating condition 2 (p. 5): "Notice that the violation of Condition 2 allows the interaction to be a direct interaction between A and B. … the treatment of the gravitational field is operationally indistinguishable from the direct interaction between A and B, unless one performs measurements directly on G (which we assume is not possible)."
- Schrödinger–Newton (§4, p. 7): "a GPT corresponding to the Schrödinger-Newton equation violates condition 2 of our no-go theorem."
- Initial state (p. 5): "We make the assumption that our particles are initially in a product state".

## 3b. Galley, Giacomini & Selby — "Any consistent coupling between classical gravity and quantum matter is fundamentally irreversible", Quantum 7, 1142 (2023), arXiv:2301.10261 (full text, v2)

This paper does not concern two masses. It concerns one matter system S coupled to G, and supplies the converse-side constraint.

**(a) Definition of classical** (§2, p. 3):
> "Definition 3 (Finite dimensional classical system). A classical system of dimension n has a state space given by an n-vertex simplex Δn with associated vector space V = R^{n+1}. Effects belong to the hypercube of [0, 1]-valued linear functionals in V = R^{n+1} and transformations are given by stochastic linear maps. Classical systems compose with all other systems (both classical and non-classical) via the tensor product."

Matter-side definition, Definition 5: "A fully nonclassical GPT system S is one that is irreducible." The paper glosses this as "there do not exist any non-disturbing measurements for the system".

**(b) Assumptions**:
- reversibility (Def. 1, an invertible linear map I on the joint state space);
- information flow S→G (Def. 2: "this is equivalent to saying there is signalling from 1 to 2").

**(c) Theorem** (§3, p. 4):
> "Theorem 1. Given two GPT systems S and G which interact via some interaction I then at least one of the following conditions must be violated: (i) The system S is fully non-classical (Def. 5) (ii) The interaction I is reversible (Def. 1) (iii) There is information flow from system S to system G (Def. 2) (iv) G is classical (Def. 3)"

Consequence (§4, p. 7): "Hence, a theory in which classical general relativity holds and matter is quantum necessarily needs to break the principle of reversibility."

**(d) Caveats.**
- "Theorem 1 is not normative and gives no reason to prefer rejecting one assumption over another." (§4, p. 6)
- "Formally, the theorem holds for finite-dimensional systems." (§1, p. 2)
- "if one accepts super-selected quantum matter one can preserve both reversibility and classicality of the gravitational field." (§4)

---

## 4. Critiques and clarifications, 2018–2026

### 4.1 Anastopoulos & Hu — Comment on BMV and MV, arXiv:1804.11315 (full text of **v1**; v2 was withdrawn by arXiv administrators, see top)

- **(a) Definition / objection.** They do not define a classical mediator. Their argument is that the relevant degrees of freedom are not physical (p. 1): "The relevant gravitational dofs in the proposed experiments are pure gauge, with no physical content, either classical or quantum."
- **(b) Locality.** They deny that the Newtonian interaction is mediated by dynamical degrees of freedom (p. 1): "the gravitational interaction is determined by the scalar constraint of General Relativity (GR), and not by a dynamical equation for physical degrees of freedom (dof)."
- **(c) What entanglement proves** (p. 1): "entanglement generated by the quantized Newtonian term is agnostic to the nature of the gravitational true dofs, classical or quantum, (i.e., to the existence of gravitons)." Also: "The proposed experiment can test such AQTs versus the standard constraint analysis of gravity … But they cannot demonstrate the quantum nature of gravity." (AQTs = alternative quantum theories.)
- **(d) Analogy offered** (p. 1): "Suppose we prepare a bipartite system that consists of two spatially-separated charge distributions. Then, the Coulomb term alone generates entanglement between the two components, irrespective of whether the EM-wave dofs have been quantized or not."

### 4.2 Christodoulou, Di Biagio, Aspelmeyer, Brukner, Rovelli & Howl — "Locally mediated entanglement in linearised quantum gravity", arXiv:2202.03368 (full text, v2; journal-ref not on arXiv)

- **(a) Definition.** They summarise the information-theoretic framing without redefining "classical" (p. 1): "a general quantum information argument has been invoked to argue that GIE would rule out the possibility that the gravitational field is a local, classical field … observing GIE certifies that gravity cannot be described by classical physics: either the interaction is nonlocal, or it is non-classical."
- **(b) Locality.** They use relativistic (Lorentz-invariant) locality, made manifest through a path integral. The phases are "on-shell actions … This provides an explicitly Lorentz invariant, hence spacetime local, and gauge invariant description of GIE." (p. 2)
- **(c) What entanglement proves, within linearised quantum gravity** (p. 2): "the effect is due to a genuinely quantum feature of the gravitational field: the possibility to be in a quantum superposition of distinct semiclassical configurations." They also propose observing *retarded* entanglement, which "cannot be explained by an instantaneous interaction" (abstract).
- **(d) Caveat.** The result is derived *assuming* linearised quantum GR. Footnote 1 (p. 1): "Some investigations of the black hole information paradox hypothesize that the ultraviolet sector of quantum gravity may have important low-energy implications, including generating longdistance entanglement … We doubt this possibility is relevant … but we do not address this question further." The retarded-entanglement test "is for the moment a gedanken experiment for gravity".

### 4.3 Martín-Martínez & Perche — "What gravity mediated entanglement can really tell us about quantum gravity", PRD 108, L101702 (2023), arXiv:2208.09489 (full text, v5)

- **(a) Two notions of locality** (p. 4): "The first notion comes from the description of spacetime and is deeply linked with causality. It states operations happen at events in spacetime, and do not affect other events which are causally disconnected from them. We will call this notion event locality. The second notion of locality comes from quantum mechanics, and states that operations that independently affect two quantum systems must be separable. We call this notion system locality".
- **Their "classical" model** (p. 3): a "quantum-controlled classical" field, in which each branch carries a retarded classical field. They write: "a quantum-controlled classical field is certainly not itself a quantum field." Also: "establishing a quantum channel cannot be taken as proof that gravity has quantum degrees of freedom".
- **(b) Critique of the mediation assumption** (p. 4): "the assumption that the gravitational interaction is implemented through system-local operations is not based on first principles. It is reasonable to demand that gravity must satisfy event locality to prevent action-at-a-distance, but it is not unthinkable to consider that it may not necessarily be system-local since this notion is operational rather than fundamental."
- **(c) What entanglement proves** (Conclusions, p. 5): "If the experiment is implemented for long times, classical gravity mediates entanglement between the masses. This can give us information about how gravity couple to quantum systems, but may not be argued as proof of existence of local quantum degrees of freedom of the gravitational field." Also (p. 4): BMV "cannot directly witness quantum degrees of freedom of gravity, unless one also assumes the existence of local gravitational mediators."
- **(d) Proposed fix.** Use interaction times of order the light-crossing time. For the BMV parameters they report the imaginary (commutator) part exceeds the real (Hadamard) part by a factor of about 10^14 (p. 3–4).

### 4.4 Kent & Pitalúa-García — "Testing the nonclassicality of spacetime: what can we learn from Bell–Bose et al.-Marletto-Vedral experiments?", PRD 104, 126030 (2021), arXiv:2109.02616 (full text, v3)

- **(a) Definition.** "Classical" here means a local hidden-variable theory (LHVT) for gravity. Abstract: "local hidden variable theories (LHVTs) can simulate the entangled correlations."
- **(b) Assumption.** Their focus is whether entanglement was actually generated, not the mediator (p. 2): "There is clearly a logical loophole in this inference, since we know that local hidden variable theories can simulate arbitrary entangled correlations in any experiment – such as the BMV proposals – that does not involve measurements in spacelike separated wings."
- **(c) What a BBMV test would prove** (p. 3): "observing correlations approximately consistent with CHSH measurements on a quantum singlet, and so violating the CHSH inequality, in our BBMV experiment would imply (modulo any remaining loopholes) that the correlations obtained cannot be explained by locally causal hidden variable models".
- **(d) Loopholes** (p. 3–4): locality, collapse-locality ("measurement events occur only when their outcomes leave a record in the gravitational field"), and freedom-of-choice. They see "less motivation for closing the detector efficiency loophole".

### 4.5 Danielson, Satishchandran & Wald — "Gravitationally Mediated Entanglement: Newtonian Field vs. Gravitons", PRD 105, 086001 (2022), arXiv:2112.10798 (full text, v3)

- **(a, b)** There is no classical-mediator definition. They analyse the Belenchia et al. / Mari et al. gedankenexperiment in QFT (linearised quantum gravity is assumed).
- **(c) Conclusion** (p. 2): "entanglement mediated by a Newtonian field is not fully distinguishable from entanglement with gravitons and, hence, that the experimental discovery of entanglement by a Newtonian field may be viewed as evidence for existence of the graviton as a fundamental particle of nature."
- **Key consistency argument** (§5, p. 9): "suppose that (i) fails, i.e., Alice's particle does not emit entangling gravitons, but suppose that (ii) holds … It follows that if it decohered in the presence of Bob we would have a violation of causality, whereas if it did not decohere in the presence of Bob we would have a violation of complementarity. Thus, it is not consistent for (i) to fail but (ii) to hold."
- **(d) Caveat.** The wording is hedged: "suggests", "may be viewed". The result holds "under the protocols of the gedankenexperiment" (abstract).

### 4.6 Fragkos, Kopp & Pikovski — "On inference of quantization from gravitationally induced entanglement", AVS Quantum Sci. 4, 045601 (2022), arXiv:2206.00558 (full text, v2)

- **(a, b) Locality as ontology choice** (abstract): "even within relativistic physics, entanglement generation can equally be described in terms of mediators or in terms of non-local processes – relativity does not dictate a local channel." In the Lorentz gauge (p. 5): "the LOCC argument therefore implies that entanglement is created by quantized mediators, since locality is pre-assumed". In the Coulomb gauge or absorber theory, the LOCC argument "does not apply".
- **(c) What entanglement proves** (Conclusions, p. 17): "no conclusion can be drawn about mediators unless the locality condition is additionally imposed. … The experiment nevertheless probes quantum aspects of gravity independently of the LOCC argument, as it involves superpositions of gravitational source masses, demonstrating the creation of superpositions of the Newtonian gravitational field. … If locality is elevated to a fundamental assumption, then LOCC indeed predicts the existence of quantized mediators if GIE is witnessed."
- **(d)** Also (p. 2): "By definition, if entanglement is observed in the experiment, then this demonstrates a non-LOCC type channel." They also argue that cosmological observations already show quantum states coherently sourcing Newtonian fields.

### 4.7 Ma, Guff, Morley, Pikovski & Kim — "Limits on inference of gravitational entanglement", PRR 4, 013024 (2022), arXiv:2111.00936 (full text, v2)

- **Scope.** This is the atom-interferometer + oscillator scheme of Carney et al., not two masses.
- **(a)** "Classical" is modelled as a random unitary channel (Conclusions, p. 7): "a random unitary channel represents the time evolution of a quantum system under the influence of classical systems containing classical uncertainties".
- **(c)** The visibility collapse and revival "cannot be considered good signatures of entanglement generation".
- **(d)** p. 7: "Our results do not contradict the claims of Ref. [17] since the models we present do not satisfy the conditions on the dynamics under which entanglement can be inferred."

### 4.8 Döner & Großardt — "Is gravitational entanglement evidence for the quantization of spacetime?", Found. Phys. 52, 101 (2022), arXiv:2205.00939 (full text, v1)

- **(a) "Classical" = LOCC** (abstract): "In the language of quantum information, a non-quantum gravitational force would be modeled by local operations with classical communication (LOCC)". They build a de Broglie–Bohm-sourced classical-spacetime model that "results in entanglement and thereby provides an explicit counterexample to the claim that only a quantized gravitational field possesses this capability."
- **(b, d) Where the locality assumption fails** (§5, p. 19), quoting MV's locality assumption: "The mediator of the gravitational interaction is spacetime curvature, with which the wave function interacts entirely locally via the Newtonian potential … There is, however, a different nonlocal element in our models … which is the dependence of the source of spacetime curvature not only on the local value of the wave function … but also on the Bohmian trajectories."
- They also say (p. 19): "the conclusion from our discussion here is not that any of the theorems … are incorrect. Rather our models show that … the assumptions underlying these theorems could be too constraining." The models are non-relativistic. The authors note difficulties for a relativistic version.

### 4.9 Hidaka, Iso & Shimada — arXiv:2205.08403 (full text fetched; only the abstract and introduction are used here)

They give a QFT analysis of a modified Mari et al. gedankenexperiment, with a massive scalar field standing in for gravity. Abstract: "decoherence due to the presence of a detector propagates with the speed of light in terms of a retarded Green's function … The quantum nature of fields, such as quantum fluctuations or emission of gravitons expressed in terms of the Keldysh Green's function also play important roles". There is no classical-mediator definition, and nothing here bears on the BMV inference beyond supporting the Danielson–Satishchandran–Wald / Belenchia line.

### 4.10 Lami, Pedernales & Plenio — "Testing the quantum nature of gravity without entanglement", PRX 14, 021022 (2024), arXiv:2302.03075 (full text, v3)

- **(a) Definition of classical, by stipulation** (§I, p. 2): "Note that here we have implicitly assumed a very specific meaning for the term classical gravity, namely, any gravitational interaction between quantum objects that can be effectively described by LOCC operations. This, in turn, also sets the meaning of the term quantum gravity as any gravitational interaction that cannot be described by LOCC operations. This delineation, which is a matter of choice, establishes the nomenclature we will adhere to for the remainder of this article."
- **(b) Locality** (p. 2): "If the gravitational interaction -assumed to be local -were to be mediated by a classical field, the time evolution operator it could induce on the system would necessarily … be representable as a sequence of local operations assisted by classical communication (LOCC)".
- **(c) Implication for BMV.** Entanglement generation is only one consequence of non-LOCC dynamics. "the set of non-entangling operations is much larger than that of LOCCs". Violating their LOCC inequality certifies the evolution "cannot be LOCC, i.e. it cannot be explained by introducing a mediator which is a local classical field."
- **(d) Loopholes** (§V, p. 23): the conclusion is either "(A) either gravity somehow `knows' the initial state of the system … or (B) the dynamical map … cannot be described by LOCC operations alone." Also: "the experiment we have described, as it stands, cannot exclude a sort of super-deterministic explanation … In other words, our LOCC inequalities have loopholes, in the same way as Bell inequalities do."

### 4.11 Oppenheim, Sparaciari, Šoda & Weller-Davies — "Gravitationally induced decoherence vs space-time diffusion", Nat. Commun. 14, 7910 (2023), arXiv:2203.01982 (full text of arXiv **v1 only**)

- **(a) Classical** means the classical side of consistent (completely positive) classical–quantum (CQ) dynamics. Main result (abstract): "such hybrid dynamics necessarily results in decoherence of the quantum system, and a breakdown in predictability in the classical phase space", with a decoherence–diffusion trade-off.
- **(b, c) On BMV** (§VI Discussion, p. 14): "For these experiments, some theoretical assumptions are needed: one requires that it is only gravitons which travel between the two masses and mediate the creation of entanglement. If this is the case, then the onset of entanglement implies that gravity is not a classical field." Also: "(although other alternatives to quantum theory are possible [85])".
- **(d)** The v1 text I read does **not** contain an explicit statement that CQ gravity cannot entangle. That statement appears in Marletto–Oppenheim–Vedral–Wilson 2025 (§2d), which cites Oppenheim & Weller-Davies (arXiv:2302.07283, not fetched). I did not check whether the Nat. Commun. version added such a statement.

### 4.12 Trillo & Navascués — "The Diósi-Penrose model of classical gravity predicts gravitationally induced entanglement", PRD 111, L121101 (2025), arXiv:2411.02287 (full text, v2)

- **(a) Classical** means the DP model: "The DP model is a theory of gravity, whereby matter is regarded as quantum and gravity, as a classical field" (p. 2–3). It is built from continuous measurement of the smeared mass density, which then sources a classical field.
- **(b) The assumption attacked** (p. 2): "There is, however, a flaw in the reasoning above: the dynamics of models of classical gravity do not necessarily decompose into sequences of pair-wise interactions between each massive particle and a classical field. In fact, as we show next, the most famous theory of classical gravity violates this fundamental assumption."
- **(c) Conclusion** (abstract): "Our results therefore imply that GIE detection is not enough to validate quantum gravity." DP GIE requires separation below a cutoff d_c "proportional to the only free parameter of the DP model". It has a finite lifetime and is "an overdamped version of the entanglement predicted by linearized gravity" (p. 4–5), so it is distinguishable in principle.
- **(d)** p. 5: falsifying DP would not prove quantum gravity, since "there is a large set of classical-quantum candidate models that could [32, 33]" fit.

### 4.13 Aziz & Howl — "Classical theories of gravity produce entanglement", arXiv:2510.19714 (full text, v3, 1 Jul 2026); Nature 646, 813 (2025) per citing papers

- **(a, b) The assumption attacked** (§1, p. 1): "The theorems for entanglement evidencing quantum gravity rest on the assumption that theories of classical gravity can only involve local operations and exchanges of classical information." Also: "Assuming the LO part of LOCC on physical grounds, leaves the CC part. … here we argue that a classical gravity interaction can generate quantum communication, and thus entanglement. The arguments and theorems for classical gravity only operating as LOCC treat matter in standard quantum mechanics or generalized probabilistic extensions … matter obeys quantum field theory (QFT)".
- **(c) Claim.** A classical gravitational potential coupled to a quantum matter field yields entanglement via virtual matter propagators, which "scale differently to the considered quantum gravity effect" (abstract).
- **(d) Key concession in v3** (§6 Summary, p. 15): "Note that despite taking the non-relativistic gravity limit, the process that is being described can be considered local in the sense that it involves the local interaction of virtual particles with the localized real particle wavepackets. Since it is a quantum mediator that is entangling the objects, this process does not break previous theorems on how LOCC cannot create entanglement. Instead, we have taken a more general view of the gravitational interaction where it is not just the mediation of the gravitational field."
- Also (§6): "However, in near-future experiments like [4] this is unlikely to be issue."
- Rebuttals: §2c (Marletto & Vedral) and §2d (Marletto, Oppenheim, Vedral & Wilson).

### 4.14 Di Biagio, Howl, Brukner, Rovelli & Christodoulou — "Circuit locality from relativistic locality in scalar field mediated entanglement", arXiv:2305.05645 (full text, v4; accepted in Quantum 2026)

- **(a, b) Definitions** (p. 1): "Relativistic locality says that no causal influence can propagate faster than the speed of light". "Subsystem locality" means "information can propagate from a system A to system B either via direct interaction between A and B, or via a chain of successive interactions with some intermediary systems", articulated as "circuit locality".
- **Key observation** (p. 7): "The notion of locality at stake in these theorems is the quantum information notion of mediation, not that of relativistic locality".
- **(c) Result** (p. 2): for A and B "kept spatially separated, each in a quantum controlled superposition of semiclassically localised states, microcausality allows to write the evolution" as a product of field-only, field–A, and field–B unitaries (eq. 5). The paper reads this as "the particular form of the locality assumption in the LOCC theorems is indeed a property of a relativistic quantum field theory in the appropriate regime".
- **(d) Limits.**
  - The result is for a scalar field. "The next step would be to prove a similar result in linearised quantum gravity" (p. 7).
  - "In general, a relativistic quantum field theory will not give rise to circuits in with unitary gates embedded in regions of spacetime." (p. 7)
  - The Suzuki–Trotter decomposition alone "teaches us nothing" about the relation (p. 2).

---

## 5. Synthesis

- **Three distinct "classical" notions are in use, and they are not equivalent:**
  1. *QI/LOCC-classical*: the field is a classical channel inside quantum theory (BMV; LPP; Döner–Großardt; Trillo–Navascués; Aziz–Howl as the target).
  2. *Constructor-theoretic*: only one information observable, or no complementary variable V (MV 2017, MV 2020).
  3. *GPT*: simplex state space, hypercube effects, tensor composition, non-disturbing measurements (GGS 2022, GGS 2023).

  Under (2) and (3), "non-classical" is strictly weaker than "quantum". Both MV 2020 and GGS 2022 say so explicitly.
- **Every theorem requires a mediation (subsystem/circuit-locality) premise.** The critiques split into two groups:
  - Group A attacks that premise. Either it is not implied by relativistic/event locality (Martín-Martínez–Perche; Fragkos–Kopp–Pikovski), or the Newtonian sector is constraint/gauge (Anastopoulos–Hu), or real classical-gravity models (DP, Bohmian-sourced) are not pairwise-mediated (Trillo–Navascués; Döner–Großardt).
  - Group B defends it. Microcausality yields circuit locality for scalar fields (Di Biagio et al. 2023/2026), Lorentz-invariant linearised QG gives superposed field configurations (Christodoulou et al.), and causality plus complementarity tie Newtonian-field entanglement to gravitons (Danielson–Satishchandran–Wald).
- **The 2025 Aziz–Howl / Marletto–Vedral / MOVW exchange turns on what "mediate" means.** MOVW: "any cnumbered field … that modulates the interaction does not mediate the entanglement". The Aziz–Howl v3 Summary concedes "it is a quantum mediator that is entangling the objects, this process does not break previous theorems". On this reading the dispute is about whether the test *as performed* isolates gravitational mediation from matter-field propagation. It is not about whether the theorems are valid.
- **Separate loophole class: was entanglement actually generated?** Kent–Pitalúa-García (LHVTs, closed by a Bell test) and Ma et al. (random-unitary channels in the atom–oscillator variant).

## 6. Summary table

| Definition of "classical" mediator/system | Who uses it (paper, locus) | What two-mass entanglement proves under it | Admitted loopholes / failure modes |
|---|---|---|---|
| Field that can supply only a classical-communication (CC) channel; LOCC theorem applied inside quantum theory | Bose et al. 2017 (p. 2) | "the mediating gravitational field is necessarily quantum mechanical in nature" | Assumes mediation (no direct interaction-at-a-distance); Casimir–Polder controlled experimentally |
| System with "only a single observable T" (vs "at least two noncommuting observables") | Marletto–Vedral 2017 (p. 2) | Mediator "must have at least another observable complementary to T"; witness of "non-commutativity of the observables on the gravitational field" | Locality (no action at a distance; Q1–C, C–Q2 only); closed timelike curves ignored; strong non-gravitational forces |
| Information medium with a single maximal information observable T, lacking a variable V satisfying non-classicality conditions 1–3 (constructor theory) | Marletto–Vedral 2020 PRD (pp. 3–4, Thm 1) | M is "non-classical"; "all classical models for gravity, obeying our general principles, are ruled out"; collapse models excluded | Locality principle (Principle 1) and interoperability assumed; non-classical is weaker than quantum; qubit probes assumed |
| GPT: simplex states, hypercube effects, tensor composition (non-disturbing measurements exist) | Galley–Giacomini–Selby 2022 (Def. 1, Thm 1) | Entanglement + mediation + classical G are incompatible, so "either gravity is not a mediator … or it has to be non-classical" (not necessarily quantum) | Violating mediation (direct AB interaction) is operationally indistinguishable without measuring G; Schrödinger–Newton violates mediation; product initial state |
| GPT classical n-simplex with stochastic maps; matter "fully non-classical" = irreducible | Galley–Giacomini–Selby 2023 (Def. 3, Thm 1) | (Single-system result) classical G coupled to irreducible quantum matter with back-reaction must be irreversible | Finite-dimensional; superselected matter evades it; theorem "not normative" |
| "Classical gravity" := any interaction describable by LOCC (stipulated, "a matter of choice") | Lami–Pedernales–Plenio 2024 (§I) | Entanglement is one witness of non-LOCC; their LOCC inequality is a stronger, entanglement-free witness | Super-deterministic loophole (gravity "knows" the input state); locality assumed |
| Classical = LHVT reproducing correlations | Kent–Pitalúa-García 2021 | BMV witness alone does not exclude LHVTs; Bell violation after transfer to photons would | Locality, collapse-locality, freedom-of-choice loopholes of the Bell step |
| Quantum-controlled classical (retarded) field; event vs system locality distinguished | Martín-Martínez–Perche 2023 | Long-time BMV: "classical gravity mediates entanglement"; shows a quantum channel, not local quantum dofs, unless local mediators are assumed | Fix: interaction times near light-crossing time (Hadamard term); 10^-14 negativity sensitivity at BMV parameters |
| Not defined; Newtonian term = pure-gauge constraint | Anastopoulos–Hu 2018 (v1) | Entanglement is "agnostic" to whether true (TT) gravitational dofs are quantum; tests alternative quantum theories only | (Argument by analogy to the Coulomb term) |
| Gauge or ontology-dependent: Lorentz gauge (local mediators) vs Coulomb/absorber (non-local) | Fragkos–Kopp–Pikovski 2022 | Non-LOCC channel; superposed Newtonian fields; quantized mediators only "if locality is elevated to a fundamental assumption" | Locality is a choice, not mandated by relativity |
| Linearised quantum GR assumed; classical alternative = local classical field | Christodoulou et al. 2022/23 | GIE from "quantum superposition of distinct semiclassical configurations"; retarded entanglement would rule out instantaneous models | UV/black-hole-inspired non-local effects set aside; retarded test is gedanken for gravity |
| QFT gedankenexperiment (no classical definition) | Danielson–Satishchandran–Wald 2022 | Newtonian-field entanglement "may be viewed as evidence for existence of the graviton" (causality + complementarity) | Hedged ("suggests"); protocol-specific |
| Relativistic locality (microcausality) vs subsystem/circuit locality | Di Biagio et al. 2023/2026 | Microcausality implies the circuit-locality form needed by LOCC theorems (scalar field, localised-superposition regime) | Scalar field only; not yet linearised QG; QFT does not generally yield such circuits |
| Classical = Diósi–Penrose CQ model (continuous measurement sourcing a classical field) | Trillo–Navascués 2025 | DP gravity can produce GIE, so "GIE detection is not enough to validate quantum gravity"; distinguishable by d_c cutoff, finite lifetime, overdamped dynamics | Classical-gravity dynamics need not decompose into pairwise mass–field steps; other CQ models remain |
| Classical = Bohmian-trajectory-sourced classical curvature (LOCC-violating) | Döner–Großardt 2022 | Counterexample: classical spacetime model that entangles | Non-local dependence of the source on trajectories; non-relativistic only |
| Classical Newtonian potential + QFT matter (virtual matter propagators) | Aziz–Howl 2025/26 | Classical gravity interaction "can generate quantum communication, and thus entanglement"; v3 concedes "it is a quantum mediator that is entangling the objects" | Effect "unlikely to be issue" in near-term experiments like [4]; rebutted by MV 2025 and MOVW 2025 |
| c-number field that "modulates" an interaction does not "mediate"; consistent CQ dynamics | Marletto–Oppenheim–Vedral–Wilson 2025 | "Detecting GME therefore remains an unambiguous witness of quantum effects in gravity" | Entanglement via other quantum channels (e.g. correlated environmental noise, refs incl. Trillo–Navascués) not excluded |
| Classical oscillator / random unitary channel | Ma et al. 2022 (atom–oscillator, not two-mass) | Visibility collapse and revival does not by itself certify entanglement | Inference conditions of Carney et al. "very restrictive" |
| CQ (completely positive classical–quantum) dynamics | Oppenheim et al. 2023 (arXiv v1) | On BMV: entanglement implies gravity is not a classical field, provided "it is only gravitons which travel between the two masses" | "other alternatives to quantum theory are possible"; published version not checked |
