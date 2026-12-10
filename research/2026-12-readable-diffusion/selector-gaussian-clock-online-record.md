# Updating the Gaussian clock record as it arrives

Four real statistics can be updated causally and suffice for the joint record and retained clock at every cut of a deterministic Gaussian monitoring schedule. The update uses a classical Gaussian reference process, while the resulting instrument statement holds for arbitrary quantum input states. A five-probe example separates this form of sufficiency from the ability to recover the actual value of an earlier read.

This extends the [whole-record compression and terminal clock result](selector-gaussian-clock-whole-record-terminal.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The innovation recursion uses established filtering ideas. Sequential Gaussian position measurement and reference-probability methods for quantum filters are also established. [Kalman and Bucy](https://doi.org/10.1115/1.3658902), [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Bouten, van Handel and James](https://doi.org/10.1137/060651239).

## Continuous online update

Use normalized free drift with $A=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$ and drift matrix $F_t=e^{At}$. Let $b\ge0$ be the deterministic strength rate and $h$ the deterministic phase per unit strength. Write $e_X=(1,0)^T$, $e_P=(0,1)^T$ and
$$
 H_t=\sqrt b\,e_X^T,\qquad
 \sigma_t=-h\sqrt b\,e_P,\qquad \nu_t=\sqrt b\,e_P/2,\qquad
 Q_t=\sigma_t\sigma_t^T+\nu_t\nu_t^T .
$$
For bounded coefficients on a finite interval, use the following classical reference process, with independent Brownian motions $W,V$ and fixed real initial phase-space point $z_0=x$:
$$
 dz=Az\,dt+\sigma_t\,dW+\nu_t\,dV,\qquad
 dY=H_tz\,dt+dW .
 \tag{1}
$$
This is a computational reference model for symmetric covariances. The shared $dW$ gives the measurement–kick covariance with the negative sign of the phased probe. Integrating the Heisenberg record gives the same noise blocks as (1) for the joint record and terminal Weyl tests. In the earlier strength-measure notation, the record test is $Y(f)=\int\sqrt b f\,dY$. Indeed the response to each process kick is free drift, so the coefficient on $dW$ at time $t$ in that test is $\sqrt b(f-hm_f)$ and the coefficient on $dV$ is $\sqrt b\,m_f/2$.

Run one filter on the actual data using zero initial state in the reference model. Its two stochastic coordinates $z^\circ$ estimate the reference terminal noise. Its deterministic error covariance $\Pi$ and gain $K$ satisfy
$$
 K=\Pi H^T+\sigma,\qquad
 \dot\Pi=A\Pi+\Pi A^T+Q-KK^T,\qquad \Pi(0)=0.
$$
Set $dI=dY-Hz^\circ dt$ and update
$$
 dz^\circ=A z^\circ dt+K\,dI,\qquad
 \dot U=(A-KH)U,\quad U(0)=I_2,\qquad
 ds=U^TH^T\,dI,\qquad \dot J=U^TH^THU ,
 \tag{2}
$$
with $z^\circ(0)=s(0)=0$ and $J(0)=0$. Thus the two components of $s$ and the two components of $z^\circ$ are the entire data-dependent storage. Here $U,J,\Pi$ are schedule-dependent deterministic matrices rather than additional random data.

For a specified reference initial point $x$, the conditional mean and covariance of the reference state at a cut are $z^\circ+Ux$ and $\Pi$. The likelihood ratio of the readout prefix relative to $x=0$ is
$$
 \exp\!\left(x^T s-\frac12x^T Jx\right).
 \tag{3}
$$
For the conditional law, the estimation error under the correct initial point obeys a linear equation with drift $A-KH$ and noises $\sigma-K,\nu$. Its covariance is $\Pi$. The instantaneous cross covariance of the error with the innovation is $\Pi H^T+\sigma-K=0$. One can verify the orthogonality with the whole past by differentiating the covariance of the error with the current integrated innovation: its drift is $(A-KH)$ times that covariance, with the displayed cross covariance as its additive term. Future error propagation from any past cut then preserves the zero covariance. The variables are Gaussian, so orthogonality gives conditional independence of the error and past innovations, and the innovation has unit quadratic variation and Brownian law. The observation and innovation generate the same filtration, by the causal linear recursion. Replacing the initial mean zero by $x$ changes the filter mean by $Ux$. Consequently the reference innovation $I$ in (2) has deterministic drift $HUx$ under that initial point. Its Gaussian drift likelihood is (3).

## Atomic probes and the batch statistics

For finitely many probes, propagate $z^\circ,U$ by free drift and $\Pi$ by the corresponding covariance congruence between shots. Immediately before a probe of strength $b_i$ and phase $c_i$, write
$$
 w_i=Y_i-e_X^Tz^\circ_-,\qquad R_i=e_X^T\Pi_- e_X+1/b_i,\qquad
 K_i=\frac{\Pi_-e_X-(c_i/b_i)e_P}{R_i},\qquad r_i=U_-^T e_X .
$$
Update at the shot by
$$
 \begin{aligned}
 z^\circ_+&=z^\circ_-+K_i w_i,&
 U_+&=U_--K_i r_i^T,\\
 \Pi_+&=\Pi_-+(b_i/4+c_i^2/b_i)e_Pe_P^T-R_i K_iK_i^T,&
 s_+&=s_-+r_i w_i/R_i,\qquad J_+=J_-+r_i r_i^T/R_i .
 \end{aligned}
 \tag{4}
$$
The covariance of the observed position and the kick at the same shot is $-c_i/b_i$. It must be included in the gain since the terminal state of that shot includes the kick. Gaussian conditioning gives the first three updates, and the scalar normal likelihood with residual mean $r_i^T x$ gives the last two.

Let $H_{\rm path},C,D,E$ denote the prefix signal matrix and the prefix meter covariance, record–terminal covariance and terminal noise covariance, respectively, in the [whole-record notation](selector-gaussian-clock-whole-record-terminal.md#joint-characteristic-function). In a grid, writing the entire prefix as a vector $Y$ gives the batch identities
$$
 s=H_{\rm path}^TC^{-1}Y,\qquad z^\circ=D^TC^{-1}Y,\qquad
 J=H_{\rm path}^TC^{-1}H_{\rm path},\quad
 U=F_t-D^TC^{-1}H_{\rm path},\quad
 \Pi=E-D^TC^{-1}D .
 \tag{5}
$$
These are immediate from the mean-shift likelihood and conditional terminal noise covariance of the same Gaussian reference variables. Equation (4) computes them with no stored record vector. Corresponding continuum identities use integrated tests against the respective covariance-inverse directions. They follow from Gaussian conditioning on the integrated-test sigma algebra and the same score identity. At a cut, the rank of the linear statistic is the dimension of the sum of the two test spaces in (5), and is generically four when retaining the uncorrected terminal clock.

## Sufficiency for an arbitrary quantum input

Fix a cut and let $Z=(z^\circ,s)$ denote the online summary. Under the classical reference with fixed initial point $x$, (3) shows that the conditional law of the raw record given $Z$ is identical to that of the reference with $x=0$. The conditional terminal state of the classical model given the raw record is a normal distribution with mean $z^\circ+Ux$ and covariance $\Pi$, so it depends on the record only through $Z$. Thus the joint classical law at each $x$ can be recovered from the terminal state and $Z$ by sampling the raw record from the zero-initial reference conditional law given $Z$. In particular this reconstruction needs no information about $x$.

For a coherent clock input, its Weyl characteristic function is that of a classical Gaussian initial point with mean equal to the displacement of the input and covariance $I_2/2$. The joint characteristic function of the quantum record and a terminal Weyl test is exactly the characteristic function of (1) averaged over that initial Gaussian, by the [joint characteristic formula](selector-gaussian-clock-whole-record-terminal.md#joint-characteristic-function). Therefore the same reconstruction works for every coherent input. More explicitly, take any bounded record test together with a terminal Weyl test. The difference between the tests performed on the original and reconstructed records defines a bounded input operator and has zero expectation in every coherent state. A bounded operator with this property is zero: multiply its coherent-state expectation by $e^{|z|^2}$ and expand in powers of $z,\bar z$, which determines all number-basis matrix elements by angular Fourier coefficients and then radial power coefficients. Thus reconstruction works for every input state, including states entangled with a reference. This proof treats the classical filtering model as a tool for reconstructing the instrument.

The summary can be read at any deterministic cut without retaining the earlier raw path. It supports every test of the unchanged clock together with the prefix record law. This sufficiency concerns joint distributions and conditional states. Reconstructing by drawing independent residual data can give a different earlier outcome on the same run.

## An actual earlier decision can be lost

Use five unphased unit-strength probes at times $t_i=i/4$, $i=0,\ldots,4$. The signal and terminal-covariance columns of the five-probe record are polynomials of degree at most three in $i$, with degrees zero through three present. Therefore the one-dimensional discarded test space is spanned by
$$
 v=(1,-4,6,-4,1)^T .
$$
It is orthogonal to the retained tests in the record covariance metric. With unphased probes, the first column of $C$ is $e_0$: the initial meter position noise has zero covariance with its kick and later noise. Also, for this $v$ the kick tails are $(0,1/4,-1/2,1/4,0)$. Thus
$$
 v^T C v=70+3/32=2243/32,\qquad
 Y_0 = u(Z)+R,\qquad \operatorname{Var}(R)=\frac{32}{2243},
 \tag{6}
$$
where $R$ is the projected Gaussian residual and $u(Z)$ is the projection on the retained tests. The residual is independent of the summary and of the retained quantum output in the joint instrument, by the characteristic factorization.

For the centered coherent input, $Y_0$ has variance $3/2$. Given the final summary, the optimal guess of the earlier bit $\mathbf 1_{\{Y_0>0\}}$ is the sign of $u(Z)$, and even a measurement on the terminal clock cannot improve it because $R$ is independent of that output. Since $u(Z)$ and $R$ are independent centered Gaussians, the sign agreement is
$$
 \frac12+\frac1\pi\arcsin\sqrt{1-\frac{32/2243}{3/2}}
       =0.9689074961\ldots .
$$
The formula follows from the angular measure of the agreement region for two independent standard normals. This gives a concrete earlier record decision that the four online statistics cannot recover perfectly on the same run. The bit can instead be saved when that first outcome is available. For policies that use actual record labels at their birth times, their register must be included in the causal experiment alongside any final sufficient summary.

## Independent checks

Batch Gaussian conditioning and the recurrence (4) agreed at every prefix of a 14-probe nonuniform schedule with both phase signs. The maximum absolute discrepancy across the two scores, two conditional means and deterministic matrices was $2.3\times10^{-15}$. A separate integration of (2) with smooth varying strength and phase gave maximum grid discrepancies of $2.6570\times10^{-4}$, $1.6598\times10^{-5}$ and $1.0374\times10^{-6}$ at 40, 160 and 640 midpoint probes for a fixed smooth input record. Exact rational covariance evaluation reproduced (6). The theorem concerns ideal real-valued statistics of deterministic monitoring schedules. The [adaptive record update](selector-gaussian-clock-adaptive-record.md) adds branch-dependent settings and bounded stopping within continuous blocks.
