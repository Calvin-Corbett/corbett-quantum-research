# Can arbitrarily soft radiation choose a detector outcome by a deadline?

**Result.** For coherent radiation from two prescribed detector histories in flat spacetime, a finite-energy portion of the outgoing field cannot give a certain branch label on every trial. This remains true when the complete future waveform would have a nonzero memory, whose usual Fock-space occupation integral can diverge in the infrared. The bound uses the physical radiative observables available in a fixed retarded-time interval. It does not impose a sharp low-frequency cutoff. It gives an energy–duration limit on an exact, possibly inconclusive branch readout and quantifies why ordinary emitted radiation is weak in the small-source examples below.

## 1. The record and the measurement being tested

Normalize the real radiation waveform \(f_j(u)\) of branch \(j\) so that \(\int \|f_j(u)\|^2du\) is radiated energy. Its components include retarded-time radiative electric field or transverse gravitational news, weighted by their flux constants, all measured directions, and physical polarizations. The model is a free radiative field initially in a common vacuum covariance state, with a prescribed classical current or weak conserved stress-energy history in each branch. The resulting field states have the vacuum covariance and different classical mean fields. This is the linear coherent-source description used in [Danielson, Satishchandran and Wald](https://doi.org/10.1103/PhysRevD.105.086001). It restricts the detector to outgoing radiative observables, not source matter, Coulomb or Newtonian near fields, an independent boundary charge, or degrees of freedom on a horizon.

For a branch difference \(f=f_0-f_1\) on a complete history, define the Fourier transform \(\widehat f(\omega)=\int e^{i\omega u}f(u)\,du\). When the two alternatives have a finite difference in the one-particle norm, their root fidelity (absolute pure-state overlap) is \(B=\exp(-N_\Delta/2)\), with
\[
E_\Delta=\int \|f(u)\|^2du
  =\frac1\pi\int_0^\infty \|\widehat f(\omega)\|^2d\omega,\qquad
N_\Delta=\frac1{\pi\hbar}\int_0^\infty
                 \frac{\|\widehat f(\omega)\|^2}{\omega}\,d\omega .
\tag{1}
\]
Each positive-frequency mode contributes its energy divided by \(\hbar\omega\) to \(N_\Delta\). The energy of the difference field is positive and can be measured using branch-prepared waveforms. It is not the difference between two total radiated energies. The complex phase of the coherent overlap is immaterial to the record's distinguishability.

Define a conclusive result as a detector record that is possible for only one of the two alternatives. With equal priors let \(P_{\rm conclusive}\) be the probability of such unambiguous identification. Any unambiguous measurement has distributions supported on \((0,?)\) and \((1,?)\), respectively. Their classical coefficient of overlap is the geometric mean of the two inconclusive probabilities. Monotonicity under measurement makes it at least the quantum root fidelity. The mean inconclusive probability is at least the geometric mean. Thus \(P_{\rm conclusive}\le1-B\). If the apparatus instead guesses on every run, its probability of being correct is bounded by \((1+\sqrt{1-B^2})/2\). These are the discrimination criteria used below. [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042). [Danielson and Satishchandran, finite-region distinguishing and soft information](https://doi.org/10.1103/mk9b-3qzz).

## 2. Complete pulses that return to the same radiative field

Suppose the difference waveform is supported in \(0\le u\le T\) and has zero integral. Then \(g(u)=\int_0^u f(v)\,dv\) vanishes at both endpoints and is zero outside the interval. For real, square-integrable radiative components, one-sided Plancherel and Cauchy–Schwarz give
\[
\begin{aligned}
\hbar N_\Delta
&=\frac1\pi\int_0^\infty |\widehat f(\omega)|\,|\widehat g(\omega)|\,d\omega\\
&\le \|f\|_2\|g\|_2
\le \frac{T}{\pi}\|f\|_2^2
=\frac{TE_\Delta}{\pi}.
\end{aligned}
\tag{2}
\]
The bars in the first line are the norms over directions and polarizations. The last inequality is the Dirichlet Poincaré inequality, which follows by expanding \(g\) in sine modes on the time interval. It applies to the whole angular waveform, so collecting fewer directions cannot evade the bound.

The bound on conclusive selection becomes \(P_{\rm conclusive}\le1-\exp[-TE_\Delta/(2\pi\hbar)]\). For 99% conclusive records in a completed \(1\,\mu\mathrm{s}\) zero-memory pulse, its difference field must carry at least \(3.05\times10^{-27}\,\mathrm J\). This is a necessary lower energy, not a threshold that guarantees success. For any finite energy the bound is strictly below one.

## 3. A finite deadline even if the final waveform has memory

Memory is a nonzero integral of the radiative waveform. Its Fourier transform can be nonzero at zero frequency, making the complete-history integral in (1) diverge like \(\int d\omega/\omega\). This is the distinction between finite energy and finite occupation for asymptotic soft states. [Carney et al., infrared quantum information](https://arxiv.org/abs/1706.03782). [Danielson et al., completion of a radiative record](https://doi.org/10.1103/PhysRevD.112.025012).

Now give the observer only the radiative observables smeared at retarded times up to the deadline \(T\), with a common branch-independent history before \(u=0\). Work in the common displaced frame. Any coherent field with the same mean waveform on that region and the same vacuum covariance has exactly the same local characteristic functions there. These characteristic functions determine the observational statistics of the radiative algebra generated by Weyl operators. This statement does not presume a tensor factorization by retarded-time bin, or a relation between a finite time and any exact frequency cutoff.

Let \(E_T=\int_0^T\|f(u)\|^2du\) and \(M_T=\int_0^T f(u)\,du\). For a useful comparison, complete each waveform after the deadline by canceling its integral with a constant compensating waveform of duration \(L>0\). Their difference on that future interval is \(-M_T/L\). The two completions are zero-memory, finite-energy Fock pulses. They reproduce the restricted states on all signals available by the deadline. They need not describe how the physical detector will evolve after \(T\).

Apply (2) to the completed difference of length \(T+L\) and energy \(E_T+\|M_T\|^2/L\). A measurement restricted to the earlier observables cannot distinguish them better than one on the full completions. Minimize this sufficient bound over completion length. For \(E_T>0\), \(M_T\ne0\), its minimizer is \(L_*=\sqrt T\,\|M_T\|/\sqrt{E_T}\), giving the finite-deadline parameter
\[
\Lambda_T=\frac{(\sqrt{TE_T}+\|M_T\|)^2}{2\pi\hbar}
\le\frac{2TE_T}{\pi\hbar}.
\tag{3}
\]
If \(M_T=0\), use no tail. If \(E_T=0\), both restricted waveforms coincide. The right inequality uses \(\|M_T\|\le\sqrt{TE_T}\). Therefore every measurement of these radiative observables satisfies
\[
P_{\rm conclusive}(T)\le 1-e^{-\Lambda_T},\qquad
P_{\rm guess}(T)\le \frac{1+\sqrt{1-e^{-2\Lambda_T}}}{2}.
\tag{4}
\]

This construction requires only the radiative mean and accessible retarded-time interval; it uses no branch-dependent measurement assumptions about the future. If an experiment grants separate access to asymptotic charges or endpoint degrees of freedom as operators, or an independent coupling to the source, these are new observables outside the bound. A finite observed memory difference obtained by integrating the news inside the interval is included. The calculation does not address exact signaling in a curved-spacetime horizon algebra, where the affine and laboratory times and the physically available observables differ.

As a control, take a square prefix \(f=A\) for time \(T\) in one real mode. The prefix alone, continued by zero, has nonzero memory and a divergent complete occupation. For the comparison continuation with \(-A\) during the next \(T\), direct Fourier integration gives \(\hbar N_\Delta=(4\log 2/\pi)E_T T\). It is finite, whereas the sufficient bound from (2) is \((4/\pi)E_T T\). The two possible futures give the same coherent radiative statistics through the deadline; their different infrared behavior belongs to the completion, not to an already available record.

## 4. Physical scale for a split-and-return experiment

In a slow-motion, far-zone dipole or quadrupole example let the branch difference be \(g(u/T)=\sin^4(\pi u/T)\) times a constant moment, for \(0<u<T\), zero otherwise. Include supporting stresses or recoil in the quadrupole of an isolated source. Use prescribed differences of a full electric dipole \(\Delta p\) or a trace-free mass quadrupole with Frobenius amplitude \(\Delta Q\). For an electric dipole the radiative waveform is proportional to the second derivative. For gravity the flux-normalized news is proportional to the third derivative. Their time integrals vanish for the chosen profile. The two standard flux laws give
\[
E^{\rm em}_\Delta =
 \frac{(\Delta p)^2}{6\pi\epsilon_0c^3 T^3}\int_0^1(g'')^2 dx,\qquad
E^{\rm grav}_\Delta =
 \frac{G(\Delta Q)^2}{5c^5 T^5}\int_0^1(g''')^2 dx .
\]
The derivative integrals are \((2\pi)^4/4\) and \(5(2\pi)^6/8\). [Electric-dipole radiation](https://phys.libretexts.org/Bookshelves/Electricity_and_Magnetism/Essential_Graduate_Physics_%28Likharev%29/08%3A_Radiation_Scattering_Interference_and_Diffraction/8.02%3A_Electric_Dipole_Radiation). [Blanchet, trace-free quadrupole and flux](https://link.springer.com/article/10.12942/lrr-2014-2).

| Prescribed example, \(T=1\,\mu\mathrm{s}\) | Difference field energy | Upper probability of an exact label |
|---|---:|---:|
| Electric dipole amplitude \(e\times 1\,\mu\mathrm m\) | \(2.22\times10^{-45}\,\mathrm J\) | \(3.36\times10^{-18}\) |
| Mass quadrupole amplitude \(10^{-15}\,\mathrm{kg\,m^2}\) | \(2.12\times10^{-49}\,\mathrm J\) | \(3.20\times10^{-22}\) |

These are illustrative classical source profiles in the coherent radiation model, not inferred properties of a real detector. The exponents in (2) for those shapes scale as \(T^{-2}\) and \(T^{-4}\) at fixed moment amplitude, while the slow-source approximation is valid. A matched change of the split-and-return waveform, plus independent recording of the emitted radiation, can therefore distinguish an ordinary radiation contribution from a candidate rule that fires simply after the mass distribution has spent a certain dwell time at its maximum separation. Ordinary phase leakage and mechanical motion unrelated to the calibrated moments need separate controls.

In the ideal *complete-pulse* electromagnetic setting one can reach the pure coherent states' unambiguous discrimination limit. Split the pulse equally; in one output displace by the known waveform that nulls branch 0, and in the other null branch 1. A click then rules out one branch. In either branch the bright output has mean occupation \(N_\Delta/2\), so the probability of an exact label is \(1-e^{-N_\Delta/2}\). This is the coherent-state receiver of [Banaszek](https://arxiv.org/abs/quant-ph/9901067), used here as an attainable control on what emitted radiation could supply to a detector. The ideal receiver uses photodetection as a primitive. It provides an exact logical record on some trials but leaves the mechanism behind a photodetector's one realized click open.

### Checks

Independent logarithmic-kernel integration in time tested 360 seeded, multicomponent piecewise constant waveforms, including exact zero-memory pulses and optimized memory-canceling completions. Twelve cases were checked by direct Fourier quadrature with maximum absolute difference below \(2\times10^{-7}\) in the dimensionless calculation. The two-part square-pulse result agrees with \(4\log 2/\pi\), and independent quadrature checked the two smooth-source energy factors. Seed 20261210. No new detector measurements were used.
