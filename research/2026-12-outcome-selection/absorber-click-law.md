# What physical interaction sets the clock for an absorbing detector?

**Result.** Turning up a real ionizing detector changes the incident matter wave. In the recorded data the stronger beam gives 2.26 times as many ions in the first 5 µs and about 8% fewer in the 1–5 ms window. A thin, backed absorber supplies a positive first-count law that incorporates this kind of backaction. Its best possible acceptance and its worst conditional Born-weight bias can be found exactly on a momentum band. Randomizing a fixed absorber between runs cannot give an exactly flat acceptance on any open band.

## 1. The ionizing beam changes what it counts

Barontini et al. use an electron beam to knock atoms out of a condensate. The ion channel produces detector counts with a calibrated branching and collection efficiency. The experiment models the local particle loss by \(-i\hbar\gamma(\mathbf x)/2\), with \(\gamma\) proportional to beam current at fixed width. Neglecting current-dependent collection changes, the ion count in a time window has the form \(C(I)=\eta I Q(I)\), where \(Q(I)\) is the time-integrated atom density weighted by the fixed beam profile. Increasing \(I\) raises the dissipation per atom locally and can change \(Q(I)\). A model in which the unperturbed wave feeds an independently adjustable clock would hold \(Q(I)\) constant. [Ionization dynamics and calibration](https://doi.org/10.1103/PhysRevLett.110.035302), [Fig. 4 and loss model](https://arxiv.org/abs/1212.4824).

I read 10 early and 10 late markers for the 170 nm beam from Fig. 4(b,c), using the original vector shapes and axis ticks. Between 200 nA and 500 nA the first 5 µs change from \(3.46\pm0.14\) to \(7.83\pm0.31\) ions. The 1–5 ms window changes from \(301.1\pm12.1\) to \(276.8\pm11.1\). The uncertainties here are readbacks of the plotted bar half-spans. They do not provide a new test of statistical significance. Under fixed efficiency and beam profile, the weighted-density ratios \(Q(500)/Q(200)\) are approximately 0.904 and 0.368 in the two windows. This follows by dividing the observed count ratio by 2.5. The experiment is on a condensate, and the density ratio is an inference in the measured ionization model. The next calculation uses a simpler independent one-particle geometry. [Time-resolved ion counts](https://arxiv.org/abs/1212.4824).

## 2. Derive the first-click distribution from local loss

Use one open input port on \(x<0\), an absorbing layer \(0\le x\le\ell\), and a reflecting wall with \(\psi'(\ell)=0\). Put \(z=a+ib\) with \(a\) real and \(b>0\). In the layer use the effective potential \(-\hbar^2z/(2m\ell)\). Its imaginary part describes a calibrated irreversible transfer channel, such as removal of one atom into an ion channel, in the Markov and single-excitation model. During no-count evolution, the unconditional first-count density is

\[
w_\ell(t)=\frac{\hbar b}{m\ell}\int_0^\ell |\psi_\ell(x,t)|^2\,dx .
\]

The incident wave is normalized to one packet. The no-count wave is unnormalized after interaction. Integrating the first-count density gives the lost norm. The survivor probability includes reflection. The conditional hazard is the same density divided by the surviving norm. This law adds the actual local transfer rate and the prior no-event backaction that the [incoming-current proposal](gaussian-flux-click.md) lacked. The thin backed layer and its absorbing boundary limit are existing models. [Tumulka, absorbing boundary as a limit of imaginary potentials](https://arxiv.org/abs/1911.12730), [Microscopic motivation and boundary rule](https://arxiv.org/abs/2310.01343).

At incident wavenumber \(k>0\), the interior mode is proportional to \(\cos(q(\ell-x))\), with \(q^2=k^2+z/\ell\). Its boundary derivative divided by its amplitude at zero is \(q\tan(q\ell)=z+\ell(k^2+z^2/3)+O(\ell^2)\), uniformly on a compact \(k\)-band. The limit is a Robin boundary \(\psi'(0)=z\psi(0)\). The boundary current on the **interacting no-count wave** is positive and equal to \((\hbar b/m)|\psi(0,t)|^2\). The reflected amplitude is \(r(k)=(ik-z)/(ik+z)\). Thus the probability of one absorbed particle and the probability of reflection add to one, and

\[
A(k)=1-|r(k)|^2=\frac{4kb}{a^2+(k+b)^2}.
\]

For scattering packets supported on \([k_-,k_+]\) with \(k_->0\), the first-count densities converge in \(L^1(dt)\) at order \(O(\ell)\), in addition to convergence of total absorption. To see this, use an incident spectral envelope \(f(k)\) of unit \(L^2(dk)\) norm. Inside the layer the scattering transfer amplitude is \((1+r_\ell(k))\cos(q\ell(1-u))/\cos(q\ell)\) at \(x=u\ell\), \(0\le u\le1\). The stationary expansion gives an \(O(\ell)\) difference from \(1+r(k)\), uniform in momentum and depth. Plancherel in \(t\) weights the squared field error by \(1/(d\omega/dk)=m/(\hbar k)\), bounded on this band. The (L^2(dt)\) field difference and the inequality \(\||g|^2-|h|^2\|_1\le(\|g\|_2+\|h\|_2)\|g-h\|_2\) give the claimed rate after averaging over \(u\). The proof assumes the incident scattering state, fixed \(z\), positive lower band edge, and time-independent layer. It does not cover arbitrary start-up states. The checker gives time-distribution differences 0.02187, 0.01092, 0.00545, and 0.00272 when successively halving the dimensionless layer width. [Comparison of absorbing boundary and imaginary-potential arrival distributions](https://arxiv.org/abs/2603.22044).

## 3. The same hardware can shift the distribution of reported clicks

Let \(R=k_+/k_-\), and design the fixed boundary to maximize its worst absorption in the band. For each \(b\), the real part \(a\) can only lower acceptance, so take \(a=0\). Then \(A(k)=\operatorname{sech}^{2}(\tfrac12\log(k/b))\). Matching the band endpoints in log distance maximizes the smaller acceptance. The optimizer and its acceptance are

\[
b_*=\sqrt{k_-k_+},\qquad A_{\min,*}=\frac{4\sqrt R}{(1+\sqrt R)^2}.
\]

This also minimizes the ratio \(A_{\max}/A_{\min}\) over all fixed complex boundaries. Write \(s=|z|\), \(\beta=b/s\), and \(u=\log(k/s)\). Then \(A=2\beta/(\cosh u+\beta)\). If \(s\) is inside the band, the ratio is minimized by putting it at the log center and using \(\beta=1\). If \(s\) is outside, write \(d\ge0\) for the log distance to the near edge. The ratio is \((\cosh(d+\log R)+\beta)/(\cosh d+\beta)\). Its derivative with respect to \(d\) is positive for \(R>1\), and it decreases with \(\beta\). Moving the optimum to the near edge and then to the center improves it.

For spatially distinct arms with incident probabilities \(p_j\) and normalized momentum envelopes \(f_j\), integral click probabilities at identical detectors are \(p_j\alpha_j\), with \(\alpha_j=\int |f_j(k)|^2 A(k)\,dk\). Counting one absorbed particle spends the incident excitation. Conditional on a click, the arm distribution is \(q_j=p_j\alpha_j/\sum_i p_i\alpha_i\). For a positive range \(m_A\le \alpha_j\le M_A\), the sharp worst total variation from the incident Born weights is

\[
\sup \tfrac12\sum_j |q_j-p_j|=\frac{\sqrt{M_A}-\sqrt{m_A}}{\sqrt{M_A}+\sqrt{m_A}}.
\]

For a fixed total incident weight \(p\) on any event set, the largest increase occurs when every arm inside has efficiency \(M_A\) and every arm outside has \(m_A\). Maximizing the resulting \(p(1-p)(M_A-m_A)/(pM_A+(1-p)m_A)\) gives the bound and a two-arm attaining example. The extrema of \(A(k)\) can be approached with narrow packets. With \(R=4\), the best fixed boundary captures at least 88.89%, and the maximum conditional weight shift is 2.94 percentage points. With \(R=100\), those figures are 33.06% and 26.99 points. Identical detectors give the original conditional weights when both incident momentum distributions are identical. Counts and reflected particles account for the entire distribution even when spectral filtering biases the clicks.

## 4. Testing an absorber with classical noise

Allow the boundary parameters to be drawn independently of the input and held constant for each run. Average \(A(k)\) over their distribution. Since \(2\beta/(\cosh u+\beta)\le\operatorname{sech}^2(u/2)\), each setting obeys \(\int_0^\infty A(k)\,dk/k\le4\). The average has the same bound. Uniform acceptance at least \(\eta\) throughout a band therefore obeys \(\eta\log R\le4\). For instance a uniform distribution of \(\log b\) over a log band of width 8 and \(a=0\) gives 0.250 efficiency at the edges and 0.482 at the center. The optimal fixed boundary only guarantees 0.071 at the edges of that band. Randomization can improve worst-case acceptance while leaving a momentum dependence.

There is also an exact obstruction to flat positive acceptance. Regarded as a function of \(x=\log k\), \(2\beta/(\cosh(x-\log s)+\beta)\) extends holomorphically to \(|\operatorname{Im}x|<\pi/2\). Its magnitude on each smaller closed strip is uniformly bounded across settings since the denominator has positive real part, at least \(\beta\). The averaged function is holomorphic there and tends to zero at both ends of the real axis by dominated convergence. A positive constant on an open real interval would force it to be that constant everywhere, which contradicts the decay. Thus this quasi-static noise model cannot preserve the conditional Born weights for every possible input spectrum in a band with positive click efficiency. Time-dependent or coherent impedance control lies outside the proof.

A concrete single-atom test would vary the calibrated ionization rate and the input momentum in two separate arms, include all heralded trials, and record the reflected port as well as the ions. The measured count time and independent reflection rate can determine the range of validity of the absorbing boundary approximation. Conditioning only on ions leaves the spectral bias above. The measured condensate turnover gives a reason to test this backaction, while the one-port clock and its bandwidth give prospective predictions for a single particle. The model supplies the jump probabilities from an explicit physical removal channel. The further rule that realizes one jump in an individual run remains open.

The [checker](absorber_click_law_check.py) reads the 20 time-window markers, checks the reflected and absorbed fluxes, verifies the bias and bandwidth calculations, and compares four thin-layer click-time distributions with the boundary limit. Run it with Python, NumPy, PyMuPDF, and the [ion-count paper PDF](https://arxiv.org/pdf/1212.4824).
