# Can nearby ordinary matter stop a gravity-triggered choice?

11 December 2026 · [First gravitational event model](gravity-flash-first-choice-test.md) · [Independent checker](flash-background-clock-check.py)

In the Poissonian gravity model where an event samples the **total** smeared mass density, matter common to both detector branches creates extra events. The same matter can slow localization, and if its smeared support covers the moving mass, no finite list of event locations gives an exact result. The model can thus produce more fluctuating gravity while supplying less evidence of an outcome. An alternative in which events identify their particle of origin gives a different answer. This is a test of the proposed physical event law and what its location records.

## 1. What an added mass does to the first event

Take two transported, noninterchanging detector branches with equal moving mass $m$, density profiles $\mu_+(x),\mu_-(x)$, and static matter $b(x)$ identical in both. Work in the prescribed path approximation, with diagonal gravitational feedback and negligible probe back-action during this test. The gravitational Poissonian spontaneous localization model uses a jump proportional to the operator square root of the total smeared mass density. Thus the location intensity in a pure branch calibration is $\kappa[b(x)+\mu_\pm(x)]$, where $\kappa=\gamma/m_0$, $\gamma$ is the rate for reference mass $m_0$, and the event map multiplies each branch by the square root of its own intensity and its feedback phase. The branch weights in a superposition are updated by these point-process likelihoods. The law of the location record is a Born-weighted mixture of the two calibrated laws, a probability calculation that leaves the question of actual initial branch status open. This is the fixed-branch reduction of Piccione and Bassi's model. [Piccione and Bassi, Eqs. 6 and 10–11](https://arxiv.org/html/2502.04996v3).

As long as there are finitely many events on bounded intervals, a finite record can assign exact zero weight only through an event of zero intensity under one branch. The no-event propagator has nonzero norm, and any mark with two positive intensities multiplies both amplitudes by nonzero factors. Under the $+$ calibration the first exact report is the first event in $\{x:b(x)+\mu_-(x)=0\}$. Its cumulative rate over a time-dependent hold is the integral of $\kappa\mu_+$ over that region at each time. The same holds with the signs exchanged. If $b>0$ on the support of $\mu_++\mu_-$, both exact-report rates vanish. If $\mu_\pm$ have disjoint support and $b=0$ there, a first event from the moving mass picks an exact branch at rate $\kappa m$. Matter whose smeared support lies outside both branches adds events without affecting their discrimination. The conclusion is for exact assignment by locations, and Gaussian smearing already has zero exact-choice rate at finite time even in the isolated case. [Finite-resolution flash analysis](finite-resolution-mass-flash.md).

The event maps also fix a bare coherence decay, before the feedback phases are included.

$$
\Gamma_b=\frac{\kappa}{2}\int [\sqrt{b+\mu_+}-\sqrt{b+\mu_-}]^2\,dx. \tag{1}
$$

Increasing $b$ reduces the integrand wherever the branches differ. This differs from a linear mass-density monitoring model, where adding a common deterministic density displaces the mean reading and leaves the density difference unchanged. A model that first selects an identified particle and records its identity alongside its location gives another control. If the spectator and target labels are available, spectator events can be ignored without reducing the target's intrinsic localization rate. The controls distinguish what the physical mark contains and how the summed mass enters the instrument. [Tilloy and Diósi, continuous mass-density monitoring](https://doi.org/10.1103/PhysRevD.93.024026).

## 2. Optimal masking for a fixed added mass

For any given pair of equal-mass profiles let $D=\tfrac12\int|\mu_+-\mu_-|\,dx$. If the added mass is $B=\int b\,dx$, the sum and difference of the two square roots, together with Cauchy–Schwarz, give

$$
\Gamma_b\ge \kappa[(m+B)-\sqrt{(m+B)^2-D^2}]. \tag{2}
$$

Indeed $2D$ is the integral of the absolute difference of the two total densities, and the squared norm of the difference of their roots is $2\Gamma_b/\kappa$. The squared norm of the sum of their roots is $4(m+B)-2\Gamma_b/\kappa$. The product bounds $(2D)^2$ and gives (2). For disjoint profiles $D=m$ and the optimal placement is $b=B(\mu_++\mu_-)/(2m)$. Both branches then have the same fractional mass contrast at every informative point, so Cauchy–Schwarz is saturated.

With overlap, a spatially tailored addition may be needed. The exact optimum over unconstrained nonnegative $b$ has

$$
b_*(x)=\tfrac12\left[\frac{|\mu_+(x)-\mu_-(x)|}{d_*}-\mu_+(x)-\mu_-(x)\right]_+,
$$

where $d_*$ makes its integral $B$ when $B>0$ and the profiles differ. The pointwise integrand in (1) is convex in $b$ and its derivative for positive intensities depends only on $|\mu_+-\mu_-|/(2b+\mu_++\mu_-)$. A single multiplier for the mass budget fixes that ratio where $b_*>0$. Where no mass is added, the one-sided derivative gives the complementary inequality. This extremum is a lower bound on what any physical geometry can do, since a laboratory $b$ must itself come from nonnegative ordinary mass convolved with the same smear.

## 3. A timed lottery with more flashes and a slower result

Take two disjoint cells with equal volumes. Both have spectator mass $\beta m$, and only the occupied branch has the additional $m$. The mark locations within a cell are exchangeable. Set $a=\kappa m$. In branch $+$ the two count rates in units of inverse time are $a(1+\beta)$ and $a\beta$, reversed in the other branch. The phase-free localization rate and total event rate obey

$$
\frac{\Gamma_b}{a}=(\sqrt{1+\beta}-\sqrt\beta)^2,
\qquad \frac{\lambda_{\rm event}}a=1+2\beta . \tag{3}
$$

At $\beta>0$, starting from equal weights, each count moves the log odds by $\pm\ell$, where $\ell=\log(1+1/\beta)$. Between counts the equal total rates give zero log-odds drift. For a target error $\delta<1/2$, latch at the first count difference of magnitude $k=\lceil\log[(1-\delta)/\delta]/\ell\rceil$. The actual calibration error under either branch is $\delta_k=1/(1+e^{k\ell})$. Conditional on the $+$ preparation, the stopped count difference has mean $k(1-2\delta_k)$ and drift $a$, giving the mean wait $k(1-2\delta_k)/a$. For the full time law, put $u=a(1+\beta)$ and $v=a\beta$. Solving the absorbing birth–death recurrence gives the transform

$$
\mathbb E[e^{-sT}]=\frac{\cosh(k\ell/2)}{\cosh[k\operatorname{arcosh}((s+u+v)/(2\sqrt{uv}))]}.
$$

The recurrence is $(s+u+v)F_j=uF_{j+1}+vF_{j-1}$ with $F_{\pm k}=1$. Substitution $F_j=(v/u)^{j/2}G_j$ gives the stated center value. The same wait holds in the other branch by reflection. As $\beta$ grows, the jump size tends to zero. On time $at/\beta$, the calibrated log odds have unit drift magnitude and variance rate two, giving the continuously monitored limit and the corresponding logarithmic confidence cost. At $\beta=0$ the first event in either cell instead gives an exact assignment at rate $a$.

With $\beta=1$, the calibrated probe counts events three times as often overall, the bare localization rate is 0.17157 of its isolated value and a 99%-confidence latch takes $6.89/a$ on average. With $\beta=10$, the corresponding values are 21, 0.02382 and $48.09/a$. These are consequences of the specified process, with ideal access to the cell marks.

## 4. The force signal and the outcome can go in opposite directions

In the gravity extension of the same event model, let a remote phase probe see a kick $+\theta$ for a mark in the first cell and $-\theta$ in the second. This is the narrow symmetric geometry approximation with fixed differential kick per mark. Branch $+$ then produces a complex probe multiplier

$$
\exp\{t[u(e^{i\theta}-1)+v(e^{-i\theta}-1)]\}.
$$

The mean unwrapped phase rate is $a\theta$ and the interferometric phase rate is $a\sin\theta$, both independent of the matched added mass. The probe attenuation rate is $a(1+2\beta)(1-\cos\theta)$ and its unwrapped phase noise variance rate is $a(1+2\beta)\theta^2$. Both increase with the common mass. In this same calculation the source's location discrimination and bare coherence decay get weaker as in (3). The growth of the remote field fluctuations therefore cannot be used as a measure of faster source choice. [Piccione and Bassi, gravitational impulses and field fluctuations](https://arxiv.org/html/2502.04996v3#S3.SS1).

The added gravitational feedback can change source visibility even though it leaves the location likelihood unchanged. If its diagonal relative phase per source-cell mark is $\pm\varphi$, the aggregate source attenuation in the same two-cell idealization is $a[1+2\beta-2\sqrt{\beta(1+\beta)}\cos\varphi]$. For $0<|\varphi|<\pi/2$ this has its minimum at $\beta=(1/|\sin\varphi|-1)/2$, where the ratio to $a$ is $|\sin\varphi|$. Thus even the sign of a change in total source visibility can depend on which physical component is calibrated. A matched test needs separate calibration of the differential impulse and the amount of readable branch information or a phase correction. Recoil, motion out of the two tracked branches and leakage require additional apparatus modeling. [Piccione, distinct localization and feedback smearings](https://doi.org/10.1088/1361-6382/ae92e5).

## 5. Published grating geometry and a control for exact support

Compact smearing allows the overlap test without the target touching any added solid. Consider a point target centered in a slit of width $w$ in a plate of thickness $t$, with a uniform ball smear of radius $R$ for all particles. Take two well-separated, equivalent slits so the moving supports are disjoint. Smeared background is positive at a putative event location if an open ball of radius $R$ there intersects a solid rib. At the grating midplane the most distant possible event points in the target's support are its upper and lower axial tips. The maximum distance to a rib is $\sqrt{(w/2)^2+(R-t/2)_+^2}$, since moving away from the slit center reduces the lateral distance, and the tips maximize the vertical distance. If $t<2R$, the background therefore covers the entire support up to measure-zero boundaries when $R\ge(w^2+t^2)/(4t)$.

Juffmann and colleagues reported matter-wave diffraction through 50 and 75 nm slits in 10 nm silicon nitride membranes with 100 nm pitch. Using their dimensions and the illustrative compact radius $R=100$ nm, the two critical radii are 65 nm and 143.125 nm. For a centered point at the midplane, the narrow case has zero rate of exact localization by location. In the wide case the small uncovered caps occupy $1.4346\times10^{-4}$ of the isolated support volume. I obtained this fraction by integrating the uncovered circular segments of the compact target sphere against the known rib geometry. At 150 m/s, the narrow grating's fully covered portion lasts only about 24 ps around the midplane in this idealized trajectory. The published work measured interference and did not run the prescribed two-slit hold, control smear radius, or measure gravitational flash counts. The geometry gives a quantitative support benchmark, and the short transit is far too brief for a sensitive single-molecule test of the proposed timing law. [Juffmann et al., molecular interference](https://doi.org/10.1038/nnano.2012.34) · [Methods PDF](https://arxiv.org/pdf/1402.1867v1).

The matched test would vary the amount of stationary mass inside the two branches' smearing volumes while holding their moving mass profiles fixed, then compare onset and calibrated noise with the spectator outside the active regions. The difference between a mass-summed mark and an origin-labelled mark persists even if the average differential Newtonian phase is the same. A fundamental law of outcome selection must specify which of these marks nature makes and why one mark occurs. The calculation gives concrete conditions under which the first gravitational mark of the summed-density model can, or cannot, be the first exact detector choice.

With the linked Methods PDF saved locally, run `python flash-background-clock-check.py 1402.1867v1.pdf` using NumPy, SciPy and PyMuPDF. The script cross-checks the optimal masking profile against 32 numerical minimizations, solves the transient generator independently for six backgrounds, tests the diagonal feedback minimum and reconstructs the slit inputs from the PDF.
