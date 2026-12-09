# When a fast response stage drops out of the calibration cost

The [cascade result](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md) gave sharp coefficients when every stage has a finite response rate on the scale of the final unresolved flip. Stages much faster than that scale can be removed from the leading cost. The rate needed to recover the instantaneous coefficient is a condition on every stage. A single stage that is fast but finite also has a computable first correction.

## Leading result

Use the diagonal pointer and one-bin delayed reports with the same independent Poisson immediate and delayed clocks. The mean delayed count is $\alpha>0$, the mean immediate count is $\nu$, and $K_i$ is the total report in bin $i$. The task is to estimate the pending parity causally at that bin's end. In bin time units, the detector stages obey
$$
 Q_0=S,\qquad \dot Q_j=\lambda_{j,\varepsilon}(Q_{j-1}-Q_j),
 \qquad dY_t=\sqrt U Q_r(t)\,dt+dW_t
$$
with $0<U<\infty$, bounded initial states and independent output white noise. Let $\eta=\varepsilon/\alpha$ for target error $\varepsilon$, and $c_{j,\varepsilon}=\lambda_{j,\varepsilon}\eta$. Suppose each $c_{j,\varepsilon}$ converges in $[0,\infty]$. Let $S_f$ be the indices with finite limit $c_j$, and put $p_{f,\varepsilon}=\prod_{j\in S_f}c_{j,\varepsilon}$.

If $S_f$ is nonempty, the sharp formula is
$$
 \lim_{\varepsilon\downarrow0}
      2U\eta p_{f,\varepsilon}^2\log W_*
       =\mathcal E(\boldsymbol c_f).
 \tag{1}
$$
Here $\mathcal E$ is the [finite-rate variational coefficient](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#experiment-and-result) for only the finite-limit stages. The formula permits arbitrary positions and rates of divergence of the omitted stages. If all stages have infinite scaled rate, the limit is
$$
 \lim_{\varepsilon\downarrow0}2U\eta\log W_*=1.
 \tag{2}
$$
In particular, recovering the instantaneous coefficient requires and is achieved by $\lambda_{j,\varepsilon}\varepsilon/\alpha\to\infty$ for every stage. The physical comparison is with the time in which about $\varepsilon$ delayed flips are expected.

## Removing fast stages in the likelihood calculation

Suppose at least one stage has a finite limit. Use the last $\eta M$ of a bin for a fixed scaled horizon $M$. Give the observer the state and response prefix there and the complete immediate-flip schedule, as in the [cascade likelihood bound](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#likelihood-bound-for-all-causal-decoders). Use the reversed observation
$$
 x_\varepsilon(z)=p_{f,\varepsilon}\sqrt U\,[Y_1-Y_{1-\eta z}]
$$
with Brownian variance parameter $U\eta p_{f,\varepsilon}^2$ and physical drift uniformly bounded by $U\eta M p_{f,\varepsilon}$ in sup norm. After transposing the response convolution, each finite stage contributes $e^{-c_{j,\varepsilon}t}$ and each fast stage contributes $c_{j,\varepsilon}e^{-c_{j,\varepsilon}t}$ for $t\ge0$. The fast factors have unit mass and total mean delay tending to zero in scaled time.

The result is the convolution of the finite-stage transformed observation with this fast approximate identity. The finite-stage map is continuous in the sup norm, using integration by parts against its causal kernel, and its output starts at zero. On compact sets of continuous paths it produces equicontinuous outputs, including when extended by zero before the left boundary. The fast convolution therefore converges uniformly on those sets to the identity, and the finite-stage map converges to the one with limits $\boldsymbol c_f$. Schilder exponential tightness lets one restrict to such compact sets before passing to the limit. The Gaussian compensator for an inserted flip remains $O(U\eta M)$ since the physical response is bounded. The one-flip posterior overlap bound then gives the same scaled confidence constraint as for the finite stages alone. Positivity of their kernel allows replacement of a signed Cameron–Martin derivative by its absolute value without increasing its energy. The finite-prefix optimization, stopping argument, and limit in $M$ yield the lower side of (1). [Schilder, small-noise Wiener path asymptotics](https://research.ibm.com/publications/some-asymptotic-formulas-for-wiener-integrals).

For the upper bound, take a near-optimal nonnegative finite-stage shape $q$ with a logarithmic cumulative tail and likelihood mass strictly below one. It can be made smooth and flat near zero by convolving with a smooth causal averaging kernel of arbitrarily small compact support away from zero. This contracts the control energy. It increases the likelihood mass by at most the kernel's mean delay: the cumulative shape is averaged, so Jensen bounds its exponential by the corresponding average of shifted exponentials, taking the pre-origin exponential equal to one. The same smoothing gives an admissible shape from the instantaneous logarithmic primitive when no finite stage remains. The resulting $q$ has square-integrable derivatives through any fixed order.

Use the terminal weight $f(s)=\eta^{-1}q(s/\eta)\chi(s)$ with the same fixed smooth cutoff and lag-compensating integration by parts as in the [cascade trigger](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#attaining-the-coefficient). In scaled time the noise weight is proportional to
$$
 \prod_{j\in S_f}(\partial_z+c_{j,\varepsilon})
 \prod_{j\notin S_f}(1+c_{j,\varepsilon}^{-1}\partial_z)
              [q(z)\chi(\eta z)] .
$$
The second product tends to the identity in the variance calculation, while the first tends to the finite-stage inverse response. The variance is asymptotic to the chosen finite-stage shape energy divided by $\eta p_{f,\varepsilon}^2$. The mean and endpoint-flip integral use the same underlying pointer weight as before. Reference training and thresholding then attain (1), and attain the upper bound of (2) using shapes approaching the instantaneous logarithm.

## The lower bound when every stage is fast

In this case the approximate identity acts on the observation derivative itself. It is enough to give the observer an instantaneous homodyne current and the response states at the start of each bin. From these it can simulate the entire lagged observation **causally** with independent auxiliary Gaussian noise, so the instantaneous oracle bound applies to every rule for the lagged record.

For one response step with rate $\lambda$, feed the upstream current $dR$ into the state
$$
 dA=-\lambda A\,dt+\lambda\,dR,\qquad
 A(0)=\sqrt U Q(0)+A_{\rm vac}.
$$
Independently generate $dB=-\lambda B\,dt+\lambda\,dV$, with $V$ a fresh Wiener process. Use the synthesized output
$$
 dY=(A-B)\,dt+dV .
$$
Here $A_{\rm vac}$ and $B(0)$ are independent centered normals of variance $\lambda/2$, also independent of the within-bin inputs. The mean conditional on the physical sign path obeys the desired response from $Q(0)$. The filtered upstream white noise in $A\,dt$ has covariance kernel $(\lambda/2)e^{-\lambda|t-s|}$. The independent high-pass term $dV-B\,dt$ has white covariance minus that kernel. Their sum is therefore white Gaussian noise on the entire bin. This is the continuous Gaussian noise-completion identity for the complementary transfer gains $\lambda/(\lambda+s)$ and $s/(\lambda+s)$. [Gough, Gohm and Yanagisawa, passive linear network transfer functions](https://arxiv.org/abs/0807.2338).

Apply the simulation through the stages and use fresh auxiliary noises at each bin boundary. Given the physical sign path, the supplied starting states specify the correct signal transients and the synthesized measured noises are independent across bins. The oracle states depend on the past and the current bin's delayed flips are fresh. Thus the [instantaneous per-bin confidence bound](selector-driven-pointer-delay-buffer-sharp-calibration.md#finite-time-confidence-tail-and-the-lower-bound) still holds for the direct record, even with these labels and the auxiliary random choices: one may give the current starting sign and immediate flips in that lower bound as well. It gives the lower bound in (2) without assuming anything about how quickly the fast rates diverge.

If any finite scaled limit is zero, (1) gives a diverging inverse-error coefficient. If all finite scaled limits are positive and there is at least one such stage, divide the finite-stage energy by their product squared. The resulting energy is a positive combination of squared derivative norms, with a unit coefficient on $\int q^2$. This follows by zero extension and the Fourier symbol $\prod (1+\omega^2/c_j^2)$, using the specified zero initial traces. Cauchy–Schwarz requires $\int q^2\ge1$ under $J\le1$. The minimum is attained by compactness, and equality in the full energy would also require zero derivative, incompatible with a feasible $q$. Thus the excess is strictly positive. A subsequence argument deals with rates that do not have limits to establish the stated necessity of every scaled rate diverging.

## The first penalty from one additional fast stage

There is a sharper statement about the family of crossover coefficients. Keep any nonempty finite-stage vector $\boldsymbol c$ fixed, and append one scaled rate $C$. Let $u_0$ be the unique optimal nonnegative control in its [finite-rate variational problem](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#experiment-and-result). Then
$$
 \frac{\mathcal E(\boldsymbol c,C)}{C^2}
 =\mathcal E(\boldsymbol c)+\frac{u_0(0)^2}{C}+o(C^{-1}).
 \tag{3}
$$
This concerns the coefficients after the small-error limit. It does not require a uniform second-order expansion of the physical waiting law.

To derive it, write $q=K_{\boldsymbol c}*u$, $F=\int_0^z q$, $w=e^{-2F}$, and $H(t)=\int_0^t K_{\boldsymbol c}(s)\,ds$. The active constraint is $J=\int w=1$; a spatial dilation to mass one decreases the energy if there is slack. The convex constraint has a positive multiplier $\rho$, with stationarity
$$
 u_0(t)=\rho\int_t^\infty w_0(z)H(z-t)\,dz .
 \tag{4}
$$
For clarity, a supporting slope of the finite convex energy value as a function of the positive mass bound gives the multiplier. It is positive because the infimum of the energy over shapes of merely finite mass is zero, by taking an arbitrarily slow spatial dilation of a smooth feasible shape. For compactly supported control variations the first variation of $J$ is finite. If all $c_j>0$, $H$ is bounded; otherwise the nonzero positive control on a fixed compact interval makes $F_0$ grow at least as a positive multiple of a power of $z$, which dominates the polynomial kernel. Positive variations rule out a zero set of positive measure, and signed compact variations on sets bounded away from zero give (4). The resulting continuous representative has $u_0(0)>0$ and $u_0'\in L^2$, by convolution with the integrable kernel when the rates are positive and by the same strong tail bound when some are zero. Differentiating (4) and exchanging the nonnegative integrals gives
$$
 u_0(0)^2=-2\int_0^\infty u_0u_0'
       =2\rho\int_0^\infty w_0q_0=\rho .
$$

Writing $\delta=1/C$, the appended-stage normalized problem minimizes $\int u^2+\delta^2\int u'^2$ under the same mass constraint but with $u(0)=0$. This is the extra trace condition on the control before the new inverse response. It is equivalent to the cascade formulation: a signed input to the full cascade can be replaced by its absolute value with no energy increase and with a no-larger constraint mass, and then the intermediate control $u$ is nonnegative. The cross term in $\int(u+\delta u')^2$ vanishes by the two endpoint traces.

For a feasible $u$, convexity of the mass and (4) give $\langle u_0,u-u_0\rangle\ge0$. Thus the excess energy is bounded below by $\|u-u_0\|_2^2+\delta^2\|u'\|_2^2$. Set $v=u-u_0$ and use $\|u'\|_2^2\ge(1-\sqrt\delta)\|v'\|_2^2-O(\delta^{-1/2})$. The trace identity $2\int|vv'|\ge u_0(0)^2$ then gives the lower penalty $\delta u_0(0)^2+o(\delta)$.

For a matching candidate, take $u_\delta=u_0(1-e^{-z/\delta})$ and scale it by $a_\delta\ge1$ to normalize $J$. The removed contribution to the primitive is bounded by $C_1\delta H(z)$. When the rates are positive this bound is uniform in $z$; otherwise it is $O(\delta(1+F_0(z)))$ and the tail is exponentially controlled. Also $\int w_0F_0=\|u_0\|_2^2/\rho<\infty$ by (4). These bounds give a first-order mass expansion with remainder $o(\delta+|a_\delta-1|)$ near $a_\delta=1$. Its nonzero scaling derivative gives $a_\delta=1+O(\delta)$ and, since the mass is normalized, $\langle u_0,a_\delta u_\delta-u_0\rangle=o(\delta)$. The squared control adjustment and the extra derivative energy are each $\delta u_0(0)^2/2+o(\delta)$, by the exponential boundary profile and continuity at zero. This proves (3). The coefficient is the same multiplier $\rho$ that gives the marginal energy cost of tightening the mass constraint.

## Independent checks

The complementary-noise simulation was checked with exactly integrated Ornstein–Uhlenbeck increments on an irregular grid. Across 230,000 Gaussian paths at $\lambda=3.8$, the diagonal variances of standardized synthesized increments ranged from $0.99986$ to $1.00372$ and the maximum off-diagonal covariance was $0.00382$.

The mass-normalized exponential boundary candidate in (3) was checked using independently integrated finite-prefix slow optimizers. At slow scaled rate $0$ and prefix length 25, the predicted first coefficient was $1.89783789$. For $C=32,128,512$, the computed $C$ times excess energies were $1.98458182$, $1.91942787$, and $1.90322942$. At slow scaled rate $1$ and prefix length 200, the boundary prediction was $4.44977307$ and the same values were $4.73910559$, $4.52302769$, and $4.46814518$. With a prefix of length 100 the corresponding prediction was $4.44959651$. These checks compare the correction to the slow optimum on the same prefix.
