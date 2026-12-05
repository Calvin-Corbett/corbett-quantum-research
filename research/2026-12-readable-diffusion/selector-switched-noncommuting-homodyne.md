# One fast detector and two noncommuting continuum records

A single vacuum homodyne current can encode simultaneous measurements of $Z$ and $X$ in two separated temporal modes in each drive cycle. Ordinary period totals give vacuum noise independent of the qubit output, even though the same waveform retains both measurement records when read with the drive phase. This extends the [commuting qubit example](selector-homodyne-reader-resolution.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The comparison below gives a reference-uniform bound and allows causal feedback at completed cycles.

The simultaneous $X,Z$ instrument is established physics. It was realized with two cavity modes by [Hacohen-Gourgy et al.](https://arxiv.org/abs/1608.06652), and its record correlations were calculated by [Atalaya et al.](https://arxiv.org/abs/1702.08077). The calculation here compares that limit with one temporally switched homodyne output and with a reader of its unsigned averages.

## 1. A single output with four pieces per cycle

Write $A=\sqrt{\kappa_z}Z$, $B=\sqrt{\kappa_x}X$ and $T=nh$ for a qubit with no other Hamiltonian during the measurement. Here $h$ is the drive period and the two $\kappa$ are fixed nonnegative strengths. Couple to one vacuum input field with the real homodyne coupling
$$
\sqrt{2}A,\quad-\sqrt{2}A,\quad\sqrt{2}B,\quad-\sqrt{2}B
$$
on the four successive quarters of each cycle. Observe its commuting output quadrature $Y$. This is the homodyne reference-probability construction in [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741). The Wiener reference measure is $\nu$. In a half-cycle with one fixed observable $C=A$ or $B$, let $f$ be $+1$ on its first quarter-cycle and $-1$ on its second. Read
$$
u_C=\sqrt{2}\int_{\text{half-cycle}} f(t)\,dY_t.
$$
Under $\nu$ the two signed increments $u_A,u_B$ are independent $N(0,h)$ variables. The single-channel Kraus propagator for each half is $e^{Cu_C-C^2h}$. Within that half the coefficient commutes with itself and the two signs have the same Itô drift. The whole-cycle Kraus matrix is
$$
P=e^{Bu_B-B^2h}e^{Au_A-A^2h}.
\tag{1}
$$

One can use the whole waveform as a report on a pair of continuous traces. In each half-cycle keep the signed cumulative integral, multiply by $\sqrt{2}$ and stretch that half-cycle to an interval of length $h$ on the corresponding trace. This deterministic transformation splits the raw path into two independent standard Wiener paths under $\nu$, and is invertible with the schedule known. Complete cycles can be released causally with latency at most $h$. On this common two-path space compare (1) with the simultaneous propagator $S$ over a cell, started at $I$ and defined by
$$
dS=-\tfrac12(A^2+B^2)S\,dt+AS\,dW^A+BS\,dW^B.
\tag{2}
$$
Here $W^A,W^B$ are the two Wiener reference coordinates and $u_C$ is the corresponding increment. Each record instrument has the density $K\rho K^\dagger$ with respect to the common reference, where $K$ is the product of its cell Kraus matrices. Both instruments preserve average trace, by the Itô equation for $K^\dagger K$ or by the exact half-cycle Gaussian integral. This comparison concerns full path reports at completed cycles.

## 2. An exact overlap and an instrument error bound

Set $s=\kappa_z+\kappa_x$ and $r=\sqrt{\kappa_z^2+\kappa_x^2}$. For one complete cycle,
$$
\mathbb E_\nu(P^\dagger S)=c(h)I,\qquad
c(h)=e^{-sh}\left[\cosh(rh)+\frac{s}{r}\sinh(rh)\right],
\tag{3}
$$
with the value one when both strengths vanish.

To derive (3), conjugate by $X$ or $Z$ and flip the corresponding Brownian sign. The law of the pair of matrices is covariant, so $\mathbb E(P^\dagger S)$ commutes with both Pauli matrices and is scalar. All matrices here are real in the $Z$ basis. Thus its scalar is also $\tfrac12\mathbb E\operatorname{tr}(PS^\mathsf{T})$.

On a cell set $U_B(t)=e^{B W^B_t-B^2t}$ and $U_A(t)=e^{A W^A_t-A^2t}$. On three qubit tensor factors the expectation $F(t)=\mathbb E[U_B(t)\otimes U_A(t)\otimes S(t)]$ obeys the deterministic Itô equation
$$
F'(t)=(-sI+B_1B_3+A_2A_3)F(t),\qquad F(0)=I.
$$
Indices specify tensor slots. The cross terms come from the second and third factors sharing $W^A$, and the first and third sharing $W^B$. The two cross terms anticommute on the third factor. The square of their sum is $r^2 I$. Take the matrix exponential and contract indices using $(U_B U_A S^\mathsf{T})_{il}=\sum_{j,k}(U_B)_{ij}(U_A)_{jk}S_{lk}$. Under contraction and normalized trace, the identity gives one, $B_1B_3$ gives $\kappa_x$, and $A_2A_3$ gives $\kappa_z$. This is (3).

Consequently the uncontrolled terminal Kraus matrices $K_P,K_S$ on the same reference space satisfy
$$
\mathbb E_\nu\|K_P-K_S\|_{\mathrm F}^2
=4(1-c(h)^n)
=4\kappa_z\kappa_x T h+O(h^2).
\tag{4}
$$
The norm here is the Frobenius norm. For a pure input with an arbitrary reference, the averaged inner product of the two unnormalized joint state vectors is $c(h)^n$, and their separate squared norms average to one. This follows by conditioning on the history before each cell and applying (3). The argument also allows the same history-dependent CPTP control at each completed cycle in the two instruments. Dilate each control with an isometry on a fresh environment. At a given common history the same isometry acts on the two vectors and preserves their inner product. Past reports may include the whole signed traces from completed cells. The schedule does not permit control inside a cell.

Regard the two resulting vectors as normalized vectors in $L^2(\nu)$ tensored with the qubit, reference and dilating systems. Measuring the commuting multiplication algebra on $L^2(\nu)$ gives the classical report. Tracing out the dilating systems and measuring this algebra can only decrease trace distance. Therefore half the output trace norm, including the classical record and any input reference, is bounded by
$$
d_{\mathrm{op}}\leq\sqrt{1-c(h)^{2n}}
=\sqrt{2\kappa_z\kappa_x T h}+O(h^{3/2})
\qquad(\kappa_z\kappa_x>0).
\tag{5}
$$
A mixed input follows by purification. The estimate is independent of the number and strength of the boundary controls. If either strength vanishes then the bound is zero and the composed Kraus propagators agree.

The source of the leading mean-square error can also be read from one cell. The Itô expansion gives
$$
P-S=[B,A]\int_0^h W^B_t\,dW^A_t+O_{L^2}(h^{3/2}).
$$
In the split product the entire mixed term is $BA\,u_Au_B$. In (2) the same product is split between the two orders by the Itô product formula. The integral here has variance $h^2/2$, and $\|[B,A]\|_{\mathrm F}^2=8\kappa_z\kappa_x$. The result is a local error of $4\kappa_z\kappa_x h^2$ to leading order. Equation (5) is an upper bound on operational distance. Equation (4) gives the sharp mean-square rate for this common coupling of the Kraus matrices.

## 3. What the unsigned reader sees

With no feedback, the ordinary raw increment over each half-cycle is Gaussian and independent of both signed increments under $\nu$, by orthogonality of the constant and signed modes. The output operator density in (1) depends only on the signed increments. Thus the unsigned half-period reports, and hence the ordinary whole-period reports, are exactly independent of the output qubit and reference. Their distributions are vacuum Gaussian at every $h$.

The unconditional map for a whole cycle is $e^{h\mathcal D_B}e^{h\mathcal D_A}$, with $\mathcal D_C(\rho)=C\rho C-\{C^2,\rho\}/2$. The two dissipators commute on the Pauli basis, even though $A,B$ fail to commute. Hence the unconditional map at every complete cycle equals the corresponding simultaneous map, and at $T$ it is $\mathcal E_T=e^{T(\mathcal D_A+\mathcal D_B)}$.

The entire raw waveform approaches a vacuum waveform in the weak sense appropriate to smooth path tests. In fact for a scalar bounded Lipschitz functional $\varphi$ of the raw path with the sup norm, uniformly over a normalized joint input $\rho$ with any reference,
$$
\left\|\int \varphi(y)K_P(y)\rho K_P(y)^\dagger\,d\nu(y)
   -\mathbb E_\nu[\varphi]\,(\mathcal E_T\otimes\mathrm{id})(\rho)\right\|_1
\le C_T\,\operatorname{Lip}(\varphi)\sqrt{h\log(2+T/h)}.
\tag{6}
$$
Interpolate the raw period endpoints linearly. Under the Gaussian reference the maximum bridge residual has second moment $O(h\log(2+T/h))$ by a Gaussian bridge tail bound and a union bound over cells. The trace weight $w_t=\operatorname{tr}K_t\rho K_t^\dagger$ obeys $dw_t=2\operatorname{tr}(L_t K_t\rho K_t^\dagger)dY_t$. It has uniformly bounded second moment because $L_t$ is bounded and $|2\operatorname{tr}(L_t K_t\rho K_t^\dagger)|\le 2\|L_t\| w_t$. Cauchy–Schwarz controls the cost of replacing $\varphi$ by its interpolated-path version on the physical instrument. For the interpolated path the factorization is exact by independence of the unsigned endpoints. The same bridge estimate controls the replacement under vacuum.

At exact resolution there remains a positive separation from the independent vacuum report with the same unconditional channel. Take a $+Z$ input with $\kappa_x>0$. The conditional qubit output for the exact report is pure. For each reported path test the projector onto that conditional state. The true instrument passes with probability one. Under a vacuum report independent of the same final state, each projector passes with probability at most the largest eigenvalue of $\mathcal E_T(|0\rangle\langle0|)$, which is $(1+e^{-2\kappa_x T})/2$. This gives an operational distinguishability lower bound $(1-e^{-2\kappa_x T})/2$ for every $h$. The same pure-state test also applies to the simultaneous instrument from (2) against its blind reference. The phase-sensitive test uses the exact waveform, so it is outside the uniformly Lipschitz path tests in (6).

These are explicit physically different reader limits for the same microscopic stream and the same unconditional channel. The simultaneous conditioned selector uses the signed temporal modes, or needs an apparatus that publishes them before time averaging. The calculation covers a bounded qubit, both Pauli channels, and controls restricted to completed cycles.

## 4. Numerical checks

For $\kappa_z=0.45$, $\kappa_x=0.8$ and $T=1.6$, the leading coefficient in (4) divided by $h$ is $2.304$. The exact expression gives $1.57720,1.87710,2.07020,2.18126$ for $h=0.4,0.2,0.1,0.05$. The blind-reader lower bound is $0.46135$ at all four resolutions.

As an independent numerical check, I approximated the simultaneous cell with 1,024 fine split steps but retained the original coarse cell on the other side of the comparison. The joint moments for this calculation are elementary Gaussian integrals of three matrix factors. Multiplying their $8\times8$ matrices and explicitly contracting indices gave values of $\mathbb E\|P-S\|_{\mathrm F}^2/h^2$ within $0.00133$ of (3) across twelve combinations of strengths and periods, including zero for a vanishing second coupling. A separate coupled Brownian simulation compared the coarse cycle to 96 fine updates on the same Gaussian increments.
