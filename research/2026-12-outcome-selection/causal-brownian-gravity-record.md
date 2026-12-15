# What does a continuous gravity record cost in vacuum noise?

14 December 2026 · [Two-deadline test](running-gravity-readout.md) · [Protected-reference test](gravity-record-erasure-test.md)

A receiver can turn an outgoing coherent radiation field into one running classical record, with the same drift and Brownian covariance shape as the optimal single-deadline quadratures. Realizing the whole record requires at least twice their vacuum variance. An independent auxiliary field attains the bound in an ideal joint measurement. The extra noise delays a first-confidence-threshold click, and even a registered crossing leaves both source paths possible. An explicit postulated projection at the crossing would yield exact Born outcomes and would change a reversal test.

## Joint readout on a finite schedule

In the [chiral current model](running-gravity-readout.md), the two held source paths give mean current difference \(A\) throughout the observed interval. The best individual quadrature at time \(t\) is \(X_t=J(g_t)\), with \(g_t(x)=\sqrt{x(t-x)}\) for \(0<x<t\) and zero elsewhere. Write \(m_t=\pi t^2/8\). The means are \(\pm Am_t/2\), and \(\operatorname{Cov}_{\rm sym}(X_s,X_t)=(\hbar/4)m_{\min(s,t)}\), while \([X_s,X_t]=(i\hbar/2)\int g_s g_t'\). Access is to one coherent radiative profile, not directly to the source mass or an independently accessible boundary charge.

Suppose the detector keeps a single classical Gaussian record, calibrated to each \(X_t\) as an observable. It must keep the drift and have the Brownian covariance \((1+\eta)(\hbar/4)m_{\min(s,t)}\) for some common noise factor \(\eta\ge0\). Calibration is an operator-level condition, equivalently the measurement is an unbiased Gaussian joint measurement of the designated quadratures with state-independent added noise. Matching the means and variances for just the two chosen input signals does not impose that condition. Other, non-Brownian record designs are outside the result.

For ordered times \(t_i\), let \(M_{ij}=m_{\min(t_i,t_j)}\) and \(\Omega_{ij}=\int g_{t_i}g_{t_j}'\). A commuting readout can be represented as \(Y_i=X_{t_i}+N_i\), with independent auxiliary operators satisfying \([N_i,N_j]=-i\hbar\Omega_{ij}/2\). The auxiliary symmetrized covariance is \(\eta\hbar M/4\). The quantum uncertainty condition is \(\eta M-i\Omega\succeq0\). This is also sufficient for a Gaussian auxiliary state on the finite-dimensional canonical algebra, with independent classical variables allowed for commuting directions. Equivalently it is the positivity condition for the calibrated Gaussian POVM. The exact minimum is therefore
\[
\eta_{\rm grid}=\left\|iM^{-1/2}\Omega M^{-1/2}\right\| .
\tag{1}
\]
One can whiten with first differences divided by \(\sqrt{m_{t_i}-m_{t_{i-1}}}\) instead of taking the symmetric square root of \(M^{-1}\). On \(N\) equally spaced positive times ending at \(T\), the minimum added variance ratios are \(0.452056\) for \(N=2\), \(0.913742\) for \(N=8\), and \(0.997347\) for \(N=64\). This result does not require a detector independently measuring the field at each time. The auxiliary may be prepared jointly before the trial. [Holevo, general Gaussian observables and their dilations](https://arxiv.org/abs/2007.02340).

## Why arbitrary readout times require \(\eta\ge1\)

Use the covariance inner product \((f,h)_D=\langle f,|D|h\rangle\). The form \(\int f h'\) is bounded in this norm by the Hilbert-transform isometry on the full line. Consequently the norm in (1) is at most one for every finite set of times. For the converse it is enough to use only times in \(0<t<T\), with any positive finite \(T\).

The span of the window functions contains smooth compactly supported smearings in its covariance-norm closure. To see this, take \(f\in C^\infty_c(0,T)\), set \(h(x)=f(x)/\sqrt{x}\), and define
\[
\phi(u)=\frac{1}{\Gamma(1/2)}
\int_u^T (v-u)^{-1/2}h''(v)\,dv .
\]
The beta integral for the successive kernels gives
\[
\frac1{\Gamma(3/2)}\int_0^T \phi(u)g_u(x)\,du
=\sqrt{x}\int_x^T(v-x)h''(v)\,dv=f(x).
\]
The integral is a limit of finite sums in the covariance norm, since \(\|g_s-g_t\|_D^2=|m_s-m_t|\) and \(\phi\) is integrable. Pick any nonzero real smooth envelope \(\xi\) supported in that interval and test the form on \(f_k=\xi\cos(kx)\) and \(h_k=\xi\sin(kx)\). As \(k\to\infty\), \(\int f_k h_k'\) and each squared covariance norm are \(k\int\xi^2/2+o(k)\), by the Fourier translations of \(\xi\) and by integration by parts. The normalized commutator can approach one. Approximating each such pair with finite sums of the window functions proves \(\sup\eta_{\rm grid}=1\), including along nested grids with dense union.

The full quadratic form with \(\eta=1\) is realized by adding an independent duplicate of the vacuum current with its coordinate reversed. For example define \(N(g)=J_{\rm aux}(g(-\,\cdot))\) in a separate copy of the field, with the reflected coordinate regarded as laid out in a prepared reference. Its commutator has the opposite sign, and its symmetrized covariance is the same. The currents \(J(g)+N(g)\) have commuting Weyl operators and twice the vacuum variance. The auxiliary can equivalently be described by the conjugate quadrature in a joint quadrature readout. Each statistic uses only the field incident by its deadline. The ideal schedule requires coherent access to its past field modes and the prepared auxiliary until the needed joint observables are read. It does not imply that measuring the signal alone at each instant is sufficient. The doubled variance is the familiar joint-quadrature noise for the auxiliary vacuum. The finite-grid threshold (1) and the density argument show why the entire running clock needs the full noise penalty even though each \(g_t\) alone needs no added noise. [Yuen and Chan, homodyne and heterodyne noise](https://opg.optica.org/ol/abstract.cfm?uri=ol-8-3-177) · [Caves, quantum amplifier noise](https://doi.org/10.1103/PhysRevD.26.1817).

## Consequences for a first event and a physical latch

On a definite source path the optimal running record in this class has the law
\[
Y_t=\pm \frac{A}{2}m_t+
\sqrt{\frac{(1+\eta)\hbar}{4}}\,B_{m_t}.
\]
The complete record through \(t\) has log likelihood ratio \(\ell_t=4AY_t/[(1+\eta)\hbar]\), since Brownian increments are independent with constant drift in the \(m\) variable. With equal priors, the sign of \(\ell\) at the first crossing of \(\pm L\) has conditional error \(1/(1+e^L)\). If the signal is held open until crossing, the mean elapsed \(m\) is
\[
\mathbb E[m_\tau]=\frac{(1+\eta)\hbar}{2A^2}L\tanh(L/2).
\tag{2}
\]
In \(m\) the log odds are a drift diffusion with drift magnitude \(2A^2/[(1+\eta)\hbar]\) and variance rate \(4A^2/[(1+\eta)\hbar]\). Brownian time change gives \(\tau_\eta\overset{\rm law}=\sqrt{1+\eta}\,\tau_0\) because \(m_t\) is proportional to \(t^2\). Thus a calibrated running receiver in this class takes at least \(\sqrt2\) times as long in every laboratory-time quantile as the fictitious undisturbed Brownian record, at a fixed confidence threshold. At 99% confidence, (2) changes from \(2.2516\,\hbar/A^2\) in the fictitious clock to \(4.5032\,\hbar/A^2\) in the saturated receiver. These are times in the \(m\) variable.

The flag from the receiver tells when a threshold was reached, while the sign is a guess. If the detector simply locks that sign, for an initial weight \(p\) on the positive path the final positive label has weight \(p(1-\varepsilon)+(1-p)\varepsilon\), with \(\varepsilon=(1+e^L)^{-1}\). A finite threshold does not produce the Born weights in general. One can instead **postulate** an objective jump at the first flag, projecting onto a path with the conditional Born probabilities given that record. This is the usual branch-projector instrument applied at the stopping point and interpreted as a real discontinuity. In a held-open channel the threshold is reached almost surely. Since the conditional weights are martingales, averaging the postulated jump gives the original Born weights. Even if the run stops at a deadline, the event fraction is the same for the two definite inputs by the symmetry of the two-sided likelihood crossing, so the completed projections have the Born proportions. A durable register could copy the selected path after the projection in a separate calibrated coupling. The running receiver produces the times, while the additional jump supplies the exact choice.

## Compare with coherent erasure

Calibrate the covariance and first-threshold times on branch-prepared trials. Compare the fixed late quadrature performed on fresh trials with a receiver retaining its whole running record, including failed-to-click trials. In a cold transmission line, a conjugate vacuum reference and joint quadrature detector supply a test of (1) and (2). The vacuum covariance of the chiral current and the accessible past coherent modes need independent verification in a given carrier and finite-band implementation. Itinerant microwave quadrature measurements exist. No data from this proposed threshold comparison or from a gravitational version are used here. [Eichler et al., propagating microwave tomography](https://arxiv.org/abs/1101.2136).

For the causal hypothesis, hold the running detector and its flag coherently until after the deadline, as in the [protected-reference eraser](gravity-record-erasure-test.md). On any finite grid, the flag can be computed reversibly from a coherently stored record, to the resolution of the digitizer. Compare a coherent-only device to one with an objective branch projection when the flag appears, even before a public record is released. For equal input weights, let \(S(T)\) be the no-flag probability on either definite path for the calibrated instrument. In the ideal branch-preserving setup the coherent version can recover full Bell fidelity by undoing the write. For the objective version the record subspace with no flag has a surviving source-reference cross block proportional to \(|e_+^{\rm no}\rangle\langle e_-^{\rm no}|\). Its norm is \(S(T)\); conclusive projections eliminate the cross block on flagged histories. With full accessible control, conditional alignment of the two surviving marker states gives optimum recovery \([1+S(T)]/2\). This is for a specified jump that removes coherence between flagged branches. Independent controls must bound ordinary leakage, including accidental classical copies of the running record. A failed reversal without those controls is compatible with an ordinary external record.

The [checker](causal_brownian_gravity_record_check.py) evaluates finite schedules by quadrature and a matrix uncertainty test, checks the dense-grid trend, and verifies the Brownian scaling and projected-source echo. This is a model calculation and an experiment proposal.
