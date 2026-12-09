# Can redundant moving pointers recover an outcome?

For this free-pointer localization model, making more copies of a position record can make the outcome reliably readable. With fixed pointer and hit shapes and a weakening hit rate per pointer, the combined hit rate must diverge for the error to vanish. Keeping the total mean heating power fixed leaves an error floor, even when a reader is given the pointers themselves directly after their first hits. This extends the [single moving-pointer result](first-hit-outcome-information-loss.md). The stochastic hit law and the coupling that produced the two position alternatives are assumptions of the calculation.

## 1. What makes one branch gain weight?

Let $\psi_0=\psi$ and $\psi_1(x)=\psi(x-d)$ with $d\ne0$ and $\|\psi\|_2=1$. Prepare $N$ distinguishable, noninteracting pointers of mass $M$ in the state
$$
 \sqrt p\,|0\rangle\psi_0^{\otimes N}
 +e^{i\chi}\sqrt{1-p}\,|1\rangle\psi_1^{\otimes N}.
$$
The orthogonal labels are stable and inaccessible to the reader. This preparation specifies the apparatus coupling through its output and supplies the position encoding. The pointers propagate freely with $U_t=\exp[-itP^2/(2M\hbar)]$ between hits. Each pointer has its own independent Poisson clock of rate $\lambda$. A hit at $y$ multiplies its wave function by $f(Q-y)$, where $f$ is real, $\|f\|_2=1$, and $f$ has finite position second moment. Assume the same moment condition for $\psi$. The probability density of the mark is the squared norm of the resulting vector before renormalization. This is a GRW-type candidate law. [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470). [Tumulka, GRW point processes](https://arxiv.org/abs/0711.0035).

Write
$$
 a_i(t,y)=f(Q-y)U_t\psi_i,\qquad m_i(t,y)=\|a_i(t,y)\|^2 .
$$
If the current weight of branch 0 is $p_t$, a hit on a previously untouched pointer changes it to
$$
 p_t^+=\frac{p_t m_0(t,y)}{p_t m_0(t,y)+(1-p_t)m_1(t,y)} .
$$
A center more likely under branch 0 raises its relative weight. A center more likely under branch 1 raises the other weight. Waiting for the hit carries no label information because the rate is the same for both branches. The two label sectors stay orthogonal, so the density for a sequence of first hits is the Born-weighted mixture of the two conditional product densities. The word conditional here refers to calibrating the model with each label prepared separately. The mixture formula follows from the squared norm of the entangled state and requires no initially selected label. The weights are martingales under the stipulated hit probabilities. They would recover the initial Born frequencies in a limit where they concentrate at the endpoints. No endpoint selection at physical, finite $N$ is inferred from this argument.

Amplification under spontaneous localization and the use of statistical distinguishability to measure redundant records are established. The calculation below concerns a specific limitation on amplification when the free pointer spreads before the hit and the hit rate per copy is reduced. [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470). [Zwolak, Riedel and Zurek on Chernoff information and record redundancy](https://arxiv.org/abs/1312.5373).

## 2. The combined hit rate controls reliability

For a specified elapsed first-hit time $t$, define
$$
 h(t)=\int_{\mathbb R}\sqrt{m_0(t,y)m_1(t,y)}\,dy,\qquad
 i(t)=\int_{\mathbb R}|\langle a_0(t,y),a_1(t,y)\rangle|\,dy .
$$
The first quantity is the classical affinity of the center distributions. The second is root fidelity when both the center and the remaining pointer are available. The center distributions are translates by $d$. Equality $h(t)=1$ would make a normalized integrable density periodic with a nonzero period. Hence $0\le i(t)\le h(t)<1$.

The free-propagation estimate in the [single-pointer calculation](first-hit-outcome-information-loss.md) needs only the position second moments for the following step. Put $\eta=\hbar t/M$, and align $a_1$ with $a_0$ by multiplying it by $\exp(idy/\eta-id^2/(2\eta))$. The integrated squared distance between the aligned vectors bounds $2[1-i(t)]$ from above. In the free kernel the remaining difference consists of a Fourier argument shift of $d/\eta$ and the phase $e^{-id(x-y)/\eta}$ across the hit profile. Translation in the Fourier argument is bounded in $L^2$ by $|d|\|x\psi\|_2/\eta$. The phase term is bounded by $|d|\|xf\|_2/\eta$. Thus
$$
 0\le 1-h(t)\le 1-i(t)\le
 \min\!\left(1,\frac{d^2(\|x\psi\|_2+\|xf\|_2)^2}{2\eta^2}\right).
$$
Consequently the integrated deficits
$$
 C_H=\int_0^\infty[1-h(t)]\,dt,\qquad C_I=\int_0^\infty[1-i(t)]\,dt
$$
are finite times with $0<C_H\le C_I$. The bound allows some sharp position information at early times. It says that the information available per late first hit declines fast enough for the integrated deficit to converge.

Let $H_\lambda$ and $I_\lambda$ be the averages of $h$ and $i$ against $\lambda e^{-\lambda t}dt$, the first-hit time law. These are the affinities of the time-flagged experiments on a single pointer. The records and the time-flagged pointer states each factor under either prepared label. At equal priors let $e_{N,\lambda}$ be the optimal label error from all later and earlier hit records of the $N$ pointers. The same lower bound applies to any reader given all the classical first-hit flags together with all the corresponding post-hit quantum pointers:
$$
 \frac12\!\left(1-\sqrt{1-I_\lambda^{2N}}\right)
 \ \le\ e_{N,\lambda}\ \le\ \frac12 H_\lambda^N . \tag{1}
$$
The upper bound uses the first-hit records alone and $\min(g_0,g_1)\le\sqrt{g_0g_1}$ for their two joint densities. For the lower bound, store each pointer just after its first hit and give the reader the stored states with their classical flags. The remaining prescribed evolution and hits can be applied to those states, with flags supplying the initial times. This simulates any later record of the stipulated dynamics. The stored-pointer experiment therefore supplies a lower bound on the minimum full-record error. Its root fidelity is $I_\lambda^N$ by multiplicativity, and the upper trace-distance inequality in Fuchs and van de Graaf gives (1). This comparison gives the reader collective quantum access after the first hits. It assumes no interventions before the first hit, no coherent copy of the already recorded time or center, and no direct access to the label. [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042).

Dominated convergence gives
$$
 1-H_\lambda=\lambda C_H+o(\lambda),\qquad
 1-I_\lambda=\lambda C_I+o(\lambda)\qquad (\lambda\downarrow0).
$$
The resulting limits, with all shapes and the mass held fixed, are:

| Limit of $N\lambda$ | Consequence for the best full-record error |
|---|---|
| $0$ | The error tends to $1/2$. |
| $\nu\in(0,\infty)$ | The limiting lower bound is $(1-\sqrt{1-e^{-2\nu C_I}})/2>0$. The limiting upper bound is $e^{-\nu C_H}/2<1/2$. |
| $\infty$ | The error tends to zero. The upper and lower bounds are exponential in $N\lambda$, using $(1-\sqrt{1-x})/2\ge x/4$. |

If $N\lambda$ fails to tend to infinity, a bounded subsequence in the table rules out vanishing error. For every finite $N,\lambda>0$ the lower bound is also strictly positive since $i(t)$ is positive for sufficiently late times. When the reader has a deadline $T>0$, use the same bounds with each first-hit affinity deficit integrated only over $t\le T$. A pointer that has emitted no hit contributes a common symbol with probability $e^{-\lambda T}$. The result assumes that the indicated records are accessible by the stated deadline. Delays in transporting records can weaken the achievable upper bound at a particular receiving site.

For $f$ with square-integrable derivative, the mean one-dimensional kinetic-energy increase per hit is $\hbar^2\|f'\|_2^2/(2M)$ for states of finite kinetic energy. With the clocks left running, the mean heating power is consequently $N\lambda\,\hbar^2\|f'\|_2^2/(2M)$. See the [stationary-pointer calculation](spontaneous-localization-heat-bound.md) for the derivative identity. Splitting a fixed heating power among more identical free pointers therefore cannot force the error to zero. In this weak-per-pointer regime the required combined rate grows at least on the order of the logarithm of the inverse target error, and the first-hit test achieves that order. The result uses fixed mass, displacement and shapes. Changing these parameters or replacing independent free evolution changes the problem.

## 3. The limiting first-hit experiment at fixed combined rate

When $N\lambda\to\nu>0$, the equal-prior optimal **first-hit** error converges to the error for distinguishing two marked Poisson processes on $(0,\infty)\times\mathbb R$ with intensities
$$
 \nu m_i(t,y)\,dt\,dy,\qquad i=0,1.
$$
For a fixed $T$, the number of marks before $T$ is binomial with parameters $N,1-e^{-\lambda T}$ and converges in total variation to a Poisson variable of mean $\nu T$. Conditional on that number, the times have the truncated exponential density, which tends in total variation to the uniform density on $[0,T]$. The conditional center density $m_i$ is the same before and after the limit. The pointer identities are exchangeable and their labels add no information. These facts give total variation convergence of the restricted experiments.

To pass to the whole time axis, modify hypothesis 1 by replacing all center laws after $T$ by $m_0(t,y)$, keeping the times. Conditional on the early experiment, the modified tail is generated by a hypothesis-independent kernel. The affinity between the original and modified single-pointer laws is $1-\int_T^\infty\lambda e^{-\lambda t}(1-h(t))\,dt$. Tensoring and using the affinity bound on total variation bounds the change in the full $N$-pointer law by
$$
 \sqrt{2N\lambda\int_T^\infty[1-h(t)]\,dt}.
$$
This tends to zero uniformly as $T\to\infty$ when $N\lambda$ is bounded. The analogous Poisson affinity on the tail is $\exp(-\nu\int_T^\infty[1-h(t)]\,dt)$, so the same limiting argument applies to the Poisson laws. The affinity of the whole Poisson experiment is $e^{-\nu C_H}$. This is a limit of first-hit readout. Equation (1) bounds the experiment that also allows subsequent records. [Leskelä, affinities and divergences of Poisson processes](https://arxiv.org/abs/2404.00294).

## 4. A Gaussian case with a quantitative prediction

Take the initial pointer packet to be a real minimum-uncertainty Gaussian with position variance $a^2$. Let the density $f^2$ be centered Gaussian with variance $b^2$. Write
$$
 s_t^2=a^2+\frac{\hbar^2t^2}{4M^2a^2},\quad
 V(t)=s_t^2+b^2,\quad
 \tau_D=\frac{2Ma\sqrt{a^2+b^2}}{\hbar}.
$$
The mark has variance $V(t)$ and mean 0 or $d$, so $h(t)=\exp[-d^2/(8V(t))]$. Conditioned on the same mark, the two quantum packets have equal position variance $v=s_t^2b^2/V(t)$, mean separation $\delta=b^2d/V(t)$, and difference in phase slope of magnitude $\kappa=\eta |d|/(4a^2s_t^2)$. In their overlap integral the common quadratic phase cancels. Completing the square gives an overlap in modulus $\exp[-\delta^2/(8v)-v\kappa^2/2]$ for normalized packets. Multiplying by $h(t)$ gives
$$
 i(t)=\exp\!\left[-\frac{d^2(a^2+b^2)}{8a^2 V(t)}\right].
$$
Define $A_H=d^2/[8(a^2+b^2)]$ and $A_I=d^2/(8a^2)$. Then $C_H=\tau_D J(A_H)$, $C_I=\tau_D J(A_I)$, with
$$
 J(A)=\int_0^\infty (1-e^{-A/(1+u^2)})\,du
     =\frac{\pi A}{2}e^{-A/2}\big[I_0(A/2)+I_1(A/2)\big].
$$
Here $I_0,I_1$ are modified Bessel functions. Substituting $u=\tan\theta$ in $J'(A)$ gives $(\pi/2)e^{-A/2}I_0(A/2)$. The displayed expression has this derivative and vanishes at zero.

Given the first-hit times $t_j$, the log likelihood under either label is normal with means $\pm\Xi/2$ and common variance $\Xi=\sum_jd^2/V(t_j)$. The conditional optimum error is $Q(\sqrt{\Xi}/2)$, where $Q$ is the standard normal upper tail. In the Poisson limit, $\Xi$ is finite almost surely because its mean is $\nu\int_0^\infty d^2/V(t)\,dt<\infty$. The likelihood expression extends to infinitely many times by convergence of the independent Gaussian sums with summable variances. The Poisson Laplace functional gives $\mathbb E e^{-q\Xi}=\exp[-\nu\tau_D J(8q A_H)]$. Integrating Craig's normal-tail formula against this Laplace transform now gives the optimal error for the limiting first-hit experiment:
$$
 \boxed{\displaystyle
 e^{\rm first}_{\rm Pois}(\nu)=\frac1\pi\int_0^{\pi/2}
    \exp[-\nu\tau_D J(A_H/\sin^2\theta)]\,d\theta .}
$$
Craig's formula follows by integrating the isotropic two-dimensional standard normal in polar coordinates over the half-plane where its first coordinate exceeds the tail threshold. At finite $N$, the same integral has integrand $[\int_0^\infty\lambda e^{-\lambda t}\exp(-d^2/[8V(t)\sin^2\theta])\,dt]^N$ inside the factor $1/\pi$. These formulas predict the error from an actual distribution of first marks in this model. [Craig, normal-tail integral](https://doi.org/10.1109/MILCOM.1991.258319).

**Independent numerical checks.** In units where $a=b=M=\hbar=1$ and $d=4$, direct integration gave $C_H=3.5607755152$, $C_I=5.9860741018$, matching the Bessel formulas. Integrating the complex post-hit wavefunction products directly at five $(t,y)$ pairs agreed with the predicted subnormalized overlap in modulus to $1.4\times10^{-17}$ absolute error. At $\nu=1$ the limiting first-mark error from the Poisson integral was $0.004297554$. The finite calculations used direct integral quadrature and, separately, 60,000 independently drawn clock sets per row with seed 20261209, averaging $Q(\sqrt{\Xi}/2)$.

| $N$ | $\lambda$ | First-hit error by quadrature | Sampling estimate | Standard error |
|---:|---:|---:|---:|---:|
| 20 | 0.0500 | 0.00965211 | 0.00965513 | 0.0000573 |
| 100 | 0.0100 | 0.00569553 | 0.00568379 | 0.0000386 |
| 400 | 0.0025 | 0.00474999 | 0.00475612 | 0.0000331 |

The prediction can be tested within the model by holding $N\lambda$ fixed and changing $N$. The first-hit error approaches the displayed positive value instead of disappearing. For this example even the all-record quantum lower bound approaches $1.58\times10^{-6}$, so subsequent information can reduce the error without forcing it to zero. These numbers are model predictions from a synthetic check.

## 5. What remains of outcome selection

A realized hit moves the relative weights through its position-dependent likelihoods. The many-pointer limit can make one label operationally decisive under the assumed jump law and amplification coupling. The physical questions that survive are what makes an individual jump occur with a classical location, what fixes the measured basis through the apparatus interaction, and whether an independently specified dynamics gives Born probabilities and causal access to records. Here position enters through the chosen hit operator, probabilities enter through its squared-norm weighting, and records are stipulated classical marks. The proof constrains a proposed mechanism with those premises.
