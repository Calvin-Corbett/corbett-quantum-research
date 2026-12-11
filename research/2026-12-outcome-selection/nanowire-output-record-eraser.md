# Can a detector export a bright pulse before the outcome becomes irreversible?

A photon can make a superconducting nanowire resistive, and growth of the resistive region changes the voltage across the readout. That voltage can drive an electro-optic modulator, so light leaving the apparatus carries a copy of which nanowire responded. Thiele et al. demonstrated this chain with a latching nanowire and optical output. The preceding [waveform analysis](nanowire-waveform-growth.md) measures a distinct part of the chain, the change in electrical rise time with illumination in another detector. Here we calculate how much coherence the exported optical record can remove on its own. [Thiele et al., *Optics Express* (2023)](https://doi.org/10.1364/OE.492035)

For a matched array, a single escaped signal photon in a path-specific optical mode destroys that path-pair's coherence in the photon-loss part of the state. The optimal remaining coherence is the weight of the part in which no signal photons escaped. A Fourier interferometer and number measurement attain this limit for arbitrary pulse shapes and number distributions. With the same receiver, interference on trials containing a specified positive number of readout photons would rule out a compulsory sharp projection before that number of photons was exported.

## Model of the exported record

Prepare a source S and an isolated reference R in a maximally entangled state of K path labels, |Φ⟩ = Σⱼ |j⟩ᵣ |j⟩ₛ/√K. The label in S coherently controls which of K detector lanes receives the signal. S and R remain available for measurement. At the output there is one bright pulse in the lane j controlled by |j⟩ₛ. Other lanes are in vacuum in the signal modes, after subtracting any known, branch-independent coherent carrier. All lanes have matched temporal, spectral and polarization modes. The pulse can be in a mixed, multimode state ρ, with arbitrary correlations between its modes. The equality assumed across paths is a cyclic permutation on those readout lanes in the **joint** state. In the ideal model, the inaccessible detector and bias degrees of freedom therefore share the same purification |u⟩ of ρ when the lane label is factored out. Equal count histograms alone do not imply this equality.

Each lane passes through the same vacuum pure-loss channel. Let η be the intensity transmission from the plane where the optical record is written to the receiver, inclusive of detector inefficiency represented as balanced loss before an ideal count. Lost signal photons from distinct lanes occupy orthogonal modes. If the physical losses overlap, if the idle lanes emit path-specific signals, or if the receiver actively adds signal photons, the single-lane loss model requires revision. Access to an otherwise lost mode places that mode on the receiver side of the model.

## A receiver that reads or erases the optical path tag

Counting directly in the K lanes identifies j whenever at least one signal photon is counted. With Pₙ the total emitted signal number distribution and G(x) = Σₙ Pₙxⁿ, the conclusive probability is 1 − G(1 − η). This uses vacuum in the other lanes and ideal counts after the modeled loss.

Alternatively, pass the matched lanes through a K-port Fourier interferometer. For each internal pulse mode, the creation operator in lane j maps to Σₗ exp(2πijℓ/K)bₗ†/√K. Consequently, any number pattern in the output acquires the branch phase exp(2πijM/K), where M = Σₗ ℓ Nₗ mod K and Nₗ is the total count in port ℓ. Apply the inverse phase to source level j conditional on M. For K = 2 the operation is a sign flip for an odd count in the antisymmetric arm. The phase depends only on M, so unresolved pulse modes, unmeasured number patterns with the same M, and a common purification need no further correction. With full capture, this recovers |Φ⟩ on every outcome. Number parity after mixing copies and recovery using an accessible part of an environment are established ideas. The result here applies them to a single bright detector pulse in an array and calculates the resulting loss and count-conditioned bounds. [Daley et al., *Physical Review Letters* (2012)](https://doi.org/10.1103/PhysRevLett.109.020505), [Miatto et al., *Quantum Information Processing* (2015)](https://arxiv.org/abs/1410.2313)

For pure loss, the no-leak Kraus operator acting on the originally bright lane is $L_0 = \eta^{\hat N/2}$, with $\hat N$ the total photon-number operator. The weight of that component is $G(\eta) = \operatorname{Tr}(\rho\,\eta^{\hat N})$. The optical receiver's Fourier correction recovers |Φ⟩ exactly in that component. When one or more photons leak, their lane records are orthogonal for every pair of distinct paths. Tracing over the lost lanes then leaves a mixture of definite R labels correlated with S and the captured field. This part is separable across R versus S plus the captured field. Its maximum overlap with |Φ⟩ remains 1/K after any deterministic operation on S and the captured optical field. The Fourier correction preserves the populations and attains that overlap. Thus the recovered path coherence factor and the optimal deterministic entanglement fidelity are

```text
C = G(η) = Σₙ Pₙ ηⁿ
Fₑ = [1 + (K − 1) G(η)] / K.
```

Here a path coherence factor is the off-diagonal element of the recovered R,S state divided by that of |Φ⟩. For spectral or temporal loss that is diagonal in a common mode basis m with transmissions ηₘ, replace $\eta^{\hat N}$ by $\prod_m \eta_m^{\hat N_m}$. The Fourier network then acts identically on every matched mode and still attains the bound. If the pulse contains exactly n photons, C = ηⁿ. For a coherent pulse with mean n̄, C = exp[−n̄(1 − η)]. For a single thermal bright mode with that mean, C = 1/[1 + n̄(1 − η)]. Thus the mean optical power alone is insufficient to predict the recovery for a general pulse state.

To include inaccessible detector records, pull the pulse in each branch back to a common lane and allow its joint state with those degrees of freedom to be |uⱼ⟩ instead of |u⟩. After Fourier correction, the pairwise factor is Cⱼₖ(η) = Σₙ ηⁿ ⟨uₖ|Πₙ ⊗ I|uⱼ⟩, where Πₙ projects onto total signal number n. Each coefficient has magnitude at most √(Pⱼ,ₙPₖ,ₙ). A measured loss curve tests the contribution of escaping light. Even perfect optical capture leaves any coherence loss from differing |uⱼ⟩, which can include branch-correlated heating, substrate phonons, bias fields or reset circuitry.

## Test a compulsory collapse after a positive readout

The [acoustic herald analysis](acoustic-herald-selection.md) tests a sharp projection at an earlier stage with published data, using a phonon as the mechanical path tag.

After the pulse has left the detector, choose between counting the separate lanes or mixing the lanes and counting the Fourier outputs. Both settings can use the same retention rule, at least r signal photons across all ports. This total is unchanged by lossless Fourier mixing. Use a protected reference, common optical phase calibration, and the same source preparation, detector evolution and pulse gate in both settings. Do not copy the lane label into a separate voltage log in the Fourier setting. A coherent preamplifier with individually controllable leakage provides a first implementation. Translating it to a dissipative nanowire requires a way to suppress or reverse path-tagged detector and bias states as well as to capture the optical field.

For balanced scalar loss in the matched model, the retained fraction Aᵣ and conditional coherence Cᵣ are

```text
Aᵣ(η) = Σₙ Pₙ Pr[Binomial(n, η) ≥ r]
Cᵣ(η) = [Σ_{n ≥ r} Pₙ ηⁿ] / Aᵣ(η)     when Aᵣ(η) > 0.
```

Both expressions account for the same accepted trials. Only the no-leak component supplies coherence, and in that component all emitted photons are counted. At η = 1, Cᵣ = 1 for every threshold with a positive retention rate. A proposed compulsory projection in the original path basis by the time r signal photons have been exported predicts Cᵣ = 0. Every accepted trial emitted at least r photons when the count process only loses photons. Testing Fₑ,ᵣ > 1/K by R,S tomography after phase correction rejects the compulsory projection in that cohort. More generally, the fraction of accepted trials attributable to a sharp path projection is at most K(1 − Fₑ,ᵣ)/(K − 1) if that projected component starts separable across R versus everything under experimental control. The projector must refer to the path recorded by the pulse, and the calibration must exclude false positive counts from the carrier or dark noise. Counts alone do not certify a particular earlier hotspot or voltage threshold. An independent, path-blind calibration is needed to test a projection tied to one of those physical stages. A null result can arise from ordinary leakage and therefore cannot identify a new law.

## Scale for a published interface

The analog characterization by Thiele et al. reports a 6.9 µW optical response at 1530 nm with 3.5 mW transmitted through the modulator and an 11 µs rise to 90%. Take a hypothetical 1 µs flat segment with a coherent common carrier of 3.5 mW and an in-phase +6.9 µW signal step at the same optical plane. Its mean **difference-mode** photon number is

```text
n̄ = Δt (√(P₀ + ΔP) − √P₀)² / (hc/λ) ≈ 26,167.
```

For the same intensities, an unknown relative optical phase can only increase the coherent displacement. Under these illustrative conditions, recovering 90% of path coherence requires capturing all but 4.03 parts per million of the displacement power. At 99.99% capture the predicted visibility is 0.0730. The numbers are a hypothetical plateau calculation at the quoted analog power scale. The publication's low-power digital readout uses different settings. It did not perform this eraser or measure the optical pulse's path-conditioned quantum state. [Thiele et al., results and optical acquisition](https://arxiv.org/html/2302.12123)

## Reproduction

Run `python nanowire_output_eraser_check.py` with NumPy. The checker expands a two-mode, rank-three mixed pulse under explicit vacuum-loss amplitudes and Fourier number counts for two, three and four paths. It compares the full corrected channel with the no-leak formula for matched and mismatched purifications, unequal transmission by mode, and positive count thresholds. It also verifies zero restored coherence on accepted runs for a compulsory projection in the tested count sector. The maximum discrepancy was 2.45 × 10⁻¹⁵ in complex channel elements. The physical process accounted for here is export of a path record by the amplified field. The predicted recovery on positive-count trials is a test of when an independent sharp choice can occur.
