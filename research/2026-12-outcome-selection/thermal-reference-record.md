# Can a reference turn thermal gravity noise into a path record?

**Result.** A prepared quantum reference for the thermal bath can expose an exactly error-free path signal on some runs, even if the reference suffers pure loss. In the slow thermal-gravity model, any fixed nonzero loss makes the readable path signal stop growing while the lost interference keeps growing. Thermal noise injected into the reference channel removes the exact guarantee for finite collected modes. A different readout of the same bath can instead erase the random phase and restore interference. These operations test whether the noise has already selected a path or can still be used to write a record.

## 1. Prepare a reference for what the bath knew at the start

Use the [warm mass and its damping bath](thermal-mass-noise.md) with linear normal modes. In a mode \(a\) of frequency \(\omega\) the two test paths induce displacements with difference \(\Delta\alpha\). Write \(d=|\Delta\alpha|^2/2\), \(n=(e^{\beta\hbar\omega}-1)^{-1}\), and \(v=2n+1\). The mode reduces the unread path fringe by \(e^{-dv}\). In the original model the bath starts thermal and no system correlated with its preparation is read out. Its two displaced thermal states have root fidelity \(e^{-d/v}\) and equal full support at positive temperature. A finite collection of such modes supplies no error-free declaration.

Prepare each regulated bath mode together with a reference \(b\) in a two-mode squeezed vacuum. Its marginal state on \(a\) is unchanged. The reference interacts with neither the path nor the thermal bath during the drive. Send it to the receiver through a vacuum-loss channel with intensity transmissivity \(\eta\), so that \(b_c=\sqrt\eta\,b+\sqrt{1-\eta}\,e\) for a vacuum mode \(e\), and keep the outgoing \(a\) fully. This is a genuinely additional preparation and coherent access resource. Nothing in the equilibrium mechanical model supplies it automatically. Monitoring a purification of a thermal reservoir is an established conditional-dynamics technique. The receiver below applies it to exact branch declarations of displaced thermal modes. [Genoni, Mancini, Wiseman and Serafini](https://arxiv.org/abs/1411.1435)

## 2. Decode a signal that has a true vacuum baseline

Choose the squeeze phase so \(\langle a b_c\rangle=\sqrt{\eta n(n+1)}\), and apply the inverse two-mode squeeze with
\[
 \tanh r=\sqrt{\frac{\eta n}{n+1}},\qquad
 a_t=\cosh r\,a-\sinh r\,b_c^\dagger,\qquad
 a_v=\cosh r\,b_c-\sinh r\,a^\dagger .
\tag{1}
\]
The centered output covariance is the product of a thermal mode \(a_t\) of occupation \((1-\eta)n\) and a vacuum mode \(a_v\). In particular \(\langle a_v^\dagger a_v\rangle=(\sqrt{\eta n}\cosh r-\sqrt{n+1}\sinh r)^2=0\). The Gaussian cross covariances vanish at the same \(r\). A displacement of \(a\) produces differences \(\cosh r\,\Delta\alpha\) and \(-\sinh r\,\Delta\alpha^*\) on the decoded modes. Therefore the mode that started in vacuum acquires a path-dependent coherent displacement. This is a variant of [coherent amplifier noise cancellation](amplifier-loss-receiver.md) with a branch displacement in place of an input photon.

An explicit error-free receiver can discard \(a_t\), split the outgoing coherent mode into two equal arms, and displace each arm to vacuum for one of the known path inputs. In the ideal photon counter a count in an arm excludes the input that makes that arm vacuum. A no-count result on both arms is inconclusive. For equal priors the resulting success for a set of such modes is \(1-e^{-I_v}\), where
\[
 I_v=\sum_j d_j\frac{\eta n_j}{1+(1-\eta)n_j}.
\tag{2}
\]
Each occupied arm's mean number is half the squared separation of the coherent amplitudes before splitting, and independent counters multiply their no-count probabilities. This reaches the optimal unambiguous discrimination probability on the decoded pure modes alone. [Coherent-state unambiguous discrimination](https://www.nature.com/articles/s41598-018-35047-6)

The total root fidelity, using both decoded modes, is \(e^{-I_\eta}\) with
\[
\begin{aligned}
 I_\eta&=\sum_j d_j\,g_\eta(v_j),\\
 g_\eta(v)&=\frac{\eta v+1-\eta}{(1-\eta)v+\eta}
       =\sinh^2 r+\frac{\cosh^2r}{1+2(1-\eta)n}.
\end{aligned}
\tag{3}
\]
This follows by multiplying the vacuum overlap by the displaced-thermal fidelity. Any error-free joint measurement must have a mean inconclusive probability of at least the root fidelity. Thus the optimal exact fraction \(p_{\rm exact}\) for equal priors satisfies
\[
 1-e^{-I_v}\ \le\ p_{\rm exact}\ \le\ 1-e^{-I_\eta}.
\tag{4}
\]
No claim of equality at general finite times is needed for that bound. At \(\eta=0\) the only accessible branch displacement is in a full-support thermal mode, so there is no exact label for finitely many modes. At \(\eta=1\) both decoded modes are pure coherent states and joint unambiguous discrimination gives \(p_{\rm exact}=1-\exp[-\sum_j d_jv_j]\).

The exact guarantee also depends on the loss port actually being vacuum. In the doubled quadrature-covariance convention where vacuum covariance is \(I_2\), replacing \(e\) with a thermal entry of occupation \(n_e>0\) changes the reference diagonal block by \(2(1-\eta)n_eI_2\). For \(n>0\) the signal block of the uncertainty matrix \(V+i(J\oplus J)\) is positive definite, with \(J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\). Its Schur complement is \((1-\eta)[(1+2n_e)I_2+iJ]\). For \(0<\eta<1\) and \(n_e>0\) this is strictly positive. Both symplectic eigenvalues of \(V\) then exceed one, and the joint states have full support for any finite collection of these pairs. The exact-label probability drops to zero, even though approximate discrimination changes continuously. This statement concerns preparation and collection of the reference. Dark counts or uncontrolled noise after decoding would also spoil the ideal count guarantee.

## 3. How much coherence of the reference must survive?

Take the susceptibility and full-pulse dilation \(f_\tau(t)=f(t/\tau)\) from the warm-mass model. The continuum sum of \(d_j\) has measure
\[
 d\mu_\tau(\omega)=\frac{F^2}{2\pi\hbar}\chi''(\omega)
                           |\widehat f_\tau(\omega)|^2\,d\omega .
\]
With \(\chi''(\omega)\sim\kappa\omega\), its integral tends to
\[
 Q_0=\frac{F^2\kappa}{2\pi\hbar}\int_0^\infty u|\widehat f(u)|^2\,du .
\tag{5}
\]
For fixed \(0<\eta<1\) and \(\beta>0\), \(u=\omega\tau\) fixed implies \(v\to\infty\). The vacuum and total weights in (2) and (3) both approach \(\eta/(1-\eta)\), are bounded uniformly for fixed \(\eta\), and the thermal remainder in (3) tends to zero. A smooth pulse suppresses the contribution from large \(u\). Both sides of (4) converge to the same value:
\[
 p_{\rm exact} \longrightarrow 1-\exp\!\left[-\frac{\eta}{1-\eta}Q_0\right].
\tag{6}
\]
This result is the continuum prediction, approached with frequency resolution adequate to resolve \(1/\tau\). A fixed finite set of gapped modes taken first would give a different slow limit. The unread loss exponent grows proportionally to \(\tau\) in the continuum. Keeping a fixed nonzero fraction of the readout *exponent* therefore requires \(1-\eta\) of order \(\beta\hbar/\tau\) or smaller over the frequencies sampled by the pulse. For instance if \(1-\eta=k\beta\hbar/\tau\) for fixed \(k\), the per-frequency fraction \(g_\eta(v)/v\) tends to \(u/(u+2k)\). A small but fixed loss does not have this scaling.

For a Gaussian pulse shape, the preceding mechanical benchmark gives \(Q_0=\Gamma_{\rm th}\beta\hbar/2\simeq1.73\times10^{-27}\), where \(\Gamma_{\rm th}=1.356\times10^{-13}\,\mathrm{s}^{-1}\) at 300 K. Even providing a reference with \(\eta=0.90\) gives a limiting exact-path probability of only \(1.55\times10^{-26}\) in this model. This is an example for the specified Newtonian geometry and ideal receiver, not laboratory evidence or a bound for all possible mass sources.

## 4. Read the phase instead and recover the interference

There is another measurement on fresh runs. Calibrate the common free evolution away and center the two outgoing displacements so their conditional operators are \(e^{+iA/2}\) and \(e^{-iA/2}\) for a known single Hermitian linear combination \(A\) of bath quadratures. Measuring \(A\) at the end has the same distribution for both paths, because its measurement commutes with both conditional operators. For a spectral result \(a\) the off-diagonal element of the test state acquires the factor \(e^{ia}\) times the outcome probability. Apply the opposite phase to the test. This restores the fringe exactly in the ideal model, even for a mixed initial bath and even for a test entangled with an untouched reference. The required record is the noise phase, and this readout does not give the path label. An already irreversible path declaration would remove that off-diagonal term and no such phase correction could recreate it.

For a simple readout calibration take \(A\) to be Gaussian with variance \(2D\), so the uncorrected fringe is \(e^{-D}\). Measure it with independent additive Gaussian error of variance \(\sigma^2\) in squared phase units. Correct using the conditional mean and obtain
\[
 C_{\rm erase}=\exp\!\left[-\frac{D\sigma^2}{2D+\sigma^2}\right].
\tag{7}
\]
This readout assumes access to the modes that make up \(A\) and no uncontrolled effects of the feedback phase gate. A causal receiver can store an already emitted, downstream mode and read it later. Directly monitoring the oscillator during the interaction can instead change its dynamics and is outside this comparison.

A controlled optical displacement can calibrate the exact-count arm and the phase erasure with the same thermal marginal state. Then a gravitational implementation would need independent calibration of the force and the collected modes. The path-count receiver explains how an added physical reference can supply a record on some runs. The alternative erasure distinguishes that possibility from a claim that the original gravity noise had already made the outcome permanent. A theory that postulates a permanent event during the unmonitored interaction must specify which physical degrees of freedom and which event rule it adds.

Run [the numerical check](thermal_reference_record_check.py) with Python, NumPy, and SciPy. It verifies 226 cases across the symplectic decoder, thermal loss, slow-pulse limit, crossover, and Gaussian feedback.
