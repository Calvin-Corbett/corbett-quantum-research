# The optimal Gaussian record for a drifting clock

The continuous Gaussian position record of a free clock compresses exactly to two numbers. They form a noisy joint observation of the initial position and momentum. The noise covariance has a closed form and reaches the minimum-uncertainty boundary as monitoring time grows. For two separated clock bins, the best harmonic witness and a bound on every decision made from the record have the same Gaussian exponent.

This extends the [weak Gaussian probe limit](selector-sequential-clock-readout-bandwidth.md#3-weak-gaussian-monitoring-and-its-continuum-record) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The free mass is $\mu$, the measurement-noise parameter is $s_0>0$, and $\hbar=1$. Continuous sequential position measurement and covariant Gaussian joint observables are established. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Holevo](https://arxiv.org/abs/2007.02340).

## 1. Two sufficient numbers for the whole record

Let $Y(f)$ be the integrated record for real test function $f$ on $[0,T]$. Set $h_0(t)=1$, $h_1(t)=t/\mu$, and $H:\mathbb R^2\to L^2[0,T]$ with these two columns. Let $W(q,p)=e^{i(qX+pP)}$. The characteristic functional of the record is
$$
 \mathbb E_\rho e^{iY(f)}
   =e^{-\langle f,Cf\rangle/2}\operatorname{tr}\rho\, W(H^*f),
 \qquad
 C=s_0^2 I+\frac{QQ^*}{4s_0^2\mu^2},\qquad
 (Qv)(t)=\int_0^t(t-u)v(u)\,du.
$$
The $QQ^*$ term is the position noise from the intervening momentum kicks. Define
$$
 G=H^*C^{-1}H,\qquad V=G^{-1},\qquad
 f_i=C^{-1}HG^{-1}e_i,\qquad Z_i=Y(f_i).
$$
Since $H^*f_i=e_i$, the two-dimensional outcome $Z$ has characteristic function
$$
 \mathbb E_\rho e^{i\xi^T Z}
      =e^{-\xi^TV\xi/2}\operatorname{tr}\rho\,W(\xi).
                                                               \tag{1}
$$
For any other $f$, write $f=\sum_i(H^*f)_i f_i+f_\perp$ with $H^*f_\perp=0$. Moreover $\langle f_i,Cf_\perp\rangle=0$. The joint characteristic function of $Z$ and any finite family of the residuals $Y(f_\perp)$ factors into (1) times a centered classical Gaussian independent of $\rho$. Thus $Z$ is obtainable from the full record and the full record on its integrated-test sigma algebra can be generated from $Z$ with independent residual noise. In particular, the two records give exactly the same total variation distance between any two preparations. The functions $f_i$ are continuous by the inverse calculation below. The [joint terminal extension](selector-gaussian-clock-whole-record-terminal.md) includes phase-shaped probes and identifies the additional statistics needed when the terminal system is retained.

## 2. The measurement strength at every drift time

Write
$$
 \gamma=\frac1{2s_0\sqrt\mu},\qquad z=\gamma T,\qquad
 D_z=\cosh(2z)+\cos(2z)+2 .
$$
The information matrix for the added noise is
$$
 G=\frac1{D_z}
 \begin{pmatrix}
 \dfrac{2\sqrt\mu}{s_0}(\sinh(2z)+\sin(2z))&
       2(\cosh(2z)-\cos(2z))\\[3pt]
 2(\cosh(2z)-\cos(2z))&
       \dfrac{4s_0}{\sqrt\mu}(\sinh(2z)-\sin(2z))
 \end{pmatrix}.                                                \tag{2}
$$
To obtain it, write $g_j=s_0^2 C^{-1}h_j$. The equation $(I+4\gamma^4 QQ^*)g_j=h_j$ has affine right-hand side. The fourth derivative gives $g_j^{(4)}+4\gamma^4 g_j=0$. The integral operator fixes the boundary conditions $g_j(0)=h_j(0)$, $g_j'(0)=h_j'(0)$, and $g_j''(T)=g_j'''(T)=0$. Integration of the differential equation gives
$$
 G_{0j}=\frac{g_j'''(0)}{4s_0^2\gamma^4},\qquad
 G_{1j}=-\frac{g_j''(0)}{4s_0^2\mu\gamma^4}.
$$
For the scaled variable $x=\gamma t$, a basis with unit initial value in the respective derivative orders $0,1,2,3$ is $\cosh x\cos x$, $(\cosh x\sin x+\sinh x\cos x)/2$, $\sinh x\sin x/2$, and $(\cosh x\sin x-\sinh x\cos x)/4$. Imposing the two terminal conditions determines the last two coefficients and yields (2).

The determinant and limiting noise are
$$
 \det V=\frac{\cosh(2z)+\cos(2z)+2}{4[\cosh(2z)+\cos(2z)-2]},
 \qquad
 V\ \longrightarrow\
   \begin{pmatrix}s_0/\sqrt\mu&-1/2\\-1/2&\sqrt\mu/(2s_0)\end{pmatrix}.
                                                               \tag{3}
$$
The limit has determinant $1/4$, the minimum allowed for this Gaussian joint observable. At finite $T$ the determinant is larger. For the best harmonic with specified spatial shift $a=\langle h_1,f\rangle$ (the momentum coefficient of the Weyl operator), minimize $\langle f,C f\rangle$ subject to $\langle h_1,f\rangle=a$. The optimizer is $a C^{-1}h_1/G_{11}$, with transfer $\exp[-a^2/(2G_{11})]$. Its position coefficient is $aG_{01}/G_{11}$. For short times $G_{11}\sim T^3/(3s_0^2\mu^2)$. It approaches $4s_0/\sqrt\mu$ at long times, so the maximal transfer approaches $\exp[-a^2\sqrt\mu/(8s_0)]$. The approach of the covariance and the information is $O(e^{-2z})$ at fixed parameters. The [schedule optimization](selector-gaussian-clock-optimal-probe-schedule.md) treats timing and probe strengths as controls under a fixed total budget.

## 3. The optimal separation exponent for the whole record

Consider two ordered position cores at distance $d>0$. The state $\rho$ is supported on their union. The ignored exact tag $\mathcal R$ removes the coherence between the cores. There is an absolute constant $C_*$ such that on the whole Gaussian record
$$
 D_{\rm TV}\bigl({\rm law}_\rho(Y),{\rm law}_{\mathcal R\rho}(Y)\bigr)
       \le \min\left(\tfrac12,\ C_*e^{-d^2/(2G_{11})}\right).
                                                               \tag{4}
$$
The exponent agrees with the optimal harmonic. For interval cores with room for packets arbitrarily close to their facing endpoints, the supremum over their supported states is at least $\pi^{-1}e^{-d^2/(2G_{11})}$ when arbitrarily narrow packets are available.

Here is the upper bound. Set $v=V_{00}$ and write $V=V_0+\operatorname{diag}(0,\nu)$, where $V_0$ has the same position variance and position-momentum covariance as $V$, with $\det V_0=1/4$. Then $\nu=(\det V-1/4)/v\ge0$. A Gaussian joint observable with covariance $V$ can be realized as the covariant phase-space measurement with pure Gaussian seed of covariance $V_0$, followed by an independent Gaussian blur of variance $\nu$ in just its momentum output. This follows from its characteristic function (1).

For a pure input supported on the two cores, decompose it as $\sqrt w\,\psi_L+\sqrt{1-w}\,\psi_R$ with normalized branch vectors, absorbing any relative phase into $\psi_R$. For a positive effect density, its off-diagonal matrix element is bounded in modulus by the square root of the two diagonal probabilities. The total variation of the pure-seed record from its pinched version is therefore at most
$\sqrt{w(1-w)}\int\sqrt{p_L p_R}$, where $p_L,p_R$ are the seed-record densities for the separate branches. Their overlap is bounded by that of their position marginals by Cauchy–Schwarz. Those are the branch position distributions blurred by Gaussian noise of variance $v$. If the left support ends at $\ell$ and the right starts at $\ell+d$, an exponential tilt with parameter $b>0$ bounds the marginal overlap by
$$
 \int\!\sqrt{p_{L,X}(x)p_{R,X}(x)}\,dx
 \le\sqrt{\mathbb E_L e^{bZ_X}\,\mathbb E_R e^{-bZ_X}}
 \le e^{-bd/2+b^2v/2}.
$$
Taking $b=d/(2v)$ gives a pure-seed variation bound $\tfrac12e^{-d^2/(8v)}$. Mixing preserves the bound.

The signed pure-seed density also has a Fourier gap in the variable conjugate to the momentum output. Its Fourier transform vanishes for $|p|<d$ at every $q$, since $W(q,p)$ cannot connect the two cores there. The [Gaussian high-pass convolution estimate](selector-delayed-clock-finite-resolution.md#2-gaussian-blur-and-a-finite-pointer-momentum-budget), using its $L^1$ part alone, bounds the further change after the momentum blur by a factor $C e^{-\nu d^2/2}$. The convolution acts in just the momentum coordinate, so the same kernel estimate applies to the joint signed density. Combining the two exponents gives
$$
 \frac{d^2}{8v}+\frac{\nu d^2}{2}
       =\frac{d^2\det V}{2V_{00}}=\frac{d^2}{2G_{11}},
$$
as in (4). The direct bound of one half follows already from the maximal trace distance between a two-sector state and its pinch.

For the lower bound choose translated equal packets at separation $a>d$ inside the cores. The optimized linear record sees a Weyl operator of shift $a$. Phase the input superposition so that its contrast is real. The [binary grating](selector-differential-clock-delayed-read-disturbance.md#2-a-binary-future-test-with-no-coherent-echo-gate) on the optimized linear record gives probability difference $|\chi(q)|e^{-a^2/(2G_{11})}/\pi$, where $q=aG_{01}/G_{11}$ and $\chi$ is the single packet's position characteristic function. The higher harmonics miss the two packet supports. Narrowing the packets as $a\downarrow d$ gives the stated lower bound. A finite preparation momentum bound can reduce this witness, as in the [finite-momentum construction](selector-delayed-clock-finite-resolution.md#3-a-finite-momentum-witness-above-the-gap).

## 4. Independent checks

I solved the continuum covariance integral equation by weighted quadrature. The kernel of $QQ^*$ at $(t,u)$ is $m^2M/2-m^3/6$ with $m=\min(t,u)$, $M=\max(t,u)$. With $s_0=0.8$, $\mu=1.2$, and six scaled durations from $z=0.12$ to $z=7$, the 440-node solution agreed with every entry of (2) within $4.3\times10^{-10}$. For example, $G_{11}$ was $0.238745$ at $z=0.5$, $2.859218$ at $z=2$, and $2.921172$ at $z=7$. The corresponding noise determinants were $12.242861$, $0.290560$, and $0.250002$.

I also integrated the covariant Gaussian seed probabilities for a superposition of two compact packets of radius $0.05$ at separation $0.7$, and applied the independent momentum blur directly. At $z=0.35,0.7,1.3,3$ the optimized cosine contrasts were $0.02620465$, $0.33699199$, $0.44906496$, and $0.45924846$. They matched the transfer formula times the input packet factor within $2\times10^{-13}$. Doubling the phase-space quadrature resolution changed the computed total variations by less than $1.2\times10^{-5}$.
