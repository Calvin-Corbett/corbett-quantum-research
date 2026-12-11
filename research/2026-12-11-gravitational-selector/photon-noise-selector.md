# Photons, collective noise, and a causal two-node record test — 2026-12-11

## Motivation and status
Calvin clarified that his original selector intuition concerned photons and noise rather than gravity. Earlier September work considered a whole-state noise layer, collective correlations and radiation reaction. This note reconnects that hypothesis with a controlled experiment. No new physical noise law has been discovered. A collective record is not the same thing as a unique outcome; the optical circuit and its control are standard quantum mechanics. Specific loss-calibrated selector comparison is an exploratory application; priority not established.

## Actual experimental constraints
Two independent Nature Physics papers were published on December 9, 2026:
- Henke et al., [Observation of quantum entanglement between free electrons and photons](https://doi.org/10.1038/s41567-026-03508-9): path/polarization tomography, closest Bell fidelity 0.543(0.008), minimum partial-transpose eigenvalue −0.059(0.008), concurrence 0.14(0.02). This excludes universal complete branch-dephasing on photon generation for the measured pairs. It does not exclude all objective collapse or distinguish all noise models.
- Preimesberger et al., [Experimental demonstration of electron–photon entanglement](https://doi.org/10.1038/s41567-026-03506-x): position/momentum uncertainty witness below separability bound, >24 standard deviations. No direct test of the proposed two-node selector.
- Chapman et al., [Photon Scattering from Atoms in an Atom Interferometer: Coherence Lost and Regained](https://doi.org/10.1103/PhysRevLett.75.3783), 1995: photon scattering and conditional interference recovery; emission alone does not imply permanent path elimination.
- Szigeti et al., [No-knowledge feedback](https://doi.org/10.1103/PhysRevLett.113.020407), 2014: noise-only environmental monitoring can cancel dephasing.
- [Nondestructive Bell-state measurement on two distant atomic qubits](https://doi.org/10.1038/s41566-021-00802-1), 2021: sequential optical ancilla interactions at two separate nodes demonstrate a practical parity-measurement architecture; not the proposed collapse test.
- [Coherent optical bus stabilizer measurement](https://arxiv.org/abs/quant-ph/0612097), [coherent-state unambiguous discrimination](https://doi.org/10.1038/s41598-018-35047-6), [two-qubit spatial noise spectroscopy](https://arxiv.org/abs/1912.04982). These are close prior art for the mathematical ingredients.

## A causal collective-noise control
Initialize two qubits in |++>. Write z_i=±1 for their computational-basis eigenvalues, p=z1 z2 for parity. A coherent optical pulse |α> undergoes a conditional π phase shift at each node sequentially; no spacelike instantaneous operation is assumed. Between nodes let intensity transmission be T. After node 2 let collection efficiency be η. Set D=2|α|². Under the loss-only beam splitter model and after choosing α real, the conditional fields are:
- inaccessible pre-node-2 field |sqrt(1−T) α z1>;
- collected final field |sqrt(Tη) α p>;
- inaccessible output field |sqrt(T(1−η)) α p>.

The overlap between two opposite coherent amplitudes ±a is exp(−2|a|²). The final field encodes parity but no individual qubit value. As a test law only, apply an objective parity projection with probability c after node 2; average off-parity coherences acquire factor (1−c). This law conserves parity populations but does not specify its physical origin, rate, dependence on photon flux or universal basis.

Let a,b be binary-string basis labels. The reduced two-qubit matrix elements before reading the accessible field equal 1/4 times
exp(−D(1−T) indicator[z1(a)≠z1(b)]) × exp(−DT indicator[p(a)≠p(b)]) × (1−c)^(indicator[p(a)≠p(b)]).
This is the Schur product of positive semidefinite Gram matrices and a parity-dephasing correlation matrix. It is a valid channel on arbitrary inputs with the factor 1/4 replaced by the input matrix elements.

### Two receivers on the exact same light
Photon number detection gives Poisson probabilities independent of parity. A count m induces a known relative phase p^m on the two-qubit basis; apply (Z1 Z2)^m after the result arrives. Averaging all outcomes, not postselecting, exactly cancels the accessible-field coherence factor. Only uncollected field overlaps and postulated objective selection remain.
Alternatively split the accessible field equally and displace to null opposite hypotheses in the two ports. A click in a bright port unambiguously identifies parity, with success 1−exp(−DTη) for equal parity priors, ideal displacement, vacuum auxiliary modes and no dark counts. These are standard quantum discrimination/erasure receivers. This selection is conditional on the actual receiver, not evidence that parity was objectively eliminated before readout. In the test law a spontaneous projection would additionally create an unobserved record.

Define normalized coherences C1=4ρ_00,10, C2=4ρ_00,01 and B=4ρ_00,11=4ρ_01,10 for |++> input with calibrated phases. Raw values C1=(1−c)exp(−D), C2=(1−c)exp(−DT), B=exp(−D(1−T)).
After count-dependent correction:
C1'=(1−c)exp[−D(1−Tη)];
C2'=(1−c)exp[−DT(1−η)];
B'=B.
Thus the model predicts c=1−C2' exp[DT(1−η)], independently of intermediate loss when T is known. The redundant relation C1'=BC2' checks the assumed loss model. These are model-dependent inferences, not bounds on arbitrary collapse: uncontrolled ordinary dephasing can mimic c, and collection loss, detector error, mode mismatch, phase noise and qubit errors require independent calibration. No energy accounting for the complete interacting apparatus or relativistic universal objective law has been provided.

Example D=3, T=0.9, η=0.95: B=0.7408182207. For c=0, raw C1=0.0497870684, C2=0.0672055127; corrected C1=0.6472646671, C2=0.8737159117. For c=0.1, corrected C1=0.5825382004 and C2=0.7863443205. Ideal accessible-field parity discrimination success 1−exp(−2.565)=0.923081. A single pulse contains a collective record while its photon-count statistics give no parity information. No paradox or retrocausality; outcomes only condition later accessible statistics.

## Correlated noise versus a selector
For centered jointly Gaussian phase noise on two qubits, local coherence v_i=exp(−Var φ_i/2). Even and odd Bell-state coherence magnitudes satisfy B_+ B_-=(v1 v2)^2 regardless of the covariance. For equal v and correlation ρ, B_±=v^(2(1±ρ)). This is a known consequence of the Gaussian characteristic function and a useful control for the original whole-state-noise idea.
For common Poisson parity kicks Z1 Z2 with rate λ/2, v1=v2=exp(−λt), but B_+=B_-=1. The same ensemble generator equals λ(P_even ρ P_even+P_odd ρ P_odd−ρ), which permits a parity-projective jump representation. Thus joint coherence can distinguish Gaussian from discrete correlated phase noise in the ideal class, but cannot distinguish a parity-selecting trajectory from a nonselecting kick trajectory if only that reduced channel is accessible. Parity selection would not select individual bits either. The proposed optical receiver provides a physically specified additional intervention.

## Numerical verification
[scripts/photon_noise_audit.py](scripts/photon_noise_audit.py) constructs truncated coherent Fock vectors (64 levels, max mean photon number 6), forms independent field overlaps, sums photon-number-conditioned corrected matrices and tests the nulling receiver. Executed with seed 20261211 for 300 randomized D∈[0,12], T,η,c∈[0,1]. Maximum matrix disagreement 2.498001805406602e−16; normalization discrepancy 9.992007221626409e−16. Positivity checked. This checks mathematical predictions, not actual data. The prior-art circuits are not claimed original.

## Next test
Reproduce the electron–photon tomography from published source data, then define a physically motivated noise law (not a fitted c), jointly predict one- and two-system spectra and test erasure against known environmental channels. Keep gravity as a comparator, not an imposed premise. Study classical/quantum spatial noise spectroscopy and explicit multi-time carrier interventions. A complete model still needs independently defined physical events, consistent causal dynamics and a prediction not mimicked by unmonitored conventional noise.
