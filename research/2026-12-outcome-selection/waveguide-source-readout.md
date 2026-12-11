# Can a click in a shared waveguide tell which emitter fired?

Two emitters can have an identical total emission clock even when left and right clicks do not reliably tell which emitter held the excitation. I derive the best common clock for declarations that never name the wrong source. It depends on how much of the outgoing radiation the receiver can combine, including whether it can combine amplitudes at different times. A phase-noise model calibrated to measured microwave spectra makes exact real-time declarations impossible when the radiation is read without the dephasing environment, while leaving the total emission clock unchanged.

## The outcome readout is a physical part of the trigger

Use the single-excitation states $|A\rangle=|eg\rangle$ and $|B\rangle=|ge\rangle$. Represent radiation at each time $t$ by a linear map $M(t)$ from the initial emitter amplitude to the vector of output-port amplitudes. This representation assumes one excitation, a Markov guide, and no unresolved noise that makes the time-conditioned radiation mixed. Any calibrated connector or radiation losses included in $M$ only reduce its collected intensity. Its time-dependent Gram matrix is $G(t)=M(t)^\dagger M(t)$. Without a port selection, $v^\dagger G(t)v\,dt$ gives the emission probability for preparation $v$.

A balanced receiver that declares the input site without error and implements the [independent-trigger law's](independent-trigger-law.md) calibrated weights at each instant must have input effects $h(t)|A\rangle\langle A|$ and $h(t)|B\rangle\langle B|$. The remaining outcome is inconclusive. Positivity gives $h(t)I\preceq G(t)$. The sharp rate is

$$
h_*(t)=\lambda_{\min}(G(t)).
$$

For $h_*(t)>0$, a receiver with linear filter $\sqrt{h_*(t)}\,M(t)^+$ achieves it, where the superscript denotes the pseudoinverse. The filter is a contraction so it can be realized with linear optics and a failure port, followed by counting the two outputs. If the rank is below two, no positive common rate exists. Here “site $A$” means the emitter holding the excitation at preparation. Exchange can move the excitation before it radiates.

If the receiver can preserve amplitudes coherently within a time bin $B$, it can use the same construction with the map from the initial emitter states to the output waveform restricted to $B$. The maximum conclusive probability in that bin for either pure site is $\lambda_{\min}(\int_B G(t)\,dt)$. Merging bins can increase the total conclusive probability because the minimum eigenvalue is superadditive. The larger bin grants access to interference between times and delays the declaration. A classical record of the separate click times lacks that operation.

## A reciprocal guide has two distinct clock limits

In a lossless reciprocal guide with equal isolated radiation rate $\gamma$ and separation angle $\phi=kd$, the standard Markov decay matrix and exchange are $\Gamma=\gamma(I+\cos\phi\,X)$ and $J=(\gamma/2)\sin\phi$, with Hamiltonian $JX$ and $X$ the site-swap Pauli operator. The port-coupling matrix $C$ has rows $\sqrt{\gamma/2}(1,e^{\pm i\phi})$. Then $M(t)=C\exp[(-iJX-\Gamma/2)t]$. Exchange and decay commute in this symmetric example. The eigenvalues of $G(t)$ are $\gamma_\pm e^{-\gamma_\pm t}$ for $\gamma_\pm=\gamma(1\pm|\cos\phi|)$ in descending order of initial rate. [Waveguide-QED coupling and exchange](https://arxiv.org/abs/1305.7135) · [Measured directional emission with a tunable exchange control](https://doi.org/10.1038/s41567-022-01869-5)

For $0<|\cos\phi|<1$, the optimal probability of making an error-free site declaration with a time-resolved receiver improves or diminishes with the radiation overlap according to

$$
\int_0^\infty h_*(t)\,dt
=1-e^{-\gamma_-t_c}+e^{-\gamma_+t_c},
\qquad
t_c=\frac{\log(\gamma_+/\gamma_-)}{\gamma_+-\gamma_-}.
$$

At overlaps 0.10, 0.50, 0.90 and 0.99 the balanced conclusive probabilities are 0.926, 0.615, 0.196 and 0.031. For each overlap strictly below one, both modes eventually radiate, so $\int_0^\infty G(t)\,dt=I$. A receiver that can combine the entire outgoing wave coherently can recover the initial site with probability one in this ideal model. At overlap one, the exact dark component invalidates that full-emission conclusion.

At quarter wavelength the overlap vanishes, so $G(t)=\gamma e^{-\gamma t}I$. Every input has the same total clock. Nevertheless the left and right port effects are proportional to $I\pm Y$ at emission, with $Y$ the imaginary off-diagonal Pauli operator, up to channel labeling. Coherent exchange rotates that receiver basis relative to the **initial** source as the clock runs. Without exchange cancellation, $2J=\gamma$. Raw direction then gives a 75.0% correct site guess with equal priors over a complete emission. Direction plus click time increases this to 77.3%. Mixing the ports coherently in the time-dependent basis gives 100% in the pure radiation benchmark.

## An unobserved bath can remove the exact real-time record

Consider equal quarter-wave radiative rates and independent pure dephasing on the two emitters. With site-label coherence decay rate $\kappa>0$, the radiation state in a time bin is the unitary port image of the remaining emitter state, weighted by $\gamma e^{-\gamma t}$. Conditional on no emission, the initial site state's Bloch components obey

$$
\frac{d}{dt}\binom{y}{z}=
\begin{pmatrix}-\kappa&-2J\\2J&0\end{pmatrix}\binom{y}{z},
\qquad
(y_A,z_A)(0)=(0,1),\quad (y_B,z_B)(0)=(0,-1).
$$

The squared norm has derivative $-2\kappa y^2$. With $J\ne0$, both initial sites have some nonzero $y$ in every open interval after preparation. Their conditional radiation states are thus both full rank in the two-port output at each $t>0$. Every nonzero effect on those ports can occur under both site preparations. In this model, an instantaneous port receiver without the bath record has **zero** exact conclusive rate. The total emission distribution is still $\gamma e^{-\gamma t}dt$.

Approximate classification remains possible. The best instantaneous port mixer measures along the Bloch vector at that time. Its correct-guess probability by the end of emission is $\tfrac12+\tfrac12\int_0^\infty \gamma e^{-\gamma t}\sqrt{y_A^2+z_A^2}\,dt$. A receiver that records raw ports and time instead uses $|y_A|$. The full-pulse pure-state construction above is a separate limit that assumes no unobserved dephasing.

I refit the lowest five drive-power records for each isolated qubit in Redchenko et al.'s Figure 1. I divided by the archived complex background and fit a one-pole complex transmission with an affine residual gain over ±17 MHz about 6.129 GHz. The resulting radiative rates divided by $2\pi$ are 5.037 and 5.090 MHz, with coherence linewidths of 4.788 and 5.024 MHz. These differ from the published approximately 4.4 MHz radiative and 3.9 and 4.3 MHz coherence rates. The radiative refits vary by about 0.2 MHz across the tested fit windows. The modeled pair is rebias-matched and assigned the mean radiative rate. I interpret the linewidth in excess of that emitter's half-radiative rate as Markov pure dephasing for the calculation. The isolated weak-drive spectra alone do not verify that noise model. [Redchenko et al., Figure 1](https://doi.org/10.1038/s41467-023-38761-6) · [Archived scattering traces](https://doi.org/10.5281/zenodo.7858567)

| Rates used for the quarter-wave calculation | Radiative lifetime | Raw direction | Direction and time | Coherent instantaneous mixer |
| --- | ---: | ---: | ---: | ---: |
| Archive refit | 31.4 ns | 67.0% | 67.2% | 90.4% |
| Published rates | 36.2 ns | 67.5% | 67.7% | 90.7% |
| No phase noise, uncanceled exchange | Any | 75.0% | 77.3% | 100% |

The percentages are predictions for prepared-site identification under the specified free-emission dynamics. Testing these success rates requires a prepared-site emission experiment and the specified receiver.

## Separate a phase disturbance from an irreversible site decision

The same reduced dephasing generator follows from two physical hypotheses. Random phase flips $Z$ at rate $\kappa/2$ produce $(\kappa/2)(Z\rho Z-\rho)$. Sharp projective site decisions at rate $\kappa$, with their results discarded, give the same generator because $\mathcal D_Z\rho=(\rho+Z\rho Z)/2$. These models therefore give identical reduced emitter and radiation readouts when the noise record is discarded, including during coherent exchange. The reduced evolution alone cannot tell which process occurred.

Prepare the emitters entangled with a protected reference and arrange a phase-noise control with an independently accessible record. A recorded phase-flip trajectory gives a known conditional unitary from the emitter to a time-tagged pair of output ports. A late inverse can undo it and recover reference entanglement. A genuinely irreversible site decision dephases the two alternatives and breaks the entanglement across the reference. In the constant-rate benchmark the chance of that decision before emission is $\kappa/(\kappa+\gamma)$. Hence even with perfect later local correction the average Bell overlap in that hypothesis is at most $1-\kappa/[2(\kappa+\gamma)]$. The two calibrations give ceilings of 0.758 and 0.768. These are predicted for that sharp-decision hypothesis, with all successfully collected emissions counted and matched collection across the hypotheses. A real scattering linewidth offers no guarantee that the laboratory can access its natural environment record. The proposed positive control uses logged phase operations or a coherently monitored auxiliary receiver.

This gives two requirements for a microscopic trigger law. A location label needs an actual receiver that can extract it from the collected field. A phase-disrupting process with the same measured linewidth needs a separate experiment to establish whether a location was irreversibly selected. The controlled exchange and directional emission needed for such a test have precedents, including coherent directional emission and absorption between two separately controlled modules. [Almanakly et al., directional absorption and remote entanglement](https://doi.org/10.1038/s41567-025-02811-1)

Run [waveguide_source_readout_check.py](waveguide_source_readout_check.py) with the [Redchenko archive](https://doi.org/10.5281/zenodo.7858567) as the positional argument. It uses Python, NumPy and SciPy, verifies the archive checksum, and checks the exact filter, time-bin and noise formulas against matrix and quadrature calculations.

