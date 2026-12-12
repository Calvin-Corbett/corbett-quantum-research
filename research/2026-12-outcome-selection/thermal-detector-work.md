# Can a warm detector make an exact outcome from a finite local trigger?

12 December 2026 · [Local detector echo](finite-region-detector-echo.md) · [Failed avalanche control](failed-avalanche-selection-test.md) · [Numerical checker](thermal-detector-work-check.py)

A detector initially in thermal equilibrium cannot obtain an exact branch label through a bounded local cyclic drive, even with coherent access to the whole detector. The useful physical quantity is the work of applying one branch's detector evolution and undoing the other's. It bounds the label error even as detector size grows. A separate thermal example has zero work, complete loss of source interference, and the same detector state on either branch. An avalanche in a powered metastable detector has additional resources and needs a separate test for actualization.

## 1. Work that measures the difference between the possible records

Consider a binary source whose two branches are preserved by the tested interaction. A finite detector with Hamiltonian $H_D$ starts in $\rho_\beta=e^{-\beta H_D}/Z$, where $\beta=1/(k_B T_D)$ and $T_D>0$. Include in the detector any apparatus whose quantum state is to be used as part of the record. During the observation interval a local source seed or an externally supplied drive makes the detector evolve as $U_j$ on branch $j$. Allow a completely general measurement on the detector after that interval. This is the closed unitary benchmark. It excludes a cold blank register or a loaded metastable element outside the initial Gibbs assumption. Quantum critical detectors can show very rapid loss of source coherence, whereas metastable models use a specially prepared detector to amplify a seed. Here the question is how distinguishable the actual detector outputs can be given its initial state and relative drive. [Quan et al., criticality and Loschmidt echo](https://arxiv.org/abs/quant-ph/0509007) · [Allahverdyan, Balian and Nieuwenhuizen, metastable detector](https://arxiv.org/abs/1107.2138).

Write $\sigma_j=U_j\rho_\beta U_j^\dagger$ and $V_{k^\dagger j}=U_k^\dagger U_j$. Let the work of the relative operation be its mean increase of detector energy in a Gibbs calibration, $W_{k^\dagger j}=\operatorname{tr}(\rho_\beta V_{k^\dagger j}^\dagger H_D V_{k^\dagger j})-\operatorname{tr}(\rho_\beta H_D)$. The two rotations preserve the spectrum of the density matrix. Substituting $\log\rho_\beta=-\beta H_D-\log Z$ gives the exact identity

$$
D(\sigma_j\|\sigma_k)=\beta W_{k^\dagger j}. \tag{1}
$$

These are two different calibration runs. Execute a branch drive and then the inverse of the other, with the initial and final energies referred to the same $H_D$. Read the mean energy increase on stand-alone detector trials. An initial nonselective energy measurement leaves the Gibbs state unchanged and permits two-energy-measurement work statistics. Equation (1) is a Gibbs relative-entropy identity for relative drives; it does not identify this work with the heat dissipated on a clicked detector trial. [Kawai, Parrondo and Van den Broeck, work and relative entropy](https://arxiv.org/abs/cond-mat/0701397) · [An et al., trapped-ion work measurement](https://arxiv.org/abs/1409.4485).

If branch $j$ uses $H_D+V_j(t)$ and the drive vanishes at the initial and final energy checks, then either of the following bounds can be used for that branch's energy change, including the norm of the change under its inverse:

$$
B_j=\min\!\left(\int\|\dot V_j(t)\|\,dt,\ \frac1\hbar\int\|[H_D,V_j(t)]\|\,dt\right). \tag{2}
$$

The first follows by differentiating $U_j^\dagger(t)[H_D+V_j(t)]U_j(t)$, and includes jump variations for sudden quenches. The second differentiates $U_j^\dagger(t)H_DU_j(t)$. The two relative works in (1) are each at most $B_0+B_1$ by conjugation and the triangle inequality. For a static bounded seed held between switch-on and switch-off, the first integral is at most twice its norm, independent of the hold length. For a finite-range interacting detector, the commutator in the second bound only uses terms overlapping the seed. Neither bound grows with the number of detector sites reached later if the seed norm or local commutator bounds are fixed. Extensively driven detectors, fresh coherent ancillas, or a source whose coupling norm grows with volume need separate accounting.

## 2. Turn the work into a label test

For equal branch priors and a binary classifier with mean error $e\le 1/2$, let $s=\beta(W_{0^\dagger1}+W_{1^\dagger0})/2$. Relative entropy decreases under readout. Joint convexity applied to the two classical label distributions and their exchanged labels then gives

$$
(1-2e)\log\!\frac{1-e}{e}\le s . \tag{3}
$$

For the convexity step, if the two conditional errors are $e_0,e_1$, average the output distribution under branch 0 with the label-flipped distribution under branch 1, giving $(1-e,e)$. The opposite average gives $(e,1-e)$. The relative entropy of these binary distributions gives the left side. This argument permits a receiver that reads the entire detector coherently. The bound is sharp as a function of the mean relative work: a Gibbs qubit and a branch-controlled energy-level swap make the two thermal populations reverse, and energy readout attains (3). For example a mean relative work of one $k_BT_D$ still gives a minimum possible average error of about 17.6 percent.

Allowing inconclusive results does not permit an exact conclusive mark at finite work either. If a flag has probability $p>0$ on branch $j$ and false-label probability $f$ on branch $k$, binary data processing yields $D_{\rm Bern}(p\|f)\le\beta W_{k^\dagger j}$. The false probability satisfies

$$
f\ \ge\ \exp\!\left[-\frac{\beta W_{k^\dagger j}+h_2(p)}p\right],\qquad
h_2(p)=-p\log p-(1-p)\log(1-p) . \tag{4}
$$

The bound survives a sequence of growing thermal detectors when the work has a uniform finite bound and the wanted flag rate stays positive, even if one uses a different collective measurement at each size. Thus changing to a thermodynamic-limit record cannot bypass the work constraint for this class of local seeds. This conclusion is about a readable record of the branch from the specified equilibrium detector. A pure ready state can instead have empty flag sectors, and a non-equilibrium detector carries resources the proof does not bound. For a known mixture with Gibbs contamination weight $\epsilon$, any average classification error is at least $\epsilon$ times the Gibbs error floor from (3), given the same branch unitary operations.

## 3. Loss of coherence with no branch information

Use an interacting Ising detector with $H_D=-J\sum_i Z_i Z_{i+1}$, no symmetry-breaking field, and thermal initial state. Take $U_0$ to be its free evolution and add a seed term $g Z_1$ during the hold on branch 1. Since the seed commutes with $H_D$, both branch detector states are exactly $\rho_\beta$ and both work calibrations give zero. Spin-flip symmetry gives $\operatorname{tr}(\rho_\beta Z_1)=0$. The source's off-diagonal element is multiplied by $\operatorname{tr}(\rho_\beta e^{-igtZ_1/\hbar})=\cos(gt/\hbar)$. It vanishes at $t=\pi\hbar/(2g)$ despite identical detector states and chance-level label inference. Reversing the relative phase operation restores the source coherence exactly. In a larger array, both equilibrium correlations and full fringe loss in this example can coexist with the absence of any accessible record from the specified detector. A purifying register, if prepared and available, changes the setup.

For a quantitative control with nonzero work, use a thermal motional oscillator. On branch 0 leave it alone and on branch 1 displace it by $\alpha$. Both relative works are $\hbar\omega|\alpha|^2$; the unreversed source contrast is $\exp[-(\bar n+1/2)|\alpha|^2]$. An et al. measured a thermal motional occupation $\bar n=0.157$ in a trapped-ion work experiment, which fixes $\beta\hbar\omega=\log(1+1/\bar n)$ for the corresponding effective oscillator. Choosing $|\alpha|=1$ gives a relative-work error floor of 8.34 percent, an unreversed contrast of 0.518, and an ordinary optimal quadrature classifier error of 19.15 percent. These are predictions for a proposed controlled displacement experiment at their temperature scale. The referenced experiment supplies the thermal and work-measurement precedent, not an avalanche or collapse observation. [An et al., Fig. 2 and work protocol](https://arxiv.org/abs/1409.4485).

## 4. Use the relative work and protected-reference echo together

Prepare the source entangled with an isolated reference qubit. Calibrate the two detector-only work sequences and the label distributions on known source branches. Use a separate phase-only setting of the kind in Section 3 to check that the ordinary echo can restore interference even when the unreversed coherence vanishes. On the test runs apply the controlled inverse that returns the detector to ready before reading a pointer. Local or global echo implementations must account for which apparatus degrees of freedom are included. Under the reversible benchmark the initial Bell state returns. A candidate that actually projected the source branch before the inverse leaves its protected reference in a single label sector on those runs. A measured Bell fidelity $F_{\rm echo}$ gives the bound $q\le2(1-F_{\rm echo})$ on their fraction. Work calibration constrains what branch information a thermal detector can carry. The echo constrains whether the branch had already become irreversible. Neither an observed work increment nor a vanished unreversed fringe supplies a stochastic rule for which branch was realized.

For gravity, a finite-norm branch-dependent seed acting only through a closed equilibrium detector faces the same work and label bounds. A powered avalanche, an external nonthermal radiation record, or an objective jump is outside that detector model and requires its own calibrated coupling and timing law. An observed exact report in the idealized thermal experiment would need an assumption to fail, and distinguishing a missing detector resource from an irreversible event requires both controls.

Run `python thermal-detector-work-check.py 1409.4485.pdf` with NumPy, SciPy and PyMuPDF. It checks the relative-entropy identity, sharp binary error bound, finite local work estimates and the phase-only control in interacting spin arrays, and reads the oscillator calibration from the source PDF.
