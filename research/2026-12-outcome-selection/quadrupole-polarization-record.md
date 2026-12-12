# Can a gravitational transition carry an exact branch label?

11 December 2026 · [Redshift and the continuum obstruction](redshift-dark-port.md) · [Finite local receiver](local-field-dark-port.md) · [Numerical checker](quadrupole-polarization-record-check.py)

An internal angular-momentum transition can give gravitational radiation a branch label that survives uncertainty in the position of the emitter. In leading-order quantized weak gravity, take two degenerate quadrupole excitations of opposite angular momentum and a common final ground state. A receiver with access to the direction and both polarizations of the outgoing quantum can give a conclusive label on $5/6$ of emissions with ideal full-sky coverage, while abstaining on the rest. Changing the polarization measurement can instead erase that same label. This is a record mechanism and a test of where an additional irreversible process could act.

## 1. A discrete source label inside a spatial continuum

Take a nonrelativistic, rotationally invariant source with initial orbital states $|l=2,m=\pm2\rangle$ and a common final $|l=0,m=0\rangle$. Ignore spin-dependent splittings and use the leading mass quadrupole coupling to the quantized radiation field. The relevant quadrupole matrix elements are proportional to $e_\pm\otimes e_\pm$, where $e_\pm=(e_x\pm i e_y)/\sqrt2$. They carry equal transition strength. The two prepared branches have the same radial density and energy and differ in rotation sense. A measurement based only on the static density would give the same distribution for both. The emitted quadrupole has angular momentum projection $m=\pm2$ about the centered source axis. [Boughn and Rothman, hydrogen quadrupole transition](https://arxiv.org/abs/gr-qc/0605052).

Let $z=\cos\theta$ for an emission direction and use a helicity frame tied to the meridian, with polarization order $(+2,-2)$. Define

$$
a(z)=\left(\frac{1+z}{2}\right)^2,\qquad b(z)=\left(\frac{1-z}{2}\right)^2,\qquad C=\sqrt{\frac{5}{8\pi}}.
$$

The helicity amplitudes at fixed frequency are

$$
f_+(\theta,\phi)=C e^{2i\phi}(a,b)^T,\qquad
f_-(\theta,\phi)=C e^{-2i\phi}(b,a)^T . \tag{1}
$$

They follow by contracting the quadrupole tensor with the two transverse helicity tensors and then normalizing on the sphere. Equivalently the angular dependence follows from the extremal spin-weighted quadrupole harmonics. Each branch gives the same angular intensity $C^2(a^2+b^2)$. A fixed helicity generally has nonzero response to both branches in a finite cone. [LIGO technical note, explicit spin-weighted harmonics in Appendix D](https://dcc.ligo.org/public/0097/T1200476/003/GW_examples.pdf).

Translating the emitter to $X$ introduces the common phase $e^{-ik\hat n\cdot X}$ into both helicity amplitudes, where $k$ is the radiation wavenumber. In the recoil model this factor acts on the motional state. At a given direction and frequency there is still just one polarization vector for each initial label, multiplied by its corresponding recoil state. This statement also applies to a scalar recoil or spectral amplitude that is common to both helicities. An unknown source position or a finite-width center-of-mass wavefunction can wash out coherence between directions and leave the two polarization lines intact. The calculation uses a calibrated common rest frame at leading nonrelativistic order. Unresolved boosts that rotate these lines are treated below.

There is a useful distinction in the field support. At fixed $k>0$ in the translation-only model, any positive-width normalizable source packet gives a reduced field state with support equal to the closed space of sections parallel to $f_m(\hat n)$ at almost every direction. For a test field vector $v$, orthogonality to this reduced state means that the Fourier transform of the finite sphere measure with angular density $v^\dagger(\hat n)f_m(\hat n)$ vanishes for almost every emitter position with nonzero packet weight. This transform is real-analytic in position, so vanishing on positive measure forces it to vanish everywhere. Uniqueness of the Fourier transform of finite measures then gives $v^\dagger f_m=0$ almost everywhere. The angular space can therefore be completely populated in this sense while retaining an exact dark polarization at each direction. The two supports differ because the angular label lives in the source's internal state, unlike the single continuously varied detuning in the [redshift model](redshift-dark-port.md). [Mityagin, real-analytic zero sets](https://arxiv.org/abs/1512.07276).

## 2. The direction and polarization receiver

For each direction, remove the known overall phases from (1), and write $u_+=(a,b)^T/\sqrt{a^2+b^2}$ and $u_-=(b,a)^T/\sqrt{a^2+b^2}$. Define $s(z)=|\langle u_-,u_+\rangle|=2ab/(a^2+b^2)$. For equal priors a polarization POVM achieves optimal unambiguous discrimination at the measured direction with effects

$$
E_+(z)=\frac{|u_-^\perp\rangle\langle u_-^\perp|}{1+s(z)},\qquad
E_-(z)=\frac{|u_+^\perp\rangle\langle u_+^\perp|}{1+s(z)},\qquad
E_?=I-E_+-E_- .
$$

The wrong label probability is exactly zero in both branches. The conclusive probability conditional on direction is $1-s(z)$. Multiplying by the angular intensity gives $C^2(a-b)^2=C^2z^2$. Thus the conclusive fraction per emitted quantum and the value for a polar cone of half-angle $\theta_0$ are

$$
P_{\rm conclusive}(\mathcal A)=\frac{5}{8\pi}\int_{\mathcal A}\cos^2\theta\,d\Omega,
\qquad P_{\rm cone}=\frac5{12}(1-\cos^3\theta_0),
\qquad P_{4\pi}=\frac56 . \tag{2}
$$

The optimality here is for separate direction and conditional polarization measurements. For a known centered source with no unobserved recoil, an ideal coherent measurement of global angular momentum can distinguish the two orthogonal outgoing modes with unit yield. For a much simpler receiver measuring direction and circular helicity separately, the best full-sky classification guesses the rotation sense from the helicity corrected for hemisphere. It returns a guess on every emission and errs with probability $1/32$. Equation (2) uses a polarization superposition suited to each direction and supplies an inconclusive outcome instead. Keeping the azimuthal direction information also makes the erasure test below possible. [Barnett and Croke, unambiguous state discrimination](https://arxiv.org/abs/0810.1970).

Exact darkness requires polarization analysis before unresolved variations mix the lines. For example, a source boost $\beta$ along the calibrated $z$ axis changes the rest-frame angle to $z'=(z-\beta)/(1-\beta z)$, with no relative helicity rotation in this meridional convention. If the receiver leaves a distribution of boosts unresolved at a recorded direction and frequency, the branch's polarization can become full rank. Two distinct contributing $z'$ at a nonpolar angle are enough. Then no positive polarization effect at that direction and frequency has zero probability for just one branch. For a detector that integrates the line without resolving frequency and uses the nominal-frame POVM, the full-sky wrong-label probability for small boosts with zero mean is

$$
P_{\rm wrong}=\frac5{16}\left(\int_{-1}^1\frac{(1-z^2)^4}{(1+z^2)^2}\,dz\right)\mathbb E[\beta^2]+o(\mathbb E[\beta^2])\simeq0.21903\,\mathbb E[\beta^2] . \tag{3}
$$

This expansion assumes the boost distribution uniformly contracts toward zero. To obtain it, expand the wrong-port amplitude at the nominal angle, use $z'-z=-\beta(1-z^2)+O(\beta^2)$ and the factor $1/(1+s)$ of the POVM, and integrate the squared linear term. The solid-angle aberration Jacobian contributes at higher order. Equation (3) quantifies the difference between an unknown position that shifts the phase and an unknown velocity that changes the conditional polarization. Finite angular bins also require a receiver that applies the angle-dependent analyzer within the bin or calibrates the resulting leakage.

## 3. A rate check and an erasure test

The long-wavelength quadrupole rate for the spin-spectator $3d\to1s$ hydrogen example gives $5.70\times10^{-40}\,\mathrm{s}^{-1}$, consistent with Boughn and Rothman. The allowed $3d\to2p$ electric-dipole decay gives $6.47\times10^7\,\mathrm{s}^{-1}$. In free space that competing channel gives an ideal upper scale of $7.35\times10^{-48}$ conclusive gravitational reports per prepared atom, even with full-sky collection. The checker independently integrates the nonrelativistic hydrogen radial functions for both rates. The comparison uses an isolated atom without engineered suppression of the electric-dipole decay. The emission rate and the output POVM are predictions assuming quantized weak gravity. The calculation does not establish a finite local graviton receiver or an observed single graviton. [Boughn and Rothman, Eq. 2.5](https://arxiv.org/pdf/gr-qc/0605052#page=3) · [Hydrogen Einstein coefficients, Table A1](https://academic.oup.com/view-large/375560502).

In the exponential decay approximation, put $\Gamma_{\rm all}=\Gamma_g+\Gamma_{\rm EM}$ for these two channels. A conclusive registered label $j$ attributed to emission by time $T$ has probability $|\alpha_j|^2P_{\rm conclusive}(\mathcal A)\Gamma_g(1-e^{-\Gamma_{\rm all}T})/\Gamma_{\rm all}$ for input $\sum_j\alpha_j|j\rangle$. The homogeneous rate fixes the distribution of emission times and the exclusive effects give the relative Born weights on conclusive reports. Propagation and collection can delay the actual registration. An event law that instead takes those weights to select one irreversible angular branch at emission supplies an extra collapse assumption. The erasure setting tests that assumption even when the predicted branch frequencies match.

Prepare the internal branches in a balanced superposition correlated with an isolated reference qubit and use a common initial motional state. After a tagged quadrupole emission, record the direction and use one of two polarization measurements. The POVM in (2) can certify the rotation label. For the erasure setting measure $(|+2\rangle\pm|-2\rangle)/\sqrt2$. For each direction, the two branch amplitudes to either eraser result have equal moduli. Their relative phase is $e^{4i\phi}$ for the plus result and $-e^{4i\phi}$ for the minus result, using (1). The recoil state at the recorded direction and frequency is shared under the assumptions above. Applying the corresponding phase correction to the reference therefore restores unit transverse contrast in the ideal joint distribution. Both eraser results can be retained. An independent optical implementation of the polarization states can check the analyzer and correction, with no gravitational emission assumed in that calibration. [Clarke et al., optical implementation of unambiguous polarization discrimination](https://arxiv.org/abs/quant-ph/0007063).

If an irreversible branch choice occurred at emission, the protected reference would already be in one label sector on those trials, and the later polarization measurement and phase correction could not restore its transverse contrast. With a common selection rule for the recorded quadrupole sample, a measured corrected contrast $V$ bounds the fraction of that sample chosen at emission by $1-V$. The two polarization settings consequently test the difference between an available branch record and an already-irreversible event. The natural transition supplies a symmetry-protected carrier for the first. An additional process would have to explain the second and survive this test.

Run `python quadrupole-polarization-record-check.py` with NumPy and SciPy. It independently contracts the spatial tensors, checks the polarization POVM and eraser phases, integrates the angular yield and boost leakage, and reproduces the two hydrogen decay scales from radial matrix elements.
