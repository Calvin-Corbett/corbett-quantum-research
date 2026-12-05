# When several coarse clock reads reveal a disturbance

Two coarse position reads can have unchanged individual statistics and a changed joint distribution. In the freely drifting clock, a bound on the spatial Fourier support of each measurement amplitude gives an exact cumulative passivity criterion. The support of the outcome effects alone cannot supply that criterion. A quadratic phase added to one read provides a counterexample even though its reported probabilities at the read time are identical.

This extends the [single-report resolution bound](selector-delayed-clock-finite-resolution.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The future tester consists of actual sequential instruments. Later pointer statistics require the state updates as well as the individual effects. [Heinosaari and Wolf](https://arxiv.org/abs/1005.5659), [Chiribella, D'Ariano, and Perinotti](https://doi.org/10.1103/PhysRevA.80.022339).

## 1. A support bound for a whole history

At time zero the ignored exact tag pinches the state into position cores separated by at least $d>0$. Before tagging, the state is supported on their union and may have coherences between them. Write $X_t=X+(t/\mu)P$ for free relative position and $\beta_j=t_j/\mu$ for successive read times $t_j\ge0$. In the interaction picture, let the position probe at time $t_j$ have the measurement amplitude
$$
 A_{j,y}=f_j(y-X_{t_j}),\qquad
 \int |f_j(x)|^2 dx=1,\qquad
 \operatorname{supp}\widehat f_j\subset[-B_j,B_j].
$$
Its reported-noise density is $|f_j|^2$. Its effect bandwidth is at most $2B_j$.

For any record $(y_1,\ldots,y_n)$ the measurement operator is $A_{n,y_n}\cdots A_{1,y_1}$. Each Fourier component of $A_{j,y_j}$ is a Weyl operator translating the original position argument by at most $\beta_j B_j$. The adjoint translates within the same bound. Multiplying such operators adds their translations, with a phase. Hence the joint effect has no matrix elements between original positions whose separation exceeds
$$
 L=2\sum_j\beta_j B_j .
                                                               \tag{1}
$$
Equivalently its restriction to the initial core subspace is block diagonal when $L<d$. Thus the entire outcome history has the same probabilities with and without the ignored first tag if $L<d$. Settings and times can be chosen using earlier classical outcomes, provided the bound holds on every complete branch and the remaining pointer dynamics is the specified free drift. The operators used on a branch are then fixed once that branch's outcomes are specified. A countable time-ordered schedule with this bound on every finite prefix gives equal cylinder probabilities and hence equal laws whenever a countable outcome process is defined.

## 2. A joint witness and the role of phase back-action

For real even $f_j$ and fixed settings, define $W(q,p)=e^{i(qX+pP)}$ so that $p$ is translation in the original position coordinate. The outcome-weighted operation for one probe acts as
$$
 \int e^{ik y} A_{j,y}^{\dagger}W(q,p)A_{j,y}\,dy
     =M_j(k,\omega)W(q+k,p+\beta_j k),
 \quad \omega=p-\beta_j q ,
$$
where
$$
 M_j(k,\omega)=\int e^{ikz} f_j(z-\omega/2)f_j(z+\omega/2)\,dz .
                                                               \tag{2}
$$
In the representation of $X_{t_j}$ as multiplication, $W(q,p)=e^{i(qX_{t_j}+\omega P)}$ shifts by $\omega$. Multiplying its kernel by the two amplitudes and integrating around the midpoint of that shift gives (2). Applying the identity backwards from the last read gives the joint characteristic function
$$
 \mathbb E_\rho e^{i\sum_j k_j Y_j}
   =\left[\prod_j M_j(k_j,\omega_j)\right]
      \operatorname{tr}\rho W\left(\sum_j k_j,\sum_j\beta_j k_j\right),
 \qquad
 \omega_j=\sum_{\ell>j}(\beta_\ell-\beta_j)k_\ell .
                                                               \tag{3}
$$
Setting $k_j=0$ integrates out a report. It can still contribute the scalar $M_j(0,\omega_j)$ through the state update. Its contribution to the overall displacement is zero.

Take the square root of the sinc-to-the-fourth noise law from the [single-report note](selector-delayed-clock-finite-resolution.md#1-an-exact-interval-for-a-band-limited-detector). Its Fourier amplitude is a nonnegative triangle positive inside $[-B_j,B_j]$. In frequency space, the factor in (2) integrates the product $\widehat f_j(s)\widehat f_j(k_j-s)$ against $\cos((s-k_j/2)\omega_j)/(2\pi)$. For $k_j$ just below $2B_j$, the nonzero overlap lies in a shrinking interval around $k_j/2$, so all these factors are positive for fixed read times. The joint shift can therefore approach (1) and reveal cross-core coherence. This makes the universal reach bound sharp over the class. Given interval cores at distance $d$ and enough total allowed bandwidth to exceed $d$, one may narrow the individual settings so their summed reach lies just above $d$, then take a connecting shift just below that reach.

For a concrete two-probe example take $\mu=1$, $t_1=0.10$, $t_2=0.12$, and $B_1=B_2=2$. Let the cores contain packets of radius $0.039$ centered at separation $0.572$, with a gap of $0.494$. The maximum shifts of either marginal of the ordinary two-probe sequence are $0.40$ and $0.48$. Thus each actual marginal is unchanged by the tag. Taking $k_1=k_2=2.6$ gives a joint shift of $0.572$. With a suitable relative phase, the Weyl expectation changes by one half the modulus of the individual packet's position characteristic function. Both scalar transfers in (3) are positive, exposing disturbance in the joint data. A binary randomized decision of probability $(1+\cos(k_1Y_1+k_2Y_2))/2$ sees half the real characteristic change.

Now append $U=\exp(i\alpha X_{t_1}^2/2)$ to the first update. Its first-report POVM remains unchanged. Since $[X_{t_1},X_{t_2}]=i(\beta_2-\beta_1)$, the second position pulled back through $U$ becomes
$$
 U^\dagger X_{t_2}U
     =X_{t_2}+\alpha(\beta_2-\beta_1)X_{t_1}.
$$
Its $k_2$ harmonic has translation $k_2[\beta_2+\alpha(\beta_2-\beta_1)\beta_1]$. The unreported first amplitude contributes $M_1(0,k_2(\beta_2-\beta_1))$, independent of $\alpha$. In the example $\alpha=50$ moves the second report alone across the same gap, with the scalar still positive. The effect bandwidth at each probe's input is identical before and after this phase change. Smooth bounded truncations of the quadratic phase retain a nonzero witness on these states by strong convergence. A bound based on the reported resolution therefore needs a restriction on how the probe updates the pointer.

## 3. Weak Gaussian monitoring and its continuum record

Take $f_j$ to be the square root of the centered Gaussian density of variance $\sigma_j^2$. Equation (2) becomes
$$
 M_j(k,\omega)=\exp[-\sigma_j^2 k^2/2-\omega^2/(8\sigma_j^2)] .
$$
Thus the joint characteristic function is the input Weyl expectation in (3) multiplied by $\exp(-k^TCk/2)$, with
$$
 C=\operatorname{diag}(\sigma_j^2)+
        \sum_j\frac{c_j c_j^T}{4\sigma_j^2},
 \qquad (c_j)_\ell =
 \begin{cases}\beta_\ell-\beta_j,&\ell>j,\\0,&\ell\le j.\end{cases}
                                                               \tag{4}
$$
The second term is the later-position contribution of the earlier measurement kicks. For a chosen displacement $a=\beta^Tk$, the largest Gaussian transfer is $\exp[-a^2/(2S)]$, where $S=\beta^TC^{-1}\beta$. This is obtained by minimizing $k^TCk$ at fixed $\beta^Tk$. The full witness also includes the input state's Weyl matrix element. The [continuum optimization](selector-continuum-gaussian-record-optimization.md) solves the corresponding covariance and gives the same separation exponent for the best harmonic and for a bound on all decisions from the record. Sequential Gaussian position models and their continuous limits are established. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543).

For spacing $\delta t=T/n$, let $\sigma_j^2=s_0^2/\delta t$ with $s_0>0$. Probe the integrated record by $k_j=f(t_j)\delta t$ for each continuous real test function $f$. Put $\beta(t)=t/\mu$. In the limit the characteristic function is
$$
 \exp[-V[f]/2]\,
 \operatorname{tr}\rho\,W\left(\int_0^T f(t)\,dt,\int_0^T\beta(t)f(t)\,dt\right),
$$
where
$$
 V[f]=s_0^2\int_0^T f(t)^2\,dt+
  \frac1{4s_0^2}\int_0^T
      \left[\int_s^T(\beta(u)-\beta(s))f(u)\,du\right]^2 ds .
                                                               \tag{5}
$$
Both terms follow by Riemann sums in (4). Applying the calculation to linear combinations of test functions gives convergence of the corresponding finite-dimensional integrated records by the continuity theorem for characteristic functions. For a reachable pair of compact packets one can choose $f$ so $\int\beta f$ equals their separation. The Gaussian transfer at that $f$ is strictly positive. Hence the continuous weak measurement can retain a joint witness against the ignored tag at any fixed $T>0$ in this model, with the required filter and sensitivity depending on $T$.

## 4. Independent checks

For the two sinc probes I evaluated the shift-dependent real-space integrals in (2) and evolved the two tagged-core packets independently by Fourier propagation. The predicted and simulated joint characteristic changes were $0.003667364$ and $0.003667361$. The ordinary second marginal was zero analytically and below $1.5\times10^{-10}$ numerically. With quadratic phase $\alpha=50$ it changed by $0.042750600$, compared with the prediction $0.042750635$. Enlarging the propagation box and doubling the grid changed these values by less than $1.3\times10^{-7}$.

For Gaussian amplitudes I separately integrated the overlap in (2) and checked its analytic expression within $10^{-13}$. At times $(0.2,0.45,0.9)$ with widths $(0.4,0.5,0.6)$ and $\mu=1$, the optimized transfer for displacement $0.6$ was $0.849097713$. In the weak-grid check I used $T=\mu=1$, $s_0=0.7$, and the constant test function $f=1.2$. The exponent variance at 24, 96, and 384 probes was $0.742228475$, $0.742328051$, and $0.742334279$, tending to the integral value $0.742334694$.
