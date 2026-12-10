# Can a detector write its timestamp at the same instant as its outcome?

**Result.** A fixed positive Hamiltonian can tie a detector's outcome and a clock reading to the same physical transition in a Bell configuration model. The clock reading then stays fixed throughout the uninterrupted run. Increasing the clock resolution leaves both the actual click-time distribution and the Born label probabilities unchanged. A finite clock gives an uncertain time on each individual trial, with an exact error law. This extends the [one-click detector](one-click-detector-and-record.md), which needed a scheduled intervention to sample whether an earlier click had occurred.

## The detector and timer share one Hamiltonian

Let \(P_j\) be the system's outcome projectors and let \(p_j=\|P_j\psi\|^2\) in the prepared state. Use a detector shape \(a>0\), a clock shape \(b>0\), and a time scale \(\tau>0\). Put \(\alpha=a+b\). At layer \(n\) the configuration is either pending with clock count \(n\), or it has a stored label \(j\) and a stored count \(m<n\). For each system sector \(j\), specify an isometry \(V_n\) from layer \(n\) into layer \(n+1\) by giving the children of each configuration and the squared amplitudes connecting them.

- A pending configuration at layer \(n\) has a pending child with squared amplitude \((n+b)/(n+\alpha)\) and a clicked child with squared amplitude \(a/(n+\alpha)\). The clicked child stores \((j,m=n)\).
- A clicked configuration has one child with squared amplitude 1 and the same stored pair. This child is part of the continuing detector dynamics without advancing the frozen clock.

Children have unique parents and the squared amplitudes leaving any parent sum to one, so \(V_n^\dagger V_n=I\). The diagonal Hamiltonian at layer \(n\) is \(\hbar(2n+\alpha)/\tau\) and the upward block is
\[
H_{n+1,n}=-\frac{\hbar}{\tau}\sqrt{(n+1)(n+\alpha)}\,V_n.
\]
The blocks for fixed system sector define \(H_j\). The full Hamiltonian is \(\sum_j P_j\otimes H_j\), with the pending configuration common to all sectors. Its quadratic form in each sector is nonnegative because
\[
\frac{\tau}{\hbar}\langle u,Hu\rangle
=\sum_{n\ge0}\left\|\sqrt{n+\alpha}\,V_nu_n-\sqrt{n+1}\,u_{n+1}\right\|^2.
\]
Use the positive Friedrichs extension of this form. Starting at the pending root, the normalized vector at layer \(n+1\) is \(V_n\) applied to the normalized vector at layer \(n\). The span of these layer vectors and its orthogonal complement both preserve the positive form, since each \(V_n\) is an isometry and the adjoint sends the layer vector back to its parent vector. On the span the Hamiltonian is the positive Laguerre chain. Its exact solution and sign of current are those in the [original one-click construction](one-click-detector-and-record.md), with shape \(\alpha\). The extra branch at each pending layer is what transfers the count to an outcome register.

The single actual configuration and the minimal current-based jump rule are physical premises. For an occupied configuration at layer \(n\), the Bell rate to each child is the squared amplitude on its edge times \( (n+\alpha)\dot s(t)\), where \(s(t)=\log(1+t^2/\tau^2)\). Reverse rates vanish along the evolving state from the initial root. The rates are at most linear in \(n\) per unit \(s\), so the infinitely extended graph has no finite-time explosion. From a pending configuration with \(n\) ticks, the birth rate of a new tick is \(n+b\) per unit \(s\). The rate of a click of label \(j\) is \(a p_j\) per unit \(s\), independent of \(n\). The click chooses the label and writes the counter in one transition. Subsequent transitions keep both values. No readout was used to produce that event. [Dürr et al., current-based stochastic jumps](https://arxiv.org/abs/quant-ph/0303056)

## What the stored count tells us about a specific click

Before the click the two rates are equivalent to an independent pure-birth clock and an exponential trigger in \(s\). Every run clicks in finite physical time with probability one. The first time \(T\) has survival \((1+t^2/\tau^2)^{-a}\), and the label \(J\) has distribution \(p_j\) independently of \(T\) and the frozen count \(M\). Adjusting \(b\) leaves those two laws exactly unchanged. If \(x=t^2/\tau^2\), then
\[
\mathsf P(M=m\mid T=t)
=\frac{(b)_m}{m!}\frac{x^m}{(1+x)^{m+b}},\qquad m=0,1,\ldots.
\]
Thus \(M/b\) is an unbiased estimator of \(x\), with variance \(x(1+x)/b\). The Fisher information about \(t>0\) is \(4b/(\tau^2+t^2)\). At fixed detector parameters, the additional preparation energy above the spectral lower edge is \(b\hbar/\tau\), so this construction pays linearly in initial clock energy for more Fisher information. This is a resource relation of the model. The graph Hamiltonian does not account for the energy of a specific laboratory implementation.

All counts have positive probability for every \(t>0\) at finite \(b\). In particular two distinct times cannot give perfectly distinguishable timestamps. The overlap between the two count distributions is exactly
\[
\sum_m \sqrt{\mathsf P(m\mid t_1)\mathsf P(m\mid t_2)}
=\left[\cosh\!\left(
\operatorname{arsinh}(t_2/\tau)-\operatorname{arsinh}(t_1/\tau)
\right)\right]^{-b}.
\]
This follows by summing the binomial generating function. The likelihood ratio is monotone in \(m\), so a single count threshold gives the best equal-prior test between the two times.

| Clock shape \(b\) | 16th–84th percentile of \(\tau\sqrt{M/b}\) when \(T=\tau\) | Minimum error distinguishing \(\tau\) from \(1.1\tau\) |
| ---: | ---: | ---: |
| 25 | \(0.849\tau\)–\(1.131\tau\) | 36.5% |
| 100 | \(0.927\tau\)–\(1.068\tau\) | 24.5% |
| 400 | \(0.964\tau\)–\(1.034\tau\) | 8.40% |
| 1,000 | \(0.978\tau\)–\(1.022\tau\) | 1.46% |

A reader who samples after a finite deadline \(t_f\) should include a pending outcome with its exact survival probability. For a clicked record, set \(z_f=t_f^2/(\tau^2+t_f^2)\). The joint probability of time tag \(m\) and label \(j\) by that deadline is
\[
p_j\, a\,\frac{(b)_m}{m!}\, B_{z_f}(m+1,a+b)
\]
with the unregularized incomplete beta function. For a completed run the conditional law of \(T^2/\tau^2\) given \(M=m\) is beta-prime with parameters \(m+1,a+b\). This gives a timing interval from the model's prior even when no exact time is available.

The calibrated clock can also distinguish population timing laws in principle. With \(z=t^2/(\tau^2+t^2)\), the infinite tag histogram specifies all moments of the finite measure \((1-z)^b\,dF(z)\). Polynomials are dense in continuous functions on \([0,1]\), so those moments fix the measure, hence the finite-time distribution \(F\) on \(z<1\). This is identifiability from an exact full histogram. A finite data set does not recover an arbitrary timing law at unlimited resolution.

## What can be read and what remains a premise

The detector writes the clock value at the first transition. Later growth leaves that value fixed. A label-and-count measurement at a deadline gives the displayed output law. The graph is infinite, with increasing couplings. Finite matrices below check its behavior over bounded times. The write is permanent along the uninterrupted configuration history. A scheduled external copy followed by return to the original Hamiltonian is still subject to the prior [passive-copy return obstruction](one-click-detector-and-record.md#4-why-an-exact-copy-cannot-be-a-passive-read-of-the-live-chain). Reading the apparatus and storing the result in a separate isolated register can preserve an archive without making the resumed detector immune to that backaction.

Clock-stopping and clock-emission models for incident particles are established precedents. This construction preserves the timing law of the detector's own first configuration jump as its internal clock changes. The joint probabilities of the final label and clock register can also be read from the ordinary unitary state. They give a measurable calibration of this detector and do not on their own establish that nature uses the added actual-configuration premise. [Aharonov et al., time-of-arrival measurement](https://doi.org/10.1103/PhysRevA.57.4130) · [Tumulka, detector click times](https://doi.org/10.1016/j.aop.2022.168910) · [Frolov, emitted clock particle](https://arxiv.org/abs/2606.01005)

**Checks.** Run `python autonomous_click_timestamp_check.py` with NumPy and SciPy. Direct evolution of 20 sparse positive-Hamiltonian truncations checked the pending probability, timestamp records, and edge currents against the analytic law. The largest difference was \(8.9\times10^{-14}\) in the tested dimensionless quantities. Independent quadrature verified 192 deadline probabilities, and finite sums checked 18 binary discrimination and overlap cases.
