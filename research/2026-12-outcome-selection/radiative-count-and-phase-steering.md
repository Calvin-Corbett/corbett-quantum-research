# Does an emitter have a finished local state before its radiation is read?

**Result.** Using the published single-photon steering data, at least 11.8% of the accepted preparations require something beyond an ordinary local quantum state fixed before the remote measurement setting, under a setting-independent mixture model. Reading the population from the same published figure gives a stronger point bound of about 12.4% at the setting with the largest reported violation. For a decaying emitter, a photon counter and phase-sensitive readout on separate runs can test the same hypothesis at a specified hold time. With six equally spaced phase settings and no dark counts, the exact efficiency threshold in the ideal single-excitation model drops from 65.14% to 39.44% when counting is added.

## 1. What can already exist before reading the radiation?

When an initially excited emitter can emit one photon, a readout of the outgoing pulse in the photon-number basis distinguishes a detected emission from no registered photon. Reading the phase quadrature of the same radiation instead can reveal coherence between vacuum and one photon, correlated with coherence between the emitter's ground and excited states. The question is whether both experiments can be explained by assigning the emitter one ordinary local quantum state before either setting and allowing the remote receiver to report whatever is compatible with that state. This includes a classical record in a reservoir that has already made the emitter completely definite. It also covers any prior ensemble of local states, even states that are mixed, superpositions, or inaccessible to the receiver. It assumes the trusted local measurements on the emitter obey the probabilities of that local quantum state. Models with additional beables that retain a joint quantum state need not have this property.

[Wiseman and Gambetta](https://doi.org/10.1103/PhysRevLett.108.220402) proposed testing detector-independent quantum trajectories by steering a driven emitter through different measurements of its fluorescence. [Daryanoosh and Wiseman](https://doi.org/10.1088/1367-2630/16/6/063028) studied other monitoring choices with different efficiency thresholds. This note uses a single released excitation at a fixed deadline, gives a count-assisted compatibility threshold including dark counts, and quantifies the obstruction using published split-photon data. It does not infer a time of physical collapse from the steering violation.

## 2. How much of the published result could come from fixed local states?

Let \(Z=|e\rangle\langle e|-|g\rangle\langle g|\) be the energy-basis sign on the trusted qubit. Let \(X_\theta=X\cos\theta+Y\sin\theta\) be a transverse Pauli operator. At phase setting \(\theta_k=k\pi/n\), record the outcome sign \(a=\pm1\) at the remote receiver and the sign \(b=\pm1\) for \(X_{\theta_k}\) on the trusted side. Define
\[
S=\frac{1}{n}\sum_{k=0}^{n-1}\mathbb E[ab\mid k],\qquad
z=\langle Z\rangle,\qquad
f_n=\frac1{n\sin(\pi/(2n))}.
\]
The largest possible average of \(|\cos(\theta_k-\varphi)|\) is \(f_n\). Projecting all equatorial directions onto a hemisphere centered at \(\varphi\) identifies the largest projection with the sum of \(n\) adjacent evenly spaced unit vectors. Their geometric series has magnitude \(1/\sin(\pi/(2n))\). For a local state with energy sign \(z_\lambda\), even arbitrary receiver reports can give at most \(f_n\sqrt{1-z_\lambda^2}\) in \(S\). Averaging the concave square root gives \(S\le f_n\sqrt{1-z^2}\), the steering bound used in the [Fuwa et al. experiment](https://doi.org/10.1038/ncomms7665).

Suppose fraction \(q\) instead uses unrestricted steering correlations. The partition must be independent of the choice of readout setting. Within each part assume positive normalized qubit predictions on the trusted side and a marginal independent of the receiver setting. The common marginal \(z\) can be different between the two parts before they are averaged. Even unrestricted quantum correlations satisfy \(S\le\sqrt{1-z^2}\) at a given marginal \(z\). For an individual phase, positivity bounds the unnormalized transverse off-diagonal element of each conditioned state by the geometric mean of its populations. Adding those bounds and applying Cauchy–Schwarz gives \(2\sqrt{p_ep_g}\), with \(p_e=(1+z)/2\). A pure two-qubit state with that population can attain the bound.

For any real \(t\), apply the linear inequality \(u\sqrt{1-z^2}+tz\le\sqrt{u^2+t^2}\) to each part:
\[
S+tz\le (1-q)\sqrt{f_n^2+t^2}+q\sqrt{1+t^2}.
\tag{1}
\]
Choosing \(t=f_n z/\sqrt{1-z^2}\) gives the simpler bound
\[
q\ge \frac{[S-f_n\sqrt{1-z^2}]_+}{1-f_n}.
\tag{2}
\]
The simplification uses \(\sqrt{1+t^2}-\sqrt{f_n^2+t^2}\le1-f_n\). Direct optimization over \(t\) in (1) can improve the bound. Equivalently, maximize the weighted sum of the two square roots under the observed marginal. This is a steering-weight bound for the measured score and marginal. A full assemblage contains further information. [Skrzypczyk, Navascués and Cavalcanti on steering weight](https://doi.org/10.1103/PhysRevLett.112.180404).

Fuwa et al. split one optical photon and measured both outputs, using six phase settings and a trusted qubit-subspace restriction on Bob's side. There was no outcome filtering on Alice's side. The reported maximum excess \(S-f_n\sqrt{1-z^2}=0.042\pm0.006\) gives an 11.80% minimum unrestricted fraction by (2) at the central value. Using an excess two quoted error units smaller gives 8.43% as a sensitivity check. This uses the published uncertainty scale, without assigning a confidence interval to the derived fraction.

The [figure extraction script](radiative_count_phase_check.py) averages the centers of four markers per setting from [the vector version of Fig. 3](https://arxiv.org/pdf/1412.7790#page=4). It obtains \(|z|\) from the right-hand side and then uses (1). These are point estimates from plotting coordinates rather than raw-shot estimates. The accepted ensemble is the heralded preparation and Bob's trusted vacuum–one-photon subspace. The percentage is about a proposed model decomposition of that ensemble.

| Reflectivity | Phase score \(S\) | Local bound | \(|z|\) | Minimum \(q\) from (1) |
| ---: | ---: | ---: | ---: | ---: |
| 0.08 | 0.35509 | 0.31637 | 0.87099 | 19.39% |
| 0.38 | 0.65275 | 0.61018 | 0.31957 | 12.40% |
| 0.50 | 0.67231 | 0.64212 | 0.07534 | 8.50% |
| 0.90 | 0.40110 | 0.52481 | 0.57949 | 0 |

The reflectivity with the largest excess need not give the largest fraction bound because the available coherence depends on the marginal. The experiment tested the incompatibility of a pre-existing-state description. Its data do not give an independent physical timestamp at which the emitter, receiver, or field made a choice.

## 3. Add the actual photon count

In a single-excitation release, keep the emitter and the field coherent through the fixed hold:
\[
|\Psi\rangle=\sqrt{p_e}|e\rangle|0\rangle+\sqrt{p_g}|g\rangle|1\rangle .
\]
For ideal exponential decay through one mode channel \(p_e=e^{-\Gamma T}\), with \(0<p_e<1\). The emitted part over that interval defines a single temporal mode to first approximation. Include attenuation and detection inefficiency in the two readout calibrations. Choose counting or one of the \(n\) phase settings only after this shared release process. For counting, let \(c_e,c_g\) be the probabilities of a click on the vacuum and one-photon parts respectively. Record both \(c=\mathrm{click}\) and \(c=\mathrm{none}\). The same count run measures the trusted side in the energy basis to obtain the four joint probabilities \(p_{c,e},p_{c,g}\). On phase runs record both signs and measure the matching quadrature on the trusted side.

**An experimental witness.** Any fixed-state model splits its latent ensemble according to the probabilities of the count result it would announce. This split describes the same ensemble used for every phase setting. The sum of the best phase scores in the two count groups obeys
\[
S\le 2 f_n\left(\sqrt{p_{\rm click,e}p_{\rm click,g}}+
                       \sqrt{p_{\rm none,e}p_{\rm none,g}}\right).
\tag{3}
\]
For each group this follows from averaging \(2f_n\sqrt{p_e^\lambda p_g^\lambda}\) over the underlying states, and Cauchy–Schwarz bounds the result by the group energy populations. Grouping by a potential count is legitimate on the fixed-state side even though the phase and count measurements are performed on separate runs. This derivation uses the full count outcome probabilities. Throwing away no-counts would change the test.

**An exact threshold for the proposed device.** The sign of ideal homodyne detection restricted to the vacuum–one-photon subspace gives a transverse qubit measurement of strength \(\lambda=\sqrt{2/\pi}\). This is the integral of \(\mathrm{sgn}(x)\varphi_0(x)\varphi_1(x)\) for the two oscillator wavefunctions. With phase-readout efficiency \(\eta_H\) the strength is \(k=\lambda\sqrt{\eta_H}\). Counting gives \(p_{\rm click,e}=p_e c_e,\ p_{\rm click,g}=p_g c_g\), with the corresponding complementary probabilities for no click. Substituting those values and \(S=2k\sqrt{p_ep_g}\) into (3) gives violation exactly when
\[
k>f_n B_{\rm count},\qquad
B_{\rm count}=\sqrt{c_ec_g}+\sqrt{(1-c_e)(1-c_g)} .
\tag{4}
\]
\(B_{\rm count}\) is the classical overlap of the two possible count distributions. For independent dark-count probability \(d\) per gate and true count efficiency \(\eta_C\), \(c_e=d\) and \(c_g=d+(1-d)\eta_C\). The same reasoning permits other calibrated values of \(c_e,c_g\).

For the matching converse, convert the conditional states \(\sigma_{a|k}\) to effects \(\rho^{-1/2}\sigma_{a|k}\rho^{-1/2}\) using the positive definite marginal \(\rho\). A fixed-state model exists precisely when these effects admit a common parent measurement. Subnormalized hidden states and parent effects are related by multiplying on both sides by \(\rho^{1/2}\) or \(\rho^{-1/2}\). In this model the transformed count effect is \(D=\operatorname{diag}(c_e,c_g)\), and the transformed phase effects are \((I\pm kX_{\theta_k})/2\), up to transposition or a phase convention. [Joint measurability and steering](https://doi.org/10.1103/PhysRevLett.113.160403).

An equatorial parent for strength \(f_n\) has \(2n\) effects \((I+\mathbf v_j\cdot\boldsymbol\sigma)/(2n)\). The directions \(\mathbf v_j\) lie on a uniform circle with spacing \(\pi/n\), oriented along the setting angles for odd \(n\) and offset by \(\pi/(2n)\) for even \(n\). Reporting the sign of the dot product with the chosen setting gives the required phase effect. Mixing in a trivial measurement gives any smaller strength. If \(B_{\rm count}>0\) and \(k\le f_n B_{\rm count}\), choose a parent \(\{G_j\}\) with strength \(k/B_{\rm count}\). The enlarged parent has effects \(D^{1/2}G_jD^{1/2}\) and \((I-D)^{1/2}G_j(I-D)^{1/2}\). The two groups have the correct count marginal. Their summed phase effects have strength \(k\), because their transverse terms acquire factors \(\sqrt{c_ec_g}\) and \(\sqrt{(1-c_e)(1-c_g)}\). When \(B_{\rm count}=k=0\), append an independent random phase sign to the count result. This supplies a compatible model for the full calibrated effects whenever (3) is satisfied. The [equatorial compatibility relation](https://arxiv.org/abs/1610.04540) supplies the component parent.

For \(\eta_C=\eta_H=\eta\), zero dark counts and six phases, (4) gives
\[
\eta>\frac{f_6^2}{f_6^2+2/\pi}=0.39444063 .
\]
Phase alone requires \(\eta>\pi f_6^2/2=0.65136574\) under the same ideal single-excitation and optical-loss model. The thresholds are independent of \(p_e\) inside \((0,1)\), although the expected score margin vanishes at the endpoints. For exponential decay the largest margin is at \(T=(\log2)/\Gamma\). These calculations concern a single release and do not transfer directly to a driven steady-state emitter or a lossy background source. Seventy-two independent optimizations over all parent outcomes (one to six phases and twelve count effects per size) agreed with (4) to within \(4.8\times10^{-8}\) in threshold strength. The explicit equatorial parent was also checked on twenty-four setting families.

## 4. Test a proposed selection time with all records

Use a controlled finite release from an emitter to a delayed or stored outgoing mode, then choose the receiver setting after the hold has ended. On the trusted side measure the emitter or its coherently mapped memory. The experiment must maintain independence of the late setting from the preparation and avoid invoking any later signal from the receiver to explain the trusted-side marginal. A photon counter and a phase-sensitive receiver should be calibrated on the same emitted mode. A separate control explicitly dephases the emitter between its ground and excited states before releasing the readout. This should remove the phase score while leaving the energy/count populations unchanged in the ideal model. The condition tests whether the state had become a fixed local quantum state by the end of the hold. A particular account that predicts a click but preserves the joint state does not imply this condition.

For statistical accounting, predeclare positive coefficients \(a_c\), and use \(2\sqrt{uv}\le a_cu+v/a_c\) to define a linear score
\[
W=S-f_n\sum_c(a_c p_{c,e}+a_c^{-1}p_{c,g}).
\]
Every fixed-state model has \(W\le0\). In the unrestricted quantum part, define \(m_e=\min_c a_c,\ m_g=\min_c a_c^{-1}\). Its maximum \(W\) is bounded by the largest eigenvalue \(\Lambda\) of the matrix with diagonal \((-f_n m_e,-f_n m_g)\) and off-diagonal entries equal to one. This follows by maximizing \(2\sqrt{p_ep_g}-f_n(m_ep_e+m_gp_g)\). It gives a lower bound \(W/\Lambda\) on the fraction requiring more than a fixed state in a setting-independent mixture under the stated marginal assumptions.

For equally probable count and phase groups, a single-shot score is \(2ab\) for phase and \(-2f_n a_c\) or \(-2f_n/a_c\) for count, according to the trusted energy result. This has mean \(W\) and a bounded range. A one-sided conditional Hoeffding bound applies with independent random groups and phases, provided the assumed calibration and the single-trial state-model bounds hold given earlier records. If the trial type is chosen within the model before the current settings, the bound also allows memory in the underlying process.

As a concrete design benchmark, choose \(p_e=1/2\), \(\eta_C=\eta_H=0.55\) and dark probability \(0.001\). The phase score is 0.59173 and the right side of (3) is 0.44665. Take the fixed coefficients \(a_{\rm click}=5\) and \(a_{\rm none}=\sqrt{p_{\rm none,g}/p_{\rm none,e}}\) from the design model. These reduce the cost of allowing rare false clicks compared with taking the exact tangent at the target probabilities. The expected linear score is 0.12313. If a 50,000-shot run produced that sample mean, it would bound the unrestricted fraction below by 9.01% at one-sided 99% confidence under those assumptions. This is a prospective sample-size benchmark. It requires the actual phase and count scores for the hardware, and a dephasing control that confirms what a fully selected record would produce.
