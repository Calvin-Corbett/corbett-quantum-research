# Can spontaneous emission choose which detector clicks?

The [competing-trigger law](independent-trigger-law.md) needs a physical event that can choose one detector channel in an individual run. Spontaneous emission is a candidate: an excitation decays, one quantum carries away the energy, and a receiving detector can amplify it. Two emitters coupled to a shared field test whether each decay can intrinsically select an emitter. **The rate of any independent, source-selecting emission compatible with the calibrated radiative dynamics is bounded by the slow decay rate of the pair.** In the ideal dark-state limit that rate is zero, even while the bright state emits. This is an obstruction to using every spontaneous emission as an independent local trigger.

## 1. Prepare an excitation that can decay in two places

Use two resonant two-level emitters with a single excitation, initially in the span of $|A\rangle=|eg\rangle$ and $|B\rangle=|ge\rangle$. Their common ground state is $|G\rangle$. Let $|\pm\rangle=(|A\rangle\pm|B\rangle)/\sqrt{2}$. The phases of $|A\rangle$ and $|B\rangle$ are chosen so that $|+\rangle$ is bright and $|-\rangle$ is dark or subradiant. In the symmetric Markov model, the coherent exchange Hamiltonian is diagonal in this basis and the radiative jump operators are

$$
L_\pm=\sqrt{\gamma_\pm}\,|G\rangle\langle\pm|,\qquad
0\le\gamma_-\le\gamma_+ .
$$

There is no drive or re-excitation during the hold. The pair can emit at most one quantum. The ordinary rates $\gamma_\pm=\gamma\pm\gamma_{12}$ depend on overlap of the couplings to the same radiation modes. Experiments already show the contrasting decay of the bright and dark states. Here those rates calibrate a limit on a proposed single-outcome process. [Lehmberg, two-atom radiation](https://doi.org/10.1103/PhysRevA.2.889). [Filipp et al., preparing a subradiant state](https://doi.org/10.1103/PhysRevA.84.061805). [Mlynek et al., two-emitter superradiance](https://arxiv.org/abs/1412.2392).

## 2. Test a physical release that chooses a source

Suppose a proposed microscopic event releases the excitation specifically at site $A$ or $B$ with equal rates $\lambda$. A pure excitation at the other site cannot cause that site's local event. If the events are mutually exclusive, the part of the instantaneous emission effect they represent is

$$
\lambda |A\rangle\langle A|+\lambda |B\rangle\langle B|=\lambda I .
$$

Equivalently, their jump operators can be $\sqrt{\lambda}|G\rangle\langle A|$ and $\sqrt{\lambda}|G\rangle\langle B|$. The calibrated total emission-rate operator is $K=\gamma_+|+\rangle\langle+|+\gamma_-|-\rangle\langle-|$. Any other emission outcomes must have a positive total rate effect, so $K-\lambda I\succeq 0$. Evaluating this on the dark state gives

$$
\boxed{\lambda\le\gamma_- .}
$$

The conclusion also holds for hidden events if they physically remove the excitation and add nonnegative probabilities to the calibrated emission rate. Resolving any part of that probability into source labels assumes distinct alternatives with no interference between the labelled events. The equal-rate bound is tight as a Markov model. Take two independent reservoirs with local rate $\gamma_-$ at each site and a shared symmetric channel of rate $\gamma_+-\gamma_-$. The three rate effects sum to $K$. A photon in an independent reservoir can drive a persistent local counter. A photon in the shared channel can drive a counter for that mode, with amplitudes from both sites entering its probability.

For example, starting bright, the probability of a source-selecting emission by $T$ in this independent-reservoir model is $(\lambda/\gamma_+)(1-e^{-\gamma_+T})$ for $\gamma_+>0$. The full probability of emission is $1-e^{-\gamma_+T}$. Bright emission therefore persists when the fraction of local events tends to zero. With truly independent and symmetric reservoirs ($\gamma_+=\gamma_-=\gamma>0$), the local jumps can exhaust the radiative rate. An input $a|A\rangle+b|B\rangle$ then has an exponentially timed source record with label probabilities $|a|^2,|b|^2$. Distinct reservoirs give a physical carrier for this record. The usual unitary coupling predicts the same counter statistics. Treating one emission as actual before any counter couples to the field is an additional premise.

## 3. Bound a source claim using only finite-time calibration

The instantaneous proof assumes a Markov rate. There is also a finite-time check of a fixed device that produces a source label for some of the emission events. Let $E(T)$ be the probability effect for at least one photon released by $T$ and $F_A,F_B$ the effects for a source claim attached to that release. These are positive operators on the initial single-excitation subspace. Any such labelled subevents of the calibrated emission satisfy $F_A+F_B\preceq E(T)$. Requiring probabilities affine in the input density matrix allows ordinary readout and any proposed new physical readout with that property. Independently calibrated pure inputs $A$ and $B$ specify what a correct or false source claim means here.

If both claims are exact, positivity and zero wrong-source probabilities force $F_A=q_A|A\rangle\langle A|$ and $F_B=q_B|B\rangle\langle B|$. Therefore

$$
\boxed{\frac{q_A+q_B}{2}\le\langle-|E(T)|-\rangle.}
$$

This holds for any dynamics producing the stated probability effects. For the calibrated symmetric Markov model, $E(T)$ has eigenvalues $1-e^{-\gamma_\pm T}$ in the collective basis. The bound is sharp for an unrestricted readout of the total radiated field. If $W$ maps the input to its emitted field component by $T$, $W^\dagger W=E(T)$. For $q$ equal to the smaller eigenvalue, the effects $q|A\rangle\langle A|$ and $q|B\rangle\langle B|$ form a submeasurement of $W^\dagger W$. For invertible $E$, write $W=VE^{1/2}$ with $V$ an isometry and measure the two corresponding field effects $VE^{-1/2}F_i E^{-1/2}V^\dagger$, with a third, inconclusive result. In the singular dark limit $q=0$. This proves attainability with field access and eventual readout. The construction only guarantees a measurement after collection. In the symmetric pure-field setting the construction is the known unambiguous-discrimination limit applied to the two conditional emitted wave packets. [Clarke et al., unambiguous discrimination of two optical states](https://arxiv.org/abs/quant-ph/0007063).

The bound also has a finite-error version. Define $q_A=\langle A|F_A|A\rangle$ and $e_A=\langle B|F_A|B\rangle$, with $q_B,e_B$ defined by reversing $A,B$. Positivity gives $|\langle A|F_A|B\rangle|\le\sqrt{q_A e_A}$, and similarly for $F_B$. Taking the dark-state diagonal of the two effects gives

$$
(\sqrt{q_A}-\sqrt{e_A})^2+(\sqrt{q_B}-\sqrt{e_B})^2
\ \le\ 2\,\Pr(\mathrm{emission\ by\ }T\mid -).
$$

This uses absolute probabilities per preparation, including abstention and no emission. A test must account for radiation into uncollected channels if the proposed label attaches to any release. At $\gamma T=1$ and $\gamma_{12}/\gamma=0.99$, the ideal device emits on $86.33\%$ of bright preparations by $T$, but the average error-free source probability on local preparations is at most $0.995\%$. The numbers are calculated for the idealized model.

## 4. What if a source is selected before it releases the photon?

Test a different physical process in the same system. Suppose an actual localization at site $A$ or $B$ can happen while the excitation is still stored. Use the candidate jumps $\sqrt{\kappa}|A\rangle\langle A|$ and $\sqrt{\kappa}|B\rangle\langle B|$. Their total hazard is $\kappa$ while an excitation is present. The location of a jump fixes the actual source at that moment, with its instantaneous squared-amplitude probability. It would destroy the bright-dark interference responsible for suppressing later light from a dark preparation. The model postulates both the site marks and their finite hazard.

The two surviving excited-state populations obey

$$
\dot p_+=-\gamma_+p_+ +\tfrac{\kappa}{2}(p_--p_+),\qquad
\dot p_-=-\gamma_-p_- +\tfrac{\kappa}{2}(p_+-p_-).
$$

Start in $|-\rangle$. Define $b=(\gamma_++\gamma_-+\kappa)/2$ and $d=\sqrt{(\gamma_+-\gamma_-)^2+\kappa^2}$. Then $p_+(t)=(\kappa/d)e^{-bt}\sinh(dt/2)$ for $d>0$. The integrated bright-mode photon probability is

$$
P_+(T)=\int_0^T \gamma_+ p_+(t)\,dt
      =\gamma_+\kappa T^2/4+O(T^3)
$$

at short times within the Markov model. For a perfect dark radiative channel and $\kappa>0$, the mean time to emit is $2/\kappa+2/\gamma_+$ for $\gamma_+>0$. This converts dark-state survival or released light into a constraint on the hypothesized pre-emission rate. A fixed symmetric device could calibrate the preparation and radiative rates with $A,B,+,-$ inputs and bound extra leakage as a function of the hold. Any extension to show a stable latch would need an interaction preserving the selected label beyond the jump under the subsequent dynamics.

Dephasing can already cause such leakage in ordinary electrodynamics. On the single-excitation sector the two localization jump terms sum to the same dissipator as random phase flips with operator $\sqrt{\kappa/2}(|A\rangle\langle A|-|B\rangle\langle B|)$. The phase flips never choose a site, and the two dissipators give the same subsequent photon count statistics for these preparations. Dark survival can exclude a specified fast physical localization rate. Excess leakage alone cannot distinguish such localization from phase noise, relative detuning, imperfect dark preparation, or other ordinary processes. [Shah et al., waveguide dark states and ordinary dephasing](https://doi.org/10.1103/PRXQuantum.5.030346).

## 5. Verification and consequence for the detector law

[Existing single-photon entanglement data](emission-selection-empirical-bound.md) independently constrain an irreversible emitter choice before the optical paths meet.

A numerical positive-effect optimization reproduced the zero-error deadline bound in 36 seeded bright/dark models, within $2.7\times10^{-12}$. A separate full three-level master-equation integration and bright-output count integration matched the proposed localization model within $4.7\times10^{-13}$. The finite-error inequality was checked on 100 generated positive-effect decompositions.

This checks a possible microscopic input to the trigger race. An emitted quantum can carry a local outcome when the interaction couples the alternatives to independent physical record channels. A shared emitter field limits even the rate at which source-selecting emissions can physically occur without changing the radiative data. The remaining step is to identify a physical law that produces one actual local mark.
