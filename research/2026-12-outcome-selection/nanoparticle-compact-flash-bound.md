# Can a mass-dependent flash choose which detector fires?

**Result.** The compact gravitational-flash candidate has two independent limitations. In a prescribed-profile silicon detector model, a charge avalanche inside the same lattice cannot supply an exact first choice if the mass supporting its flashes is present in both outcomes. Even a near-certain choice based on the whole flash record is too slow at the carrier seed. Independently, 95 published sodium-cluster scans bound the rate of any nonnegative smearing of a given finite radius within the same jump law. The rate restriction comes from measured interference. The detector conclusions are conditional predictions of the jump law.

## 1. The candidate event and what makes it conclusive

Use the mass-density jump of [Piccione and Bassi](https://doi.org/10.1088/1361-6382/ae1540), with the compact-support variant studied in [the first-choice note](gravity-flash-first-choice-test.md). A flash at \(x\) acts by \(L_x=\sqrt{\gamma\,\widehat\mu(x)/m_p}\), with \(\int\widehat\mu(x)dx=M I\) for a system of fixed mass. The reference mass \(m_p\) is the proton mass. The nonnegative unit-integral smearing has support in a ball of radius \(R\). Each flash may also give a diagonal feedback phase. For two fixed, diagonal, nonmixing record histories, let \(\mu_j(x,t)\) be the smeared mass profile in history \(j\).

A flash in \(dx\,dt\) multiplies the weight of history \(j\) by \(\mu_j(x,t)\), followed by normalization. For strictly positive prior weights, the only way a finite history can make one weight exactly zero is a mark with zero intensity under that history. For history \(j\), define the exclusive mass by

\[
M_{\mathrm{excl},j}(t)=\int_{\mu_{1-j}(x,t)=0}\mu_j(x,t)\,dx .
\]

The chance of an exact selection by time \(\tau\), conditional on \(j\) in the Poisson-mixture representation, is

\[
1-\exp\left[-\frac{\gamma}{m_p}\int_0^\tau M_{\mathrm{excl},j}(t)\,dt\right].
\]

To obtain this representation, multiply the conditional jump intensities and the no-flash likelihoods in each branch. The law for every measurable record is the sum of the two resulting Poisson laws weighted by the initial Born weights. This is a calculation of record probabilities. The conditional presence and timing of an exact selection follow from the diagonal jump update. Finite total intensity over the interval ensures there are only finitely many marks.

A fixed common background \(b(x,t)\) contributes to both profiles. If \(b>0\) wherever either outcome adds mass, then both profiles have the same positivity set and \(M_{\mathrm{excl},j}=0\). In the idealization of [a silicon avalanche detector](https://pmc.ncbi.nlm.nih.gov/articles/PMC3928900/) with an unchanged lattice and a positive smearing throughout its interior, this condition holds for electronic rearrangements confined to the interior and covered by the smeared lattice. It can fail at a surface, for displaced nuclei, or if other detector components move. A calculation for a particular device needs the actual profiles, including the amplification and readout stages.

### Can repeated weak flashes do the job before the click?

For equal priors write \(P_j\) for the law of the complete flash record up to \(\tau\). With prescribed profiles the intensity is \(r_j=\gamma\mu_j/m_p\). The affinity is \(\int\sqrt{dP_0 dP_1}=e^{-D/2}\), where

\[
D=\frac{\gamma}{m_p}\int_0^\tau dt\int dx\,
       (\sqrt{\mu_0}-\sqrt{\mu_1})^2 .
\]

For one Poisson count of mean \(a\) or \(b\), the affinity sum is \(e^{-(a+b)/2}\sum_{n\ge0}(\sqrt{ab})^n/n!=e^{-(\sqrt a-\sqrt b)^2/2}\). Multiply over cells and pass to the continuous record. By Cauchy-Schwarz, total variation is at most \(\sqrt{1-e^{-D}}\). Even an observer given every exact flash coordinate and time can recover the Born-weighted branch label with probability at most \((1+\sqrt{1-e^{-D}})/2\). Success probability \(0.99\) requires \(D\ge -\log[4(0.01)(0.99)]\simeq3.229\).

The integrand is at most \(|\mu_0-\mu_1|\). Wherever \(b>0\) it is also at most \((\mu_0-\mu_1)^2/(4b)\). If the two idealized histories differ only in the locations of at most \(N(t)\) electrons, the integrated absolute difference is at most \(2m_eN(t)\) by normalization of the smearing. Holes describe differences in electronic occupation. This benchmark does not assign them additional rest mass. The resulting optimistic bound is \(D\le 2\gamma (m_e/m_p)\int_0^\tau N(t)\,dt\). With the conservative \(R=20\) nm rate from `3, 99% discrimination requires about \(4.85\times10^6\) electron-seconds of different trajectories, or \(4.85\times10^{12}\) on average for \(1\,\mu\mathrm{s}\). A single differing electron for \(1\,\mu\mathrm{s}\) gives success probability at most \(0.50000041\). These are mass-only predictions before branch-dependent nuclear motion or external amplification, with no branch mixing and no feedback-induced changes to the prescribed profiles.

## 2. Shape-independent dephasing for a flying particle

For a translating rigid particle of mass \(M\), let \(p_M(x)\) be its normalized smeared mass profile. Write \(f=\sqrt{p_M}\), set \(A=R+a_M\), and assume the unsmeared object is supported in a ball of radius \(a_M\). The overlap at transverse separation \(s>0\) is \(B(s)=\int f(y)f(y+s\hat x)\,dy\). The jump causes decay of center-of-mass coherence at rate \((\gamma M/m_p)(1-B(s))\). A diagonal translation-covariant kick adds a phase inside this overlap. Its real part is bounded above by \(B(s)\), so it cannot weaken the damping bound at a fixed \(M,v\). This argument applies to the one-body transverse model. It assumes the collapse and the feedback leave longitudinal propagation and transmission calibration unchanged.

Disintegrate the integral over transverse lines and the residue \(u\in[0,s)\) of the longitudinal coordinate. At fixed \(u\), the samples \(f(u+ks)\) on the line occupy at most \(n(s)=\lceil 2A/s\rceil\) consecutive slots almost everywhere. Include zero slots if the support has holes. The adjacency matrix of a path with \(n\) vertices and off-diagonal entries \(1/2\) has top eigenvalue \(\cos(\pi/(n+1))\), from the sine eigenvector with zero endpoints. Its quadratic form is the sum of adjacent products. Integrating the corresponding inequality over lines and residues and using \(\int f^2=1\) gives

\[
B(s)\le \cos\!\left[\frac{\pi}{n(s)+1}\right] \quad (0<s<2A),
\qquad B(s)=0 \quad(s\ge 2A).
\]

At \(s=0\), \(B=1\). This bound holds over all admissible shapes. A noncompact kernel, such as a Gaussian with nonzero tails, is outside its scope.

In three equally spaced gratings, the first Talbot harmonic at mass \(M\) and speed \(v\) has the separation history \(s(t)=h\min(t,2T-t)/(Md)\), \(T=L/v\), where \(d\) is grating period and \(L\) the gap. Use \(g_A(s)=1-\cos[\pi/(n(s)+1)]\) inside \(2A\), with \(g_A(0)=0\) and \(g_A(s)=1\) beyond. The resulting minimum dephasing exponent is \(\gamma\mathcal A\), with

\[
\mathcal A(M,v,R)=\frac{M}{m_p}2T\int_0^1
                  g_A\!\left(\frac{hT}{Md}u\right)\,du.
\]

Using \(S_k^{(0)}(M,v)\) for the \(k\)-th optical intensity coefficient and \(w\) for the joint mass and speed weights,

\[
V(\gamma)\le
\frac{2\sum_{M,v}w\,|S_1^{(0)}|e^{-\gamma\mathcal A(M,v,R)}}
     {\sum_{M,v}w\, S_0^{(0)}} .
\]

The triangle inequality matters when different masses or speeds contribute different fringe phases. Using an attenuated sum before taking absolute values can give a spurious exclusion if attenuation removes a cancellation. The zeroth harmonic has zero separation throughout and remains unchanged in this model.

## 3. Apply the bound to measured sodium fringes

[Pedalino et al.](https://doi.org/10.1038/s41586-025-09917-9) observe interference of sodium clusters containing roughly 7,000 atoms. Their [preprint](https://arxiv.org/html/2507.21211) gives a period \(d=133\,\mathrm{nm}\) and speed \(158\pm9\,\mathrm{m\,s^{-1}}\). The [data and author optics calibration](https://doi.org/10.5281/zenodo.17502163) give \(L=0.98375\,\mathrm{m}\), laser powers and the mass scan. The calibrated mass mean here is 171,284 Da. The two flight gaps take \(12.45\,\mathrm{ms}\) at the mean speed and the first-harmonic peak separation at the mean mass is \(109.1\,\mathrm{nm}\). A sphere at \(971\,\mathrm{kg\,m^{-3}}\) gives \(a_M=4.12\,\mathrm{nm}\) at this mass. A different particle shape or support radius requires recalculating the bound. The more massive scan range in the paper is outside this analysis.

The supplied reproduction script checks the ZIP against the published checksum, keeps all 95 listed interference scans with first grating power of at least 1 mW, and fits a fixed-period sinusoid plus intercept to each. It makes a one-sided visibility lower bound by projecting an F confidence ellipsoid onto the first-harmonic amplitude and the intercept, with Bonferroni adjustment across the scans. This gives nominal simultaneous 95% coverage under the fit's independent, equal-variance Gaussian residual model. The scan at central power 15.252 mW gives \(V=0.09754\), lower limit \(0.06271\). At 7.544 mW the fit gives \(V=0.05725\), lower limit \(0.02962\), and unattenuated optical envelope \(0.04452\). The latter scan sets the tightest rate limit at every radius in the table.

For the optics, use the archived mass calibration with its double-charge conversion and transmission window, a Gaussian speed grid, and Fourier quadrature for the Talbot coefficients. The calculation omits the empirical \(0.78\) visibility factor reported in the optical calibration. A check with higher optical quadrature resolution reproduces the rates to the printed precision, up to the last digit. Raising the whole envelope by 25% tests sensitivity to the optical normalization. Allowing two more fitted harmonics weakens the bound further. These checks do not bound all optical systematics, residual correlations, or changes in beam transmission. The comparison is conditional on the stated calibration and model, and is separate from the published [GPSL heating bounds](https://doi.org/10.1088/1361-6382/ae92e5).

| Compact support radius \(R\) | Upper \(\gamma\), nominal optics (\(\mathrm{s^{-1}}\)) | Upper \(\gamma\), 25% larger envelope (\(\mathrm{s^{-1}}\)) | Upper \(\gamma\), 25% larger envelope and three fitted harmonics (\(\mathrm{s^{-1}}\)) |
|---:|---:|---:|---:|
| 5 nm | 0.000209 | 0.000324 | 0.000473 |
| 10 nm | 0.000226 | 0.000350 | 0.000512 |
| 20 nm | 0.000270 | 0.000419 | 0.000611 |
| 40 nm | 0.000442 | 0.000686 | 0.001002 |
| 60 nm | 0.000645 | 0.000999 | 0.001459 |
| 100 nm | 0.001148 | 0.001779 | 0.002600 |
| 200 nm | 0.002952 | 0.004577 | 0.006695 |
| 500 nm | 0.013547 | 0.021020 | 0.030761 |

At \(R=20\,\mathrm{nm}\), the nominal bound implies a total flash rate at most \(46\,\mathrm{s^{-1}}\) for the mean cluster, or a mean interval of at least \(22\,\mathrm{ms}\). With both sensitivity changes it is at most \(104\,\mathrm{s^{-1}}\), or at least \(9.6\,\mathrm{ms}\). For a separate detector with a constant branch profile, reaching 99% probability of exact selection by \(1\,\mu\mathrm{s}\) requires at least \(2.85\times10^{-17}\,\mathrm{kg}\) of exclusive smeared mass in the nominal calculation. The more permissive rate still requires \(1.26\times10^{-17}\,\mathrm{kg}\), about 7.5 billion proton masses. Increasing total detector mass with the same atoms in both configurations does not supply the required exclusive mass.

An experimental discriminator is the [pre-click reference test](failed-avalanche-selection-test.md) with a reversible electronic record and a second setting that moves a calibrated, spatially separate mass. The compact mass-flash model predicts that exact selection tracks the exclusive mass and dwell time of the displaced record. The ordinary carrier signal can be calibrated in both settings, and ordinary record leakage must be measured independently. Losing coherence alone cannot identify a flash or establish that it makes the gravitational field.

### Reproduction

Install Python packages `numpy`, `scipy`, `pandas` and `openpyxl`, then run:

```sh
python nanoparticle_flash_bound.py
python nanoparticle_flash_bound.py --velocity-samples 97 --phase-samples 128 --fit-harmonics 3
```

Use `--archive` for an existing copy of the published ZIP. For the shift integral, splitting at \(s/(2A)=1/n\) makes the integration a staircase sum. The code omits positive terms for \(n>2000\), weakening the inferred dephasing and therefore weakening the rate bound. Independent checks covered 60 shift-matrix eigenvalues, seven piecewise quadratures, and complete two-cell Poisson record sums for overlapping and partially disjoint intensities.
