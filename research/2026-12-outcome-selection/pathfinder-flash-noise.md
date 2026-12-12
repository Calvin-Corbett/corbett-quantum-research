# Would a gravity-triggered outcome shake a free-falling test mass?

11 December 2026 · [Common mass and the first flash](flash-background-choice.md) · [Independent calculation](pathfinder-flash-noise-check.py)

I applied the same gravity-trigger model to LISA Pathfinder's test masses. At fixed rate and Gaussian smearing, a variant in which each event identifies its originating particle predicts about 255,000 times more *localization power* than a variant that samples the total smeared density, for the 100 nm comparison here. The two variants give the same gravitational force fluctuations in the fixed mass configuration if the kick depends only on the reported location. These predictions follow from different physical records and show how to test the distinction with mass motion. The flight measurement provides a noise ceiling for the model terms. It does not establish a gravitational trigger.

## 1. Two kinds of motion from the same event

Let $X_1,X_2$ be the coordinates of two test masses $M$ along their line of centers. Let $\mu_C(x)$ be their total collapse-smeared mass density, including any stationary background, and $U_G(x)=-G\int\mu_G(y)/|x-y|\,dy$ the gravitational potential per unit flash-source mass, with the feedback smearing in $\mu_G$. Use prescribed rigid motion, constant mass, and the nonrelativistic impulsive feedback law. The jump operator is diagonal in position, with complex coefficient

$$
L_x=\sqrt{\gamma\mu_C(x)/m_0}\exp[-i m_0 U_G(x)/(\hbar\gamma)] .
$$

This combines the jump and feedback in Piccione and Bassi's model, with $m_0$ a reference mass and $\gamma$ its flash rate. Different spatial smearings for collapse and feedback are allowed. Use $m_0=m_p$ in the comparison. [Piccione and Bassi, jump and field law](https://arxiv.org/html/2502.04996v3) · [Piccione, separate smearings and heating](https://doi.org/10.1088/1361-6382/ae92e5).

For the differential velocity $V=P_2/M-P_1/M$, put $D=(\partial_{X_2}-\partial_{X_1})/M$. The generator adds local variance rate $\int [L_x^\dagger,V][V,L_x]dx=\hbar^2\int |D L_x|^2dx$. This identity comes from subtracting $(\mathcal D^\dagger_L V)V+V(\mathcal D^\dagger_L V)$ from $\mathcal D^\dagger_L(V^2)$. At a fixed configuration and at frequencies well below the inverse kick duration, the one-sided equivalent acceleration spectrum is twice the variance rate. A differentiable complex amplitude $\sqrt\mu e^{i\theta}$ contributes separate positive terms from $D\sqrt\mu$ and $\sqrt\mu D\theta$. Consequently

$$
S_{\Delta a}=A\gamma+B/\gamma,\qquad
A=\frac{\hbar^2}{2m_0}\int\frac{(D\mu_C)^2}{\mu_C}\,dx,\qquad
B=2m_0\int\mu_C(D U_G)^2\,dx . \tag{1}
$$

The $A$ term is the localization disturbance, while the $B$ term is the gravitational kick noise. The published model's noise covariance follows from the same Poisson law. Its force-fluctuation term decreases when events occur more often because the kick is then smaller at fixed mean gravity. These are intrinsic model terms, evaluated in the fixed-configuration approximation. The rest of the instrument noise as well as dynamical response and correlated control channels would be needed for a complete fit to the flight record. [LISA Pathfinder constraints on other collapse models](https://doi.org/10.1103/PhysRevD.95.084054) · [Measuring classical-gravity diffusion](https://arxiv.org/abs/2501.13030).

For an origin-tagged variant, replace $L_x$ by one jump operator for each constituent's smeared density $\mu_i(x)$, with the same location-dependent feedback phase. The aggregate Poisson intensity is unchanged at fixed classical positions. The phase coefficient $B$ is also unchanged. The gradient coefficient changes from $(\sum_iD\mu_i)^2/\sum_i\mu_i$ to $\sum_i(D\mu_i)^2/\mu_i$. Cauchy–Schwarz orders the tagged coefficient above the summed coefficient. Equality requires the same local relative gradient in all contributing densities. In a nearly uniform translating solid, summing erases most gradients in the interior and leaves the exterior boundary. Resolving the particle identities retains the interior gradients. This is the many-body version of the stationary mass masking test. It specifies two different physical jump instruments, since deleting a label after a labelled jump does not turn its detector back-action into the summed-density jump.

Another Cauchy–Schwarz check is $2\sqrt{AB}\ge 2\hbar |\int D\mu_C D U_G\,dx|$. Static common mass drops out of the right side because it does not translate with either mass. With the same smearing for both kernels the right side is the positive Newtonian norm of the differential density derivative multiplied by $2\hbar G$. Adding static mass can transfer disturbance between the two terms of (1) while the product bound still holds. The tagged model obeys the same bound and can have a substantially higher minimum.

## 2. Apply the law to the published flight instrument

The Pathfinder paper gives two quasicubic masses of $1.928\pm0.001$ kg, side $46.000\pm0.005$ mm, and center spacing $376.00\pm0.05$ mm. The published white amplitude is $1.74\pm0.05$ fm s$^{-2}/\sqrt{\rm Hz}$ above 2 mHz. I extracted those values from the paper's instrument description and fitted white-level paragraph. The mission analysis explains the evolution of the high-frequency floor through ordinary residual-gas Brownian noise. I give all of an illustrative $1.84$ fm s$^{-2}/\sqrt{\rm Hz}$ budget to the added model terms without subtracting fitted backgrounds. This is a scale comparison using the central value plus twice its reported uncertainty, with no new statistical confidence claim. [Pathfinder measurement](https://doi.org/10.1103/PhysRevLett.120.061101) · [Published PDF](https://spiral.imperial.ac.uk/server/api/core/bitstreams/0c297075-989b-4fbf-8e7f-b01ec2a2d1c1/content) · [Mission noise analysis](https://doi.org/10.1103/PhysRevD.110.042004).

Treat the test masses as uniform cubes of side $L$ and take the collapse smear to be a Gaussian of standard deviation $r_C=100$ nm. For a cube the smeared profile factors as three one-dimensional blurred top hats. Their transverse integrals give $L^2$. For $r_C\ll L$, each face contributes $C/r_C$ to the remaining one-dimensional information integral, where $C=\int \phi(z)^2/\Phi(z)\,dz=0.903197286$ for the standard Gaussian density $\phi$ and CDF $\Phi$. Integrating the two active faces and the two disjoint cubes gives

$$
A_{\rm sum}\simeq\frac{2\hbar^2 C}{m_0 M L r_C},\qquad
A_{\rm tag}=\frac{\hbar^2}{m_0 M r_C^2}.
$$

The second formula uses independent Gaussian spatial marks centered at each fixed constituent in the rigid mass. Each constituent of mass $m_i$ contributes $m_i/r_C^2$ to the translation information before dividing by $M^2$. The approximations treat the actual quasicubic bodies as uniform and ignore surface imperfections and mirrors or electrodes. An appreciable common density within a smearing distance of either test mass surface would change $A_{\rm sum}$.

For feedback, take smearing scales small compared with the cube sides. For a flash inside either cube, average the Newtonian axial field of a point source over each receiving cube, then subtract the two velocity increments. The calculation includes the self impulse from the same flash. The cube field follows by integrating the derivative of $1/r$ over the axial coordinate and evaluating the remaining two rectangular face integrals. Integrating its differential square over positions in the source cubes gives $B=1.57170\times10^{-41}\ {\rm m^2\,s^{-4}}$. Events outside the two test masses and possible control-path correlations are outside this estimate. If the force rule ignores self impulses and retains only mutual impulses from those marks, the coefficient is $2.88903\times10^{-45}\ {\rm m^2\,s^{-4}}$. That is a separate force rule examined for sensitivity.

| Localization mark | Coefficient $A$ | Rate interval from the two-cube noise budget | Lowest predicted amplitude |
|---|---:|---:|---:|
| Total density at one location | $1.35426\times10^{-33}\ {\rm m^2\,s^{-2}}$ | $4.64\times10^{-12}$ to $2.50\times10^3\ {\rm s^{-1}}$ | $5.40\times10^{-19}\ {\rm m\,s^{-2}/\sqrt{Hz}}$ |
| Particle identity and location | $3.44864\times10^{-28}\ {\rm m^2\,s^{-2}}$ | $4.64\times10^{-12}$ to $9.82\times10^{-3}\ {\rm s^{-1}}$ | $1.21\times10^{-17}\ {\rm m\,s^{-2}/\sqrt{Hz}}$ |

The intervals solve $A\gamma+B/\gamma\le (1.84\times10^{-15})^2\,{\rm m^2\,s^{-4}/Hz}$. They are conditional model scales, with no claim of a best bound on the published GPSL parameter space. Omitting self impulses moves the first row's low-rate edge to $8.53\times10^{-16}\ {\rm s^{-1}}$. Both variants can fit within the budget. Reported ordinary noise, another mass geometry, or interferometric limits at the same parameters are needed to discriminate them in the overlap. [Existing interferometric rate restriction](nanoparticle-compact-flash-bound.md).

## 3. What this means for a first choice

If one identifiable electron carried an entire distinct path record, even an ideal mark which gave the exact branch on its first occurrence could occur at most at rate $\gamma m_e/m_0$. At the upper edge of the tagged benchmark that gives a probability below $5.4\times10^{-12}$ in one microsecond. Finite smearing or ambiguous mark locations only reduce this contribution. Larger masses recruited later in a detector and non-mass interactions are physically different ways to form a record. This bound concerns the isolated electronic seed under the candidate law.

At the low-rate edge for the full impulse calculation, the two Pathfinder masses together would already supply about $1.07\times10^{16}$ model marks per second. Integrating those kicks for a second gives excess kurtosis about $2.1\times10^{-16}$ in the ideal compound-Poisson channel, using the fourth impulse moment divided by the event count and the squared second moment. A smooth noise trace on this timescale therefore gives almost no access to individual triggers. The useful comparison is how the force power and the localization power change under physical changes to where the detector mass sits or how finely an event resolves it.

Run `python pathfinder-flash-noise-check.py pathfinder-freefall.pdf` after saving the linked institutional PDF. The script reads the published fit and geometry, checks the cube field against independent two-dimensional quadrature, repeats the three-dimensional integration at two resolutions, verifies the exact blurred-face integral and reproduces both noise-budget intervals.
