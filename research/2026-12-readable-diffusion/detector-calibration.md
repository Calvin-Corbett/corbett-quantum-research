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

## 3. A finite-precision bound on hidden dissipative dynamics

Use the same finite-dimensional Markov model and let $\bar\ell$ be residual population leakage averaged over Haar pure states, or over an exact projective 2-design. Write each residual Kraus operator as $L_j=c_j I+A_j$ with $c_j=\operatorname{tr}L_j/d$ and $\operatorname{tr}A_j=0$. The scalar parts drop out of the pure-state leakage. The first and second Haar moments, $\mathbb E P=I/d$ and $\mathbb E(P\otimes P)=(I+F)/(d(d+1))$ for the swap $F$, give

$
\bar\ell=\sum_j\frac{\operatorname{tr}(A_j^\dagger A_j)}{d+1}.
$

This is the state-averaged short-time fidelity-loss identity applied to the residual generator. In particular, subtraction removes the known dissipators before the average is interpreted. A residual Hamiltonian contributes zero and cannot be estimated by this measurement.

The scalar shift in a Lindblad operator changes the dissipator only by a Hamiltonian term. Absorb those terms into an effective Hamiltonian and write the residual dissipative generator as $\mathcal R_{\rm diss}=\sum_j\mathcal G_{A_j(\cdot)A_j^\dagger}$. The trace-norm inequality for left and right multiplication holds also after tensoring with an identity. It bounds the CP sum and its two compensator terms by $2\|\sum_j A_j^\dagger A_j\|_\infty$ in diamond norm. For the CP part this uses the usual diamond norm identity for a CP map. Since the operator norm of the positive sum is bounded by its trace,

$
\|\mathcal R_{\rm diss}\|_\diamond\le 2(d+1)\bar\ell.
$

If calibration and statistical error give a defensible upper bound $U$ on $\bar\ell$, compare the full generator with the one retaining the recovered dissipators and the **same effective Hamiltonian** but dropping the residual dissipators. The integral identity for the difference of semigroups and contractivity of CPTP propagators give a diamond distance at time $T$ bounded by $\min\{2,2(d+1)UT\}$. This controls the residual dissipative effect even on an input entangled with a reference. It does not bound the unknown Hamiltonian, the rate of scalar jumps, or the physical identity of the channels.

**Finite time-step control.** For a total generator with a validated bound $B\ge\|\mathcal L\|_\diamond$, estimate its mean leakage from the average of $1-\operatorname{tr}[P e^{h\mathcal L}(P)]$, divided by $h$. The integral remainder $e^{h\mathcal L}-I-h\mathcal L$ has diamond norm at most $h^2 B^2/2$ by integrating CPTP propagators against $\mathcal L^2$. The slope bias is therefore at most $h B^2/2$. Add this allowance, a statistical upper error on the measured slope, and the uncertainty from subtracting recovered dissipators when forming $U$. This is an error budget, not an experimental estimate.

**Dimension control.** A single blind channel $L=\sqrt\gamma\,|1\rangle\langle1|$ has $\bar\ell=\gamma(d-1)/(d(d+1))$. On $(|1\rangle+|2\rangle)/\sqrt2$ its generator output has trace norm $\gamma/2$. Thus an average can hide a fixed disturbance on a two-dimensional sector as $d$ grows. A general worst-case bound in terms of the average alone must allow dimension dependence. The opposite control $L=c I$ has $\bar\ell=0$ and zero dissipative effect at every $c$, while the rate of the associated blind events is unrestricted.

The average fidelity identity is established. See [Pedersen, Møller and Mølmer](https://arxiv.org/abs/quant-ph/0701138) and [Abad et al. on Lindblad contributions to average gate fidelity](https://doi.org/10.22331/q-2025-04-03-1684). The application here uses the residual after calibration to bound the operational effect of unseen dissipative dynamics.

## 4. Counting hidden events above a stated effect threshold

In the same bounded-rate Markov model, define a significant hidden jump relative to the *actual conditioned state just before it*. For a hidden mark $j$ with rate map $J_j$, the instantaneous rate on input $\rho$ is $r_j=\operatorname{tr}J_j(\rho)$, and for $r_j>0$ its normalized output is $\rho_j=J_j(\rho)/r_j$. Count it if the trace distance $D(\rho,\rho_j)=\frac12\|\rho-\rho_j\|_1$ is at least a declared $\epsilon>0$. This threshold is an operational definition within a chosen trajectory model. It does not give a unique physical meaning to every event in an unraveling.

For a pure joint input $P=|\psi\rangle\langle\psi|$, with the hidden maps acting on the system and the identity on any reference, the contribution of mark $j$ to the instantaneous leakage is $r_j[1-\operatorname{tr}(P\rho_j)]$. The fidelity upper bound on trace distance gives $r_jD(P,\rho_j)^2\le r_j[1-\operatorname{tr}(P\rho_j)]$. For a mixed input, purify it and apply the same calculation to the lifted output. Partial trace contracts trace distance and preserves the rate, so the estimate also holds for the actual mixed input with the purification leakage on the right. If $A_{jk}$ are the traceless parts of the hidden Kraus operators, the sum of those leakage contributions is at most $\|\sum_{jk}A_{jk}^\dagger A_{jk}\|_\infty$, even with a reference. This follows by dropping the nonnegative projection-back term from each squared norm in section 2.

With the upper estimate $U$ for $\bar\ell$ from section 3, the total instantaneous rate of $\epsilon$-significant hidden jumps is therefore bounded by $b=(d+1)U/\epsilon^2$ for every pre-jump state. The compensator identity gives $\mathbb E N_\epsilon(T)\le bT$. For a simple point process with those bounded intensities, the survival probability $S(t)$ of having no significant jump obeys $S'(t)\ge-bS(t)$ almost everywhere, by stopping its counting compensator at the first counted event. Thus $\Pr(N_\epsilon(T)\ge1)\le1-e^{-bT}$. The bound also covers state changes due to ordinary controls between jumps, provided the residual generator and bound are valid throughout the experiment. The count excludes the ordinary control events themselves.

**Sharp effect-versus-rate control.** For any $0<\theta\le\pi/2$, use equiprobable unitary jumps $U_\pm=\exp(\pm i\theta Z)$ with total rate $\gamma/\sin^2\theta$. Averaging the two unitary channels cancels the cross terms. The residual generator is exactly $\gamma(Z(\cdot)Z-\mathrm{id})$ for all $\theta$. On the equator of the Bloch sphere, each jump has trace distance $\sin\theta$ from its input. The leakage rate is therefore $\gamma$, independent of $\theta$, while the total event rate grows without bound as $\theta$ goes to zero. The threshold bound based on the exact leakage is attained for this input when $\epsilon=\sin\theta$. For any qubit state the distance is at most $\sin\theta$, so a fixed positive threshold eventually counts none of these jumps. Even excluding strictly silent identity events does not identify the total count from the calibrated reduced dynamics.

The jump intensity and compensator used here are standard in [Donvil and Muratore-Ginanneschi, Quantum trajectory framework for general time-local master equations](https://doi.org/10.1038/s41467-022-31533-8). The inequality is an application of the standard [Fuchs–van de Graaf fidelity and trace-distance bounds](https://arxiv.org/abs/quant-ph/9712042). The selector-specific inference is a count bound under a declared operational effect threshold, with an exact equal-generator control for the unresolved count of weak events.

## 5. Prior work and relation to the selector

[Amini, Pellegrini and Rouchon](https://arxiv.org/abs/1312.0418) model continuous-time filtering with imperfect observation. [Rudinger et al.](https://arxiv.org/abs/2103.03008) use instrument tomography to characterize both quantum output and classical outcome. [Maciejewski, Zimborás and Oszmaniec](https://arxiv.org/abs/1907.08518) discuss the inversion of known classical readout noise. The linear recovery above uses that established logic on outcome-resolved rate maps. The residual population-flow check supplies the additional selector test. It isolates which claim can be constrained by calibration and which still requires a physical premise about the semantics of selection and the availability of the record.
