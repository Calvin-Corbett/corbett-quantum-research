# Exact fine-bin accuracy for a smooth private pointer

There is an exact leading accuracy bound when a translation pointer has both a kinetic-energy limit and a limit on its fourth momentum moment. Write the limits in the pointer's carrier frame as $\langle P^2\rangle\le K^2$ and $\langle P^4\rangle\le QK^4$, with $Q>0$. For a uniform clock prior on a ring of circumference $L$, in the regime $KL\to\infty$ and $K\delta\to0$ the best bin-decoding probability satisfies
$$
 \frac{P_\star}{K\delta}\ \longrightarrow\
 C(Q)=
 \begin{cases}
 \dfrac{\sqrt2}{3}(3Q)^{1/4}, & 0<Q\le3,\\[4pt]
 \sqrt{1-1/Q}, & Q\ge3 .
 \end{cases}
                                                               \tag{1}
$$
At $Q=3$ the optimal pointer reaches $0.816497$ in this normalization, compared with $0.797885$ for a Gaussian using the same kinetic and fourth-moment budgets. It has a finite second spatial derivative norm and fits the momentum regularity of the finite detector pulses.

This sharpens the [energy and smoothness bound](selector-energy-optimal-fine-clock.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The argument uses the covariant receiver bound and the Green-function method for sharp point evaluations. The two active momentum constraints give the new piecewise coefficient. [Ilyin and Zelik](https://arxiv.org/abs/1303.0957), [Ilyin, Laptev and Zelik](https://arxiv.org/abs/1407.0675).

## 1. A quartic bound on the receiver

Let $u=P/K$ denote dimensionless momentum. On the ring its lattice is $u_k=2\pi k/(KL)$, of spacing $\gamma=2\pi/(KL)$. For any pointer, write $a_k$ for the nonnegative norms of its momentum components, with $\sum a_k^2=1$. If the pointer is mixed, purify it for the upper bound. Allowing the receiver the purifier only improves its ability to decode. The [cyclic measurement bound](selector-optimal-subresolution-clock-decoding.md#2-a-bin-center-fourier-measurement) gives $P\le(\sum a_k)^2/m$ for $m=L/\delta$. For every $\alpha\ge0$ and $\beta>0$, put $q(u)=1+\alpha u^2+\beta u^4$. Then
$$
 \frac{P}{K\delta}
 \le (1+\alpha+\beta Q)\frac{\gamma}{2\pi}
                        \sum_{k\in\mathbb Z}\frac1{q(u_k)}.
                                                               \tag{2}
$$
This is weighted Cauchy–Schwarz and the two moment budgets. In the large-ring limit the sum becomes the integral of $1/q$. Thus the continuum optimization is to maximize $(\int f(u)\,du)^2/(2\pi)$ over nonnegative amplitudes with $\int f^2=1$, $\int u^2 f^2\le1$ and $\int u^4f^2\le Q$. It suffices to find a reciprocal quartic that saturates the weighted inequality and every constraint whose multiplier is positive.

Write $D_a(z)=1+2az^2+z^4$ with $a\ge0$, and take $f(u)$ proportional to $1/D_a(u/b)$ for $b>0$. Let $I_a=\int_{\mathbb R}D_a^{-1}\,dz$ and $J_j=\int_{\mathbb R}z^{2j}D_a^{-2}\,dz$. For $I_a$, reciprocal substitution on the positive half-line gives $\int_0^\infty(1+z^2)D_a^{-1}\,dz$. The change of variables $z-1/z$ then gives $I_a=\pi/\sqrt{2(a+1)}$. Reciprocity also gives $J_2=J_1$. Differentiating $I_a$ gives $J_1=I_a/[4(a+1)]$, and expanding $D_a/D_a^2$ gives $J_0=(2a+3)J_1$.

The normalized reciprocal quartic therefore has
$$
 \int u^2 f^2=\frac{b^2}{2a+3},\qquad
 \int u^4 f^2=\frac{b^4}{2a+3},\qquad
 \frac{(\int f)^2}{2\pi}=\frac{b\sqrt{2(a+1)}}{2a+3}.        \tag{3}
$$
For $Q\le3$ take $a=0$ and $b=(3Q)^{1/4}$. The fourth budget is saturated, while the variance is $\sqrt{Q/3}\le1$. This is the equality case of (2) with $\alpha=0$. For $Q\ge3$ take $a=(Q-3)/2$ and $b=\sqrt Q$. Both budgets are saturated, and $\alpha=2a/b^2\ge0$, $\beta=b^{-4}>0$. Substituting these choices in (3) gives (1). The two cases join with the same first derivative at $Q=3$.

## 2. Attaining the bound with a position read

For the lower bound, sample the phase-aligned reciprocal quartic on the ring momentum lattice and normalize. To ensure the finite lattice moments lie within both budgets, first reduce the momentum scale of the continuum profile by a factor $1-\varepsilon$. This creates strict slack. Riemann sums recover its norm, moments and amplitude integral as $KL\to\infty$. Let $\varepsilon\downarrow0$ after taking the bound. The squared position amplitude at zero divided by $K$ tends to $(\int f)^2/(2\pi)$ for the chosen continuum profile.

A position read with binning has success
$$
 \int_{-\delta}^{\delta}(1-|x|/\delta)|\phi(x)|^2\,dx
$$
for the uniform ring prior and $\delta<L/2$. This follows by averaging the within-bin phase of the latent time. The sampled profile has $\sum_k|\kappa_k|\,a_k/\sqrt L\le C_QK^{3/2}$, since $|u|f(u)$ is integrable. Its position amplitude on $|x|\le\delta$ consequently differs from its peak at zero by at most $C_Q(\delta K)\sqrt K$. The direct read reaches the coefficient from (3) in the joint limit. Together with (2) this proves (1) even when $K$ varies as the grid is refined. It concerns the leading success coefficient. Optimizing at fixed nonzero $K\delta$ is a different problem.

For $Q=3$ the dimensionless momentum amplitude is proportional to $1/(1+u^4/9)$. The real position amplitude, divided by its value at zero, is
$$
 e^{-z}(\cos z+\sin z),\qquad z=\sqrt{3/2}\,K|x|.
                                                               \tag{4}
$$
It follows by inverse Fourier transform or by solving the fourth-order Green-function equation on each half-line and matching at the origin. Its first derivative is continuous at zero. The finite fourth moment gives $\|P^2\phi\|=\sqrt3\,K^2$, exactly the corresponding Gaussian value. For $Q\ge3$, attaining at least a fraction $1-\epsilon$ of the unbounded-fourth-moment coefficient requires $Q\ge (2\epsilon-\epsilon^2)^{-1}$ in the range where that fraction exceeds $\sqrt{2/3}$. For example, a one-percent coefficient loss requires $Q$ of at least about $50.25$.

## 3. Consequence for the finite transduction pulse

Use the line pointer corresponding to the above momentum profile, with $K$ proportional to $h^{-1}$ and fixed $Q$. In the [finite-resolution transduction](selector-finite-resolution-exit-pointer.md), the chiral pointer at the end of the pulse is $e^{-i\kappa P^2/(2m_{\rm p})}$ applied to its initial shape, followed by the position translation carrying the retarded label. Prepare the initial pointer with the opposite known free phase on the chosen profile. This phase commutes with the momentum moments and with the position translation. The completed pointer then has the desired position density and the kinetic moments in (3). The detector's spatial cutoffs act on the optical guide coordinate, so this preparation does not enlarge its spatial coupling interval.

For any fixed $Q>0$, the reciprocal quartic has poles away from the real momentum axis and its position amplitude and first two position derivatives have exponential envelopes on scale $h$, with constants allowed to depend on $Q$. Coincident poles add a polynomial prefactor that can be absorbed into a wider exponential envelope. The bound $\|P^2\phi\|\le C_Qh^{-2}$ holds before and throughout transduction. These are the inputs needed for the [active-guide dispersion bound](selector-dispersive-causal-write-pulses.md#3-dispersion-is-paid-on-the-still-active-guides). The conditional tag boundary estimates also retain their powers with an exponential envelope $C_Q h^{-1}e^{-c_Q|q-r|/h}$ at readout. In the strip estimate, a width-$w$ boundary contributes at most $C_Q(w/h)e^{-c_Q|q-a|/h}$ before taking the square root. Its integral after the square root is $O_Q(\sqrt{wh})$. The commuting word operations preserve the noise law at fixed optical position. Thus substituting the optimized pointer at any fixed $Q$ preserves the stated detector comparison scales. The sharp coefficient (1) concerns the pointer-only read with a uniform prior. The [joint pointer-and-slot comparison](selector-joint-slot-fine-clock-coefficient.md) gives that receiver's coefficient as a finite-block optimization and shows when slot coherence can improve it.

## 4. Independent checks

I integrated the reciprocal quartic and its second and fourth moments directly for $Q=0.5,1.5,3,5,9,16,32$. The coefficients were $0.521694860$, $0.686589048$, $0.816496581$, $0.894427191$, $0.942809042$, $0.968245837$ and $0.984250984$. I also optimized the two weights in (2) numerically on a separate finite momentum lattice and checked its candidate amplitudes against all three discrete budgets. The feasible coefficients were within $2.1\times10^{-9}$ of their discrete upper bounds. The truncated-lattice values differed from the continuum coefficients by at most $6.9\times10^{-5}$. Direct Fourier quadrature for the $Q=3$ pulse reproduced (4) at four nonzero positions to within $6\times10^{-14}$.
