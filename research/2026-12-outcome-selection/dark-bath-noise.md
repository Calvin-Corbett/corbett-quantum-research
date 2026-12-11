# Could a steady background force account for the noise that might select an outcome?

**Result.** In a silicon mechanical resonator, the deposited pulse data require different dark occupancies at different laser repetition rates if the measured mechanical damping applies. Even conservative use of the reported intervals leaves a gap of about 0.65 phonons. A steady, white force source can account for only part of the noise in that model. The calculation also gives a way to distinguish a classical force from a thermal bath under independent temperature calibration, and shows why neither the heating nor damping can establish that the noise chose a result.

## 1. Separate the fast decay from the steady noise

The experiment uses a 5.358 GHz mechanical mode in a release-free optomechanical crystal and detects sideband photons to estimate its occupation. I re-fit the ten released light-off ringdown points in Fig. 3(d) to \(A e^{-\gamma_0 t}\), weighting by the tabulated errors. This gives \(\gamma_0/(2\pi)=0.6610\pm0.0199\) MHz, consistent with the published 0.660 MHz. A separate weighted fit to the ten Fig. 5(f) pump–probe occupations yields \(\gamma_{\rm coh}/(2\pi)=0.6107\) MHz and a remaining occupation of \(0.824\pm0.046\). The Fig. 5(f) CSV labels its time column `ns`. I used microseconds, as on the published delay axis and in the depicted pulse sequence. These fits use independent point weights as a descriptive replay. The physical origin of the slow reservoir is still open in the paper. [Published experiment, Figs. 3 and 5](https://www.nature.com/articles/s41467-026-79092-6), [Deposited data](https://zenodo.org/records/21905754).

For the ten repetition-rate measurements of Fig. 5(e), write \(n_i\) for the occupation just before a 100 ns pulse, \(n_f\) for the fitted asymptotic occupation with the pulse held on, and \(n_{\rm end}\) for the population when it actually ends. Under positive on-pulse damping, \(n_{\rm end}\) lies between \(n_i\) and \(n_f\). A single, constant dark bath plus a steady white force would give one effective dark occupation \(n_0\) and

\[
n_i=(1-r)n_0+r n_{\rm end},\qquad
r=e^{-\gamma_0(1/R-T_{\rm pulse})}.
\]

This steady-cycle equation lets us bound \(n_0\) without fixing the rate during the short optical pulse. The lower bound uses the smallest allowed \(n_i\) and the largest allowed \(n_{\rm end}\). The upper bound uses the largest allowed \(n_i\) and assumes only \(n_{\rm end}\ge0\). Specifically, for the deposited error-bar endpoints \(n_i^-\), \(n_i^+\), \(n_f^+\), the admitted range is contained in

\[
\left[\max\!\left(0,\frac{n_i^- -r\max(n_i^+,n_f^+)}{1-r}\right),\ \frac{n_i^+}{1-r}\right].
\]

I treated the lower and upper columns in Fig. 5(e) as the labeled asymmetric error magnitudes around the reported occupations. Comparing both endpoint rows in this way gives an interval consistency check rather than a joint statistical confidence calculation.

At \(R=19.930\) kHz the unused interval is 50.076 µs, and the data require \(n_0\in[0.1264,0.1897]\) at nominal damping. At \(R=605.327\) kHz the unused interval is 1.552 µs, and the same model requires \(n_0\in[0.8467,1.0785]\). The lower bound at the fast rate exceeds the upper bound at the slow rate by 0.657 phonons. Even \(\gamma_0/(2\pi)=0.55\) MHz leaves a gap above 0.65. Solving for the maximum damping compatible with a common floor gives a necessary \(\gamma_0/(2\pi)\le0.1203\) MHz, far below either measured ringdown. The upper and lower bounds are monotonic in damping in opposite directions. The conclusion assumes the ringdown damping carries into the repetition-rate test, the deposited occupations describe this mode, and the dark interval has one common time-independent generator. Optical history affecting the bath, changing the damping, or changing the inferred occupation can evade that model. The authors likewise observe slow, optically dependent noise. [Fig. 5 and pulse sequence](https://www.nature.com/articles/s41467-026-79092-6).

For a constant additive excitation rate \(C\) in the dark and nonnegative heating from ordinary sources, the slowest sequence implies \(C\le0.1897\gamma_0\), or about \(7.9\times10^5\) quanta/s at nominal damping. This is an attribution ceiling in this optically driven experiment, with every unassigned excitation counted in favor of the extra force. It gives neither a detection nor a competitive universal bound on gravitational collapse.

## 2. What can upward and downward transitions identify?

For a weak force coupled linearly to one oscillator, define \(U\) and \(D_{\downarrow}\) as the upward and downward rates per oscillator ladder factor. In the Markov and secular model, \(\mathcal L=U\mathcal D[a^\dagger]+D_{\downarrow}\mathcal D[a]\), where \(\mathcal D[L]\rho=L\rho L^\dagger-\{L^\dagger L,\rho\}/2\). The rates are proportional to the force's ordered spectra at \(-\Omega\) and \(+\Omega\), respectively. A real stationary classical force contributes equally to both at this order. The difference \(D_{\downarrow}-U=\gamma\) is the net damping, and \(\dot{\bar n}=U-\gamma\bar n\). [Clerk et al., quantum noise spectra and detailed balance](https://arxiv.org/abs/0810.4729).

Suppose the other forces come from independent passive equilibrium baths at genuinely calibrated temperatures between \(T_{\min}\) and \(T_{\max}\). Each gives nonnegative \(\gamma_b\) and an upward contribution \(\gamma_b n_B(\Omega,T_b)\). Summing gives the sharp interval for a symmetric excess rate \(C\),

\[
\max(0,U-\gamma n_B(\Omega,T_{\max}))\le C\le U-\gamma n_B(\Omega,T_{\min}).
\]

The endpoints are attainable by choosing the corresponding equilibrium occupations and putting the rest of \(U\) into symmetric excitation. An upper endpoint below zero rejects the assumptions. The bound uses local bath calibration. The temperature of a cryostat or an occupation-derived effective temperature alone does not fix the temperature of each local bath in a driven device. At 5.358 GHz the ideal Bose occupation is 0.00588 at 50 mK and \(6.8\times 10^{-12}\) at 10 mK, illustrating how consequential this distinction can be. The measured chip data above do not establish a usable independent ceiling for all local baths.

Even complete monitoring of the oscillator alone cannot distinguish certain mechanisms in this model. With one bath of occupation \(n_b\) and damping \(\gamma\), adding the symmetric term \(C(\mathcal D[a]+\mathcal D[a^\dagger])\) gives exactly the generator of a warmer bath at occupation \(n_b+C/\gamma\). Both have identical oscillator outcomes for arbitrary preparations and interleaved oscillator-only operations when the same Markov model applies throughout. An independent bath measurement or a controlled change of thermal coupling is essential to identify the symmetric component.

## 3. Address the outcome itself with a second record

For a white linear force on a physical displacement \(X\), parameterize the ensemble evolution by \(-D_X[X,[X,\rho]]/\hbar^2\). In the oscillator secular limit the rate above is \(C=2D_X x_{\rm zpf}^{2}/\hbar^2\). For two held paths with displacement separation \(d\), the coherence decay rate is \(\Gamma_\phi=D_X d^2/\hbar^2=(C/2)(d/x_{\rm zpf})^2\). This comparison requires a common coupling to the same calibrated coordinate and a white spectrum between the two experiments. A colored force and a nonlinear mass-density localization law need their own spatial and spectral response. [Mechanical noise tests of collapse](https://arxiv.org/abs/1411.4341).

The same double commutator permits a real stochastic Hamiltonian force or a continuous measurement of \(X\). In the force model, a complete external log of the force is independent of the prepared path and predicts the phase correction. In the measurement model, an ideal available record can be normalized as \(dY=(2\sqrt{2D_X}/\hbar)\langle X\rangle dt+dW\). For two equally likely fixed paths at \(X=\pm d/2\), the integrated record distinguishes them with error \(\Phi(-\sqrt{2\Gamma_\phi T})\), where \(\Phi\) is the standard normal CDF. The force log gives chance-level guesses between those same preparations. Thus an independent candidate noise record can be tested either for phase prediction or for Born-weight updating through a correlated path signal. A continuous measurement record still approaches a sharp outcome over time. [Continuous measurement model](https://arxiv.org/abs/quant-ph/0611067), [Finite dephasing and exact finite-time selection](README.md).

The single-mode experiment would prepare zero or one phonon with matched optical history, vary the time in the dark, and measure initial population slopes. The zero-phonon slope is \(U\). Subtracting the one-phonon slope from it gives \(\gamma\). An independent thermal calibration then bounds a steady symmetric component before any claim about its source. A second experiment would use a tagged source or protected reference to test correlations with an external candidate record under matched force power. The measured optomechanical data already constrain the stationary explanation. They do not identify any universal field that provides a real path record or an actual outcome.

The [checker](dark_bath_noise_check.py) verifies the three data hashes, replays the fits and dark-floor intervals, and tests the equal generators and passive-bath bounds on 500 seeded examples each. Run it with Python, NumPy, SciPy, and the [deposited figure tables](https://zenodo.org/records/21905754).
