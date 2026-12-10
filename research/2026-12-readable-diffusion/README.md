# Continuous sample paths with passive records and a Bell witness

## 1. Work on the selector continuum question

There is a continuous-path analogue of one operational feature of the [flagged jump example](../2026-09-catalog/artifacts/selector-extension/flagged_semigroup_note.md). Classical path records can be read without disturbing their joint law, each site's entire record is independent in law of the remote setting, and one local read per site can still attain CHSH 4. The construction concerns fixed classical settings and classical pointer paths. It is a check on proposed assumptions for the continuum problem in [OPEN-ITEMS item 1](../../selector-problem/OPEN-ITEMS.md).

Choose bits $x,y$ before the run. For independent standard Brownian motions $W,V$ starting at zero, let $s=(-1)^{xy}$ and, for $0\le r\le1$, set

$$ A_t=W_t,\qquad B_t=srW_t+\sqrt{1-r^2}\,V_t. $$

At fixed settings the pair is a time-homogeneous Markov diffusion with additive independent increments. The increment covariance over duration $t$ is $t$ times the matrix with diagonal entries $1$ and off-diagonal entries $sr$. The heat semigroup is Feller on the classical pointer space $\mathbb R^2$, including the degenerate endpoint $r=1$. Both local processes are standard Brownian motions for every setting pair, so no measurable test on a site's own path up to any finite time detects the other setting. The sign $s$ parameterizes the joint law. The representation by $W,V$ does not give each side a local algorithm with access only to its own setting.

Take the selected records to be the pointer paths themselves. Reading any finite collection of past values copies classical data into an auxiliary register without updating the pointers or the increment law. This yields exact readout at any sampled resolution and leaves all joint cylinder probabilities unchanged when the copy outcomes are ignored and the experimental controls are held fixed. Rational-time values determine the full continuous path. These are restricted operational analogues of R1 and R2, with access to the local classical history. They do not construct A2 readers for arbitrary quantum systems or establish R1 at a finer hidden granularity.

At any fixed $T>0$ let each side output the sign of its own endpoint. At $r=1$ the outputs agree for $xy=0$ and disagree for $xy=1$, with fair marginals and no discarded runs. The correlators are $(1,1,1,-1)$, giving CHSH 4. At $r=0$ the paths are independent and the same test gives CHSH 0. For intermediate $r$ the two endpoint signs disagree exactly when the two projection directions give opposite signs on an isotropic planar Gaussian. The disagreement wedges occupy a fraction $\arccos(sr)/\pi$ of the angle, so the CHSH score is $8\arcsin(r)/\pi$. At $r=\sqrt{3}/2$ the covariance is strictly positive definite and the score is $8/3$. The witness exceeds $2\sqrt{2}$ for $r>\sin(\pi\sqrt{2}/4)$, including nondegenerate cases. This threshold is for this readout.

The result isolates joint noise as a locality assumption. Continuity, passive readability, and setting-independent local path laws allow the correlation to sit in the joint quadratic covariation, $[A,B]_t=sr t$. A quantum-local realization with entanglement shared before the settings are chosen would give a quantum binary Bell behavior under the same endpoint test, and therefore obey the Tsirelson bound. The example leaves open a continuous quantum selector with endogenous records, quantum interventions, or spacetime-local dynamics.

## 2. Prior work

- Ketterer, Laversanne-Finot and Aolita already establish supraquantum Gaussian no-signalling behaviors with continuous outputs. The step used here is to specify consistent Brownian path laws and passive history reads for the repository's continuum question. Priority for that path formulation has not been established. [Physical Review A 97, 012133 (2018)](https://doi.org/10.1103/PhysRevA.97.012133).
- Continuous quantum filtering supplies a genuine output-nondemolition framework. That framework makes structural assumptions about the observation algebra and system dynamics beyond the classical path-law assumptions tested here. [Bouten, van Handel and James, An Introduction to Quantum Filtering](https://arxiv.org/abs/math/0601741).
- The repository's flagged jump construction addresses complete two-way no-signalling for a finite-dimensional quantum channel. This note uses classical diffusions and does not extend the full quantum-channel proposition.

## 3. The locality assumption and its exact threshold

A quantum-local reader should be part of a **local realization of the record process**. Prepare one bipartite state independently of the settings. At each site generate the record using local instruments, local settings and local history, with no exchange between sites during the experiment. For a fixed finite schedule, each site's entire instrument sequence, including decisions based on earlier local outcomes, composes into a local POVM for its transcript. This premise constrains the joint law. Requiring a separate valid Gaussian covariance matrix for each pair of settings constrains only each experiment in isolation.

**Necessary test.** For each setting pair, pick the same time interval of duration $h>0$ and use the raw increments divided by $\sqrt h$. Suppose these outcomes have a shared-state local realization. The standard quantum moment argument supplies a single real positive semidefinite Gram matrix for the two centered, unit-variance observables per side. Its diagonal entries are $1$, and its cross-party entries are the four normalized increment covariances. For continuous outcomes, take the first-moment operators of the clipped local POVMs on a purification of the shared state. The norm of each operator applied to the state is at most the square root of the corresponding classical second moment, by the POVM Schwarz inequality (or its projective dilation). The Gram vectors converge as the clip goes to infinity, by the same inequality applied to differences and the finite marginal second moments. Their cross-party inner products are the raw product moments, by local commutation and convergence in $L^2$. The resulting vectors have norms at most $1$ and can be padded to unit norm with private orthogonal components, leaving cross-party entries unchanged.

For this family those cross entries are $r,r,r,-r$. The usual vector CHSH bound applied to them gives $4r\le 2\sqrt2$. This bound concerns the **unbinned** covariance and holds for every $h>0$. In particular, the $r=\sqrt3/2$ control from section 1 passes the sign-based Tsirelson check while failing the raw moment test. An arbitrarily short interval has the same normalized obstruction because the increment law rescales exactly. This argument uses the same moment-positivity principle as macroscopic locality and Tsirelson's correlator characterization, cited below.

**Sufficient construction in the Brownian family.** Let $W_1,W_2,V_0,V_1$ be independent standard Brownian streams distributed as shared classical randomness, independently of the settings. Alice uses $A_0=W_1$ or $A_1=W_2$, while Bob uses
$$
B_0=r(W_1+W_2)+\sqrt{1-2r^2}\,V_0,\qquad
B_1=r(W_1-W_2)+\sqrt{1-2r^2}\,V_1 .
$$
For $0\le r\le 1/\sqrt2$ each local stream has variance rate $1$. Every setting pair reproduces the original law on entire paths, since the Gaussian processes have independent increments and the prescribed cross covariance. The independent-stream control is $r=0$. At $r=1/\sqrt2$ the two private-noise coefficients vanish, but every selected pair still has a positive definite covariance. Thus $r\le 1/\sqrt2$ is exactly the shared-state local realizability range of this family. Entanglement cannot enlarge it and shared randomness already attains it.

This is the local realizability range with an abstract shared classical resource. The [Gaussian covariance boundary and its shared-state cost](selector-gaussian-covariance-boundary.md) proves that a fixed normal tensor-product preparation cannot attain the Gaussian endpoint even for one window, bounds the entropy needed below it, and gives a one-squeezed-pair realization of each window below the boundary.

[Approximate Gaussian records](selector-approximate-gaussian-memory.md) gives a shared-memory bound when all four transcript laws are only close in total variation. For Gaussian detector laws the necessary entropy at the boundary matches a squeezed-pair construction to a bounded cost per window.

[The classical register size at fixed accuracy](selector-classical-register-gaussian-boundary.md) gives the sharp leading alphabet cost for arbitrary classical local report laws at the Gaussian boundary. It also gives a dimension bound when one quantum site has a joint measurement for both settings.

[The shared Shannon entropy at fixed error](selector-classical-entropy-at-fixed-error.md) gives the sharp coefficient $(1-4\varepsilon)_+/2$ of $n\log n$ for a discrete classical shared resource. Four cheaper components each use the tolerance of just one setting pair.

**Scope of the adaptive extension.** For settings chosen at deterministic grid times as functions of each site's own past transcript, hold the settings fixed until the next grid time and use the fresh increments of the four shared streams on that interval. Conditional on the full past of the source streams and controls, the next increments have the specified joint Gaussian law for the current settings. Concatenation therefore realizes the piecewise-controlled process locally throughout this range. This is an explicit adaptive construction in the classical model. The general quantum selector would need compatible local record instruments across refinements and a controlled continuum limit. A single positive second-moment matrix for bare records does not supply that structure or prove it follows from A0–A5 and readability.

### References for the moment test

- Cleve, Høyer, Toner and Watrous give Tsirelson's vector characterization and CHSH consequences in [Consequences and Limits of Nonlocal Strategies, Theorem 4](https://cs.uwaterloo.ca/~watrous/Papers/NonlocalGames.pdf). The norm bound for real-valued records above is its second-moment formulation.
- Navascués and Wunderlich use positive semidefinite completion of the joint covariance for macroscopic Gaussian currents in [A glance beyond the quantum model, Eq. (4) and Appendix C](https://arxiv.org/abs/0907.0372). The calculation here applies that established criterion to the selector's raw increments and pairs it with a causal Brownian realization.

## 4. Open ideas

[Time-grid consistency and adapted readers](time-grid-consistency.md) establishes a terminal path instrument under CP marginal consistency and gives a control that rules out inferring an online reader from it.

[An adapted quantum reader](adapted-quantum-reader.md) gives an explicit qubit monitoring instrument with passive output copying, compatible grids and a two-site Bell control.

[Exact selection records](exact-selection-record.md) compares marked projective jumps and phase flips with identical system-only dynamics, and gives an exact event reader when the emitted mark is accessible.

[Detector calibration](detector-calibration.md) derives when finite jump-rate maps can be recovered and gives a residual disturbance test for blind channels.

[Spacelike order independence](spacelike-record-order.md) gives a continuous-time marked control and shows why testing outcome-resolved maps is stronger than testing averaged channels.

[A local Weyl record instrument](weyl-record-instrument.md) applies the spacelike ordering and adapted reader tests to two regions of a common scalar field.

[Field-only readability](field-only-readability.md) gives a faithfulness obstruction to exact recovery of an unrecorded Gaussian selection and a sharp-read control.

[Record memory and nondisturbance](record-memory-compatibility.md) gives an exact future-tester criterion and shows that controlled feedback from a retained record is compatible with a passive read.

[A continuous record with quantum memory](continuum-record-with-memory.md) gives a shared CP path law, a finite-grid convergence check and a causal-break control.

[A first-passage record](first-passage-record.md) constructs a readable stopping event and separates finite-grid convergence from convergence of exact timestamp laws.

[Physical record storage](record-storage-resolution.md) separates an exact classical continuum from a normal quantum meter and gives finite-energy bounds for readable bins.

[The selector readability test at a cut](selector-readability-at-a-cut.md) gives an operational condition for the original label and a sharp information–disturbance bound in a smooth two-qubit echo. A commuting example reads the same memory register that continues to couple to the system.

[A continuum dilation from delayed selector records](delayed-selector-dilation.md) builds one Hilbert-space model from positive, compatible marked data with causal birth times. It allows unbounded memory and makes each original label readable from its birth in the equivalent model.

[A Bell-pair test for positive marked data](selector-marked-choi-test.md) identifies the operational equivalence needed to use delayed labels in the reconstruction. It gives a contextual record example that passes passive readout and fails equivalence on the named system ports.

[Reconstructing continuum selectors from approximate records](selector-approximate-record-reconstruction.md) gives a quantitative repair of finite marked causality and an exact subsequential continuum dilation from tight, calibrated finite tests. A qubit control shows why a near-causal mark can stay far from any exact repair that keeps the public channel fixed.

[Fixed-channel stability of early quantum records](selector-fixed-channel-record-stability.md) repairs approximate birth-time independence using a gap of the complementary input response. It gives a matching inverse-gap obstruction for populated environments and separates weakly occupied noise from an adaptively amplified record defect.

[Repairing record release times in a fixed quantum process](selector-fixed-process-release-repair.md) imposes all birth-time constraints together without altering the unmarked adaptive experiment. Orthogonal corrections give a root-sum-square bound and extend to all real cuts when a common finite terminal environment is available.

[Early-record repair in an infinite environment](selector-infinite-environment-record-repair.md) uses a uniform tester bound on high modes to preserve the fixed public process under finite compression. It gives a gap-free compactness argument for continuous records and an energy estimate for a confined bosonic detector.

[Finite-mode control from an unconfined source](selector-unconfined-source-mode-tightness.md) proves uniform terminal mode tails from the integrated omitted source coupling and a particle-number bound, including adaptive controls. An orthogonal resonant-drive control has bounded energy and no uniform finite-mode tail.

[Mode requirements for a shrinking selector source](selector-point-source-mode-bandwidth.md) proves matching switching and mode-width scalings for a coherent chiral source. The bounded-drive sign family also gives an exact common Fock-space dimension test at fixed retained weight.

[A shrinking chiral source with noncommuting quantum jumps](selector-noncommuting-chiral-point-limit.md) bounds the continuum error in the exact outgoing times, marks and conditional emitter state. The count instrument converges uniformly under a transit-time switch budget, and a fast scalar pulse train gives a strict vacuum-count gap.

[Feedback from the exit counts of a finite-width quantum source](selector-chiral-exit-count-feedback.md) extends the noncommuting point limit to exact exit-triggered quantum instruments and count-dependent couplings in the same lead. A first-click shutoff gives a linear second-count probability from light still in flight.

[The sharp continuum rate for chiral counting and feedback](selector-chiral-sharp-feedback-rate.md) gives linear error in source width plus detector flight time for a fixed schedule, with matching worst-case dependence on the number of prescribed interventions. The proof compares exact count histories, and gives a square-root bound for their coherent amplitudes.

[A positive-energy lead with an exact-label exit detector](selector-positive-energy-exit-feedback.md) uses overlapping smooth apertures to retain the linear feedback limit in a semibounded field. The detector delivers the original calibrated label, with a uniform bandwidth estimate for the full count instrument.

[A dispersive lead with compact source and detector couplings](selector-compact-dispersive-exit-feedback.md) establishes the exact-label continuum feedback limit for a positive quadratic dispersion and finite-duration compact transfer pulses. Only the field still available to the apparatus enters the dispersion estimate.

[A finite-resolution Hamiltonian pointer for the outgoing clock](selector-finite-resolution-exit-pointer.md) transduces the clock into a physical pointer with a joint continuum bound for arbitrary measurable feedback on the reported time. A latent-coordinate test separates that result from access to the underlying label.

[A stored detector record for continuum feedback](selector-stored-exit-clock-feedback.md) writes time bins into finite registers and uses them in coherent feedback without intermediate projective reads. A read-only offset retains the analog-report convergence rate with arbitrary measurable feedback.

[A positive-energy program clock for the stored exit record](selector-autonomous-program-clock.md) executes detector and feedback pulses with one time-independent Hamiltonian. A clock-mollifier comparison retains the linear continuum error at sufficient clock and guide mass.

[A completed-record selector for the autonomous detector](selector-autonomous-completed-record-law.md) defines a minimal-current tape process and bounds the probability of any late change by the clock's leakage into old write zones. It gives stable completed histories, approximate passive copying and an endpoint-agreement counterexample.

[Completed records under a finer selector](selector-refined-completed-record-law.md) proves the late-change bound uniformly over finite smooth position readouts of the clock and field. Matching unfinished write histories requires more control of hidden hazards than matching the signs of the quantum currents.

[Continuous positions in the autonomous record selector](selector-continuous-autonomous-trajectories.md) constructs a weak Bell trajectory law for continuous clock and guide coordinates with variable particle number. It keeps the uniform late-change estimate for completed words.

[Actual first crossings and the detector's reported times](selector-actual-crossing-time-match.md) matches outgoing trajectories to completed counts, controls backward crossings and gives a bound on the discrepancy between actual crossing times and reported labels.

[Fixed exit planes and the readable time-bin scale](selector-fixed-plane-crossing-bins.md) matches first crossings at a plane chosen before the run and proves a sharp binned-clock discrepancy of order $h/\Delta$ at mesoscopic resolution.

[A quantum lower bound on reading a crossing time](selector-quantum-timing-resolution-bound.md) proves a matching timing-resolution limit for any pointer-and-slot quantum decoder and computes an optimal parity-readout benchmark by Fourier blocks.

[How far an outgoing interferometer can reach across a clock bin](selector-temporal-range-of-outgoing-readers.md) gives matching displacement bounds for the disturbance of a direct clock copy and shows how an inaccessible Gaussian pointer changes the accessible interference.

[Private clock records and the full outgoing count train](selector-many-count-private-clock-records.md) relates terminal count-copy disturbance to private distinguishability of the whole count pattern. Individual calibrated arrival tags give a linear many-count bound with feedback. A shared sum pointer leaves a two-particle count ambiguity coherent.

[Passive clock copies in the dispersive outgoing field](selector-dispersive-outgoing-count-passivity.md) retains the detached optical guides in the continuum comparison. It bounds the disturbance of copying either their transported release bins or their raw terminal position bins after dispersive spreading.

[A guide-mass lower bound for raw terminal clock bins](selector-dispersive-raw-bin-lower-bound.md) uses one-photon interference across a terminal bin boundary. In the controlled curvature regime, it matches the dispersive spreading term for grids narrower than the square root of the detector scale.

[Refocusing terminal clock bins with a compact positive lens](selector-compact-terminal-clock-lens.md) restores the release positions at a common read time by a finite harmonic pulse in each detached guide. It bounds spatial truncation and lens timing errors on the full field.

[An autonomous program clock for terminal optical refocusing](selector-autonomous-terminal-clock-lens.md) keeps the dispersive detached state in the translating-clock comparison and extends the compact lens to a semibounded static Hamiltonian. It gives explicit clock mass and smoothing scales for terminal passivity.

[A finite terminal writer for the refocused count record](selector-finite-terminal-count-writer.md) adds smooth spatial counting pulses and a finite tape to the autonomous lens. It proves terminal tape accuracy and passivity with the physical kinetic term present throughout the write.

[A finite passive record of first-crossing bins](selector-finite-first-crossing-bin-record.md) extends the terminal writer to the high-carrier trajectory model. It matches the new tape to actual first crossings at every plane in a fixed exit interval and bounds disturbance to the retained optical field.

[One private decoder for a continuum count instrument](selector-uniform-private-count-decoder.md) proves the uniform criterion over input references, gives an exact channel-fidelity formulation and constructs a one-photon separation between unreferenced and reference-stable passivity.

[Causal count reads and feedback in the continuum](selector-causal-count-reads-feedback.md) bounds the joint error from replacing successive optical reads by private reads under adaptive feedback. For chiral release counts the linear private-clock bound is uniform in the number of checkpoints.

[Finite release-write pulses for dispersive feedback](selector-dispersive-causal-write-pulses.md) extends adaptive optical-versus-private reads to compact finite counters in the autonomous quadratic detector. It bounds the spatial smoothing error at each release while paying dispersion only on the still-active field.

[Shifted clock grids and the limit of passive resolution](selector-shifted-grid-resolution-limit.md) reconstructs fine time-bin occupations from jointly saved coarse grids. It quantifies their accumulated optical disturbance and gives the exact-resolution obstruction for normal nonvacuum states.

[Optimal private-clock decoding below the pointer width](selector-optimal-subresolution-clock-decoding.md) bounds the success of all fine-bin decoders on the physical pointer and slot, transfers it to first crossings, and gives the optimal Gaussian success and the bin-center Fourier correction.

[The energy cost of resolving a private clock bin](selector-energy-optimal-fine-clock.md) optimizes the fine-bin success coefficient over pointer shapes and quantum receivers at fixed kinetic variance. It quantifies the loss when the fourth momentum moment is bounded for finite detector dynamics.

[Exact fine-bin accuracy for a smooth private pointer](selector-smooth-pointer-exact-accuracy.md) solves the two-moment accuracy optimization and identifies the reciprocal-quartic pointer. The optimized fixed-budget shape satisfies the momentum conditions of the finite transduction and feedback pulses.

[Fine clock resolution with a coherent release slot](selector-joint-slot-fine-clock-coefficient.md) gives an exact operator formula for the joint receiver's fine-bin coefficient, brackets its periodic bulk limit and constructs a two-guide coherence advantage.

[Does slot coherence help in the periodic exit detector?](selector-periodic-release-slot-coherence-gain.md) computes the bulk coefficients with angle-space measurement and domination bounds, including controlled time sampling and pointer truncation. It finds strict coherence gains for a complete periodic release profile.

[Broad pointers and the coherence gain of a release slot](selector-broad-pointer-slot-scaling.md) derives matching broad-pointer coefficients for coherent and dephased slots. The aperture onset controls the fractional timing exponent and the size of the coherence correction.

[Broad-pointer timing with an infinitely flat release ramp](selector-flat-ramp-broad-pointer-scaling.md) matches private receiver bounds for a smooth exponential taper. It gives the logarithmic scale and the first nonzero coherence gain for that family.

[The onset slope and the coherence gain of a flat ramp](selector-flat-ramp-slope-condition.md) extends the receiver comparison to smooth flat tapers with controlled logarithmic slope. It gives a slope integral and an explicit ramp with two subsequential coherence coefficients.

[A held release slot and the limit of a short switch](selector-held-slot-short-switch-scaling.md) bounds coherence gains at arbitrary Gaussian pointer widths by the switch duration. It derives the first coherence correction for a smooth switch after a fixed-slot hold, including a range of narrowing switches.

[When an unobserved shift erases private clock resolution](selector-jittered-pointer-clock-resolution.md) gives a bin-width threshold for noisy pointers even with coherent slots. It derives the exact slot-position coefficient and the all-receiver leading gain with a dephased slot and dominant Gaussian jitter.

[A reference pointer for a jittered continuum clock](selector-jitter-reference-momentum-threshold.md) gives the momentum-limited timing width for jointly jittered signal and reference pointers. It identifies when common motion cancels and bounds the residual shift for any joint quantum receiver.

[Finite apertures for a shared-jitter continuum clock](selector-jitter-reference-finite-aperture.md) accounts for momentum spent on localizing the reference and for erasure by a finite capture window. It gives an exact RMS-aperture limit and matching large-jitter hard-slit bounds.

[Reading the differential clock before capture](selector-differential-clock-before-capture.md) constructs a finite relative-coordinate meter insensitive to common translation. It bounds motion during the pulse and the gain of a reader confined to a moving common-position window.

[A position record can change a later clock read](selector-differential-clock-delayed-read-disturbance.md) gives a free-drift tester for passivity of the differential-clock read. It derives the sharp momentum cost at a boundary and constructs a direct meter rotation that reduces that cost.

[When a finite detector can see disturbance of a clock record](selector-delayed-clock-finite-resolution.md) identifies an exact interval of passivity for a single band-limited position report and gives a Gaussian-noise bound with a finite momentum budget.

[When several coarse clock reads reveal a disturbance](selector-sequential-clock-readout-bandwidth.md) bounds the whole history of coarse position probes and gives a joint disturbance witness invisible in each marginal. It identifies the role of phase back-action and computes the continuous weak Gaussian record.

[The optimal Gaussian record for a drifting clock](selector-continuum-gaussian-record-optimization.md) compresses the continuous Gaussian record to a noisy joint observation of initial position and momentum. It solves the noise covariance and bounds the disturbance detectable from the whole record.

[The whole Gaussian record and the retained clock](selector-gaussian-clock-whole-record-terminal.md) identifies the extra record coordinates needed for an unchanged terminal clock, gives a two-coordinate reduction after displacement, and proves the sharp large-phase-budget harmonic variance for the whole record.

[Updating the Gaussian clock record as it arrives](selector-gaussian-clock-online-record.md) gives exact four-coordinate online recursions for the retained instrument at every cut. It also quantifies the lost ability to recover an actual earlier decision from the summary.

[Adaptive Gaussian clock records](selector-gaussian-clock-adaptive-record.md) extends the online description to causal control choices and stopped monitoring blocks. A purity identity reduces its storage, and a six-shot control shows that the four fixed-schedule coordinates can lose the selected setting.

[The integration window of a continuously measured driven pointer](selector-driven-pointer-readout-window.md) quantifies stability under transverse drive. It gives a finite-time bound for the full homodyne record with the terminal pointer, identifies the longer Zeno integration scale, and bounds the extra coherence visible when the terminal qubit is retained.

[The detector-efficiency threshold for reading a driven pointer](selector-driven-pointer-efficiency-threshold.md) proves a noisy-telegraph limit for the full output record and terminal pointer when detection loss competes with Zeno stabilization. It computes the optimal all-history initial-label error at finite signal per Zeno lifetime and gives the threshold for vanishing error.

[Bounded detuning feedback and the continuum readout limit](selector-driven-pointer-bounded-detuning-feedback.md) extends the all-history error to arbitrarily fast record-dependent longitudinal control. It proves a sharp integrated flip-rate bound and shows that constant detuning at the control limit attains the best limiting error.

[Continuous readout with relaxation and thermal excitation](selector-driven-pointer-thermal-transition-limit.md) obtains the full-record asymmetric telegraph limit with independent bath jumps and computes the all-history initial-label error. It identifies how direct bath transitions add to the information threshold and checks the stationary filtering density against its forward equation.

[Reading the initial pointer from detected bath jumps](selector-driven-pointer-counted-bath-jumps.md) proves a joint homodyne and first-count limit, identifies the residual hidden rates that prevent exact initial-label recovery, and determines a sharp logarithmic small-loss order for counting alone near a dark state.

[Continuous readout when a bath counter loses the jump directions](selector-driven-pointer-unmarked-counts.md) derives a sharp threshold from corrected homodyne drift and unequal count waiting times. It gives matching vanishing-error criteria with hidden flips and identifies the perfectly counted symmetric experiment where the timestamps alone carry no initial-label information.

[False clicks and the information needed to read a binary pointer](selector-driven-pointer-false-counts.md) proves the readout threshold for a symmetric detector that confuses genuine flips and background counts. It gives an exact leading strong-signal coefficient when all genuine flips are registered and identifies when timestamps remove the telegraph logarithm.

[The strong-signal error with both missed flips and false clicks](selector-driven-pointer-mixed-count-error.md) derives the joint leading error from a linear contribution at registered times and a logarithmic contribution from missed flips. A sequential readout meets the information bound across their crossover.

[How finely a bath counter must resolve click times](selector-driven-pointer-binned-click-timing.md) derives the finite-bin readout coefficient and the sharp logarithmic error for wider bins. Correct totals preserve the linear strong-signal law only when bins stay on the homodyne information timescale.

[Readout when both the homodyne current and click record are binned](selector-driven-pointer-binned-homodyne.md) derives the leading one- and two-click errors for a detector that also averages the homodyne current. It proves that asymptotically exact readout in this model requires the expected number of clicks per bin to vanish.

[The limiting readout error at a finite number of clicks per bin](selector-driven-pointer-finite-bin-error.md) gives the exact strong-signal error from the entire binned record and proves the cubic cost of inferring the first bin's ending sign from later observations.

[How fast readout approaches chance when many flips fall in one bin](selector-driven-pointer-dense-bin-advantage.md) derives the dense-bin readout advantage with homodyne noise and proves that the sign of the first average attains the leading constant for the full record.

[How rare background clicks must be to preserve parity readout](selector-driven-pointer-rare-background-parity.md) proves the dense-bin threshold $jd\delta^2\to0$ for rare background clicks when the homodyne strength per genuine flip is bounded below and derives the full-record telegraph limit and error at the critical product.

[Background-click tolerance at weak homodyne strength](selector-driven-pointer-weak-homodyne-parity.md) extends the threshold to every positive homodyne strength. The extra factor $1+j/b^2$ accounts for the longer record needed when homodyne noise dominates.

[When missed flips and false clicks add to the readout error](selector-driven-pointer-binned-missed-and-delayed-clicks.md) derives the dense-bin threshold for independent missed flips and false reports. It also gives an exact-readout example with delayed reports, an initially empty buffer, and the same marginal error rates.

[A running delay buffer leaves an initial-state readout error](selector-driven-pointer-running-delay-buffer.md) proves the error caused by unobserved pending reports at preparation and reduces the full-history decision to an exact finite-prefix likelihood after the initial sign times pending parity is identified.

[Causal preparation with a running click-delay buffer](selector-driven-pointer-delay-buffer-causal-calibration.md) constructs a passive preparation trigger and proves that calibration from one noisy homodyne average per bin has exponential waiting cost in the inverse squared parity-error tolerance.

[Edge-resolved homodyne calibration of a running delay buffer](selector-driven-pointer-delay-buffer-edge-homodyne.md) gives a two-integral trigger with waiting cost exponential in inverse parity error and proves that even the full waveform cannot improve that exponent.

[The sharp waiting constant for delayed-report calibration](selector-driven-pointer-delay-buffer-sharp-calibration.md) proves the optimal constant in the inverse-error exponent and attains it with a trained sign reference and one weighted terminal measurement.

[Time sampling needed for fast delayed-buffer calibration](selector-driven-pointer-delay-buffer-sampling-resolution.md) proves the sharp waiting constant for a fixed sample grid and gives the time resolution and crossover cost for the digital weighted trigger.

[The optimal sampled-homodyne calibration crossover](selector-driven-pointer-delay-buffer-optimal-sampled-crossover.md) gives the sharp waiting constant at finite scaled sample width for every causal rule and constructs digital weights that attain it.

[How many time averages are needed for fast calibration?](selector-driven-pointer-delay-buffer-nonuniform-sample-budget.md) proves the iterated-logarithm budget for nonuniform rectangular averages and the additional fine sampling needed to attain the full-waveform constant.

[The waiting penalty per surplus homodyne sample](selector-driven-pointer-delay-buffer-surplus-sample-penalty.md) proves the sharp inverse-square correction from a finite surplus of samples and constructs a nonuniform placement that attains it.

[Detector response lag changes the preparation waiting exponent](selector-driven-pointer-delay-buffer-response-lag.md) proves the inverse-error waiting powers for a detector with finite signal response before output noise, and realizes the one-stage case with a longitudinally driven damped cavity.

[The sharp calibration cost of a single detector response stage](selector-driven-pointer-delay-buffer-response-crossover.md) determines the sharp one-stage cubic coefficient and the response-rate crossover by a half-line variational problem valid for full-waveform causal decisions.

[Sharp calibration with a cascade of detector response stages](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md) determines the sharp waiting coefficients for multiple response stages and mixed rates, with a quantum realization through cascaded cavity transmission.

[When a fast response stage drops out of the calibration cost](selector-driven-pointer-delay-buffer-fast-stage-limit.md) proves the joint high-bandwidth limit, including the necessity of fast response in every stage and the leading correction of one finite fast stage.

[When mean lag predicts the calibration penalty](selector-driven-pointer-delay-buffer-mean-lag-and-echo.md) proves the additive first penalty of several fast stages, the concentration condition needed for a general lag response, and a passive optical echo with a smaller penalty at the same mean.

[Quantum measurements reduce the parity calibration wait to a power law](selector-driven-pointer-delay-buffer-quantum-receiver.md) bounds every causal measurement on the emitted quantum field, constructs an attaining photon-count receiver for the waiting power, and identifies why exact conclusive reading fails with the always-on hidden clock.

[Mixed Gaussian output restores exponential calibration waiting](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md) proves that any fixed mixed white Gaussian noise restores exponential waiting for arbitrary quantum receivers, and gives a pure squeezed output with the same homodyne data and polynomial waiting.

[Several-photon readout tolerates more Gaussian mixedness](selector-driven-pointer-delay-buffer-multiphoton-mixedness.md) extends polynomial waiting to every noise power above the critical one and constructs a widening-window receiver with subexponential waiting at the critical power.

[An optical noise reference can restore fast parity calibration](selector-driven-pointer-delay-buffer-optical-noise-reference.md) proves a pure-mode criterion for several Gaussian outputs, locates the loss boundary for a squeezed optical reference, and constructs a photon-number tag that restores polynomial waiting when Gaussian tags leave exponential waiting.

[Rare quiet bins can restore polynomial parity calibration](selector-driven-pointer-delay-buffer-quiet-bin-calibration.md) gives a necessary and sufficient variance-tail condition for polynomial waiting, and a finite photon-counting pilot that attains the same power bounds without a noise tag.

[Finite optical capture changes the parity calibration power](selector-driven-pointer-delay-buffer-finite-quantum-capture.md) gives matching waiting bounds for a capped passive receiver, an exact latency error floor, and the optimal weak-capture amplitude for a single transient-removing mode.

[Stored squeezing can compensate for finite capture coupling](selector-driven-pointer-delay-buffer-squeezed-capture-energy.md) proves matching waiting orders under an instantaneous photon budget and constructs a two-mode squeezed memory that recovers the unrestricted waiting power at the required energy scale.

[Hidden detector kicks and exact record recovery](selector-gaussian-clock-hidden-kick-readability.md) derives the conditional purity loss from unobserved Gaussian noise and bounds the error when a reader tries to recover the sign of a hidden impulse from the visible record and the retained clock.

[A sharper sign receiver for a hidden Gaussian kick](selector-gaussian-clock-optimal-kick-sign-receiver.md) determines the high-signal error coefficient by converging receiver bounds and shows a strict non-Gaussian advantage over homodyne. It also gives a generator-variance bound for arbitrary probes.

[Energy-matched probes for the sign of a hidden kick](selector-gaussian-clock-energy-matched-sign-probe.md) reduces arbitrary probe optimization to a compact problem over generator laws and constructs a non-Gaussian probe that improves on the Gaussian optimum at the same variance.

[How accurately a clock can read the sign of a hidden kick](selector-gaussian-clock-sign-probe-dual-bound.md) proves that exact binary readout through a regular unitary shift requires separated label supports. The all-probe lower bound and the explicit non-Gaussian receiver bracket the inverse-width coefficient within $1.76\times10^{-6}$.

[The variance cost of exact readout across a kick interval](selector-gaussian-clock-kick-gap-variance.md) shows that the required generator variance jumps by a factor of three when one kick difference becomes a shrinking interval. It constructs exact countable-spectrum probes approaching the limit and bounds the errors of finite truncations.

[Error rates on either side of the continuum readout threshold](selector-gaussian-clock-kick-interval-error-rates.md) proves that the optimal error for two narrow uniform kick intervals drops from quadratic to quartic at the continuum variance threshold. Its lower bounds hold for arbitrary width-dependent receivers and its upper bounds use two- and four-level clocks.

[The sharp quartic constant for finite-level clocks](selector-gaussian-clock-quartic-constant.md) proves that four levels are necessary for a rate better than quadratic, and attain the optimal quartic coefficient under a fixed level count or bounded scaled spectral radius.

[A growing spectrum beats the four-level quartic constant](selector-gaussian-clock-growing-spectrum-quartic.md) constructs a clock at the same critical variance whose quartic error coefficient is at most $80/81$ of the fixed-level optimum.

[A tighter bracket for the unrestricted quartic readout constant](selector-gaussian-clock-unrestricted-quartic-bracket.md) bounds the unrestricted coefficient between $1.54729\ldots$ and $1.58819\ldots$. It proves a variance cost for the spectral tail and gives a sparser detector attaining the new upper bound.

[The sharp quartic readout law across the critical variance](selector-gaussian-clock-sharp-quartic-law.md) closes the unrestricted coefficient at $1.5472942194\ldots$ and gives the error law for variance changes of order $a$.

[The quartic readout law for nonuniform kick intervals](selector-gaussian-clock-nonuniform-interval-law.md) derives the coefficient for even profiles with unequal widths and priors, including singular laws whose supports fill the intervals.

[The continuum readout law for skewed kick profiles](selector-gaussian-clock-skewed-interval-law.md) gives the sharp coefficient with arbitrary centered interval profiles and shows how relative skew changes the readout error.

[A finite kick grid costs less to read than a filled interval](selector-gaussian-clock-finite-grid-readability.md) constructs exact ten-level readers and a lower quartic upper coefficient for five-point profiles matching the uniform interval's hull and first four moments.

[The sharp variance slope for exact readout of the five-point kick grid](selector-gaussian-clock-sharp-five-point-variance.md) proves the unrestricted slope $37.5943229351\ldots$ using a spectral phase inequality and a ten-level exact clock attaining it.

[The sharp quartic error law for the five-point kick grid](selector-gaussian-clock-five-point-quartic-law.md) matches the unrestricted critical-variance lower bound with a ten-level receiver, and gives the full error law for variance shifts of order $a$.

[Ten generator levels are necessary at the sharp five-point bounds](selector-gaussian-clock-five-point-minimal-levels.md) proves the minimum count for the exact-readout and critical-error results, and an inverse-square variance penalty for exact readers limited to nine levels.

[The first-order variance cost of exact continuum readout](selector-gaussian-clock-exact-readout-variance-slope.md) constructs exact readers and proves the sharp linear increase in variance required as the kick intervals widen.

[The third absolute moment required by sharp continuum readout](selector-gaussian-clock-third-moment-cost.md) identifies the necessary high-momentum spectrum and proves a logarithmic third-moment cost to approach the sharp constants.

[The sharp logarithmic cost of a third-moment budget](selector-gaussian-clock-sharp-third-moment-log.md) gives matching leading constants for the third moment needed to approach exact-readout variance and critical-error optima.

[Higher generator moments have a sharp power cost](selector-gaussian-clock-higher-moment-power.md) proves matching power laws for every moment order above three and bounds the leading fourth-moment constants.

[The sharp fourth-moment budget for continuum readout](selector-gaussian-clock-sharp-fourth-moment.md) constructs a nonuniform spectrum that attains the fourth-moment lower bound, giving the exact resource curve for both variance and error excess.

[The optimal fourth-moment clock has a unique limiting spectral tail](selector-gaussian-clock-fourth-moment-rigidity.md) proves the necessity of the nonuniform equality spectrum and derives the small-budget edge of the critical error curve.

[The bandwidth needed for a finite clock to approach the continuum limit](selector-gaussian-clock-log-bandwidth.md) derives logarithmic bandwidth and level-count barriers and constructs finite clocks attaining the unrestricted coefficient at any superlogarithmic scaled radius.

[What spectral continuity buys a hidden-kick reader](selector-gaussian-clock-generator-spectrum-readability.md) proves the broad-kick limits for discrete and absolutely continuous generator laws, constructs singular continuous counterexamples, and identifies the density required for inverse-width error.

[Optimal measurement times for a freely drifting clock](selector-gaussian-clock-optimal-probe-schedule.md) gives the best placement and strength split for a specified Weyl harmonic at a fixed probe budget. It proves endpoint optimality for momentum-only reads and identifies the role of measurement phase.

[Finite kick budgets for phase-shaped clock probes](selector-gaussian-clock-finite-kick-budget.md) gives the total-kick limit for a momentum harmonic. It constructs a three-probe schedule that beats all two-probe schedules at finite budgets and identifies a small-phase regime where endpoints remain optimal.

[The exact threshold for an intermediate clock probe](selector-gaussian-clock-intermediate-probe-threshold.md) gives the exact budget separating globally optimal endpoint schedules from schedules improved by an interior probe. Its proof includes signed clock responses with overshoots.

[How an intermediate clock probe turns on](selector-gaussian-clock-probe-window-onset.md) solves the optimal continuous schedule just above the threshold. It gives the linear growth of its short interior window and the quadratic reduction in variance.

[Four clock probes attain the large-kick limit](selector-gaussian-clock-large-kick-four-probes.md) identifies the sharp large-budget coefficient at fixed readout strength. It constructs four probes that attain it and proves a strictly higher limit for three.

[The large-kick clock limit with a minimum probe spacing](selector-gaussian-clock-minimum-probe-spacing.md) proves the sharp spacing penalty and the strength threshold between the optimal three- and four-probe schedules.

[How fast four clock probes must move closer](selector-gaussian-clock-shrinking-probe-spacing.md) derives the first noise correction for four probes and its crossover as the minimum spacing shrinks with the kick budget.

[Five clock probes and the shrinking-spacing crossover](selector-gaussian-clock-five-probe-crossover.md) proves that a fifth probe improves the first correction from $M^{-1/6}$ to $M^{-2/9}$ and gives the exact minimum-spacing crossover at the new scale.

[The continuum clock limit at large kick budget](selector-gaussian-clock-continuum-large-kick.md) proves matching $M^{-1/3}(\log M)^{4/3}$ excess-noise bounds with arbitrary probe counts and continuous strength densities. It also identifies the required terminal concentration and the sharp exponents for each fixed probe count.

[A hard readout-rate cap for the continuum clock](selector-gaussian-clock-capped-readout-rate.md) finds the capped excess-noise order with an upper strength budget and the exact leading noise coefficient when fixed total strength must be used.

[Peak phase control in the continuum clock](selector-gaussian-clock-peak-phase-cap.md) proves the necessary and sufficient growth of the peak phase density for the large-kick limit, the matching joint noise order, and the sharp noise floor when the peak is fixed.

[The critical phase-control limit of the continuum clock](selector-gaussian-clock-critical-phase-control.md) gives the exact leading variance when the peak phase control grows on the squared-log scale. It proves how the phase and mandatory-strength time costs add, and computes the noise at the nominal threshold.

[The exact balance point with mandatory readout strength](selector-gaussian-clock-mandatory-balance.md) resolves the logarithmic noise law when peak control and mandatory readout exhaust the leading drift time. It gives the exact coefficient on the nominal curve and locates the adjacent boundary window.

[The optimal full-rate terminal response in the balance window](selector-gaussian-clock-optimal-terminal-response.md) solves the terminal phase switching problem and the restricted leading coefficient for decaying entry at full rate. It gives a sharper upper bound for unrestricted schedules.

[Optimizing entry into full-rate readout](selector-gaussian-clock-optimized-full-rate-entry.md) removes the fixed entry-slope assumption for positive monotone approaches and determines the improved leading coefficient. It constructs the attaining precursor under both phase caps.

[Placing mandatory readout strength in the balance window](selector-gaussian-clock-readout-placement.md) proves the sharp coefficient for amplitude-ordered responses with arbitrary readout placement and residual. It also derives the finite-budget strength allocation and gives a split-readout example for an overshooting response.

[A Hamiltonian regularity criterion](selector-hamiltonian-regularity.md) characterizes exact bounded and integrable-norm dilations by a two-time bound on intervention histories. Markov dephasing separates this bound from continuity of the reduced channels.

[A strong continuity criterion](strongly-continuous-selector-dilation.md) gives an exact unitary propagator when system actions are continuous on accumulated histories. It keeps the original record even across jumps in reachable memory, and includes the square-root regime of Brownian dephasing.

[Real and record-triggered interventions from dense grids](selector-stopping-time-grids.md) extends compatible marked grid data to real times and bounds the joint record-and-system error of rounding a finite adaptive strategy. A Brownian model reaches the square-root timing exponent.

[Accumulating weak selector interventions](selector-accumulating-interventions.md) gives convergence and a restart through the accumulation cut when the coherent and fresh-outcome deviations are summable in the stated norms. The commuting rotation example identifies the sharp trace-distance failure when the random or coherent contributions diverge.

[Readable records in bath configurations](selector-configuration-record.md) separates one-time equivariance from persistence of the original label. An oscillator example gives a quantitative position-history obstruction and a coupled pointer with a verified almost-sure current flow.

[A guided pointer for a countable-mode bath](selector-countable-mode-pointer.md) proves exact number readout and uniform convergence of truncated configuration paths in the vacuum-plus-one-excitation sector, with potentially unbounded mode frequencies.

[A guided pointer for unbounded particle number](selector-fourier-number-pointer.md) combines a phase pulse and Fourier conversion to register each number exactly. It gives a global flow for a countable-mode class and bounds the number of pointer jumps through the singular readout endpoint.

[Fourier readout with an evolving bath](selector-fourier-moving-bath.md) extends the number pointer to concurrent bath motion and bounded smooth interactions. It proves global guidance through the pulse and recovers the number encoded at the earlier cut even if occupation changes during readout.

[Number-changing dynamics during encoding](selector-number-changing-encoder.md) gives a conservation criterion for the fixed positive Fourier pulse and an exact transported coupling for a nonlinear two-mode bath.

[Local access to transported labels](selector-transported-label-locality.md) gives an exact support criterion for positive binary encoding and a sharp distinction between classical report error and full marked-state error in a continuous-time walk.

[Distributed readout of a transported label](selector-distributed-label-reader.md) identifies the shared entanglement needed for exact separate couplings with delayed meter pooling, and gives sharp coherence loss with a partially entangled pair.

[Communication and the cost of exact readout](selector-distributed-feedback-cost.md) gives the exact one-way threshold and the leading entanglement cost across a cut with arbitrary two-way feedback.

[An interactive reader below one ebit](selector-interactive-reader.md) gives explicit local measurements and feedback that realize the full marked bath instrument with a $(2/3,1/3)$ pair.

[Delayed readout with an always-on bath](selector-delayed-moving-reader.md) gives exact local capture and release in a two-site walk and a single-pointer reader that uses the coherent hopping.

[Late local readout in a continuum bath](selector-late-continuum-readout.md) proves a positive error floor after spreading at fixed control action and constructs exact encoding at an addressable initial cut.

[Quantitative limits for late local readout](selector-late-readout-bounds.md) gives explicit error floors at finite times and a sharp detector-radius law for short observation windows in the lattice walk.

[The full marked instrument at ballistic scale](selector-ballistic-instrument.md) gives the sharp diamond-error limit and the fourth-power radius law for small error.

[The outgoing-mode bound for long windows](selector-outgoing-mode-bound.md) makes the free lattice and spatial-continuum radius laws uniform in observation duration at subexponential control action.

[Late readout in a driven bath](selector-driven-scattering-readout.md) extends the radius law to persistent local drives and gives the modified threshold after single-impurity scattering.

[Exterior echoes and recovery of the selector mark](selector-exterior-echo-readout.md) gives sharp readout limits when controlled lattice reversal or a spatial phase pulse sends part of the packet back to the detector.

[Coherent readout with a moving detector](selector-moving-detector-readout.md) determines which velocity weights a prescribed moving region can read and gives an explicit shared-meter pulse construction.

[The moving detector action threshold](selector-moving-action-threshold.md) shows that $\sqrt{L/R_L}$ total coupling action is necessary for a fixed improvement and sufficient to approach the swept-mode readout to fixed tolerance.

[Peak-limited moving readout](selector-peak-limited-sweep.md) gives finite-duration pulses, different label and quantum error rates for a fast sweep, and the rate recovered by holding the detector on velocity rays.

[Extra time under a peak cap](selector-peak-sweep-time-tradeoff.md) gives matching full-readout error bounds between the fast sweep and fixed ray-hold allowance.

[Early stopping under a peak cap](selector-peak-early-stopping.md) proves the sharp $G^{-4/3}$ full readout rate at zero extra time and the matching crossover for adaptive monotone stops.

[Joint age and peak scaling](selector-joint-age-peak-scaling.md) proves the sharp error law along explicit simultaneous scalings of packet age, detector radius, peak multiple and time allowance.

[Shifted velocity bins](selector-shifted-bins-joint-scaling.md) widen the sharp simultaneous age and peak regime and identify faster direct tagging at stronger peaks.

[The per-cell tagging threshold](selector-per-cell-tagging-threshold.md) gives exact direct tagging at action $\pi/4$ for balanced ordered bin gates, with matching full and label error orders below it.

[The smooth traveling potential](selector-traveling-potential-threshold.md) gives the physical peak threshold for straight position-diagonal neutral tagging and an explicit calibration with error $O(L/R_L^2)$.

[Optimizing the neutral sweep](selector-neutral-sweep-optimization.md) gives the sharp peak-versus-deadline law, with a forward speed schedule and exact ray calibration for one or more occupied bands.

[Error below the neutral deadline](selector-neutral-deadline-error.md) gives the leading quadratic label risk and linear full error, including optimal velocity profiles and prior-dependent constants.

[The neutral-meter label frontier](selector-neutral-label-frontier.md) gives the exact label-risk allocation at all deadlines, including examples where a shorter sweep improves the result.

[The full neutral-meter frontier](selector-neutral-full-frontier.md) gives an exact matrix program for marked quantum error, with finite exposure brackets and optimal mixtures of prescribed paths.

[Certified continuum sweep allocation](selector-certified-sweep-allocation.md) gives a finite joint program with a converging error bracket for the optimal prescribed sweep and for randomized paths.

[The neutral-meter deadline with record-conditioned motion](selector-feedback-neutral-deadline.md) proves the same threshold for vanishing full marked error when the detector steers using live meter records in the continuum ray model.

[A finite-radius detector with feedback](selector-finite-radius-feedback.md) transfers this threshold to a free spatial Schrödinger bath when the radius grows faster than $L^{3/4}$ and remains sublinear in the packet age. The comparison is uniform over feedback trees and includes grazing and returning paths.

[Smaller detectors and contact time](selector-contact-time-ray-comparison.md) transfer the threshold for radii above $L^{1/2}$ when unusually long contact is confined to a small velocity set. This includes prescribed paths with waits or returns and feedback policies with a controlled family of trajectories.

[A conditional hold that breaks the ray approximation](selector-adaptive-hold-phase.md) shows that the unrestricted comparison can fail at and below $L^{3/4}$, even above the square-root radius scale. A narrow-window scan followed by a force pulse makes the kinetic phase observable in the final mark.

[The readout deadline from the returned wavepacket](selector-returned-packet-deadline.md) proves that the original high-fidelity deadline nevertheless holds for unrestricted classical steering throughout $\sqrt L\ll R_L\ll L$ on the free Schrödinger line.

[A transparent moving detector at fixed radius](selector-transparent-moving-front.md) gives a prescribed smooth potential that transmits each local crossing with the required meter phase. With strict deadline slack it returns the occupied packet with vanishing error even at a fixed sufficiently large radius.

[Resonant transmission below the ray deadline](selector-resonant-fixed-radius-deadline.md) constructs a fixed-radius regime where two smooth transmission resonances deliver the full mark at the geometric reach deadline. The ray deadline is strictly later in this regime.

[The sharp stationary scattering peak](selector-stationary-scattering-peak.md) proves that below the paired-resonance peak every stationary matrix potential leaves a nonzero vacuum-to-packet coherence, even with reflection and noncommuting meter couplings.

[Weak time-modulated readout at fixed radius](selector-driven-closed-channel-deadline.md) reaches the geometric deadline for any fixed positive peak. Two closed-channel resonances tuned by a prescribed drive give transparent transmission and an orthogonal meter mark.

[How fast the driven peak can shrink](selector-driven-shrinking-peak.md) gives a sufficient scale $\kappa_L\gg L^{-1/3}$ for the geometric deadline and an impossibility bound at $\kappa_L\ll L^{-1/2}$ for arbitrary classical feedback.

[The cube-root peak scale for a straight detector](selector-weak-peak-straight-converse.md) proves the matching exponent using the time spent by the evolving packet in the tube. It also bounds record-conditioned trajectories with a limited number of straight legs.

[The cube-root peak scale under unrestricted steering](selector-weak-peak-unrestricted-converse.md) transfers the matching exponent to arbitrary finite classical record trees and moving trajectories. Descendant records preserve a uniform localized free propagator, which bounds the actual residence time in the tube.

[One-pass action and accuracy](selector-one-pass-action-accuracy.md) gives matching inverse-square error bounds in the action multiple for sequential coherent schedules and a lossless moving readout construction on regular windows.

[Feedback within a fixed bin order](selector-feedback-one-pass-action.md) proves the same inverse-square lower bound when intermediate apparatus records control the gates and the budget applies only to total action along each history.

[The revisit tradeoff](selector-revisit-action-tradeoff.md) extends the action lower bound to sliding local blocks and gives the necessary and sufficient scale of revisitable excitation weight for exact readout.

[Physical sweep action and accuracy](selector-physical-sweep-action-accuracy.md) proves the inverse-square lower bound for finite-radius lattice and spatial detectors whose velocity rays stay within a fixed tube of their running maximum.

[Return distance and action](selector-return-distance-action.md) gives an inverse-square bound on the sum of readout error and backward ray lag, along with matching short capture-and-release loops and their deadline.

[The prescribed return deadline](selector-prescribed-return-deadline.md) proves the loop deadline is necessary even for paths that change with packet age and use arbitrarily many turns.

[Adaptive delivery times](selector-feedback-delivery-times.md) gives an absolute earliest-delivery bound and a charge-check protocol that returns some occupied packets earlier at the same worst-case deadline.

[Optimal speed-limited readout paths](selector-speed-limited-detector.md) gives the exact reachable velocity intervals, when a reversal helps, and the resulting time and error laws.

[Adaptive paths and randomized readout](selector-adaptive-detector-readout.md) proves the optimal label error is unchanged by feedback and certifies a full-instrument improvement from path randomization.

[The full adaptive selector optimum](selector-adaptive-instrument-optimum.md) gives a moment SDP lower bound and proves that balanced path mixtures attain it, including the symmetric two-sweep lattice example.

[Uneven velocity coverage](selector-uneven-adaptive-coverage.md) bounds the full adaptive error from a tail missed by every path. At the lattice band speed, two sweeps with a carried excitation slot give a better decay rate than controls that preserve each occupied velocity.

[The sharp lattice band-speed rate](selector-sharp-band-speed-rate.md) uses paired outgoing modes for a feedback lower bound and a mixture of sweep lengths with coherent excitation storage for the matching upper bound.

[The near-band-speed crossover](selector-near-band-speed.md) gives matching error orders as the speed cap crosses the lattice band speed and approaches full coverage.

[Velocity-edge power laws](selector-velocity-edge-exponents.md) give the sharp rates for other packet preparations and show how a relative phase can remove the logarithmic factor.

[Finite preparation width](selector-finite-preparation-width.md) gives the optimal known seed over a fixed number of consecutive lattice sites and proves the odd-width logarithmic cost survives retuning.

[The balanced-cut entanglement gap](selector-ppt-relaxation.md) gives the exact PPT cost and certifies a lower bound of $0.812608$ ebits for local protocols with any number of communication rounds.

[A continuum memory-rank test](continuum-memory-rank.md) gives a readable record with no finite-dimensional realization across a cut unless another memory resource is supplied.

[Continuum instruments with coherent memory](continuum-memory-rank.md#16-a-common-limit-with-coherent-quantum-memory) gives sufficient temporal composition and tightness conditions. [The spatial locality test](continuum-memory-rank.md#23-which-locality-premise-survives-the-continuum-construction) separately identifies the common local factorization needed to retain Bell locality.

[Exact readability and hidden marks](continuum-memory-rank.md#63-a-drift-only-diffusion-cannot-be-an-exact-finite-time-label-reader) explains why passive access to a noisy waveform does not establish R1 for a hidden label. [The hybrid continuum example](continuum-memory-rank.md#74-a-hybrid-continuum-selector-with-explicitly-readable-local-marks) combines diffusive trajectories with local jumps whose separate marks can be read exactly and passively.

[A clock condition for Bell collision counts](selector-collision-clock-limit.md) proves joint trace-norm convergence of the timed Bell record and final quantum state for fresh count pointers. Pulse-phase calibration gives order $h$. A scalar control exposes a raw-clock gap, and a peak bound gives the exact leading timing cost.

[Reading a Bell jump inside a weak collision](selector-intracollision-clock-readability.md) shows that a single timestamp threshold disturbs a continuum endpoint count law. A cancellation test gives an order-one lower bound for accurate whole-record readers, including adaptive repair. The calculation also identifies the sharp per-cell error scale at which repair can mask the effect in the final counts.

[A crossing timestamp carried by a one-way field](selector-outgoing-crossing-clock.md) gives a finite-width emitter whose exit record is passively readable downstream. Its joint instrument converges at order the source width, and a semibounded energy version bound controls a refining partition read.

[A stationary detector for the outgoing crossing clock](selector-stationary-crossing-meter.md) uses finite density-to-qubit gates at a fixed position to copy the original time bin. It gives a sharp boundary-error scale for nonnegative bin gates and a refining positive-energy implementation with explicit peak coupling and readout delay.

[Repeated emissions and a passive outgoing clock](selector-repeated-outgoing-counts.md) couples fresh propagating modes to a stationary number or parity meter without a hard occupation cutoff. It bounds whole-record aliasing and gives joint continuum convergence and vanishing delay for semibounded, synchronized source and detector pulses.

[Continuum feedback from delayed outgoing counts](selector-delayed-count-feedback.md) gives a joint record-and-state bound of order cell width plus detector delay for count-triggered quantum instruments. It controls adaptive semibounded source dynamics and tests the role of the rate bound and the clock label available to the controller.

[The diffusive limit of Bell pointer motion](selector-diffusive-bell-traffic.md) derives the Brownian innovation from fresh pointer configurations and the measurement drift from their actual flips. Directed flip counts and their Gaussian fluctuations retain pulse dependence even when the readable record and conditional state agree.

[Reading the initial signs of the diffusive innovation](selector-reading-diffusive-innovation.md) gives a sharp marked-readout obstruction under private pulse reversals. An early reader can restore the outgoing marginal, while its joint correlation with the original input signs fails both on the cell grid and after Brownian accumulation.

[Time resolution of quantum jump records](selector-microphase-jump-record.md) derives the phase-marked limit, a necessary and sufficient criterion for binned convergence, and the extra symmetric traffic created by fast sign changes of the quantum current.

[Time resolution of a continuous homodyne instrument](selector-homodyne-reader-resolution.md) gives an exact operational criterion in terms of the retained temporal modes. One rapidly modulated qubit detector has the same dephasing at every speed, while whole-period and half-period reports have different limiting information.

[The sharp drift budget for waveform readout](selector-sharp-diffusive-readout-budget.md) bounds the hidden-label information in a continuous detector current with shared noise. A Gaussian observation dominates all such bounded-budget adaptive measurements, with equality attained by a nondemolition qubit monitor.

[Two noncommuting readouts on a single homodyne current](selector-switched-noncommuting-homodyne.md) gives a quantitative instrument limit with feedback at completed cycles. Signed slot readouts converge to simultaneous $X,Z$ monitoring. Unsigned cycle totals retain exactly the vacuum law and give no information about the qubit output.

[Position and momentum on a switched homodyne field](selector-switched-canonical-homodyne.md) proves convergence of the full oscillator instrument uniformly over input states and cycle-boundary feedback. Perfect unsigned modes give vacuum reports. At nonzero leakage, a finite energy bound restores uniform readout accuracy.

[Spatial summability for a field reader](selector-field-mode-summability.md) gives a normal Fock-space instrument for square-summable linear probe strengths and a vacuum obstruction when that sum diverges. The independently controlled timing error can vanish even in the obstructed case.

[Bounded nonlinear interactions during field monitoring](selector-field-bounded-interaction.md) preserve the spatial summability criterion. A divergent covariance removes all finite-rank output weight uniformly over input states. A Weyl-Lipschitz Hamiltonian retains the signed readout limit while the interaction acts during each cycle.

[Unbounded two-body dynamics during field readout](selector-field-two-body-interaction.md) constructs a normal Fock-space instrument after removing the particle cutoff. The signed switched record converges with a number-moment bound. Under bounded one-particle covariance, divergent total strength sends the output out of every fixed number sector even with the interaction.

[Coulomb dynamics and the point-density readout](selector-coulomb-density-point-limit.md) gives an energy-controlled switched reader at fixed smearing. As the smearing shrinks at finite nonzero strength, compact tests retain only the fraction $e^{-nsT}$ of the Coulomb-evolved state. Divergent strength removes all compact-test weight.

[Point-density counts with local particle removal](selector-point-density-count-and-removal.md) identifies the escaping weight as the first-count probability. Removing the particle in the resolved region yields trace-norm convergence of the position and time record together with the state of the Coulomb-interacting survivors.

[A particle-number-preserving point reader](selector-point-reader-number-preserving-release.md) uses a local mode-transfer unitary to release the detected particle into a fixed-width orbital. The complete count record and final state converge in trace norm. Feedback retaining a particle in a shrinking click neighborhood leaves an escaping branch and incurs an inverse-square localization energy cost.

[Memory and energy of a coarse point reader](selector-point-reader-coarse-memory-energy.md) proves matching bounds for the release energy when the feedback receives only a spatial bin. The unresolved click state occupies order $(\delta/\epsilon)^3$ modes, and bounded-energy reversible feedback requires memory of that dimension.

[Feedback latency of a point reader](selector-point-reader-feedback-latency.md) gives the exact recoverable fraction for a fixed aperture. A controller matched to the evolved mode needs delay $o(\epsilon)$ for full first-count recovery. An undrifted transfer needs $o(\epsilon^2)$. A spectator Hardy estimate extends the aperture result to Coulomb dynamics.

[Finite control pulses for a point reader](selector-point-reader-finite-control-pulse.md) constructs an aperture-supported pulse while the Coulomb dynamics continues and controls repeated detection with dead times. The one-particle optimum links aperture capture to the integrated control norm.

[One-body feedback for a point reader](selector-point-reader-one-body-control.md) recovers the full count instrument by shifting spectator orbitals through a local sequence of modes. The occupied-target test bounds spectator-preserving fidelity, and the strong spectator limit requires growing mode rank and one-particle action $\pi$.

[Scalar-potential release after a point count](selector-point-reader-scalar-release.md) gives a one-particle construction confined to the aperture. The pulse attains the inverse-duration integrated force and inverse-square potential-variation orders required for rapid finite-width release.

[Guarded scalar release for overlapping particles](selector-point-reader-guarded-scalar-release.md) uses a local occupancy measurement to select a release radius after a count. A Hardy estimate controls the mean energy across radii and gives trace-norm convergence for the complete Coulomb record.

[Finite density meters for a continuum point reader](selector-point-reader-finite-density-meter.md) realize the guard with simultaneous one-body density couplings during Coulomb evolution. Disjoint transition shells bound the backaction uniformly across dyadic levels and give a joint record and state limit with explicit meter-duration scaling.

[Pinning the clicked packet during a density measurement](selector-point-reader-pinned-density-meter.md) uses a matched local scalar trap to keep the carrier in every meter's plateau. The complete record converges for any vanishing guard duration, with the timing requirement moved to the trigger and the specified trap strength.

The general question is whether the selector axioms supply the temporal, spatial and record premises in a physically specified continuum model. The examples above establish sufficient constructions and counterexamples in restricted classes.
