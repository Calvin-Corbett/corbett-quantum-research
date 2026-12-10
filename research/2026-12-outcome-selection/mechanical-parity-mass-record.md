# Can a gravity record select a joint result without exposing its parts?

**Result.** If gravity senses the sum of two independent mass displacements, its Gaussian record can learn their parity only by acquiring information about the individual configurations. In a two-cell control with both within-parity visibilities at \(0.99\), the best additive record gives at most about a \(50.32\%\) chance of guessing the parity. A shared mechanical mode with a parity-dependent equilibrium gives a different prediction. Its record can read the joint result while preserving both within-parity coherences.

## 1. Four mass configurations and a resolved joint result

Let two detector cells have configuration signs \(s_1,s_2\in\{\pm1\}\). The source quantity of interest is \(q=s_1s_2\), the parity. A detector of \(q\) should leave a superposition within each \(q\) sector intact in the ideal test. For example, the parity can be read while an isolated reference remains entangled with the choice between \((+,+)\) and \((-,-)\). Quantum parity meters and their protection of same-parity coherence are established in other systems. The question here is which mass response would supply such a meter in a gravitational model. [Ristè et al. on parity measurement](https://arxiv.org/abs/1306.4002). The [complete-pattern result](additive-gravity-detector-records.md) treated a reader that needs both individual labels. Here the experiment asks for their parity while protecting what remains quantum within it.

Model the field record in calibrated and whitened spatial modes by a Brownian signal, with drift in units of inverse square-root time. Up to a common offset the drift for each of the four configurations has a unique decomposition
\[
 \theta_{s_1,s_2}=s_1u+s_2v+s_1s_2w.
\tag{1}
\]
Here \(u,v\) are the additive responses of the cells and \(w\) is the response to their joint configuration. The components are vectors in the record modes. Everything below needs only their span. A (hypothetical) ideal Gaussian mass monitor whose coupling exactly accounts for the Diósi–Penrose dephasing can identify these vectors by mapping a mass-density difference \(f\) to drift difference \(\Delta\theta\) with \(\|\Delta\theta\|^2/8=G\langle f,f\rangle_{1/r}/(2\hbar)\), using the repo's dephasing convention. An actual force reader may retain only a subset of those field modes and may add noise. This record interpretation is a physical assumption separate from the dephasing formula. [Tilloy and Diósi on the Newtonian measurement-and-feedback model](https://doi.org/10.1103/PhysRevD.96.104045). [Finite spatial resolution of a gravity record](gravity-field-record-resolution.md).

Under constant drift and a hold of duration \(t\), the sufficient statistic \(Y\) is normal with unit covariance and mean \(\sqrt t\,\theta_{s_1,s_2}\). The calibration experiment takes equal priors for \(q=\pm1\), and equal weights for the two configurations within each parity. The experiment can use mixtures for output calibration and coherent reference preparations for the within-parity coherence test. Define \(a_\pm=u\pm v\). The two record laws are Gaussian mixtures with centers \(\sqrt t(\pm w+a_\pm)\) and \(\sqrt t(\pm w-a_\pm)\). The equal-prior best success is \((1+D)/2\), where \(D\) is the total variation between the parity laws.

## 2. Observable bound for additive mass records

If \(w=0\), let \(\phi\) be the centered unit Gaussian. The parity likelihoods are
\[
 \frac{p_\pm(y)}{\phi(y)}=e^{-t\|a_\pm\|^2/2}
                         \cosh(\sqrt t\,a_\pm\cdot y).
\tag{2}
\]
Both parity means are identical. Expanding (2) in \(L^1(\phi)\) gives
\[
 D(t)=t\,\operatorname E\big|
           (u\cdot Y)(v\cdot Y)-u\cdot v\big|+O(t^2)
\tag{3}
\]
for \(Y\) standard normal under the reference law. For orthogonal \(u,v\), the formula holds at all times as
\[
 D(t)=\left[2\Phi(\|u\|\sqrt t)-1\right]
      \left[2\Phi(\|v\|\sqrt t)-1\right].
\tag{4}
\]
Each individual Gaussian channel optimally estimates its own sign, and the odds for the parity factor through the product of their two sign biases.

The two within-parity visibilities of the ideal efficient monitor are the root overlaps of the two sign-flipped calibration record laws within each parity:
\[
 V_\pm=e^{-t\|a_\pm\|^2/2}.
\tag{5}
\]
This expression uses a held pair with no separate phases or loss, and follows by integrating the product of the positive square roots of the likelihoods. Additional dephasing can reduce measured visibility. Discarding some classical marks can only increase the root overlap of the remaining record laws, by Cauchy–Schwarz. Thus the root overlap of the accessible laws is at least the measured visibility, provided the reference test preserves those records and excludes amplitude filtering or selective trial retention. A low visibility alone supplies no evidence that the postulated gravity record exists.

There is a sharp all-time test when the two within-parity visibilities are matched, \(V_+=V_-=V\):
\[
 D(t)\le \left[2\Phi(\sqrt{-\log V})-1\right]^2 .
\tag{6}
\]
For proof, fix the lengths of \(a_+\) and \(a_-\). In (2) the two likelihood ratios are increasing functions of \(|X|\) and \(|Z|\), where \(X,Z\) are standard normals with correlation given by the angle between the vectors. The expected minimum of the two ratios is the integral of their joint exceedance probabilities over the threshold. For any bivariate normal correlation, \(\Pr(|Z|>b\mid X=x)\) is increasing in \(|x|\), because the conditional mean shifts away from zero at fixed conditional variance. Thus \(\Pr(|X|>a,|Z|>b)\) is at least the product of the marginal tail probabilities. The expected minimum is smallest, and \(D\) largest, when the two projection directions are orthogonal. The degenerate limiting directions follow by continuity. When their lengths also match, the orthogonal configuration is equivalent to equal-length orthogonal \(u,v\) in (4), which yields (6). This includes \(V=1\) by continuity. The same upper bound holds when both measured visibilities are at least \(V\), even if the accessible root overlaps differ. For each pair of lengths the worst orientation is orthogonal. In that orientation, shrinking either length is a noisy rescaling of the corresponding coordinate that keeps its baseline Gaussian law fixed, so it cannot increase total variation. At \(V=0.99\), (6) gives \(D\le0.006377\), or about \(50.32\%\) maximum success.

## 3. A shared mechanical response that changes the prediction

If \(w\ne0\), the two record means separate already at leading order, giving
\[
 D(t)=\sqrt{2/\pi}\|w\|\sqrt t+O(t).
\tag{7}
\]
The zero-mean symmetric mixtures contribute only at order \(t\). With \(u=v=0\) one has \(D=2\Phi(\|w\|\sqrt t)-1\) exactly, and \(V_+=V_-=1\). A real finite Gaussian record still gives no exact declaration at any finite time. In the pure parity model, the record does drive the posterior toward a parity eigenvalue with its Born weight in the long hold, subject to the physical assumption that the signal is an actual monitor. It does not discriminate the two configurations within that sector.

For a candidate source of \(w\), use a relative separation coordinate \(x\) in a mechanically closed pair. The center of mass of two equal beads is held fixed. One cell shifts an elastic element's rest coordinate and applies a force, while the other changes its stiffness. A conditional potential is
\[
 U(x;s_1,s_2)=\tfrac12(k+\kappa s_2)(x-\alpha s_1)^2-Fs_1(x-\alpha s_1),
 \qquad k>|\kappa|.
\]
Its stable minimum is \(x=s_1(\alpha+F/(k+\kappa s_2))\). Setting \(\alpha=-Fk/(k^2-\kappa^2)\) cancels the additive equilibrium response and leaves
\[
 x=-\frac{F\kappa}{k^2-\kappa^2}\,s_1s_2.
\tag{8}
\]
Put the beads at \(\pm(a+x)\mathbf n\) with \(a>|x|\). Both configurations have the same mass and mass dipole. If \(x=\eta q\) and each bead has mass \(m\), their difference in the second mass moment along \(\mathbf n\) is \(8ma\eta\). The gravitational signal is quadrupolar, as in the [balanced mass control](balanced-mass-noise.md), but here the joint equilibrium dependence supplies a parity-sensitive source. Including the spring, actuators, supports, and recoil can add a mass response not captured by the bead centers. The two stiffnesses can also leave different widths or transient records even at equal centers. The design requires independent calibration of these contributions and of the complete delivered signal. Equation (8) characterizes the equilibrium positions. The full device still requires a calibrated parity record.

## 4. An outcome-resolved experiment

First calibrate the four force histories, and set the parity reader using held-out runs. Then measure the two within-parity visibilities with a protected reference. A parity success above the additive envelope (6), with the visibilities matched and histories calibrated, shows a joint signal unavailable from the two separate linear mass responses in this Gaussian model. The short-time dependence in (3) and (7) supplies a second comparison. An ordinary engineered readout or an electrical parity signal can also violate the additive envelope, so the putative gravitational signal requires independent coupling and background calibration. Conversely, a phase-noise match to the unconditional detector channel can give visibility loss while supplying no readable parity signal. The joint test targets both a readable outcome and the coherence it should leave intact.

Run [the numerical check](mechanical_parity_mass_record_check.py) with Python, NumPy, and SciPy. It checks 34 cases for the Gaussian parity laws, the sharp equal-visibility envelope, and the mechanical response.
