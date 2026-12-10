# Can a force delay reveal when an outcome was recorded?

**Result.** Two reciprocal classical force models can produce the same complete source–probe experiment, even with a finite propagation delay and arbitrary interventions on the two systems. Their hidden communication records can nevertheless reach a \(99\%\) confidence threshold at mean times differing by a factor of almost fourteen. The equality holds for a pure delay with an already populated noise line. An initially empty line or a known finite-bandwidth link exposes the difference.

## 1. Send the existing two feedback models through a causal link

The [reciprocal force construction](reciprocal-classical-force-readout.md) gives equal averaged dynamics for two different weak measurement strengths \(m_+,m_-\) when
\[
 h=\sqrt{ab},\quad r=d/g,\quad
 m_\pm=\frac{h\pm\sqrt{h^2-d^2-g^2}}{2(1+r^2)},\quad h^2>d^2+g^2 .
\]
The calibrated scaled configuration operators are \(U=\lambda Z_S\), \(V=\lambda^{-1} Z_P\), with \(\lambda=(a/b)^{1/4}\). The two locals are measured by \(\sqrt m U,\sqrt m V\) with independent unit white innovations. A current generated at either site applies local phase feedback of coefficient \(\sqrt m\,r\) at emission and opposite-site phase feedback of coefficient \(g/(2\sqrt m)\) after the delay. In these scaled coordinates the two squared strengths \(A=m(1+r^2)\) and \(B=g^2/(4m)\) swap when replacing \(m_+\) by \(m_-\), with \(A+B=h\). The deterministic force calibration and the cross-noise coefficient \(d=rg\) are the same.

Let \(K\) denote the same causal filter on each cross link. A pure delay acts as \(Kf(t)=f(t-\tau)\) with \(\tau\ge0\). For a real linear causal filter the coefficient of an emitted noise increment \(dy(s)\) in a later integrated phase against a path function \(w(t)\) is \((K^\dagger w)(s)\). This adjoint is a bookkeeping operation in the history integral. The physical actuation at time \(t\) still depends only on earlier emissions. Finite-delay dynamics generally require an explicit record history. [Wiseman on continuous quantum feedback](https://doi.org/10.1103/PhysRevA.49.2133).

## 2. Integrate the current for arbitrary diagonal history segments

Expand the source and probe histories in the \(Z\) bases between the intervention times. Use \(\Delta u=u_{\rm L}-u_{\rm R}\) and \(\Sigma u=u_{\rm L}+u_{\rm R}\) for the differences and sums of the scaled configuration values on the two density-matrix paths, and use the same notation for \(v\). Extend differences by zero outside the active time window. For a preloaded link, assume statistically independent white noise was emitted before the initial preparation, with no unknown branch-dependent drift. This makes all feedback noise waves that arrive in the measured window available. Any known pilot evolution can be calibrated separately.

At one emission, the Gaussian product of the bra and ket measurement amplitudes is centered at \(\sqrt m\,\Sigma u\,dt\), multiplied by the local overlap \(\exp[-m(\Delta u)^2dt/2]\). Its feedback phase coefficient is \(\sqrt m\,r\Delta u + g(K^\dagger\Delta v)/(2\sqrt m)\). Integrating the two Gaussian currents gives the multiplier \(\exp[-D_m-i\Theta]\) on each pair of histories, with
\[
\begin{split}
 D_m={}&\tfrac12 A(\|\Delta u\|^2+\|\Delta v\|^2)
       +\tfrac12 B(\|K^\dagger\Delta u\|^2+\|K^\dagger\Delta v\|^2)\\
      &+\tfrac d2\big[\langle\Delta u,K^\dagger\Delta v\rangle
                       +\langle\Delta v,K^\dagger\Delta u\rangle\big],\\
 \Theta={}&\tfrac g2\int
       \big[\Sigma u(s)(K^\dagger\Delta v)(s)
           +\Sigma v(s)(K^\dagger\Delta u)(s)\big]\,ds .
\end{split}
\tag{1}
\]
Norms are over emission times, including preloaded noise. The phase from local self-feedback vanishes for the binary paths, since \(\Sigma u\,\Delta u=u_{\rm L}^2-u_{\rm R}^2=0\) and likewise for \(v\). A term in (1) containing \(\Sigma u\) or \(\Sigma v\) has zero encoded signal before preparation. The formula can be obtained first for discrete Gaussian bins with integer delay and then in their white-noise limit. Arbitrary local operations, including noncommuting pulses, enter as matrix elements between segments. Equality of all history multipliers implies equality for any such experiments, including adaptive instruments that do not see the hidden currents and probes entangled with independent ancillas. [Jørgensen and Pollock on influence functionals and multi-time quantum processes](https://arxiv.org/abs/1902.00315).

## 3. Why a pure delay leaves the processes indistinguishable

For a pure delay with prehistory noise, \(\|K^\dagger f\|=\|f\|\). In (1) the only root-dependent terms then combine into \(A+B=h\). The retarded force phase and the delayed noise correlations are already identical. Thus every visible joint history agrees for the two models. This is stronger than agreement of averaged channels at one time, and holds despite memory from the previously emitted feedback. Taking fresh independent preparation of the sites after loading the link is part of this comparison. Histories that tap the link or disturb its prehistory test a different experiment.

Consider the hidden source current with its branch pinned and equal priors. Its drift is \(\pm2\sqrt m\,\lambda\) in unit white noise. The log likelihood ratio starts at zero, has drift \(\pm8m\lambda^2\), and variance growth rate \(16m\lambda^2\). Stop at either boundary of log odds \(\pm L\). With no overshoot, the posterior confidence is \(1/(1+e^{-L})\), and the mean decision time under either branch is
\[
 \operatorname E\,T_L=\frac{L\tanh(L/2)}{8m\lambda^2}.
\tag{2}
\]
For example, the exit probability follows from the constant-drift diffusion on a bounded interval, and its mean follows from the expected stopped log odds divided by its drift. At \(a=b=1,\ d=0.4,\ g=0.3\) in common units and \(L=\log99\), the two mean times are \(1.67588\) and \(23.34199\). The ideal preloaded-delay experiments on the source and probe still give identical statistics. A finite confidence crossing is a decision from an assumed physical record, and the likelihoods continue to overlap at every finite time.

## 4. Two controls expose the hidden measurement rate

For an empty link switched on at preparation, \(K^\dagger\) contributes only from emission times at or after preparation. During \(0<t<\tau\) no cross feedback has arrived, and a source Ramsey test with the probe pinned has \(V_S(t)=\exp[-2\lambda^2 A t]\). In the example, at \(t=0.5\) with \(\tau>0.5\), the two predicted visibilities are \(0.39337\) and \(0.93521\). More generally the pure-delay exponent for this test is \(2\lambda^2[A t+B(t-\tau)_+]\). The difference shows up at the switch-on boundary and then remains an offset in the log visibility. A naturally operating field need not provide an empty delay line.

A second control works even with prehistory noise. For a stable real linear time-invariant link, use
\(\|K^\dagger f\|^2=\int |K(\omega)|^2|\widehat f(\omega)|^2\,d\omega/(2\pi)\).
Subtracting (1) between roots gives
\[
 D_{m_+}-D_{m_-}=\frac{A_+-A_-}{2}
    \sum_{f=\Delta u,\Delta v}\big(\|f\|^2-\|K^\dagger f\|^2\big).
\tag{3}
\]
Consequently any lossless phase filter with \(|K|=1\) retains the ambiguity. A known attenuating filter exposes a difference for histories with weight in the attenuated band, provided the two models use the same filter and no extra independently adjustable noise. For a delay followed by a one-pole filter with response time \(\tau_b\), \(|K(\omega)|^2=1/(1+\omega^2\tau_b^2)\). On a Ramsey window \(f=1_{[0,t]}\), the norm is \(t-\tau_b(1-e^{-t/\tau_b})\), obtained by integrating the autocorrelation kernel \(e^{-|t-t'|/\tau_b}/(2\tau_b)\) over that window. With the probe pinned,
\[
 -\log V_S(t)=2\lambda^2[h t-B\tau_b(1-e^{-t/\tau_b})].
\tag{4}
\]
For the same example and \(t=\tau_b=1\), the two visibilities are \(0.14730\) and \(0.44023\). An independently measured transfer function and these visibilities can recover the root \(m\) of the stipulated feedback model even without tapping the record. The retarded force calibration can be checked by applying a known change of one pinned source sign. A response before the cross link has delivered that signal is outside the model.

These experiments give two ways to learn how quickly a specified hidden record forms when the finite connection is under experimental control. A general gravitational theory still requires a physical justification of that connection, its initial state, and any effect on the source outcome beyond the calibrated force. Equal visible history statistics can conceal different record formation times when those features remain unobserved.

Run [the numerical check](retarded_force_record_check.py) with Python, NumPy, and SciPy. It verifies 145 cases for retarded histories, noncommuting interventions, empty and loaded lines, finite bandwidth, and confidence timing.
