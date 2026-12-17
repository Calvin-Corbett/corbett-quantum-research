# How fast can a gravity-shifted photon carry an exact path label?

17 December 2026 · [Frequency-shift receiver](redshift-emission-time-choice.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

For one loaded excitation and a bounded release rate, optimizing the shape of the photon raises the exact-label yield. It cannot remove the phase accumulation needed to make every emitted photon readable. In the worked example, the certified best all-trial probability when every emitted photon must have an exact label is **83.34%**. Allowing a separate inconclusive result raises the best exact-label probability to **86.11%**. Both cases require the photon to be read coherently across release times. A time count by itself produces no source-path label.

## Write the optimization in measurable quantities

Use the [frequency-shift receiver](redshift-emission-time-choice.md) with a constant angular-frequency difference \(\Omega\) between the source paths, a single vacuum output, and one initial excitation. Choose the same rate \(0\le\kappa(t)\le K\) for both paths. Work in the dimensionless time \(x=\Omega t\), with deadline \(D=\Omega T\), cap \(k=K/\Omega\), and release density \(w(x)\) per unit \(x\). The survival is \(S(x)=1-\int_0^xw(y)\,dy\). A feasible density obeys \(0\le w(x)\le kS(x)\). These linear inequalities include depletion of the initial excitation. They allow arbitrary measurable time dependence of the rate while holding the Hamiltonian and output channel fixed.

The total emission probability is \(P=\int_0^D w\) and the complex overlap of the two emitted wavepackets is \(z=\int_0^D e^{ix}w(x)\,dx\). The optimal balanced, exact-read probability is \(q=P-|z|\), with the vacuum and ambiguous photons scored as inconclusive. Requiring every emitted photon to give an exact label is the distinct constraint \(z=0\). The two conclusive effects are \(qP_s\) for the held-path projectors \(P_s\), so the conclusive channel labels have the Born weights. This uses ordinary unambiguous discrimination of the two wavepackets. [Clarke et al.](https://arxiv.org/abs/quant-ph/0007063).

## A bound valid for every allowed shape

Choose a real vector \(\lambda=(\lambda_1,\lambda_2)\) and let \(g(x)=1+\lambda_1\cos x+\lambda_2\sin x\). Define the real function \(V\) by the backward equation

\[
V'(x)=-k[g(x)-V(x)]_+,\qquad V(D)=0 .
\]

For any allowed rate, \((SV)' + wg = S[V' + (w/S)(g-V)]\le 0\). Integrating gives

\[
P+\lambda_1\operatorname{Re}z+\lambda_2\operatorname{Im}z\le V(0).
\]

Equality is attained by opening the release at the rate cap wherever \(g>V\) and closing it wherever \(g<V\). At a tie any allowed rate gives the same instantaneous bound. This proves that \(V(0)\) is the support value of the feasible emission data for each \(\lambda\), including for waveforms that use more than two windows.

For \(z=0\), every \(\lambda\) gives an upper bound on \(P\). A saturating feasible schedule proves the optimum. For \(q=P-|z|\), any \(|\lambda|\le1\) gives an upper bound on \(q\). In fact the best exact-read probability is \(\min_{|\lambda|\le1} V(0)\). The finite-dimensional set of feasible \((P,\operatorname{Re}z,\operatorname{Im}z)\) is convex and compact because the density inequalities are linear and closed under weak convergence of the bounded densities. Apply convex minimax to exchange the maximization over that set and the minimization over the unit disk. The formula includes cases with no orthogonal emitted pair. [Sion](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf).

## Certify a two-window optimum

Take \(k=4\) and \(D=\pi+0.25\), the same deadline and rate cap as the [earlier equal-envelope example](redshift-emission-time-choice.md). Setting the rate to \(k\) on \([0,a]\) and \([b,D]\) and to zero in between yields

\[
I(u)=\int_0^u k e^{(-k+i)x}dx,\qquad
z=I(a)+e^{-ka+ib}I(D-b),\qquad P=1-e^{-k(a+D-b)}.
\]

The solution of \(z=0\) near \(a=0.13449\) and \(b=3.07805\) can be bracketed using the positive lengths \(a\) and \(l=D-b\). The magnitude condition is \(|I(l)|=e^{ka}|I(a)|\). For these lengths, below \(\pi/2\), both sides increase strictly with their own length, since the instantaneous release phasor makes an acute angle with the accumulated integral. The phase condition is \(D-\pi=l-\arg I(l)+\arg I(a)\). The right side increases along the magnitude constraint. The arguments \(\arg I(a)\) and \(l-\arg I(l)\) strictly increase on these short intervals because they are the arguments of integrals of positive weights over expanding phase arcs. In the latter term change variables in the integral and use weights proportional to \(e^{kx}\). Thus one can locate the root by scalar bracketing without presuming that a two-window waveform is globally optimal.

To show global optimality of this root, set \(m=(a+b)/2\), \(d=(b-a)/2\), and take \(g(x)=1-A\cos(x-m)\). Choose \(A>0\) so that

\[
g(b)=\int_b^D k e^{-k(x-b)}g(x)\,dx.
\]

This is one linear equation for \(A\), with the bracketed solution giving \(A\simeq2.43454\). With the proposed schedule define \(V(x)\) as the expected remaining reward given survival at \(x\). Then \(g(a)=g(b)=V(b)=V(a)\). On the closed gap \(V\) is constant and \(g\) lies below it. On the early window \(g'<0\), and on the late window \(g'>0\), since \(m<\pi\) and \(D-m<\pi\). On either open window \((e^{-kx}(g-V))'=e^{-kx}g'\). Starting at the respective switching equality gives \(g>V\) on both open windows. So this schedule satisfies the backward equation and saturates the upper bound for every allowed rate profile with \(z=0\). It gives \(P=q=0.8333917\), up from \(0.7746003\) for the earlier equal-envelope construction.

With an inconclusive photon allowed, set \(A=1\) and vary \(m\). Obtain \(b\) by the late-window equality above, and put \(a=2m-b\). Near \(m=1.545093\), the complex number \(e^{-im}z\) becomes real and positive. The root is bracketed by \(m=1.54\) and \(m=1.55\). The late-window equality has a continuous root there, since its derivative at the crossing is \(g'(b)>0\). The same sign test for \(g-V\) holds, so this schedule attains \(V(0)\) for its chosen \(\lambda\). Alignment makes \(V(0)=P-\operatorname{Re}(e^{-im}z)=P-|z|\), certifying optimality for the exact fraction with inconclusive outputs. This gives \(a\simeq0.151767\), \(b\simeq2.938418\), and \(q\simeq0.8611442\), with \(P\simeq0.911057\).

## The half-turn threshold still limits the event

If every emitted photon has an exact label, \(P>0\) requires \(D>\pi\). There is also a yield bound just above threshold. Put \(D=\pi+\epsilon\) with \(0<\epsilon<\pi\). The midpoint projection of \(z\) is \(\int_0^D \cos(x-D/2)w(x)\,dx\). Among all densities of mass \(P\) bounded above by \(k\), this integral is minimized by filling the two ends at height \(k\) for lengths \(P/(2k)\). Moving density toward the ends can only reduce the projection. The minimum is

\[
2k[\sin(D/2)-\sin(D/2-P/(2k))].
\]

For \(z=0\) this must be nonpositive, giving \(P\le2k\epsilon\). The earlier bounded two-envelope construction attains \(2k\epsilon+O(\epsilon^2)\) for fixed \(k\). Thus starting just after the half turn gives a vanishing exact yield when every emission must count. Before the threshold, a coherent analyzer can still label a subset while declaring the rest inconclusive. The direct gravity benchmark retains its **1.90 million year** half-turn time.

## Use the optimized schedule in the event comparison

In the ordinary model an exact timestamp applies a known phase and leaves the source path weights unchanged. A coherent mode readout can drive one of two exclusive detector registers at the end of the schedule. To say that one source path becomes actual already at the first release still requires a path projection in the emission instrument. This candidate has the same count curve and Born weights as before. Its distinguishing prediction is in the protected-reference reversal.

At the optimal \(z=0\) setting, copy only which of the two release windows received the photon and correct the phase on the source with that information. The ordinary output gives all-trial Bell fidelity **99.91%** from the two window overlaps and the survival term. A hypothesized real path choice at every first release gives at most **58.33%**. The phase reference, loss calibration, matched zero-shift control and injected-projection control are specified in the [receiver proposal](redshift-emission-time-choice.md). Time-controlled release and recovery of single microwave photons have been demonstrated. The optimized discrimination and the outcome comparison above are model predictions. Neither uses gravitational-event data. [Yin et al.](https://arxiv.org/abs/1208.2950).

The [checker](redshift_release_rate_bound_check.py) brackets the exact-emission solution, checks its backward bound against a separate discretized linear program, and compares the achievable exact-report probability with the unit-disk upper bound. [Saved check output](results/redshift-release-rate-bound.txt).
