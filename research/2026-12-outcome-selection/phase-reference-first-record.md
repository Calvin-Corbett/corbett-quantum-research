# Which photon count first fixes a phase-coded detector result?

11 December 2026 · [Independent checker](phase-reference-selection-clock.py) · [Four-phase detector data](https://doi.org/10.1103/PRXQuantum.2.020305)

An outgoing optical signal can supply an exact detector label through destructive interference. Check one port where each candidate signal would be vacuum. A click in that port eliminates that candidate. The first exact report occurs when three alternatives have been eliminated in a four-path detector. An earlier click can still carry partial information. The same outgoing field, counted directly without comparing its phase, gives an ordinary stream of clicks that carries zero path information. These statements use photon counting as the physical recording operation. They do not derive the occurrence of one microscopic detection event from unitary dynamics alone.

## 1. Quantifying the record available by a deadline

Consider $M$ possible pointer alternatives $j$ prepared with equal weights. Couple them nondestructively to an outgoing optical pulse so that branch $j$ writes a coherent amplitude $\sqrt\mu\,\omega^j$, where $\omega=e^{2\pi i/M}$ and $\mu$ is the integrated mean signal photon number accrued by the deadline. For a flat pulse, $\mu=\Phi_s T$ at time $T$ and flux $\Phi_s$. The pointer alternatives can be prepared separately to calibrate reporting errors. The same coupling can then be used with their coherent superposition.

With a known phase reference, the Gram matrix of the received states is circulant with entries $G_{jk}=\exp[\mu(\omega^{k-j}-1)]$. Its Fourier eigenvalues are $M$ times the Poisson probabilities of photon number modulo $M$. To see the exact report ceiling, symmetrize any receiver over the cyclic phase rotations. An exact receiver of conclusive probability $S$ has a success output of norm $\sqrt{S}$ for each input in a distinct label sector. The failure output must have Gram matrix $G-SI\succeq0$. Conversely any such residual Gram matrix gives a valid isometry on the input span, with orthogonal conclusive labels. Thus the maximum is $\lambda_{\min}(G)$. This is the established symmetric-state unambiguous discrimination bound. [Chefles and Barnett](https://doi.org/10.1016/S0375-9601(98)00827-5) · [Izumi et al., Appendix A](https://arxiv.org/abs/2009.02558v3).

Now let the receiver have access to a reference beam with mean photon number $\rho$ and a common, uniformly unknown optical phase. The available joint state is the phase average of the signal and reference together. It is block diagonal in their total photon number $N\sim\operatorname{Poisson}(\mu+\rho)$, and the distribution of $N$ is independent of $j$. At fixed $N$, the two-mode state is pure with amplitudes

$$
\sqrt{\binom{N}{k}p^k(1-p)^{N-k}}\,\omega^{jk}|k,N-k\rangle,\qquad p=\frac{\mu}{\mu+\rho},\quad 0\le k\le N.
$$

The states in the sum above span at most $N+1$ Fourier sectors. Measuring total photon number preserves the conditional state and makes the optimal sector receiver available. Conversely, any POVM on this block-diagonal input has the same probabilities as its block-diagonal part, and zero overall error requires zero error in each sector. The exact finite-reference ceiling is

$$
S_M(\mu,\rho)=M\sum_{N=0}^{\infty}P(N)\min_{0\le r<M}
\Pr[\operatorname{Bin}(N,p)\equiv r\pmod M]. \tag{1}
$$

The bound includes any declaration time reported up to the deadline. Coarsening all such declarations into their labels is a POVM on the received light. It does not require the receiver to wait until the deadline. The optimum at one deadline can be implemented by a joint sector receiver on the received light.

For $M=4$ and equal intensities, (1) agrees with the established polarization result in van Enk's Eq. (19) when expressed in terms of the total intensity $\lambda=\mu+\rho$. For even positive $N$ the conditional failure probability is $2\,2^{-N/2}$, and for odd $N$ it is $\sqrt{2}\,2^{-N/2}$. The vacuum never yields a label. Averaging gives $1-S_4=e^{-\lambda}[2\cosh(\lambda/\sqrt{2})+\sqrt{2}\sinh(\lambda/\sqrt{2})-1]$. The sector form above also handles arbitrary intensities and alphabet size. [Van Enk, Sec. III.D–E](https://arxiv.org/abs/quant-ph/0207138).

With no phase reference, all $M$ phase-labelled signals have the same optical density matrix and the ceiling is zero. Exchanging the signal and reference permutes the residues $k\mapsto N-k$, giving $S_M(\mu,\rho)=S_M(\rho,\mu)$. Because a receiver with known absolute phase could generate the reference locally and simulate the phase average, (1) is bounded by the unlimited-reference ceiling with signal $\mu$, and by symmetry with signal $\rho$. For four phases, a reference with one mean photon therefore limits the conclusive fraction to 24.55%, regardless of signal strength, if there is no other phase reference. As $\rho\to\infty$ at fixed $\mu$, the binomial law conditional on $N$ tends in probability to Poisson$(\mu)$, recovering the ideal phase reference formula.

For simultaneous finite nonzero fluxes at onset, the earliest nonzero sector is $N=M-1$. Its smallest residue weight is $\min(p,1-p)^{M-1}$, attained at an end of the binomial distribution. It follows that

$$
S_M(\Phi_s T,\Phi_r T)
=\frac{M\min(\Phi_s,\Phi_r)^{M-1}}{(M-1)!}\,T^{M-1}+O(T^M). \tag{2}
$$

For four phases the fourth alternative first becomes exactly readable at order $T^3$. The unlimited-reference cap has the same cubic onset with the signal flux in the coefficient. An independent nonzero initial hazard predicts a linear fraction of reports, which fails this bound if all the operative information is in these optical modes and the report must be exact.

## 2. A physical mechanism that supplies the first exact report

Split both the signal and its co-propagating reference equally into $M$ arm pairs. In arm $k$, choose a passive beam splitter and relative phase so its counted output is dark for hypothesis $k$. The signal amplitude coefficient has squared modulus $\rho/(\mu+\rho)$ and the reference coefficient has squared modulus $\mu/(\mu+\rho)$. The other output leaves the receiver. For fixed proportional flat fluxes the settings are time independent. With true calibration branch $j$, the independent counts have mean $\mu_{\rm eff}|\omega^j-\omega^k|^2/M$ up to the deadline, where $\mu_{\rm eff}=\mu\rho/(\mu+\rho)$. The global phase can be unknown because the measured intensities depend on the relative phase. A count in a dark-for-$k$ arm is impossible for input $k$ in the ideal model.

The last of the $M-1$ first counts in the nonzero arms leaves one candidate, and the first exact report occurs at that time. Its complete waiting distribution is the product of the $M-1$ first-count distributions. In particular, the four-phase design gives

$$
\Pr(T_{\rm report}\le T)= (1-e^{-\mu_{\rm eff}/2})^2(1-e^{-\mu_{\rm eff}}).
$$

The quantum instrument has the same probability law when the source is coherently prepared, by the orthogonality of its branch labels. The operation at the first exact report annihilates the other source branches. It gives the eventual single-label probabilities as their initial weights if the pulse continues and an exact report occurs almost surely for each input. At any finite cutoff the unsuccessful trials are included. This adapts the known ideal-reference nulling receiver to finite signal and reference fluxes in the optical circuit. [Van Enk, static receiver](https://arxiv.org/abs/quant-ph/0207138) · [Izumi et al., adaptive receiver](https://doi.org/10.1103/PRXQuantum.2.020305).

| Signal photons accrued | Unlimited reference ceiling | Equal reference ceiling | Half-strength reference ceiling | Passive counting with equal reference |
|---:|---:|---:|---:|---:|
| 0.25 | 0.00811 | 0.00724 | 0.00115 | 0.00043 |
| 1.00 | 0.24555 | 0.17541 | 0.04960 | 0.01925 |
| 1.50 | 0.50507 | 0.33902 | 0.12686 | 0.05160 |
| 3.00 | 0.90390 | 0.70799 | 0.43591 | 0.21628 |

Directly counting the unrecombined signal instead produces Poisson counts of the same mean $\mu$ for every path. Each count applies a diagonal phase $U|j\rangle=\omega^j|j\rangle$ to the source. Any $n$-count record has a state-independent probability and the only update is $U^n$. The source coherence between labels $j,k$ averaged over this record is multiplied by $\exp[\mu(\omega^{j-k}-1)]$, which is also the multiplier obtained by discarding the outgoing field. So a genuine detector click can be a phase kick with no outcome information. Interfering a separate phase reference with that same field can instead turn the count history into an exact record. The phase reference and readout matter to the physical explanation. Loss of source coherence alone cannot distinguish these implementations.

## 3. An early-time test that counts false declarations

Let $Q$ be the unconditional fraction of trials labelled by the deadline and $P_e$ the fraction with a wrong declaration in equal-prior calibration. For the ideal state ensemble above, including the finite reference, the ceiling gives the following relaxed constraint for inaccurate readers.

$$
\sqrt{Q-P_e}\le \sqrt{S_M}+\sqrt{(M-1)P_e}. \tag{3}
$$

For the proof at fixed $N$, let the receiver isometrically write its answer into one of $M$ conclusive sectors or a failure sector. Take the normalized flat-modulus Fourier vector of the least Gram eigenvalue. Its conclusive image has norm at most $\sqrt{\lambda_{\min}(G_N)}$. Split the image into the sum of correct contributions and wrong contributions. The correct terms are in orthogonal label sectors and have squared norm $P_{\rm correct\mid N}$. Each label has $M-1$ possible wrong contributors, so Cauchy–Schwarz bounds their combined squared norm by $(M-1)P_{e\mid N}$. The triangle inequality gives (3) within each sector. Apply it in the weighted direct sum to obtain (3) for the mixed state. The unrestricted finite-error optimum may be tighter. The bound also applies with a known absolute phase by the same proof for the pure alphabet.

I extracted the observed circles from the vector plots in Izumi et al., Figure 7. For mean signal photon number 3 and ten adaptive stages, the plotted conclusive fraction is about 45.03%, and the plotted error probability is about 0.378%. The paper reports a 60 microsecond signal pulse and roughly 66% total detection efficiency. The plotted results are at the full pulse, so they do not give the corresponding five-microsecond statistics. [Published experiment](https://doi.org/10.1103/PRXQuantum.2.020305) · [Reference PDF with Figure 7](https://arxiv.org/pdf/2009.02558v3).

As a test scale, take a flat pulse with the same photon-number and duration and scan its early cutoff. At five microseconds $\mu=0.25$. Even the ideal known-phase receiver can report exactly on at most **0.811%** of trials. A constant hazard chosen to match only the published 45.03% full-pulse fraction would predict **4.864%** by five microseconds. If a receiver really reported that early fraction with these light states, (3) would force at least **0.475% of all trials** to receive a wrong early report, or **9.77% of the early declarations**. This is a projection for a flat pulse, conditional optical preparations and a varied cutoff. It is not an inference of an early-time event rate from Figure 7. Compare exact-label rates by counting both failures and wrong labels on prepared branches, and keep the signal, reference and optical receiver calibrated at every cutoff. An additional storage channel would require its own test.

Run `python phase-reference-selection-clock.py 2009.02558v3.pdf` with NumPy, SciPy and PyMuPDF. The script compares 60 exact number-sector spectra to direct Gram eigensolves, checks the phase-kick channel, tests the error bound on 90 generated receiver isometries, and reads 16 measured markers from the PDF.

The calculation gives an actual mechanism and waiting law for an electrically recorded optical outcome. The law explains which label becomes readable and when in this apparatus. A fundamental selector would still need to explain why one microscopic counting history is realized, including when the recorder can be reversed or moved. A candidate gravity process that uses this kind of phase record would have to identify its physical reference and match both the timing law and the phase-only control.
