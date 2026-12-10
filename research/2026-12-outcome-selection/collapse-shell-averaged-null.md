# Does the gravity pulse from a chosen outcome have negative averaged energy?

**Result.** In Fedida and Kent's weak-field, stationary-packet model, a light ray can miss both source masses and still cross a collapse shell with negative total null energy along the entire ray. This occurs when the chosen outcome increases the mass near the collapse vertex. It persists when the conical shell is smeared over a finite time. A narrow light beam therefore has an outcome-dependent expansion kick in the proposed theory.

## The question left by the gravitational record

Fedida and Kent propose sourcing a local semiclassical metric with the quantum state conditioned on collapses in the causal past. In their two-packet example, a collapse at the origin changes the source density inside its future light cone. The bulk source alone then fails to conserve stress-energy across the cone. The distributional field equations supply a shell on the cone. The preprint finds that its local null energy can be negative and asks whether an averaged null energy condition also fails. The calculation here uses its stationary source and linearized shell equations. The proposal prescribes the gravitational consequences of a choice. It takes the collapse itself as an input. [Fedida and Kent, sections VIII–IX](https://arxiv.org/html/2611.24227v1)

The null integral is taken on a complete flat-background affine generator, as appropriate to the leading weak-field calculation. Let \(x^0=ct\), \(r=|\mathbf x|\) and \(u=x^0-r\). In the preprint's notation the static source jump \(\Delta\rho\) gives
\[
\begin{aligned}
\mu&=-\frac{c^2}{r^2}\left[2\int_0^r s^2\Delta\rho(s\boldsymbol\omega)\,ds+
\Delta_{S^2}\int_0^r (s^2-s^3/r)\Delta\rho(s\boldsymbol\omega)\,ds\right],\\
j^A&=\frac{c^2}{2r^4}D^A\int_0^r s^3\Delta\rho(s\boldsymbol\omega)\,ds,\qquad
p_{\rm shell}=-\frac{c^2 r}{4}\Delta\rho(r\boldsymbol\omega).
\end{aligned}
\]
Here \(\boldsymbol\omega=\mathbf x/r\) and \(\mu,j^A,p_{\rm shell}\) are the shell coefficients, with \(T_{00}^{\rm shell}=(\mu/2)\delta(u)\). The angular Laplacian is that of the unit sphere. These are Eqs. (225)–(227) and (287)–(289) of the preprint. [Fedida and Kent, shell formulas](https://arxiv.org/html/2611.24227v1#S9.SS1.SSS2)

## A complete ray that misses both packets

Use a mass \(M\) with two stationary profiles normalized to one. The near profile is spherical, supported in a ball of radius \(a\) about the collapse vertex. The far profile is in a ball of radius \(a_{\rm far}\) centered at \(D\,\hat{\mathbf z}\). Before the outcome the gravity source has weights \(p,1-p\). When the near outcome is selected the jump is the near profile minus the far profile, multiplied by \(\Delta M=(1-p)M>0\). Pick
\[
a<R<D-a_{\rm far}.
\]
On the sphere of radius \(R\), the near packet has already been fully processed by the shell, while the far packet has not been reached. The radial integrals in the shell formulas are spherical, so their angular derivatives are zero. No bulk source is present on that sphere. It follows that
\[
\mu=-\frac{c^2\Delta M}{2\pi R^2},\qquad j^A=0,\qquad p_{\rm shell}=0.
\]
The singular stress there has the form \((\mu/2)n_\alpha n_\beta\delta(u)\), with \(n_\alpha=(1,-\boldsymbol\omega)\).

Take the complete null line
\[
x^0=R+\lambda,\qquad \mathbf x=(\lambda,R,0),\qquad -\infty<\lambda<\infty.
\]
It passes the near packet at distance \(R\) and the far packet at distance \(\sqrt{R^2+D^2}\), so its bulk null-energy integral is zero. It crosses the future cone exactly once, at \(\lambda=0\). The derivative of \(u=R+\lambda-\sqrt{R^2+\lambda^2}\) there is one. The tangent \(\ell=(1,1,0,0)\) is spatially perpendicular to the shell generator at crossing. Consequently the entire averaged null energy is
\[
\boxed{\displaystyle
{\cal I}=\int_{-\infty}^{\infty}T_{\alpha\beta}\ell^\alpha\ell^\beta\,d\lambda
=-\,\frac{c^2\Delta M}{4\pi R^2}<0 .}
\]
The integral includes the entire null line and the bulk contribution vanishes. If the far outcome is selected, the same ray has \({\cal I}=+c^2pM/(4\pi R^2)\). The Born-weighted mean vanishes in this stationary model. Conditioning on which detector outcome occurred gives the sign.

For the paper's Gaussian profiles, take equal width \(\sigma\), centers separated by \(D=20\sigma\) and \(p=1/2\). On the tangent ray with \(R=5\sigma\), both Gaussian tails make positive bulk contributions. With \(q_\sigma(\mathbf x)\) the normalized Gaussian, the bulk integral is
\[
{\cal I}_{\rm bulk}=\frac{c^2M}{4\pi\sigma^2}
\left[(1+p)e^{-R^2/(2\sigma^2)}
 +(1-p)e^{-(D^2+R^2)/(2\sigma^2)}\right].
\]
It follows by splitting the integration at the cone and integrating the two half lines through the stationary profiles. The shell current is perpendicular to the ray by axial symmetry. The pressure term and the angular correction to \(\mu\) can be obtained by differentiating \(q_\sigma(s\boldsymbol\omega-D\hat{\mathbf z})\). At the equator the angular Laplacian multiplies the far density by \((sD/\sigma^2)^2\). Including those terms and the bulk column gives \({\cal I}=-0.001591376\,c^2M/\sigma^2\), within \(0.011\%\) of the compact-profile value in this geometry. This is a stationary-wavepacket calculation. Long-time spreading or additional sources would have to be included if present along the ray.

## Beam bundle, finite shell width and an observable

For a parallel bundle with \(x^0=q+\lambda,\ \mathbf x=(\lambda,\mathbf b)\) and impact parameter \(b=|\mathbf b|\), the crossing radius is \(r_*=(q^2+b^2)/(2q)\) for \(q>0\). The delta function contributes a Jacobian \(1/(1-\boldsymbol\omega\cdot\hat{\mathbf x})=r_*/q\). Across the same spherical gap,
\[
{\cal I}(b)=-\frac{c^2\Delta M q}{4\pi r_*^3}.
\]
Choose an annulus with \(q=R_1\), \(R_1\le r_*\le R_2\), \(a<R_1<R_2<D-a_{\rm far}\). Its rays all miss both source packets. Since \(b\,db=q\,dr_*\), integrating this null-energy deficit over the transverse impact parameters gives
\[
\int_{\rm annulus}{\cal I}(b)\,d^2 b
=-\frac{c^2\Delta M q^2}{4}\left(\frac1{R_1^2}-\frac1{R_2^2}\right).
\]
This is an integrated null-energy component on the bundle. Any additional source proposed to restore nonnegative averaged null energy on those rays must supply at least that amount with positive sign on the same bundle. The integration surface here is a null bundle.

In the linearized model one can smear the entire conserved source, including the bulk transition and shell, by averaging small positive time shifts of the collapse. Let the shifts in \(x^0\) lie in a compact interval \([0,\delta]\) with a smooth nonnegative weight. For a sufficiently small \(\delta\), all shifted crossings of a chosen ray still lie in the radial gap. The same negative contribution holds for each shifted cone, with \(q\) replaced by \(q-s\). Regularizing the shell this way preserves conservation and yields a finite-width pulse with negative averaged null energy. The sign persists for this finite-width pulse.

A narrow initially parallel light beam provides a geometrical readout. To first order in \(G\) its expansion \(\theta=d\log(\mathrm{area})/d\lambda\) changes by \(-\int R_{\mu\nu}\ell^\mu\ell^\nu d\lambda\). The shear and expansion squared terms enter at higher order for that initial beam. Einstein's equation gives the tangent ray's jump as
\[
\Delta\theta=-\frac{8\pi G}{c^4}{\cal I}
=\frac{2G\Delta M}{c^2R^2}
\]
for the near outcome, and the opposite signed coefficient \(-2GpM/(c^2R^2)\) for the far outcome. A conditional beam-expansion signal can therefore accompany the proposed outcome, even though averaging over unlabelled runs makes that signal vanish. Ordinary vacuum Weyl curvature can change the beam's shear, with no first-order Ricci contribution where the beam crosses no matter. For the illustrative \(M=1\,\mathrm{kg},p=1/2,R=0.1\,\mathrm m\), the predicted conditional kick in this geometry has magnitude \(7.43\times10^{-26}\,\mathrm m^{-1}\). The corresponding laboratory sensitivity remains unestablished. [Ricci and Weyl contributions to optical focusing](https://arxiv.org/abs/1309.6540)

## What this requires of the proposed process

For standard unitary relativistic field theories in flat space the averaged null energy on a complete null line is nonnegative under the hypotheses of the relevant field-theory results. The conditional shell here cannot be modeled just as the expectation of an ordinary stress tensor in a state that obeys those conditions. It needs the extra effective stress of the collapse prescription or a compensating physical source. The corresponding averaged condition at all orders in the curved model remains open. [Hartman, Kundu and Tajdini, averaged null energy](https://arxiv.org/abs/1610.05308) [Faulkner et al., deformed half-spaces](https://arxiv.org/abs/1605.08072)

The [reproduction](collapse_shell_null_energy_check.py) checks 96 affine crossings, 72 Gaussian shell and bulk columns, and 64 bundle and smoothing cases. The predicted optical kick has not been measured for this model.
