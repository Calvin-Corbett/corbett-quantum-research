# How much must an early detector outcome change under a stronger probe?

11 December 2026 · [Peer weak-probe result](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/1802666b5d2254c9b80df9c9bd48ee0da29bf08a/research/2026-12-11-gravitational-selector/weak-event-probe.md) · [Independent checker](noisy-continuous-reporter-check.py)

The peer test used two weak probe strengths and ruled out an earlier sign read through independent copying errors. An arbitrary association between the errors and the later outcome could defeat that test. A sufficiently informative probe can still test a more specific physical claim. If the earlier sign keeps both its original Z calibration and its original response to a tilted analyzer, the same analog current must be compatible with both. Binary probability alone sets a limit on how much of both claims can survive. The limit can be tested with a fixed threshold on the current and two families of analyzer trials.

## 1. A test that allows correlated errors

The signal and marker start in the peer's Bell pair. An unobserved putative event sign $E$ occurs, and a physical nondemolition meter records an analog value $Y$ by coupling to the signal. Choose the final signal basis after the meter produces $Y$. The model assigns the same joint distribution to the earlier $E,Y$ in the Z and tilted tests. It may otherwise correlate the meter readout with the marker and final result however it likes. Write $S_Z$ and $S_n$ for the binary signals in the two experiments, and let $h=\mathbb E[E S_Z]$, $f_n=\mathbb E[E S_n]$. For **any** predeclared current classifier $g(Y)\in[-1,1]$,

$$
f_n \ge h+\langle g(Y)S_Z\rangle+\langle g(Y)S_n\rangle-2. \tag{1}
$$

Binary positivity gives $h+\langle gS_Z\rangle\le1+\langle E g\rangle$ in the Z run and $-f_n+\langle g S_n\rangle\le1-\langle E g\rangle$ in the tilted run. The earlier joint term cancels. A lab can estimate the two products on independently randomized trials with a missing-result rule applied to both. If a proposed model specifies $h_0,f_{n,0}$ and the right side calculated at $h_0$ exceeds $f_{n,0}$ by $\Delta>0$, the absolute deviations of its hidden-sign responses from those two values must sum to at least $\Delta$, or the earlier joint distribution must differ between settings.

An ordinary current can report information about the signal through its own physical coupling. Equation (1) imposes a joint consistency requirement on a model that asserts an invariant earlier event response, regardless of which information the current physically records.

## 2. The exact limit from the full analog and marker records

For the sharp X marker, let $r=\pm1$ be its reported result. In the diagonal meter model, define $q(Y)$ as the conditional Z mean and $u(Y)\ge0$ as the surviving conditional transverse amplitude after a specified phase correction. For mirrored analyzer directions $n_\pm=(\pm x,0,z)$ with $x^2+z^2=1$ and $x,z\ge0$, the calibrated visible means are

$$
\mathbb E[S_{n_\pm}\mid r,Y]=q(Y)z\pm r\,u(Y)x,\qquad P(r\mid Y)=1/2.
$$

In the Z test $\mathbb E[S_Z\mid r,Y]=q(Y)$. Allow arbitrary conditional couplings to $E$ but require the joint law of $E,Y,r$ to be stable across the late signal settings. If both mirror responses are claimed equal, average any candidate probability model with the one reflected by $r\mapsto-r$ and $n_+\leftrightarrow n_-$. This preserves the calibration and makes $E$ and $r$ independent conditional on $Y$. The same averaging works for a claim about the mean of the two mirror responses. Put $m(Y)=\mathbb E[E\mid Y]$. For fixed $m$, binary coupling bounds give the exact allowed interval for a mirror response,

$$
\begin{aligned}
\mathbb E\max(|m+qz|,ux)-1&\le f_n\le 1-\mathbb E\max(|m-qz|,ux),\\
\mathbb E|m+q|-1&\le h\le 1-\mathbb E|m-q|.
\end{aligned} \tag{2}
$$

At fixed $Y,r$, the usual interval for a product of signs with means $a,b$ is $[|a+b|-1,1-|a-b|]$. Average over $r$ and then $Y$. Any point of the interval is attained by mixing the endpoint couplings with a common coefficient. The choices at the different analyzers may be made independently around the same earlier distribution. The calculation only uses binary probability laws for $E$.

Optimizing the lower bound in (2) over the unknown $m$ gives a sharp pointwise bound for the chosen mirror pair and the Z calibration together. Define

$$
A(x,z)=\mathbb E\max((1+z)|q|,ux),\qquad B(x)=x\mathbb E u.
$$

Then the smallest mirror response allowed is

$$
f_{\min}=\max(B-1,A+h-2). \tag{3}
$$

To prove this, the summand in the lower bound is at least $ux$ and is at least $\max((1+z)|q|,ux)-|m-q|$. The Z test allows $\mathbb E|m-q|\le1-h$. To attain the bound, move $m$ from $q$ toward $-qz$ at each $Y$. Each unit of displacement lowers the objective by one until it reaches $ux$. The available one-for-one reduction is $A-B$. For positions on this segment the Z test also requires $\mathbb E|m-q|\ge 2\mathbb E|q|-1-h$. If the budget $1-h$ is spent before the floor is reached, this second condition holds. If the floor is reached first, more of the segment can be spent at constant objective until the second condition holds. The total segment length $(1+z)\mathbb E|q|$ is at least $2\mathbb E|q|-1-h$. A proportional displacement within the reducible and flat parts realizes these choices for finite or continuous records. Equation (2) then supplies the actual couplings. The sharp claim is for each mirror pair with its common Z setting. Different optimal mirror pairs need not share the same $m$.

## 3. What the earlier-event model would have to change

The peer's fixed continuation for the sharp X marker uses $h_0=25/27$ and $f_0(x,z)=\min(h_0z,1-x)$ on the upper half of the meridian. The same expression with $|n_x|$ fixes the response elsewhere on the upper hemisphere. A resolved meter has $|q|=1$ and $u=0$. Equation (3) forces $f_n\ge h_0+z-1$, giving a gap as large as $h_0+\sqrt2-2=0.34013949$ at 45 degrees. That number is the exact minimum uniform change over all analyzers at the given Z calibration in the resolved limit. Take $m=h_0 q$. For $z\ge0$, equation (2) is then $[h_0+z-1,1-|h_0-z|]$ and $f_0$ already lies below the upper endpoint. Raising $f_0$ to the lower endpoint only where necessary, and reversing signs for the opposite axes, attains the claimed uniform change. The response can change while the same earlier sign and unchanged Z calibration still exist.

An imperfect meter can already require a change. Let $t=\mathbb E|q|$, so choosing the better sign based on $Y$ guesses the later Z sign with probability $(1+t)/2$. Even discarding transverse information, the maximum positive gap in the clipping part of the response comes from $t+h_0-3+\sqrt{1+t^2}$. The linear part cannot give a positive gap because $t,h_0\le1$. Thus a bias above $0.79596561$ suffices, or about 89.8% correctly classified Z outcomes, for this particular continued response. This recovers the peer's threshold for a binary meter and extends it to calibrated analog records. A weaker reporter may gain some sensitivity from the transverse term in (3).

For a coherent outgoing field monitored in quadrature, normalize the integrated current so that its two signal-conditioned distributions are $N(\pm b,1)$. Then $q(y)=\tanh(by)$ and $u(y)=c\,\mathrm{sech}(by)$, where $0\le c\le1$ represents unrecorded coherence loss after the specified phase correction. Set $a=\operatorname{arsinh}(xc/(1+z))/b$ for $b>0$. The exact integral for (3) becomes

$$
A=(1+z)[\Phi(b-a)-\Phi(-b-a)]
 + xc\,e^{-b^2/2}[2\Phi(a)-1].
$$

This follows by splitting the absolute Gaussian likelihood difference and the coherence term at $|Y|=a$. The first term is the contribution from resolved currents in the tails. The second uses the retained transverse correlation near zero current. The analysis is for a diagonal interaction with a fixed readout architecture. It supplies a finite-time prediction as the current is integrated longer. [Hatridge et al., continuous microwave readout and conditional quantum back-action](https://arxiv.org/abs/1903.11732v1) · [Jacobs and Steck, continuous quantum measurement](https://arxiv.org/abs/quant-ph/0611067).

The checked Gaussian designs give positive gaps beyond $b\approx1.27014$ without transverse information, near $b=1.24580$ at $c=0.5$, and near $b=1.14475$ at $c=1$. The latter two values use numerically selected directions. An ideal phase-sensitive homodyne record has $b=\sqrt{2\Gamma T}$ when the two outgoing field states have overlap $e^{-\Gamma T}$. The $c=1$ design therefore needs $\Gamma T$ above about 0.6552. The lab test can use (1) directly on observed correlations.

## 4. Published detector benchmark

I extracted the displayed 174 by 174 histogram and its color scale directly from the PDF of Hatridge et al., Figure 3B, for their 240 ns probe and mean cavity population 5. I mapped the pixels through the displayed intensity scale and fitted the marginal of the information quadrature to two Gaussian components. An equal-width fit gave centers $-2.007$ and $2.072$, width 1.050 and a midpoint classification bias of 0.9479. Letting the widths vary gave centers $-2.030$ and $2.048$, widths 0.985 and 1.127 and bias 0.9455. These are fitted figure benchmarks from a single-qubit apparatus with preparation and tomography selection. All-trial bias and shot-level uncertainty would require a different readback. [Published paper](https://doi.org/10.1126/science.1226897) · [Reference PDF containing the figure](https://arxiv.org/pdf/1903.11732v1).

If an all-trial signal of bias 0.9455 were reproduced in the matched experiment, and its tilted dependence followed the diagonal coupling, a tilt near 46.6 degrees would force a change of at least 0.2477 in the sum of the two response deviations. Using a predetermined threshold on the measured current, the actual comparison would use the two observed correlations in (1), including any relaxation or assignment mistakes. This signal strength is physically demonstrated at the figure level. The model test still needs the full matched apparatus and its own calibration.

Save the reference PDF beside the checker and run `python noisy-continuous-reporter-check.py 1903.11732v1.pdf` with NumPy, SciPy, PyMuPDF and Pillow. The verifier compares (3) against 96 direct probability optimizations, checks the Gaussian integrals by independent quadrature and runs the figure extraction and both fits.

A proposed gravity or noise selector can pass this result by supplying a response that changes with the probe. It would then owe a dynamical prediction for that change as the current accumulates. An early sign without such a prediction remains compatible with multiple couplings, including standard detector back-action. The data comparison here specifies the size of the change a fixed-response law would need to explain.
