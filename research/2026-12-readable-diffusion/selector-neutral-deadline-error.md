# Label and quantum error just below the neutral-meter deadline

Just below the exact neutral-meter deadline, the optimal label error is quadratic in the time shortfall and the optimal full quantum error is linear. The two leading constants can be computed from the occupied velocity density on the part of the band where the peak limits the sweep. Measuring only labels can hide the larger residual coherence between the vacuum and occupied codewords.

[The all-deadline label frontier](selector-neutral-label-frontier.md) gives an exact allocation formula away from the small-shortfall limit and allows the sweep to stop before the far edge.

Use the [optimized neutral sweep model](selector-neutral-sweep-optimization.md), with the whole occupied packet on a positive regular velocity band $I=[v_-,v_+]$ strictly below the physical speed cap $b$. Its normalized velocity density $f$ is smooth on the band and bounded above and below by positive constants. Use prescribed scaled paths, including fixed paths with returns, and smooth position-diagonal controls with neutral apparatus. Classical control feedback is allowed along the prescribed path. First take the large-age limit within this model, then approach the exact deadline. The full error is half diamond distance against ideal marked readout of the vacuum and occupied codewords.

Set $g=4\kappa$ for balanced control with peak coefficient $\kappa$, and $g=2\kappa$ if the vacuum generator is zero. Put $\ell_0=\pi/(2g)$, and define the peak-limited part of the band by
$$
A=\{v\in I:\ \ell_0>1/(b-v)\},\qquad
M=|A|,\qquad J=\int_A\frac{dv}{f(v)} .
$$
Assume $M>0$, so the exact readout deadline $\Gamma_*$ is strictly above the fastest traversal. Write $d=\log(\Gamma_*/\Gamma)>0$ for the log-age shortfall and $B=gd$. With prior probabilities $\pi_0,\pi_1>0$ summing to one, the optimal label risk and full error have asymptotics
$$
P_{\rm label}=\frac{\pi_0\pi_1}{\pi_0 J+\pi_1 M^2} B^2+o(B^2),
\qquad
\Delta_{\rm full}=\frac{B}{2\sqrt J}+o(B).
$$
For equal priors the label coefficient in $B^2$ is $1/[2(J+M^2)]$.

## The deadline forces a total angular deficit

For a regular ray let $\ell(v)$ be the [contact density in log age](selector-neutral-sweep-optimization.md#contact-time-is-a-local-cost-in-velocity), and define its available angular deficit
$$
s(v)=(\pi/2-g\ell(v))_+ .
$$
The neutral apparatus on this ray cannot reach a projective angle from the vacuum greater than $g\ell(v)$. If the prescribed path reaches the whole band, it also has $\ell(v)\ge1/(b-v)$ on the band and along the approach from the origin. Subtract its integrated contact-time lower bound from the exact geometric deadline. This gives
$$
\int_A s(v)\,dv\ge B .
$$
The argument counts all return passes in $\ell$.

The same inequality up to $O(B^2)$ suffices for a path that stops short. If it leaves a tail untouched, that tail has the vacuum meter state. For full error $O(B)$ its weight is $O(B^2)$ by testing the vacuum-to-occupied coherence there. For label risk $O(B^2)$ its weight is also $O(B^2)$, from the false-negative test on occupation and the small vacuum false-positive probability. The lower density bound converts this to an $O(B^2)$ missing velocity length. The missing contribution to the integrated deadline on a band separated from the speed cap is then $O(B^2)$. Larger errors already exceed the claimed optimal order or coefficient. These arguments are in the ray limit of the [physical transport comparison](selector-traveling-potential-threshold.md#a-direct-ray-transport-estimate).

## Full quantum error measures residual coherence

After ignoring the mark, the target kills the vacuum-to-occupied input operator. In the actual ray evolution its returned operator has off-diagonal vector $u(v)$ times the overlap of the ray meter and vacuum meter, including their purified records. The angle bound gives overlap magnitude at least $\sin s(v)$. Testing the off-diagonal input operator in the diamond norm gives
$$
\Delta_{\rm full}\ge \frac12\left(\int_I f(v)\sin^2 s(v)\,dv\right)^{1/2}.
$$
The phase or sign of the overlap can vary with velocity. Its norm directly enters this test.

If $\Delta_{\rm full}=O(B)$, the portion of $\int_A s$ where $s$ exceeds any threshold tending slowly to zero is $o(B)$. Indeed $\int_I f\sin^2 s=O(B^2)$, and $\sin s$ is bounded below by a fixed multiple of $s$ on $[0,\pi/2]$. On the remaining portion $\sin s=(1+o(1))s$. Weighted Cauchy-Schwarz and the deficit constraint give
$$
\int_I f\sin^2s\ \ge\ (1-o(1))B^2/J .
$$

For the matching profile, on $A$ use $s(v)=C/f(v)$ with $C=B/J+O(B^2)$, clipped to the largest deficit permitted by fastest travel, $\pi/2-g/(b-v)$. Outside $A$ use zero deficit. The clipped region has width $O(B)$ near the edge where the fastest-travel deficit vanishes. It changes the integrated deficit by $O(B^2)$, which can be restored by adjusting $C$. Run the forward schedule with log-age density $\max\{1/(b-v),(\pi/2-s(v))/g\}$ on the band. Use the [spatial calibration](selector-neutral-sweep-optimization.md#a-monotone-schedule-and-exact-ray-calibration) with target angle $\pi/2-s(v)$ in place of $\pi/2$. Smoothing, cutoff taper and endpoint guard margins can be chosen with an $O(B^2)$ time cost, which can be absorbed into the deficit normalization. The age limit is taken with those choices fixed.

Read the meter with vacuum always marked zero. The occupied part returned with mark zero is $u\sin s$ and the mark-one part is $u\cos s$. On any pure code-reference input with vacuum and occupied reference components $\alpha$ and $\beta$, the off-diagonal mark-zero trace norm is at most $2\|\alpha\|\|\beta\|\,\|u\sin s\|$. Its maximum is $\|u\sin s\|$. The population and mark-one wave errors are $O(B^2)$ because the profile is uniformly $O(B)$. This gives $\Delta_{\rm full}\le \tfrac12\|u\sin s\|+O(B^2)$ and proves the full coefficient.

## A biased mark improves the label coefficient

Let $\psi=\arcsin\sqrt{\alpha_1}$, with $\alpha_1$ the vacuum false-positive probability. In a purified final measurement, the angle from the vacuum meter state to the mark-one subspace is $\pi/2-\psi$. The ray angle bound and the triangle inequality imply occupied missed-label probability at least $\sin^2((s(v)-\psi)_+)$ on each ray. Thus
$$
P_{\rm label}\ge \pi_0\sin^2\psi+
            \pi_1\int_I f(v)\sin^2((s(v)-\psi)_+)\,dv .
$$
If the risk is $O(B^2)$ then $\psi=O(B)$, and the same trimming of larger residual angles gives an $o(B)$ loss in the deficit constraint. In particular $\int_A(s-\psi)_+\ge (B-M\psi)_+-O(B^2)$. Weighted Cauchy-Schwarz reduces the leading lower bound to minimizing
$$
\pi_0\psi^2+\frac{\pi_1}{J}(B-M\psi)_+^2 .
$$
Its minimizer is $\psi=\pi_1 M B/(\pi_0J+\pi_1 M^2)$, with the risk coefficient stated above.

For the upper bound use $s(v)=\psi+C_{\rm label}/f(v)$ on $A$, clipped at the fastest-travel deficit, with $C_{\rm label}=(B-M\psi)/J+O(B^2)$. Schedule the sweep using this deficit as before. To avoid overrotation on rays with $s(v)<\psi$, use the smaller marker angle $\pi/2-\max\{s(v),\psi\}$ there. The calibration only needs weakly less action for those rays. Choose the mark-one meter vector tilted toward vacuum by angle $\psi$ from its orthogonal state. The vacuum false positive is then $\sin^2\psi$, and the missed label on ray $v$ is exactly $\sin^2((s(v)-\psi)_+)$. Clipping, smoothing and guard costs are of higher order in the resulting risk. This proves the matching label expansion.

For a nonuniform density example on $[0.2,0.7]$ with $b=1$ and $g=0.8$, take $f(v)=[0.7+0.6(v-0.2)/0.5]/0.5$. The predicted coefficients of $d$ and $d^2$ are about $0.974494$ for full error and $1.264851$ for equal-prior label error. Standalone quadrature of the clipped profiles approached both constants as the shortfall decreased.
