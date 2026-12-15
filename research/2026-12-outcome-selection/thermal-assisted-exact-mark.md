# Can a noisy detector mode help produce an error-free outcome?

15 December 2026 · [Returned-idler receiver](returned-idler-threshold-echo.md) · [Causal threshold](causal-exact-threshold-record.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A thermal mode can help decide which path to test, while a second detector mode supplies the conclusive evidence. In the returned-idler model at 80% capture, a simple adaptive receiver raises the exact-report probability from 8.69% to 12.88% without changing the ordinary reversal baseline. An arbitrary receiver in this example cannot exceed 15.67%. Even the best receiver with arbitrarily small nonzero idler loss has a strictly lower exact-report yield than a receiver with complete capture.

## One full-support mode and one exclusive test

Use the unequal-support states from the [returned-idler decoder](returned-idler-threshold-echo.md). One mode \(C\) is in one of two pure coherent states \(|u_\pm\rangle\). Another mode \(M\) is in a displaced thermal state \(\tau_\pm\) of common occupation \(N=n(1-f)>0\) for \(0<f<1\). On each definite input the two modes factor. The unrelated undisturbed received mode can be absorbed into a branch-independent ancilla. Set
\[
g=\frac{fn}{1+(1-f)n},\qquad D=|\alpha|^2,\qquad r=\langle u_-|u_+\rangle=e^{-D g}.
\]
The two \(M\) displacements have magnitude \(\sqrt{D(1+g)/2}\). Their phases may be chosen to be real and opposite. The labels are path labels of the source, whose interaction with these modes preserves the paths.

Let \(|w_\pm\rangle\) be the unit ket in the span of \(|u_\pm\rangle\) orthogonal to \(|u_\mp\rangle\). An unambiguous effect \(E_\pm\), compressed to this span on \(C\), has the form \(A_\pm\otimes|w_\pm\rangle\langle w_\pm|\), where \(A_\pm\) is positive on \(M\). The wrong branch has support equal to all of \(M\) times \(|u_\mp\rangle\), and positivity forces an exact effect to vanish on that support. Thus the conditional success on branch \(j\) is
\[
q_j=(1-r^2)\operatorname{tr}(\tau_j A_j),\qquad
E_++E_-\le I .
\tag{1}
\]
The apparatus reflection symmetry allows the positive and negative labels to be exchanged and averaged, so maximizing the equal-prior success also gives the largest balanced, common \(q_j\) in this model. The event of interest is a conclusive count following the exclusive test. A noisy estimate on \(M\) alone may direct the test. It cannot certify the result. [Rudolph, Spekkens and Turner, mixed-state discrimination supports](https://arxiv.org/abs/quant-ph/0303071).

## Solve the pure proxy while retaining the full-support constraint

First replace each \(\tau_j\) by the coherent state \(|t_j\rangle\) with the same displacement. Keep the effect constraint (1) from the full-support problem. In particular, a device cannot use \(M\) to give an exclusive label by itself in this optimization. Put \(s=\langle t_-|t_+\rangle=e^{-D(1+g)}\). For any pure auxiliary pair of real overlap \(s\) under the same constraint, the largest balanced success is
\[
q_*(r,s)=
\begin{cases}
(1-r^2)(1+\sqrt{1-s^2})/2, & s\le 2r/(1+r^2),\\
1-rs, & s\ge 2r/(1+r^2).
\end{cases}
\tag{2}
\]
The returned-idler proxy uses the first case, since \(s<r\). The optimal operation in that case is to discriminate the auxiliary state with minimum error, then perform the one-sided exclusive test on \(C\) for the guessed branch. The guess is correct with probability \((1+\sqrt{1-s^2})/2\), and the selected effect on \(C\) succeeds with probability \(1-r^2\) if the guess was correct. A wrong guess gives an inconclusive result. A coherent displacement that nulls the other input on \(C\), followed by photon counting, implements that one-sided test. [Cook, Martin and Geremia, closed-loop coherent-state discrimination](https://doi.org/10.1038/nature05655) · [Banaszek, displacement and count receiver](https://arxiv.org/abs/quant-ph/9901067).

For the upper bound in (2), restrict \(M\) to the span of its two proxy states. Choose coordinates \(t_\pm=(\sqrt{(1+s)/2},\,\pm\sqrt{(1-s)/2})\) and \(w_\pm=(\sqrt{(1+r)/2},\,\pm\sqrt{(1-r)/2})\), choosing their phases separately. Average the effects with their exchanged and conjugated versions. It suffices to take \(A_+={\small\begin{pmatrix}a&b\\ b&d\end{pmatrix}}\), \(A_-=Z A_+ Z\), with \(b\ge0,\ a\ge d\). The last ordering follows by swapping \(a,d\), which swaps the two constraint blocks and increases the objective when \(a<d\). The constraint \(E_++E_-\le I\) separates into the even and odd parity blocks. When \(a\ge d\), the even-block determinant bounds \(b\) at least as tightly as the odd-block determinant, and the even diagonal bounds imply those of the odd block.

Write the even block as \(K=\operatorname{diag}(\sqrt{1+r},\sqrt{1-r}) A_+ \operatorname{diag}(\sqrt{1+r},\sqrt{1-r})\). The resulting constraints are \(0\le K\le I\) and \(K_{22}\le uK_{11}\), where \(u=(1-r)/(1+r)\). Optimize \(v^{\mathsf T}Kv\) for \(v=(t_{+,1}/\sqrt{1+r},t_{+,2}/\sqrt{1-r})\), then multiply by \(1-r^2\). The unconstrained optimum requires \(Kv=v\). Its minimal matrix \(|v\rangle\langle v|/\|v\|^2\) satisfies the diagonal ratio precisely when \(s\ge 2r/(1+r^2)\). If it fails, adding the perpendicular-direction eigenvalue cannot fix it, since the other endpoint \(K=I\) also fails. In that case the diagonal-ratio constraint is active at the maximum. Otherwise one could improve by a sufficiently short convex step toward an unconstrained optimum. An active ratio gives \(a=d\). Up to \(a=1/2\), \(b\le a\) and the best success increases. For \(1/2\le a\le1/(1+r)\), the best success is
\[
(1-r^2)a+\sqrt{(1-r^2)(1-s^2)}\sqrt{(1-a)^2-r^2a^2}.
\]
This is concave in \(a\) with right derivative \(1-r^2-(1+r^2)\sqrt{1-s^2}\) at \(1/2\). In the relevant case that derivative is nonpositive. Taking \(a=b=d=1/2\) gives the first line of (2). In the unconstrained case the maximum is \((1-r^2)\|v\|^2=1-rs\).

## Return to a genuinely thermal detector

The trace distance between \(\tau_j\) and its same-displacement pure proxy is \(N/(1+N)\), by undoing the common displacement and using the vacuum weight of a thermal state. Every \(A_j\) is an effect and the domain in (1) is kept identical. Hence for the true optimum \(q_{\rm opt}\) at \(f<1\),
\[
\left|q_{\rm opt}-q_*(r,s)\right|
\le (1-r^2)\frac{N}{1+N}.
\tag{3}
\]
This comparison does not allow a receiver to relax the error-free requirement at small \(N\). A simpler attainable rate uses a homodyne sign on \(M\) to choose the one-sided test. For the stated quadrature convention its success is
\[
q_{\rm hom}=(1-r^2)\Phi\!\left(\sqrt{\frac{D(1+g)}{N+1/2}}\right),
\tag{4}
\]
where \(\Phi\) is the standard normal cumulative distribution. The sign measurement is only routing. Each properly nulled conclusive count has zero probability on the opposite path. The balanced pure-mode-only receiver remains available with success \(1-r\).

For \(n=1/2,\ D=1/4,\ f=0.8\), (4) gives \(0.12876\), compared with \(0.08690\) from using the vacuum mode alone. Equation (3) upper bounds the exact yield of every receiver on the collected modes by \(0.15668\). As \(f\uparrow1\), \(N\to0\), \(r\to e^{-nD}\), and \(s\to e^{-(n+1)D}\). The exact optimum therefore tends to \(0.19094\) in this example. At \(f=1\) both modes are pure, the restriction (1) changes, and a joint coherent receiver attains \(1-e^{-(2n+1)D}=0.39347\). The discontinuity concerns exact reports. It is not a prediction of a discontinuous collapse rate for a fixed physical apparatus. [Preparation-mixing constraint on support-defined event rules](prepared-memory-selector.md).

If this receiver runs once when the public likelihood first crosses its threshold at clock \(x\), use \(D=\rho x/8\). For (4), the cumulative exact count probability up to clock \(X\) becomes \(\int_0^X q_{\rm hom}(x)[-S_L'(x)]dx\), in the short readout-pulse limit. Both the crossing law and the conclusive probability at a given crossing are the same on the two definite paths. Exact labels by the deadline have that common factor times the initial Born weights. A durable copy can be made only on the conclusive branch. This identifies a timed local detector instrument; making a click fundamentally irreversible is a further event law.

## Echo test at the same ordinary leakage

Apply the [fixed-exposure protected-reference test](returned-idler-threshold-echo.md), with the public clock turned off in the echo calibration or coherently reversed. Keep the auxiliary guess and final flag inside the coherent receiver. Ordinary optimal Bell recovery is \((1+B)/2\), with \(B=e^{-D/(2n+1)}\) from the same inaccessible signal mode, independent of \(f\). An objective path projection on each conclusive click leaves the cross block only on inconclusive histories. The inaccessible signal factor still gives \(B\). The remaining conditional cross block has trace norm at most \(1-q_{\rm hom}\), since both no-click vectors have squared norm \(1-q_{\rm hom}\). Thus the objective receiver gives
\[
F_{\rm event}\le \frac{1+B(1-q_{\rm hom})}{2}.
\tag{5}
\]
At \(f=0.8\) the example gives an upper bound of \(0.88443\), versus the ordinary recovery of \(0.94125\). In the limit of vanishing idler loss the specified optimal proxy receiver gives equality with \(q_*\) in place of \(q_{\rm hom}\), since the remaining idler vacuum is independent and the accessible failed-write cross block is rank one. The limiting objective recovery is \(0.85700\), and using the full-return optimum gives \(0.76763\). These predictions require coherent reversal of the routing measurement and independent controls for leakage or wrong-path clicks. A classical recording of the guess during reversal can introduce ordinary extra disturbance. The quantitative experiment and a corresponding gravity receiver are prospective.

Run the [checker](thermal_assisted_exact_mark_check.py) with NumPy, SciPy, CVXPY and Clarabel. Forty-two finite optimizations of (1) without the symmetry reduction agreed with (2) to within \(3\times10^{-9}\). The checker also reproduces the trace-distance bound, homodyne receiver and echo numbers.
