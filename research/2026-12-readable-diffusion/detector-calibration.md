# What detector calibration can establish about hidden selections

## 1. Recovering the outcome operations

The [missed-event comparison](exact-selection-record.md) fixes a single accessible instrument and varies the hidden mechanism. An extra experiment can separate those descriptions if it changes the visibility of the same physical channels in a calibrated way. This note states that conditional result for a finite-dimensional time-homogeneous Markov model with a declared list of jump types.

Let $J_j$ be the unknown CP jump-rate map for physical type $j$. A detector setting $a$ reports label $m$ on that type with independently calibrated probability $C^{(a)}_{mj}$, with the column deficit accounting for loss. Assume the setting is downstream of the jump and changes neither the underlying $J_j$ nor the averaged system generator $\mathcal L$. The label-resolved CP map over a short interval $h$ is

$$
h M_{am}+O(h^2),\qquad M_{am}=\sum_j C^{(a)}_{mj}J_j .
$$

The short-time expansion assumes finite bounded rates and excludes other unknown sources of that label. The $O(h^2)$ contributions include multiple jumps and evolution within the interval. The maps $M_{am}$ can in principle be estimated by instrument tomography with trusted informationally complete preparation and analysis. Counts alone determine the trace functionals of the maps, leaving the post-click state transformations undetermined.

Stack all settings and recorded labels into one response matrix $C$. A known response of full column rank has a left inverse and uniquely recovers the declared $J_j$ as linear combinations of the measured maps. An exact reconstruction must give CP maps and agree with the independently measured unconditional generator under the model. Poor conditioning amplifies tomographic error. If two channels have identical response columns, the click data determine their sum. Even the unconditional generator fails to separate them if changing their split leaves the sum unchanged. As a control, for a setting-independent two-mark detector with known efficiency $\eta>0$ and known label-flip probability $q$, the two response eigenvalues are $\eta$ and $\eta(1-2q)$. At $q=1/2$ the two marks cannot be separated under that response, while a second setting with $q\ne1/2$ restores full rank. Varying attenuation *after* a fixed blind detector only rescales the existing rows and never exposes a channel whose response column remains zero.

## 2. Testing for additional disturbance after calibration

There is a stronger conditional check on the remaining blind channels. Define the dissipator of a CP rate map by

$$
\mathcal G_J(\rho)=J(\rho)-\tfrac12\{J^\dagger(I),\rho\}.
$$

Assume the unconditional generator consists of a Hamiltonian and a sum of such dissipators, including any unmodeled Markovian background as additional positive Lindblad terms. Subtract the recovered dissipators from the unconditional generator. For any normalized pure state $\psi$ let $P=|\psi\rangle\langle\psi|$. The residual first-order population flow out of that state is

$$
\ell(P)=\operatorname{tr}\!\left[(I-P)\left(\mathcal L-\sum_{j\,\mathrm{recovered}}\mathcal G_{J_j}\right)(P)\right].
$$

A commutator and each anticommutator contribute zero to this trace. Each residual Kraus operator $L$ contributes $\|(I-P)L\psi\|^2$. A strictly positive value for some $P$ is evidence of residual dissipative dynamics under the assumed model. It does not identify their jump labels or distinguish an extra hidden selection from other dissipation. A negative value in exact data contradicts the proposed subtraction and model assumptions.

If the residual vanishes for all pure states, every putative residual Kraus operator maps every ray to itself. Such an operator is scalar, by applying it to basis vectors and their superpositions. In exact data it suffices to test an orthonormal basis and the $d-1$ normalized superpositions of its first vector with each other basis vector. The basis tests force every residual Kraus operator to be diagonal in that basis, and the superpositions force all diagonal entries to agree. Therefore the model permits no additional **state-disturbing** hidden Lindblad jump when the reconstructed channels exhaust the measured dissipative flow. A blind identity jump remains possible at any rate because its jump and compensator cancel identically. This is a distinction between excluding hidden disturbances in a calibrated Markov model and proving that all events, including dynamically silent events, are enumerated. Informational incompleteness, unknown upstream effects of the calibration, and unmodeled memory are outside the inference.

## 3. Prior work and relation to the selector

[Amini, Pellegrini and Rouchon](https://arxiv.org/abs/1312.0418) model continuous-time filtering with imperfect observation. [Rudinger et al.](https://arxiv.org/abs/2103.03008) use instrument tomography to characterize both quantum output and classical outcome. [Maciejewski, Zimborás and Oszmaniec](https://arxiv.org/abs/1907.08518) discuss the inversion of known classical readout noise. The linear recovery above uses that established logic on outcome-resolved rate maps. The residual population-flow check supplies the additional selector test. It isolates which claim can be constrained by calibration and which still requires a physical premise about the semantics of selection and the availability of the record.
