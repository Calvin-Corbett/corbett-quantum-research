# Quantum measurements reduce the parity calibration wait to a power law

A continuous coherent output can carry substantially more usable information about a delayed pointer than its homodyne record. In the cascade model, a receiver that measures one temporal mode and counts photons reaches a mean calibration wait proportional to a power of the inverse error. A matching power holds against arbitrary passive quantum receivers on the emitted field. No such receiver can decide the pending parity with zero error at finite time, even when it can abstain.

## Setting and result

Keep the [diagonal pointer and running report delay](selector-driven-pointer-delay-buffer-sharp-calibration.md#result). In units of one bin, the immediate and delayed clocks have rates $\nu$ and $\alpha>0$, and the public total in bin $n$ is $K_n=J_n+H_{n-1}$. The target is $(-1)^{H_n}$ at the end of a stopping bin. The final measured output port of the [passive cavity cascade](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#a-quantum-realization-with-transmitted-outputs) is coherent conditional on the genuine sign path $S$. Its real amplitude is $\sqrt U Q_r(t)/2$, where
$$
 Q_0=S,\qquad \dot Q_j=\lambda_j(Q_{j-1}-Q_j),\qquad
 0<U<\infty,\quad 0<\lambda_j<\infty.
$$
The rates and number $r$ of stages are fixed as the target error tends to zero. The direct coherent output is $r=0$. The receiver can make arbitrary causal measurements on this port and use the public reports. Hidden jump ports and intracavity states stay inside the device. In this class the least mean wait $W_{\rm q}(\varepsilon)$ for average error at most $\varepsilon$ satisfies
$$
 W_{\rm q}(\varepsilon)=\Theta(\varepsilon^{-(2r+1)}).
 \tag{1}
$$
With complete homodyne data, the logarithm of the mean wait grows as $\varepsilon^{-(2r+1)}$. [Cascade result](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#experiment-and-result). [Direct-output result](selector-driven-pointer-delay-buffer-sharp-calibration.md#result). Equation (1) gives the optimal power for quantum receivers. Its upper bound below includes a receiver-specific constant.

## A bound for every quantum receiver

Let $k=2r+1$, $P=\prod_j\lambda_j$ with the empty product equal to one, and $D=\sqrt{U}P/(r!\sqrt{k})$. Condition on the sign and entire hidden history up to the start of the last $s$ of bin $n$, and on all immediate flips in the bin. Public reports through bin $n$ are then fixed and the remaining delayed clock is fresh. Its even and odd parity each have prior probability at least
$$
 m(s)=\frac{1-e^{-2\alpha s}}2\ge\alpha e^{-2\alpha}s
 \quad(0<s\le1).
$$

For two delayed paths under this conditioning, the output fields differ only in the final window. At elapsed time $t$ in it, the difference of their coherent amplitudes is bounded by $\sqrt U P t^r/r!$. For $r\ge1$ this follows by integrating the product of $r$ causal exponential kernels against the difference of two signs, whose magnitude is at most two. The direct case is the same estimate with $r=0$. The two continuous-mode amplitudes therefore differ in $L^2$ norm by at most $Ds^{k/2}$. Normalized coherent vectors can be phased to have nonnegative overlap, with squared vector distance $2(1-e^{-\|b-b'\|_2^2/2})\le\|b-b'\|_2^2$. The coherent state of the whole available output, including the common prefix, obeys the same estimate. [Glauber, coherent radiation fields](https://doi.org/10.1103/PhysRev.131.2766).

A causal quantum policy determines an effect $E_{n,j}$ on the available field for the event “first stop in bin $n$, guess $j$.” This includes adaptive measurements, memory and private randomness. The effect can depend on the public reports. For two histories $h,h'$ with the same conditioning and any such effect, the triangle inequality applied to $E_{n,j}^{1/2}|\psi_h\rangle$ gives
$$
 \big|\sqrt{p_j(h)}-\sqrt{p_j(h')}\big|\le Ds^{k/2},
 \qquad p_j(h)=\langle\psi_h|E_{n,j}|\psi_h\rangle .
 \tag{2}
$$
Let $A_{n,j}(y)$ be the probability, conditional on the fixed history $y$, of stopping in bin $n$ and guessing $j$ correctly. On every path of the opposite parity, $\sqrt{p_j}$ is at least $(\sqrt{A_{n,j}(y)}-Ds^{k/2})_+$. This follows by taking the supremum of (2) over correct paths, whose conditional probabilities have total mass at most one. Write $A_n$ and $B_n$ for the unconditional probabilities of stopping in bin $n$ with a correct and a wrong guess. Averaging over $y$ and summing over $j$ gives
$$
 B_n\ \ge\ m(s)\left(\sqrt{A_n}-\sqrt2\,Ds^{k/2}\right)_+^2.
 \tag{3}
$$
Here the reverse triangle inequality in $L^2$ over the revealed history and the two labels bounds the norm of the positive part by $\sqrt{A_n}-\sqrt2\,Ds^{k/2}$. Take $s=\min\{1/2,(A_n/(8D^2))^{1/k}\}$ for $A_n>0$. Equation (3) yields $B_n\ge c A_n^{1+1/k}$, where $c>0$ depends only on the fixed detector and clock rates.

For finite mean wait $W$, at least $1/2$ of the correct-decision probability lies in the first $N=\lceil4W\rceil$ bins if $\varepsilon\le1/4$, by Markov's inequality. Summing the convex bound on $B_n$ over those bins gives $\varepsilon\ge c\,2^{-(1+1/k)}N^{-1/k}$. This proves the lower side of (1). For any finite bin with $A_n>0$, (3) also gives positive wrong-decision probability, so a rule with exactly zero error has zero probability of any finite conclusive answer.

The qualitative support mechanism is simple. Condition on the public reports and optionally the earlier hidden history and the immediate-flip path. Poisson jump times have positive densities on their ordered simplices and enter the coherent output continuously in $L^2$. Given a finite hidden path of either parity, append one flip arbitrarily close to the decision boundary. It changes the target without changing the public reports, and the field through that boundary converges in norm to the original field. The closed spans of the coherent vectors in the supports of the two mixtures therefore coincide. A positive effect that vanishes on one support vanishes on both. This is the support obstruction from unambiguous discrimination of mixed states, applied here to the delayed continuum record. [Rudolph, Spekkens and Turner, unambiguous discrimination of mixed states](https://arxiv.org/abs/quant-ph/0303071).

## Photon counting in a mode that removes the cavity transient

Fix a terminal window of length $s$ in each tested bin. Write $L=\prod_{j=1}^r(\partial_t+\lambda_j)$ on that window. If the sign is constant there, $Q_r=S+v$ with $v\in\mathcal V_s=\ker L$. All dependence on the unknown states of the response stages at the window's start is in this finite-dimensional space. Let $f_s$ be the unit $L^2(0,s)$ mode obtained by projecting the constant function $1$ orthogonally to $\mathcal V_s$ and normalizing. For $r=0$ take $f_s=1/\sqrt s$. The mode amplitude on a constant sign is exactly $\pm a_s$, with
$$
 a_s=\frac{\sqrt U}{2}\|(I-\Pi_{\mathcal V_s})1\|_2
    \ \sim\ \frac{\sqrt U\,P\,s^{r+1/2}}{2 r!\binom{2r}{r}\sqrt{2r+1}}.
 \tag{4}
$$
To obtain the constant, choose functions $v_j\in\ker L$ with $v_j^{(\ell)}(0)=\mathbf1_{\ell=j}$ for $0\le\ell<r$. Then $s^{-j}v_j(sx)\to x^j/j!$ uniformly for $0\le x\le1$. Also $1-v_0(t)=Pt^r/r!+O(t^{r+1})$ because $Lv_0=0$. The rescaled projection converges to projection off polynomials of degree less than $r$. The residual of $x^r$ is the monic shifted Legendre polynomial, whose norm is $1/[\binom{2r}{r}\sqrt{2r+1}]$. This argument includes repeated response rates. [NIST DLMF, Legendre normalization](https://dlmf.nist.gov/18.3).

Split the measured mode equally and displace the two arms by $-a_s/\sqrt2$ and $+a_s/\sqrt2$. Measure photon presence in each arm. Accept when exactly one arm clicks, reporting the sign that would make the other arm vacuum. With no flip in the window, this succeeds with probability $p_s=1-e^{-2a_s^2}$ and the sign is exact on acceptance. If there are flips, the amplitude difference from the no-flip continuation is bounded by $Ds^{k/2}$. Thus the photon-count acceptance probability is $O(a_s^2)$ uniformly over flip paths and cavity initial states. For example, summing the mean counts of the two displaced coherent modes bounds the probability of any click by $|\beta|^2+a_s^2$ for signal amplitude $\beta$. The two-arm measurement is the usual unambiguous receiver for opposite coherent signals; the transient-removing mode and the Poisson error bound apply it to this calibration problem. [Banaszek, optimal coherent-state receiver](https://arxiv.org/abs/quant-ph/9901067).

The temporal-mode measurement can be formulated as an ideal POVM by the bin boundary. A fixed attenuation in mode collection only replaces $a_s$ by a fixed multiple. For example a vacuum memory oscillator with controllable passive coupling can capture fraction $\xi\in(0,1)$ of the mode energy by using
$$
 \kappa(t)=\frac{\xi |f_s(t)|^2}{1-\xi\int_t^s |f_s(u)|^2\,du}
$$
and the phase of $f_s$ in its input coupling. Solving the linear oscillator equation gives the coefficient $\sqrt{\xi} f_s(t)$ from input to the memory at $s$, with the remaining amplitude from its initial vacuum. The coupling is bounded for each fixed window; it may grow as the window shrinks. This implementation still assumes a receiver measurement available at the boundary. [Yamamoto and James, quantum memory in linear networks](https://arxiv.org/abs/1403.1698).

## Error and waiting time of this receiver

Use only tested bins with $K_n=0$, which rules out immediate flips there and has probability $e^{-(\nu+\alpha)}$. In the final window the delayed clock is fresh. With no final-window flip the test accepts with probability $p_s\sim 2a_s^2$. With any final-window flip it accepts with probability at most $O(a_s^2)$ and the prior weight of these paths is $O(\alpha s)$. Removing the homogeneous transient makes these estimates independent of the earlier response states. Reversing the starting sign just swaps the click labels.

The sign reference is $I=S_0(-1)^{H_0}$. To train it, use the [earlier even-bin procedure](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-sign-reference-from-detections-before-the-trigger) with a smooth nonnegative occupation weight supported inside a bin. The [fixed cascade compensation](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#an-attaining-terminal-measurement) produces this weighted occupation in the mean and finite Gaussian variance. At bin time $t$ multiplying by the running reported parity from the previous bin gives expectation $I e^{-2\alpha-2(\nu+\alpha)t}$. A logarithmic number of disjoint training pairs makes its error $o(s)$, and the running parity at the decision boundary, together with the inferred sign and reference, gives the pending parity. With an intervening untested bin between all used even bins, the acceptance probability is $e^{-(\nu+\alpha)}2a_s^2(1+o(1))$. The mean wait including training is asymptotic to $e^{\nu+\alpha}/a_s^2$. The error is $O(\alpha s)+o(s)$, so taking $s$ proportional to $\varepsilon$ attains (1).

The leading error of this particular receiver can also be computed. Conditional on exactly one final-window flip, its position $x$ as a fraction of the window is uniform. For a transition from positive to negative, the ratio of signal amplitude to $a_s$ tends to $2I_x(r+1,r+1)-1$, where $I_x$ is the regularized incomplete beta function. Indeed at leading order the step response projected onto $f_s$ is proportional to
$$
 \int_x^1 P_r(2t-1)(t-x)^r\,dt=\int_x^1 t^r(1-t)^r\,dt .
$$
The identity follows by integrating the Rodrigues formula by parts $r$ times. This gives the stated beta fraction after dividing the projected step at $x$ by the projected step at zero. The wrong-click probability divided by $p_s$ then converges to $I_x(r+1,r+1)^2$. Multiple flips contribute $O(s^2)$ relative to $p_s$ by the uniform count bound. Thus the accepted error after reference training is
$$
 \alpha s M_r+o(s),\qquad
 M_r=\int_0^1 I_x(r+1,r+1)^2\,dx .
$$
At $r=0$ this gives an achievable wait $4e^{\nu+\alpha}\alpha/(3U\varepsilon)$ to leading order, by selecting $s$ with slight error slack. For general fixed $r$, (4) and the same choice give
$
 \limsup_{\varepsilon\downarrow0}\varepsilon^k W_{\rm q}(\varepsilon)
    \le \frac{4e^{\nu+\alpha}(r!)^2\binom{2r}{r}^2 k}{UP^2}(\alpha M_r)^k .
$
This coefficient comes from the specified receiver. Equation (3) matches the power.

A sufficient physical addition for an exact conclusive record is a terminal interval certified free of hidden flips, together with a known initial sign reference. For instance one can disable the delayed clock in that interval and keep the $K_n=0$ check for immediate flips. Then a click in the transient-free mode certifies parity. In the original always-on clock, opposite-parity paths approach each other at the endpoint, which is the feature that forbids exact conclusive readout.

## Independent checks

Numerical quadrature projected the constant against the exponential basis for one and two rates, and against exponential-polynomial bases for repeated rates. The table uses $U=1.7$ and $s=0.00125$. It reports the amplitude divided by the expression on the right of (4), and the integrated one-flip wrong-click probability divided by $p_s$. The latter check used the exact step response and coherent photon-count probabilities before taking a small-window limit.

| Rates $\lambda_j$ per bin | Amplitude ratio | One-flip wrong-click ratio | $M_r$ |
|---|---:|---:|---:|
| Direct | 1.000000000 | 0.333368744 | 0.333333333 |
| $2.4$ | 0.999999550 | 0.371428569 | 0.371428571 |
| $2.4,\,2.4$ | 0.999999786 | 0.391774890 | 0.391774892 |
| $1.3,\,3.1$ | 0.999999790 | 0.391774890 | 0.391774892 |
| $2.4,\,2.4,\,2.4$ | 0.999999850 | 0.404817404 | 0.404817405 |
