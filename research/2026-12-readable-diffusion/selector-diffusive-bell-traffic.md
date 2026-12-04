# The diffusive limit of Bell pointer motion

In repeated weak collisions, an outgoing quadrature record can be derived from the actual Bell trajectory of each pointer in the readout basis. The incoming pointer signs supply the Brownian innovation. The imbalance of actual pointer flips supplies the measurement drift. The scaled numbers of forward and backward flips also have limits, with smaller Gaussian fluctuations whose variances retain the shape of the interaction pulse.

This treats the diffusive side of the Bell-path convergence question identified in [PR #16](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/16), following [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) and the [Bell counting limit](selector-collision-clock-limit.md). Diffusive conditional-state limits for discrete measurements are established by [Pellegrini](https://arxiv.org/abs/0709.1703). The calculation here includes the initial beables and the directed traffic *during* each collision, using the minimal current prescription of [Dürr, Goldstein, Tumulka and Zanghì](https://arxiv.org/abs/quant-ph/0303056).

## 1. Fresh signs and the signed current in a weak cell

Let $H=H^\dagger$ and $L$ be bounded on a finite-dimensional system. It may include retained quantum memory and a finite untouched reference. In each cell of length $h$ use a fresh pointer in state $|0_Z\rangle$. Its configuration basis and final readout basis are the two eigenvectors $|+\rangle,|-\rangle$ of $X$. First apply $e^{-ihH}$ on the system. Then implement
$$
\exp\!\left[\sqrt h\,F(s)G\right],\qquad
G=L\otimes|1_Z\rangle\langle0_Z|-L^\dagger\otimes|0_Z\rangle\langle1_Z| ,
$$
where $s\in[0,1]$ is the rescaled time of the pointer pulse, $F(s)=\int_0^s v(r)\,dr$, and $\int_0^1v(r)\,dr=1$. The real pulse $v$ is bounded and can change sign. All treated pulses have a fixed finite $\int_0^1|v|$. Each pointer stops interacting after its own pulse.

Denote the incoming and outgoing signs in cell $k$ by $\xi_k,\eta_k\in\{-1,1\}$. Conditional on the entire earlier microscopic pointer history, $\xi_k$ is fair because the pointer is new and in state $|0_Z\rangle$. Thus the sequence $\xi_k$ is independent and identically distributed. The conditional system density matrix $\rho_{k-1}$ at the cell start is the one conditioned on the earlier final signs. The intermediate histories of the already frozen pointers do not enter the subsequent Hamiltonian or its conditional system vector. Equivariance within each frozen sector then gives the conditional outcome law for $\eta_k$.

Put $m(\rho)=\operatorname{tr}[(L+L^\dagger)\rho]$. For the current into the plus sector, write $p_+(s)$ for its Born weight and $J(s)=p_+'(s)$. Expanding the even and odd $Z$-sector amplitudes separately gives, uniformly in the input and $s$,
$$
p_+(s)=\tfrac12+\tfrac{\sqrt h}{2}F(s)m(\rho_{k-1})+O(h^{3/2}),
\qquad
J(s)=\tfrac{\sqrt h}{2}v(s)m(\rho_{k-1})+O(h^{3/2}|v(s)|).
\tag{1}
$$
There is no order-$h$ term in $p_+(s)-1/2$ because it is the overlap of the even and odd $Z$ amplitudes. The preliminary $H$ pulse changes $m$ only by $O(h)$. In the two-state minimal Bell process the $-\to+$ rate is $[J]_+/p_-$ and the $+\to-$ rate is $[-J]_+/p_+$. Here the denominators stay bounded below for small $h$. Thus the number of actual flips in one cell is dominated by a Poisson variable of mean $O(\sqrt h)$, uniformly over the past.

Let $n_k^\pm$ count the two directed flips in a cell. Define the pulse areas $a_+=\int v_+$ and $a_-=\int(-v)_+$, so $a_+-a_-=1$. For a scalar $m$, write
$$
\begin{aligned}
\gamma_+(m)&=\tfrac12(a_+m_+ + a_-(-m)_+),\\
\gamma_-(m)&=\tfrac12(a_-m_+ + a_+(-m)_+).
\end{aligned}
$$
The conditional expected number of flips is the integral of the corresponding positive current. By (1),
$$
\mathbb E[n_k^\pm\mid\mathscr G_{k-1}]
   =\sqrt h\,\gamma_\pm(m(\rho_{k-1}))+O(h^{3/2}).
\tag{2}
$$
Here $\mathscr G_{k-1}$ includes the past microscopic paths, before drawing the next fair input sign. For every individual path,
$$
\eta_k-\xi_k=2(n_k^+-n_k^-).
\tag{3}
$$
The two fluxes in (2) retain $a_++a_-$, while their difference is $m/2$ for every pulse of unit net area.

## 2. Joint limit of the readout, the state, and the directed traffic

Define the two cumulative signs on the physical clock by
$$
B^h_t=\sqrt h\sum_{k\le t/h}\xi_k,\qquad
Y^h_t=\sqrt h\sum_{k\le t/h}\eta_k .
$$
Use the left-endpoint state $\rho^h(s)=\rho_{k-1}$ on cell $k$. The centered part of $\sqrt h(\eta_k-\xi_k)$ has conditional variance $O(h^{3/2})$, by the flip bound. Doob's inequality and (2)–(3) imply
$$
\mathbb E\sup_{t\le T}
 \left|Y^h_t-B^h_t-\int_0^t m(\rho^h(s))\,ds\right|^2
 \le C_T\sqrt h .
\tag{4}
$$
The bias of the approximating sum is $O_T(h)$, including a final partial interval. This is a coupling on the actual Bell probability space. The innovation is the original fresh-sign walk, up to the vanishing centered flip contribution.

For the conditional state, let
$$
\mathcal L(\rho)=-i[H,\rho]+L\rho L^\dagger
 -\tfrac12\{L^\dagger L,\rho\},\qquad
\mathcal H(\rho)=L\rho+\rho L^\dagger-m(\rho)\rho .
$$
The exact outgoing projection on sign $\eta$ has Kraus operator
$$
M_\eta=2^{-1/2}\left[I+\eta\sqrt h L+
     h(-iH-\tfrac12 L^\dagger L)+O(h^{3/2})\right].
$$
Normalization gives the update
$$
\rho_k-\rho_{k-1}=
 h\mathcal L(\rho_{k-1})+
 \mathcal H(\rho_{k-1})
       [\sqrt h\,\eta_k-hm(\rho_{k-1})]+O(h^{3/2}).
\tag{5}
$$
The remainder is uniform on density matrices, since the sign probabilities are bounded below. Substituting $\xi_k$ for $\eta_k$ in the innovation term after removing the predictable mean changes the state recursion by a centered martingale with maximal squared norm $O_T(\sqrt h)$ and a total vanishing bias. This also follows with matrix-valued increments by applying the same bracket estimate to each Hilbert–Schmidt component.

For the actual directed flip counts $N^h_\pm(t)$ through time $t$, equations (2) and Poisson domination give
$$
\mathbb E \sup_{t\le T}
 \left|\sqrt h\,N^h_\pm(t)
       -\int_0^t \gamma_\pm(m(\rho^h(s)))\,ds\right|^2
 \le C_T\sqrt h .
\tag{6}
$$
For (6), use the centered whole-cell sums and then bound the unfinished cell by $\sqrt h\max_k(n_k^++n_k^-)$. The maximum has bounded second moment: the cell Poisson bound and a union bound give $\Pr(\max_k(n_k^++n_k^-)\ge r)\le C_T (C\sqrt h)^r/(h\,r!)$ for $r\ge3$. The partial-cell term in (6) therefore costs $O_T(h)$ in squared norm.

The joint limits on a fixed horizon, for the finite-dimensional càdlàg paths with continuous limits, are
$$
\begin{aligned}
d\rho_t&=\mathcal L(\rho_t)\,dt+\mathcal H(\rho_t)\,dB_t,\\
dY_t&=m(\rho_t)\,dt+dB_t,\\
\sqrt h\,N^h_\pm(t)&\ \Rightarrow\
                  \int_0^t\gamma_\pm(m(\rho_s))\,ds .
\end{aligned}
\tag{7}
$$
Here $B$ is a standard Brownian motion, the limit of $B^h$. The bounded drift, bounded predictable second moments and vanishing jumps give tightness by the martingale criterion. In (5), the covariation with $B^h$ identifies the state martingale coefficient as $\mathcal H$. The bracket of the state martingale is the corresponding outer-product bracket, since the centered flip correction has vanishing bracket. The state SDE has a unique law by extending the coefficients from the compact convex set of density matrices to bounded Lipschitz functions. The state in any limit is density-valued because the discrete states are. Equations (4) and (6) identify the other components. This gives the usual normalized diffusive instrument together with a law for the rescaled microscopic flip traffic.

## 3. Smaller Gaussian fluctuations of the Bell activity

One can also retain the leading random correction to (6). Center by the discrete-state integrals, since this avoids requiring a quantitative convergence rate of $\rho^h$ to its limiting SDE. Define
$$
Z^h_\pm(t)=h^{-1/4}\left[
  \sqrt h\,N^h_\pm(t)-\int_0^t\gamma_\pm(m(\rho^h(s)))\,ds
\right].
$$
Up to a term vanishing uniformly in probability, this is the martingale with increments $h^{1/4}(n_k^\pm-\mathbb E[n_k^\pm\mid\mathscr G_{k-1}])$. The partial-cell error goes to zero by the maximum-flip bound in §2. For these increments the conditional bracket terms are
$$
\begin{aligned}
\mathbb E[(\Delta Z_\pm)^2\mid\mathscr G_{k-1}]
  &=h\,\gamma_\pm(m(\rho_{k-1}))+O(h^{3/2}),\\
\mathbb E[\Delta Z_+\Delta Z_-\mid\mathscr G_{k-1}]
  &=O(h^{3/2}),\\
\mathbb E[\Delta B^h\,\Delta Z_\pm\mid\mathscr G_{k-1}]
  &=O(h^{5/4}).
\end{aligned}
\tag{8}
$$
In the first two lines any difference between the first and second count moments apart from the single-flip term requires at least two flips, of probability $O(h)$. In the last line $\xi_k$ is bounded and the mean number of flips is $O(\sqrt h)$. The same Poisson bound gives Lindeberg: at small $h$ only the tail of at least three flips can exceed any fixed jump-size threshold in the rescaled coordinate.

Together with the state and innovation brackets, (8) yields the joint limit
$$
dZ_\pm(t)=\sqrt{\gamma_\pm(m(\rho_t))}\,dW^\pm_t .
\tag{9}
$$
The Brownian motions $B,W^+,W^-$ can be taken mutually independent. To see uniqueness of this joint law despite possible zero rates, the limiting martingales have zero cross brackets and the specified diagonal brackets. Divide each traffic martingale by its volatility on the positive-rate set and complete it with independent Brownian increments on the zero-rate set. Lévy's characterization gives a Brownian vector. The state is a strong solution driven by $B$, so the two traffic noises have conditionally independent Gaussian laws given $B$ with the stochastic clock in (9). Tightness, bracket passage and the vanishing-jump condition here are the standard martingale convergence steps. See [Rebolledo](https://doi.org/10.1007/BF00587353) and [Whitt](https://arxiv.org/abs/0712.1929).

Equivalently, the correction to the separated record in (4) satisfies
$$
h^{-1/4}\left[Y^h_t-B^h_t-\int_0^t m(\rho^h(s))\,ds\right]
 \ \Rightarrow\ 2(Z_+(t)-Z_-(t)).
\tag{10}
$$
Its limiting conditional bracket density is $2(a_++a_-)|m(\rho_t)|$. A reversing pulse with the same endpoint unitary keeps the reported $Y$ and conditional state law fixed at every grid size, yet increases this microscopic variance and the total scaled flip traffic. The limiting laws in (7)–(10) concern the rescaled records and numbers of flips. Literal microscopic flip lists on an ever finer grid have different jump sizes, counts and time resolution.

## 4. Physical readout and independent checks

The endpoint $X$ sign is a sharp value of the specified configuration variable. Its pointer is decoupled after the pulse and can be copied there. Holding that pointer register supplies passive readout of the accumulated diffusion. The fresh signs and internal flip times used in (4)–(10) are components of the guidance construction. Reading them while the pointer is coupled calls for a separate nondisturbance test. The number-basis counting law is obtained with a different pointer read basis. In that configuration the incoming $Z$ value is certain and the rare outgoing flips are of order $h$. The two experiments use the same interaction, with distinct sharp pointer variables.

For $L=0.6I$ I propagated the exact two-state Bell probabilities on monotone segments of $F$. The pulses $F:0\to1$ and $F:0\to1\to0\to1$ give identical endpoint sign bias. At $h=1/16384$, the two mean directed traffic coefficients per unit horizon were respectively $(0.599991,0)$ and $(1.199982,0.599991)$. For the reversing pulse the scaled variance coefficients were $(1.188837,0.597179)$, approaching $(1.2,0.6)$. Its scaled cross covariance decreased from $0.077714$ at $h=1/64$ to $0.005573$ at $h=1/16384$.

For a noncommuting system check I used $H=0.23Z+0.31X$ and $L=0.13I+0.22iZ+0.5|0\rangle\langle1|$. On input $\sqrt{0.58}|0\rangle+e^{0.4i}\sqrt{0.42}|1\rangle$, direct exponentiation of the collision unitary gave the sign mean divided by $\sqrt h$ approaching the predicted $m=0.7145975$. At $h=1/8$ it was $0.6913402$, and at $h=1/128$ it was $0.7131650$. Over the same spacings the worst normalized posterior error in (5), divided by $h^{3/2}$, stayed between $0.2775$ and $0.3438$. The normalization error stayed below $5\times10^{-16}$.
