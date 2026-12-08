# The integration window of a continuously measured driven pointer

A homodyne record can be copied passively while the system observable being recorded is being driven. These are two distinct requirements for a useful record. In a qubit pointer continuously monitored in $Z$ and driven transversely at angular frequency $\Omega$, the time scale for reliably reading the initial pointer and preserving its later value is
$$
 \kappa^{-1}\ll T\ll\frac{\kappa}{\Omega^2},
 \tag{1}
$$
in the strong-measurement regime $|\Omega|/\kappa\to0$. Here $T$ is the integration time and $\kappa$ is the measurement parameter defined below. This gives a model with an explicit Zeno upper scale to complement the continuous-time $R1/R2$ treatment in [PR #16](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/16), whose no-drive pointer example checks the lower integration scale. The record law is compared on the entire homodyne history and the terminal pointer. Keeping the terminal qubit instead of measuring it exposes a larger coherence error on part of this window.

The transition rate proportional to $\Omega^2/\kappa$ is established Zeno physics. The calculation here gives a finite-time total-variation estimate for the complete record with the terminal pointer, and separate bounds for its retained quantum state, to identify the additional stability condition in the continuum question [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). [Bauer, Bernard and Tilloy, measurement-induced jump rates](https://arxiv.org/abs/1410.7231), [Slichter et al., continuous measurement of a driven qubit](https://doi.org/10.1088/1367-2630/18/5/053031).

## The homodyne instrument and its frozen comparison

Let $H=\Omega X/2$, $L=\sqrt\kappa Z$, and take unit-efficiency homodyne detection of the measured output quadrature. Use a reference Wiener law for the record $Y$. The unnormalized conditional amplitudes, for initial pointer $|+\rangle$ in the $Z$ basis, can be written $(u,-iw)$ with $u,w$ real. For $g=\Omega/2\ge0$ their linear Itō equations are
$$
 \begin{aligned}
 du&=-\tfrac{\kappa}{2}u\,dt+\sqrt\kappa\,u\,dY-gw\,dt,\\
 dw&=-\tfrac{\kappa}{2}w\,dt-\sqrt\kappa\,w\,dY+gu\,dt ,
 \end{aligned}
 \qquad (u_0,w_0)=(1,0).
$$
The record density is $u_T^2+w_T^2$ relative to Wiener measure. With a terminal $Z$ measurement the two joint densities are $u_T^2,w_T^2$. With the terminal qubit retained, the matrix density is the outer product of $(u_T,-iw_T)$. Negative $\Omega$ only changes a phase convention. Starting from the other pointer eigenstate reflects the record and interchanges the terminal labels, with the same errors. [Bouten and van Handel, reference-probability quantum filtering](https://arxiv.org/abs/math-ph/0508006).

The frozen instrument sets $\Omega=0$ during the same interval, with reference amplitude
$$
 f_t=\exp(\sqrt\kappa\,Y_t-\kappa t)
$$
for the initial plus label and terminal plus state. Its record law has drift $2\sqrt\kappa$ under the physical measure. Define
$$
 J(T)=\frac{T}{2\kappa}-\frac{1-e^{-2\kappa T}}{4\kappa^2},\qquad
 \xi=\Omega^2J(T),\qquad
 s_T=\frac{|\Omega|}{4\kappa}(1-e^{-2\kappa T}).
$$
These respectively set the small transition probability and the accessible transverse coherence.

## Full record with a terminal pointer measurement

Let $p_{\rm flip}=\mathbb E[w_T^2]$ under the reference probability, and $z(t)=\mathbb E[u_t^2-w_t^2]$. The unconditional population difference and the amplitude overlap $c(t)=\mathbb E[u_t f_t]$ solve
$$
 z''+2\kappa z'+\Omega^2 z=0,\qquad
 c''+2\kappa c'+\tfrac{\Omega^2}{4}c=0,
 \qquad z(0)=c(0)=1,\quad z'(0)=c'(0)=0 .
$$
The first equation is the dephased Rabi equation. The second follows by adjoining $\mathbb E[w_t f_t]$ and applying Itō's product rule. Each has the scalar Volterra form $F=1-q\mathcal K F$, with $q=\Omega^2$ or $\Omega^2/4$ and
$$
 (\mathcal K F)(t)=\int_0^t
     \frac{1-e^{-2\kappa(t-s)}}{2\kappa}F(s)\,ds .
$$
The sup norm of $\mathcal K$ on $[0,T]$ is $J(T)$. For small $\xi$ the expansion gives
$$
 p_{\rm flip}=(1-z(T))/2=\xi/2+O(\xi^2),\qquad
 \mathbb E(u_T-f_T)^2=(3+z(T))/2-2c(T)=O(\xi^2).
 \tag{2}
$$
In the amplitude difference the linear terms cancel.

The full-record total variation with terminal $Z$ satisfies
$$
 \boxed{\displaystyle
 D_{{\rm rec},Z}
 =p_{\rm flip}+\mathbb E[(u_T^2-f_T^2)_+]
 =\frac{\xi}{2}+O(\xi^2).}
 \tag{3}
$$
The first equality uses $\mathbb E(u_T^2-f_T^2)=-p_{\rm flip}$ and the wrong-terminal component of the actual density. To bound the positive part, expand $u_T$ by variation of constants using the two scalar no-drive propagators. These propagators are positive for every reference trajectory. If $U_{2n}\ge0$ denotes the term with $2n$ switches after removing its sign, then $u_T=f_T-U_2+U_4-U_6+\cdots$. The pathwise series converges absolutely by the time-ordered integral bound for a fixed continuous path.

The unsigned sum is the corresponding amplitude with both transverse couplings positive. Its overlap with $f_T$ solves the same scalar Volterra equation with the sign of $q=\Omega^2/4$ reversed. By positivity, the sum of overlaps of terms after $U_2$ is bounded by the scalar Neumann remainder:
$$
 \mathbb E\!\left[f_T\sum_{n\ge2}U_{2n}\right]=O(\xi^2).
$$
For example this coefficient comparison follows by retaining a parameter on the transverse coupling and expanding the positive overlap in that parameter. Now $(u_T^2-f_T^2)_+\le 2f_T\sum_{n\ge2}U_{2n}+(u_T-f_T)^2$, so (2) proves (3). In particular $\Omega^2T/(4\kappa)$ is the leading total-variation discrepancy when $\kappa T$ is large and $\Omega^2T/\kappa$ is small. The endpoint flip accounts for the entire leading classical discrepancy.

## Retaining the terminal qubit

With the terminal qubit retained, let $D_{\rm cq}$ be the trace distance of the full classical record and qubit from the frozen instrument. Pointwise dephasing in the pointer basis gives the classical comparison (3), and the off-diagonal entry in the actual matrix density has magnitude $|u_Tw_T|$. Testing that entry or adding it to the diagonal matrix gives
$$
 \max\{D_{{\rm rec},Z},\mathbb E|u_Tw_T|\}
 \ \le D_{\rm cq}\le D_{{\rm rec},Z}+\mathbb E|u_Tw_T|.
 \tag{4}
$$
There is an exact pathwise identity for this entry because the two noise terms cancel in the product:
$$
 u_Tw_T=g\int_0^T e^{-2\kappa(T-t)}(u_t^2-w_t^2)\,dt .
$$
The total reference mean norm squared is one, so $\mathbb E|u_Tw_T|\le s_T$. Its mean is at least $(1-O(\xi))s_T$ by the Volterra bound on $z(t)$ for $t\le T$. Hence
$$
 \mathbb E|u_Tw_T|=s_T[1+O(\xi)].
 \tag{5}
$$
The retained-state discrepancy is of order $\xi+s_T$ in the small-$\xi$ regime. In particular, for $T\gg1/\kappa$ the extra coherence scale is $|\Omega|/(4\kappa)$, while the classical pointer flip scales as $\Omega^2T/(4\kappa)$.

## The time needed for a useful record

For equiprobable initial pointer states, the frozen optimum report is the sign of $Y_T$ with error $\Phi(-2\sqrt{\kappa T})$, where $\Phi$ is the standard normal cumulative distribution. The sufficient statistic is the endpoint because the frozen likelihood ratio is $\exp(4\sqrt\kappa Y_T)$. The best actual error differs from the frozen error by at most $D_{{\rm rec},Z}$ after discarding the terminal label, since total variation bounds the change in the risk of every report. The sign test itself has the same upper guarantee.

For $|\Omega|/\kappa\to0$, vanishing report error and vanishing frozen-record discrepancy hold together precisely in (1). Sufficiency follows from (3)–(5). If $\kappa T$ stays bounded, the actual report error stays close to the nonzero frozen error. If $\Omega^2T/(2\kappa)$ tends to a positive limit $\lambda$ or to infinity, the slow root of the exact population equation gives $p_{\rm flip}\to(1-e^{-\lambda})/2$ with the convention $e^{-\infty}=0$. Thus the terminal error alone precludes a frozen comparison at that scale.

For a quantitative trade, minimize report error plus record discrepancy over the integration time. With $\eta=|\Omega|/\kappa\to0$, the classical optimum has order $\eta^2\log(1/\eta)$. Take $\kappa T=\log(1/\eta)$ for the upper bound. For the lower bound, if $\kappa T\le\tfrac12\log(1/\eta)$ the frozen Gaussian tail is larger than order $\eta^2\log(1/\eta)$, and the actual risk changes by at most $O(\eta^2\log(1/\eta))$. At longer times the population flip already has order at least $\eta^2\log(1/\eta)$ by the monotonic overdamped solution. With the qubit retained the optimum of report error plus $D_{\rm cq}$ is $\eta/4+o(\eta)$. The same choice of integration time makes report and classical error $o(\eta)$ and achieves the upper bound by (4)–(5). Any sequence with vanishing joint cost must have $\kappa T\to\infty$ and $\xi\to0$, so (5) gives the matching lower coefficient.

The output still has the usual self-commuting and past-output/future-system commutation relations of the homodyne instrument with the transverse drive. The physical assumption quantified here is approximate stability of an initially stored pointer value over the integration interval. Reading or copying the already emitted output and comparing the driven instrument to a frozen pointer are separate operations.

An independent matrix-exponential check propagated the Lindblad state and the crossed reference overlap. For $(\Omega/\kappa,\kappa T)=(0.12,1),(0.05,4),(0.025,12)$, it gave $p_{\rm flip}/\xi$ of $0.49949,0.49915,0.49918$. The unconditional transverse coherence divided by $s_T$ was $0.99775,0.99625,0.99657$. A separate split-step simulation of the record densities found the positive excess term in (3) much smaller than the flip probability for a weak drive.
