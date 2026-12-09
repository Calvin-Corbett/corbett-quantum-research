# Pointer motion removes exact position declarations

The [stationary localization model](spontaneous-localization-heat-bound.md) can give an exact outcome at the first hit possible for only one branch. Add ordinary free motion between hits and that exclusive event disappears. For two nonzero compactly prepared branches and a compact localization profile, every position mark has positive likelihood under both branches at every finite hit. An ordinary harmonic trap also has this property at the random hit times. A separate short-time calculation quantifies the small errors in a region that was exclusive at preparation.

The spreading of bounded wave packets is established. The question here is its effect on an entire stream of compact localization hits and on the resulting branch declaration probabilities. [Hegerfeldt, instantaneous spreading](https://arxiv.org/abs/quant-ph/9809030). [McQueen, compact profiles and the tails problem](https://arxiv.org/abs/1501.05778).

## A coupled branch label and moving pointer

Let the initial state of a two-state label and a position pointer be
$$
 \sqrt p\,|0\rangle\psi_0+\sqrt{1-p}\,|1\rangle\psi_1,\qquad 0<p<1.
$$
The $\psi_i$ are individually normalized with bounded support. The label is a stable physical alternative: neither the pointer Hamiltonian nor the proposed hit operator acts on the label. Between hits the pointer evolves by $U_t=\exp[-iP^2t/(2M\hbar)]$. A hit of location $y$ multiplies each pointer component by $f(Q-y)$, for a nonzero, normalized, compactly supported $f\in H^1(\mathbb R)$. The total rate is a finite constant $\lambda$, so waiting times have a density and each gap is strictly positive almost surely. The hit position density and joint normalization are the same as in the stationary model.

For any nonzero compactly supported pointer component $\psi$, the free evolution at any $t>0$ is proportional to
$$
 e^{ix^2/(2\eta)}\int e^{-ixz/\eta}\,e^{iz^2/(2\eta)}\psi(z)\,dz,
 \qquad \eta=\hbar t/M.
 \tag{1}
$$
The integral is entire in $x$ because the input is integrable and supported on a bounded interval. It is nontrivial by Fourier uniqueness or unitarity. Its real zeros have measure zero. Therefore
$$
 \|f(Q-y)U_t\psi\|^2>0
$$
for every $y$. The positivity uses the fact that a normalized localization profile is nonzero on a set of positive measure. After applying it the component is again nonzero and compactly supported.

Induct over the successive gaps and hits. Both unnormalized branch components survive every hit, so both realized branch weights remain strictly positive at each finite time. Conditional mark densities are positive under both labels even when earlier marks have produced different pointer wavefunctions. The finite marked-record laws starting from either branch are therefore mutually absolutely continuous. For any purported zero-error announcement based on the hits at a finite stopping time, intersect its announcement event with the finite-horizon events that it has already occurred. Each such event has zero probability under the opposite branch only when it also has zero probability under the claimed branch. Thus abstention cannot create a finite-time exact declaration from this record.

The same proof applies to a harmonic oscillator at the gaps with $\sin(\omega t)\ne0$. Its Mehler kernel is a quadratic phase times a Fourier kernel with nonzero scale factor $M\omega/(\hbar\sin\omega t)$. The exceptional gaps form a discrete set and are avoided almost surely at Poisson hit times. A finite harmonic trap leaves this support obstruction in place at the sampled gaps. An ideal dynamics with invariant disjoint support sectors gives the stationary control from the previous calculation. The theorem concerns exact extinction of the two label components through the stipulated position hits.

## The size of the leakage into a formerly exclusive mark region

Consider the first gap after a compact preparation. Let the wrong branch $\psi$ have support $[a,b]$ and vanish at both endpoints. Define the integrated acceptance weight for a bounded set $Y$ of position marks by
$$
 W_Y(x)=\int_Y f(x-y)^2\,dy.
$$
Choose $Y$ so that the support of $W_Y$ is a positive distance from $[a,b]$. The probability of that mark event on the wrong calibration branch at a first-hit time $t$ is
$$
 P_Y(t)=\int W_Y(x)|U_t\psi(x)|^2\,dx .
$$
At $t=0$ this probability is zero. It is positive for all $t>0$ whenever $W_Y$ is nonzero. For $\psi$ smooth up to each endpoint from inside its support, suppose the first nonzero endpoint derivatives have order $m\ge1$, where one of the two derivatives at that order can vanish. Then
$$
 P_Y(t)= A_m\left(\frac{\hbar t}{M}\right)^{2m+1}
           +o(t^{2m+1}),
 \qquad
 A_m=\frac1{2\pi}\int W_Y(x)
     \left[\frac{|\psi^{(m)}(a)|^2}{|x-a|^{2m+2}}
          +\frac{|\psi^{(m)}(b)|^2}{|x-b|^{2m+2}}\right]dx .
 \tag{2}
$$
It suffices that the interior derivatives extend continuously through order $m+2$ to the endpoints. In particular the cosine profile of the stationary optimization has $m=1$ and produces cubic leakage. A smooth enough profile with $m=2$ produces fifth-power leakage. Equation (2) is a short-time prediction within the nonrelativistic position model. [Granot and Marchewka, endpoint derivatives in short-time propagation](https://arxiv.org/abs/quant-ph/0508089).

For the detector probability in (2), use the free kernel with prefactor $(2\pi i\eta)^{-1/2}$. Away from the support, integrate its oscillatory integral by parts using $\partial_z e^{i(x-z)^2/(2\eta)}=i(z-x)e^{i(x-z)^2/(2\eta)}/\eta$. The first $m$ endpoint terms vanish. The first nonzero terms have magnitude $\eta^{m+1}|\psi^{(m)}(j)|/|x-j|^{m+1}$ at $j=a,b$. Another integration by parts bounds the remainder by $O(\eta^{m+2})$ uniformly on the separated support of $W_Y$. Squaring with the kernel prefactor gives the diagonal terms in (2). The cross term has phase difference linear in $x$ with slope of order $(b-a)/\eta$, so it vanishes to leading order after integration with the bounded compactly supported weight. This yields the coefficient for the spatial mark event, including its detector profile.

For a correct branch with $P_Y^{\rm correct}(0)>0$, the latter probability is continuous in $t$ by strong continuity of $U_t$ and boundedness of $W_Y$. With equal prior weights, the posterior weight on the wrong label given $Y$ is asymptotic to $A_m(\hbar t/M)^{2m+1}/P_Y^{\rm correct}(0)$. This is small for an early hit but remains positive. Calibration using the two prepared labels gives the same conditional error. It does not require a pre-existing hidden binary label in the superposition.

If the first hit time $T$ is unobserved and exponential with rate $\lambda$, the probability of this wrong mark has the high-rate expansion
$$
 \mathbb E[P_Y(T)]\sim A_m(2m+1)!
             \left(\frac{\hbar}{M\lambda}\right)^{2m+1}.
 \tag{3}
$$
This follows by the exponential moment integral and the bounded tail contribution from $t$ outside a fixed short-time neighborhood. For the same fixed hit profile the mean momentum diffusion grows linearly with $\lambda$, as in the [heating calculation](spontaneous-localization-heat-bound.md#a-sharp-heat-cost-for-exact-selection). The high-rate limit can improve approximate branch confidence while every finite rate still has the exact-selection obstruction. Equation (3) is a first-hit result. A bound on the long-time posterior of a fully moving pointer would require its repeated conditional dynamics.

## Shape and a matched heating comparison

For loading a compact packet with tunable edge regularity, consider even profiles supported on $[-d,d]$ of the form
$$
 f_m(x)=N_m\cos^m(\pi x/(2d)),\qquad |x|<d,
 \quad m=1,2,\ldots .
$$
In the stationary model for branch separation $d$, the exclusive mark rates remain $\lambda/2$ for both labels, since each exclusive layer is one half of the support. Their derivative energy is
$$
 \int |f_m'|^2=\left(\frac{\pi}{2d}\right)^2\frac{m^2}{2m-1}.
$$
This follows by dividing the cosine-power integrals for the squared derivative and the squared profile. The family with $m=2$ has $4/3$ of the heating of the $m=1$ kernel at the same stationary rate. If the compact pointer packet has the corresponding edge shape, the short-gap leakage changes from the cubic to the fifth power. Multiplying a wavefunction nonzero at the endpoints by $f_m$ also creates that vanishing order. This example compares two prescribed shapes. It does not assert a universal extra heating penalty for making a boundary smoother, and the exact obstruction persists for either profile.

## Independent checks

Exact Fresnel propagation was integrated separately from the endpoint asymptotic. The wrong input was the normalized $\cos^m(\pi x/2)$ packet on $[-1,1]$ and the correct one was its translate by $3$. The hit profile was the same normalized cosine on $[-0.25,0.25]$ for both comparisons. Accepting $Y=[2.7,3.3]$ uses a region with a positive initial gap to the wrong packet. The spectral coefficients and exact quadrature gave the following values.

| Packet order $m$ | Predicted $A_m$ | Numerical $P_Y/\eta^{2m+1}$ at $\eta=0.0025$ | Correct mark probability at $\eta=0$ |
|---:|---:|---:|---:|
| 1 | 0.0171867508674 | 0.0171867200038 | 0.547304270718 |
| 2 | 0.0603386268014 | 0.0603390140178 | 0.672566659598 |

Independent quadrature over an exponential first-hit time for $m=1$ and $\hbar/M=1$ gave rescaled wrong-mark probabilities $\lambda^3\mathbb E P_Y=0.10260674$, $0.10308174$, and $0.10310613$ at $\lambda=50$, $100$, and $200$, approaching $6A_1=0.10312051$. The stationary control at $t=0$ gives zero wrong marks by disjoint support. The numerical check makes the distinction between small error and exact elimination explicit.

Exact position selection in this candidate needs a mechanism protecting disjoint physical sectors through the intervening motion, or an interaction that can act on the stable label itself. Ordinary free motion coupled only to the compact localization hits supplies neither protection. These statements concern the specified wavefunction branches and the accessible position record; the physical origin of an actual outcome remains a separate question.
