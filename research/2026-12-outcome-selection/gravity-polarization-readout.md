# Can gravity read a photon's linear polarization?

**Result.** In source-free Maxwell theory with a duality-invariant weak gravitational interaction, two perpendicular linear polarization tags formed from the same wavepacket induce identical gravitational records. This holds for each complete, adaptive gravity-only measurement history and for joint histories that also include a duality-invariant energy reading. A charged transducer can convert the tag into motion of matter that gravity can distinguish. The amount of discrimination in a bounded model is limited by a term that measures how strongly the transducer breaks the optical symmetry.

## 1. Which information reaches gravity?

Use units with \(c=1\). Take the source-free Maxwell field quantized on flat spacetime in the interaction picture, with the leading weak-field gravitational interaction \(\frac12\int h_{\mu\nu}:T_{\rm EM}^{\mu\nu}:\,d^3x\), up to the choice of sign convention. The photon is prepared independently of the gravitational field and probe. Use free modes and boundary conditions that preserve electric–magnetic duality. This is the usual source-free transformation of the electric and magnetic fields. [Agulló, del Río, and Navarro-Salas](https://doi.org/10.1103/PhysRevD.98.125001)

\[
\mathbf E'=\mathbf E\cos\theta+\mathbf B\sin\theta,\qquad
\mathbf B'=\mathbf B\cos\theta-\mathbf E\sin\theta.
\tag{1}
\]

The quadratic forms \(\mathbf E^2+\mathbf B^2\), \(\mathbf E\times\mathbf B\), and \(E_iE_j+B_iB_j\) all remain invariant. For field operators use symmetric products and normal order with the common duality-invariant vacuum. For the energy and stress terms the mixed products cancel. For momentum density the symmetric products with two electric or two magnetic fields cancel under the antisymmetric spatial contraction, and the surviving mixed terms have coefficient \(\cos^2\theta+\sin^2\theta\). Thus the full local stress tensor is invariant, including momentum and shear. A rate depending on the total energy alone would impose much less than this symmetry.

Write \(D_\theta=\exp[i\theta(N_+-N_-)]\) for the photon duality rotation in terms of the positive- and negative-helicity number operators. Equation (1) is the conjugation by \(D_\theta\) in the free-mode convention used here. Both the free dynamics and the specified interaction commute with \(D_\theta\otimes I_g\), even if the metric perturbation acts as an operator on a quantum gravitational probe. Time ordering keeps this commutation.

Let \(\lvert+\rangle,\lvert-\rangle\) be normalized one-photon wavepackets with opposite helicities and the same momentum distribution, with relative phases fixed by the preparation. Define the two linear tags \(\lvert x\rangle=(\lvert+\rangle+\lvert-\rangle)/\sqrt2\) and \(\lvert y\rangle=(\lvert+\rangle-\lvert-\rangle)/\sqrt2\). The phase convention gives \(D_{\pi/2}\lvert x\rangle=i\lvert y\rangle\). They are perpendicular linear polarizations for a collinear packet. For noncollinear packets the result compares the two duality-related preparations. After any evolution \(U\) above, the two joint states satisfy
\[
\rho_{{\rm EM},g}^{\,y}
  =(D_{\pi/2}\otimes I_g)\rho_{{\rm EM},g}^{\,x}
              (D_{\pi/2}^\dagger\otimes I_g),\qquad
\rho_g^x=\rho_g^y.
\tag{2}
\]
Consequently the best gravity-only decision with equal priors succeeds with probability \(1/2\). The gravitational field can still distinguish two helicity preparations when their stresses differ. Equation (2) concerns the linear pair related by duality.

## 2. A timed record has the same restriction

For any fixed history, insert each gravity-only instrument and subsequent duality-preserving time evolution in chronological order. Every resulting history effect commutes with the photon duality. This remains true when later settings depend on earlier gravity outcomes, because those settings are fixed for the history being evaluated. Inserting an optical energy instrument with Kraus operators that are functions of the free Maxwell Hamiltonian has the same property. Summing over any set of histories preserves equality, as does conditioning on any shared energy reading with nonzero probability.

An exact early mark \(x\) must have zero probability on the \(y\) input. Equation (2) forces its probability to vanish on \(x\) as well. The same holds for an exact \(y\) mark. This excludes a positive-rate gravity-only mark for this pair under the stated interaction, even with unlimited gravity-only processing and a record of the coarse energy. The reasoning also applies to a classical stochastic stress law whose **individual history effects** commute with \(D_{\pi/2}\). Covariance that rotates the marked outcomes along with the photon, or invariance of an averaged map, gives no such conclusion. An outcome-selecting law of that kind would need to specify where its orientation-sensitive variable enters.

The source-free model uses the standard weak, normal-ordered Maxwell coupling specified above. Charged optics and material boundaries can break the symmetry. Quantum field theory on general curved backgrounds also has a duality anomaly associated with curvature and net helicity. That anomaly is outside this model. Its existence supplies neither a detector click rule nor a prediction of linear-polarization discrimination. [Curved-spacetime duality anomaly](https://doi.org/10.1103/PhysRevLett.118.111301)

## 3. How a detector makes the tag visible to gravity

For a bounded joint Hamiltonian \(H(s)\), extend \(D=D_{\pi/2}\) by identity on the transducer and probes and define \(H^D=D^\dagger H D\). Initialize the transducer and probes independently of which tag was chosen. Undoing \(D\) on the outgoing optical system relates the two gravity states to the propagators of \(H\) and \(H^D\) on the same input. Duhamel's identity gives
\[
\delta_g(t)\equiv\tfrac12\|\rho_g^x(t)-\rho_g^y(t)\|_1
 \ \le\ \min\left\{1,\ \frac1{\hbar}\int_0^t\|H(s)-H^D(s)\|\,ds\right\}.
\tag{3}
\]
Here the norm inside the integral is the operator norm. For mixed inputs, purify them with an untouched auxiliary system. The pure-state trace distance after two propagators is at most their operator-norm difference, and tracing out the optical system and transducer cannot increase it. All terms commuting with \(D\) cancel in the integrand. The equal-prior optimal guess has probability \((1+\delta_g)/2\). The probability of an exact declaration with an inconclusive result allowed is at most \(\delta_g\): for a measurement with disjoint conclusive marks, the total variation of the two output laws equals their average conclusive probability.

A polarizing beam splitter uses electromagnetic interactions with matter to route the equal-energy tags into separate paths. In a model of a coherent transducer, the two paths control different balanced mass redistributions with equal monopole and center of mass. Their different quadrupoles give different tidal couplings. The earlier [conserved quadrupole construction](quadrupole-outcome-pulse.md) shows how such a source can respect mass and momentum conservation. A two-state gravity probe then has an effective differential phase \(U_{\rm probe}=\exp[-i\chi Z_{\rm route} Z_g/2]\). With the probe initially in the positive \(X_g\) state, the overlap magnitude of the two conditional probe states is \(\lvert\cos\chi\rvert\). The trace distance is \(\lvert\sin\chi\rvert\), and the optimal exact-declaration probability for these equiprobable pure states is \(1-\lvert\cos\chi\rvert\). At small \(\chi\), a biased guess is possible at first order and an error-free declaration at best at second order. This is an ordinary coherent interaction that can convey the label.

## 4. Test the stage where a record becomes irreversible

Hold the tag energy and coarse energy history fixed. Compare free propagation with a reversible polarization-to-mass transducer, and calibrate the sign of the differential force by swapping the routes. Free propagation predicts a zero gravity-only polarization signal under (2), for either label assignment. Material routing predicts a probe response controlled by \(\chi\) and reversed under the swap. For deterministic-input calibration use \(x\) and \(y\) separately. For the reversibility test prepare a coherent superposition or entangle the two tags with a protected reference. Reverse the transducer and refocus the differential coupling before reading out the polarization or reference. Coherent leakage to the probe is reversible in this model if the probe is retained. A permanent early declaration in the linear basis removes the relative phase on the declared trials and cannot be undone by reversing that same Hamiltonian. The comparison generalizes [the test that retains the coarse heat bit](heat-marker-eraser.md).

This is a comparison of physical processes. It identifies a route by which ordinary matter can write a polarization-dependent gravitational signal and gives a zero-signal control before that transduction. The calculation leaves open whether an additional interaction produces an irreversible outcome. It uses simulated records and supplies no measured gravitational discrimination or laboratory sensitivity estimate.

Run [the numerical check](gravity_duality_tag_check.py) with Python, NumPy, and SciPy. It checks 201 cases across the ten Maxwell stress components for two wave vectors with both helicities, adaptive probe records with a common energy bit, bounded Hamiltonian perturbations, and an explicit routed-probe phase model.
