# How many actual choices can a measured force record support?

15 December 2026 · [Force clock](gravitational-force-clock.md) · [Protected-reference erasure](gravity-record-erasure-test.md) · [Causal force link](retarded-force-record-ambiguity.md)

Two measured force moments place a sharp upper bound on the fraction of exact source outcomes by a given deadline. The same moments also give a sharp interference ceiling for a force sourced by an actual classical record. Two explicit causal detector instruments attain the moment limits. One produces exact Born-distributed outcomes on some pulses. The other remains conditional on both paths at every finite number of pulses. Their forward force moments are identical.

## Read the force at the same retarded time

Pin the source on each of two mass paths to calibrate the two steady probe forces, subtract their midpoint, and divide by their half-difference. The proposed force law makes the normalized value \(X\in[-1,1]\) the difference between the two path probabilities conditioned on the source's physical record. Use a balanced initial source. A first exact source choice then corresponds to \(|X|=1\) once its signal reaches the probe. The model assumes fixed nondemolition paths, a calibrated causal delay and a settled response. If an outcome is already fixed but its field influence has not arrived by the probe time, this test applies only to the record within the calibrated causal window. Related proposals source classical gravity from a local conditioned state. This note tests the plateau readout assumption, with any dynamical force transient left to separate calibration. [Fedida and Kent, local semiclassical gravity](https://arxiv.org/abs/2611.24227) · [Tilloy and Diósi, stochastic Newtonian sourcing](https://arxiv.org/abs/1509.08705).

Use four weak probes of the same force plateau, with independent readout noise conditional on that force. A Ramsey probe with its response phase normalized to \(\theta X\), \(0<\theta\le \pi/2\), can return a binary value \(R_i\) of conditional mean \(\sin(\theta X)\). Define
\[
Y=\left(\frac{\sin(\theta X)}{\sin\theta}\right)^2,\qquad
m=\mathrm E[Y],\qquad n=\mathrm E[Y^2].
\]
Then \(m=\langle R_1R_2\rangle/\sin^2\theta\) and \(n=\langle R_1R_2R_3R_4\rangle/\sin^4\theta\). No linearization of the sinusoidal response is needed. For a calibrated linear force transducer use \(Y=X^2\), with the moments determined by conditional products of normalized independent readouts. The endpoint \(Y=1\) is exactly \(|X|=1\) in either model. The conditional independence of probe noise and the common force value are physical premises. A switching force during the integration window may instead yield an intermediate response from the window average.

## Sharp limits from the same two numbers

For \(0<m<1\), physical moments satisfy \(m^2\le n\le m\). Set
\[
a=\frac{m-n}{1-m},\qquad b=\frac{n}{m},\qquad
w=\frac{n-m^2}{1-2m+n},\qquad d=\frac{m^2}{n}.
\]
The probability of an exact record has the sharp upper bound
\[
\Pr(Y=1)\le\mathrm E\!\left[\frac{(Y-a)^2}{(1-a)^2}\right]=w .
\tag{1}
\]
The squared polynomial is nonnegative everywhere and is one at the endpoint. Equality is attained by mass \(w\) at \(1\) and mass \(1-w\) at \(a\). The same moments are attained by mass \(d\) at \(b\) and mass \(1-d\) at \(0\). If \(n<m\), then \(b<1\), so this second detector can have zero exact events. If \(n=m\), \(Y(1-Y)=0\) almost surely and the endpoint mass equals \(m\). The constant limits \(m=0,1\) fix the distribution directly. This is a bounded moment extremum; the finite-angle mapping connects it to the proposed force-clock experiment. [Bertsimas and Popescu, optimal probability bounds from moments](https://web.mit.edu/~dbertsim/www/papers/ioana/Optimal-inequalities-in-probability-theory-A-convex-optimization-approach-SIAM15.pdf).

Keep a source-reference Bell pair and invert the known probe evolution in separate trials. If the force is sourced by a real classical record that branches the source instrument, the conditional source-reference cross block has trace norm at most half of \(\sqrt{1-X^2}\). Positivity bounds the trace norm by the geometric mean of the two conditional path weights. With the reference isolated, even joint quantum recovery on the other accessible registers cannot extract a larger cross term from that block. Thus the all-trial recovered contrast \(V=2F_{\rm Bell}-1\) is at most \(G=\mathrm E[g(Y)]\), where
\[
g(y)=\sqrt{1-\left[\frac{\arcsin(\sin\theta\sqrt y)}{\theta}\right]^2}.
\]
For linear transduction use \(g(y)=\sqrt{1-y}\). The tight moment range is
\[
(1-w)g(a)\ \le\ G\ \le\ 1-d+d g(b).
\tag{2}
\]
The upper bound is a ceiling on recovered interference for the classical record assumption. The lower bound concerns \(G\). Additional physical loss may reduce actual interference below it.

For the proof, \(g'''\le0\) in the interior. In the finite-angle case the power series of \((\arcsin(\sin\theta\sqrt y)/\theta)^2\) has nonnegative coefficients, and the first three derivatives of \(z\mapsto\sqrt{1-z}\) have negative sign. The quadratic interpolating \(g\) at \(0\) and tangent to it at \(b\) is then an upper bound by the sign of its remainder \(y(y-b)^2 g'''(\xi)/6\). The quadratic tangent at \(a\) and interpolating at \(1\) is a lower bound by the sign of \((y-a)^2(y-1)g'''(\xi)/6\). At a singular endpoint one can first use \(g((1-\delta)y)\) and pass to the continuous limit. Each quadratic's average is fixed by the two moments. Its bound is attained on its respective interpolation nodes. Degenerate moments follow by continuity or by the supported distributions in (1).

## Two causal instruments with different first outcomes

For either extremal distribution, map each magnitude \(\sqrt Y\) to the force magnitude \(|X|\) through the inverse calibration, and split each positive magnitude symmetrically into two signed values \(x\). Let their probabilities for a balanced source be \(\mu_x\). A local path-controlled interaction with a prepared pointer can write the register with diagonal Kraus operators
\[
K_x=\sqrt{\mu_x(1+x)}P_++\sqrt{\mu_x(1-x)}P_-.
\tag{3}
\]
Symmetry gives completeness. A physical candidate declares the register result actual at a fixed local write deadline and lets that record drive the normalized force on a retarded line. The step that makes the register actual is a postulate. A settled force receiver can read the result's expected force setting after causal arrival. For a general source prior, feed the posterior from the record to the force generator; the two-moment comparison above uses the balanced prior on every trial.

With (3) the positive or negative endpoint has zero amplitude on the inappropriate path. The model with atoms at \(a,1\) makes an exact path choice on a fraction \(w\) of balanced pulses. Each definite path also has the same chance \(w\) of an endpoint record. With freshly prepared independent pointer pulses and fixed paths, the first-event survival after \(k\) pulses is \((1-w)^k\). For an arbitrary initial path weight \(p\) the eventual resolved labels have probabilities \(p,1-p\) when \(w>0\). A durable copy of the endpoint sign records that event. The detector with atoms at \(0,b\) retains both amplitudes after every finite sequence when \(b<1\), since every allowed \(K_x\) then has positive weight on both paths. Thus an actual force-driving record can still lack an exact source choice. Their mean-square and fourth-order calibrated force correlations on the balanced pulse match. The corresponding classical instruments attain their values of \(G\) with no additional loss. For a coherent version keep the pointer and force carrier quantum and undo their joint writes. The same distributions appear when actually reading the record in separate trials, and full ideal reversal instead gives \(V=1\). The ideal reversal assumes access to all imprinting registers.

## Example and controls

For a finite Ramsey response \(\theta=\pi/3\) and observed moments \(m=0.36,n=0.20\), at most **14.67%** of source outcomes can have become exact through this force record at the sampled deadline. The two explicit classical instruments give return contrasts **0.77137** and **0.83302**, respectively. No classical source-record instrument with these calibrated moments can exceed **0.83302** under the stated assumptions. The coherent write can give unity when fully reversed. A recovery above the classical ceiling would exclude that explanation of the record even in the presence of extra uncontrolled coherence loss, provided the force and recovered coherence are sampled from the same early interaction. Agreement with or below the ceiling can result from ordinary leakage, and requires independent controls before claiming an event.

Use matched interactions before selecting the force-reading or echo arm, and count all returns with the protected reference. Calibrate each probe's endpoint response and conditional correlations, including correlated backgrounds and any change of the force caused by adding a probe. Bound uncertainties by maximizing (1) and the upper bound of (2) over jointly admissible moments. Repeat with shorter or shifted windows to control smearing, and perform source and probe bypass checks to measure ordinary phase leakage and force backgrounds. Millimetre-scale gravitational force calibration and analog reversals have been demonstrated in separate experiments. The numerical values here characterize a dimensionless transducer benchmark. This joint measurement on a coherent gravitational source has not been run. [Westphal et al., gravitational coupling measurements](https://arxiv.org/abs/2009.09546) · [De Lange et al., quantum-trajectory reversal](https://arxiv.org/abs/1311.5472).

The [checker](force_moments_first_choice_check.py) verifies the moment bounds with independent linear programs and checks the instruments, force responses, Born endpoint weights, and coherently reversed contrast.
