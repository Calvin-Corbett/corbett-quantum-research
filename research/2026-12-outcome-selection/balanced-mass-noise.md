# Can two balanced masses isolate a gravitational contribution to interference loss?

**Result.** Two counterbalanced detector modules cancel a spatially uniform electric force and uniform gravitational acceleration in the paths being compared. In the Diósi–Penrose model their correlated interference loss falls as \(R^{-5}\), with a sign that reverses as the aligned modules rotate. The signed difference of two decay rates equals twice the signed Newtonian phase rate with a specified phase convention when both use the same kernel. Linear electric noise can be rejected independently by reversing the charge on each module. This tests the source and normalization of the proposed noise. Its signal can still be produced by random phases with no individual outcomes.

## 1. Hold the center of mass fixed locally

Use two coherent mechanical modules, each with one logical bit \(s_i=\pm1\) and two equal spherical beads of mass \(m\). The beads in a module sit at \(+b_{s_i}\mathbf n\) and \(-b_{s_i}\mathbf n\) relative to its center, where \(b_s=a+s\delta/2\) and \(0<\delta<2a\). The module centers are separated by \(R\widehat{\mathbf R}\) and their axes are aligned. Compare a quasi-static hold of length \(t\) followed by coherent reversal. The model assumes any actuator, support, and recoil are included in the branch densities. The two-bead formula applies when the additional branch-dependent moments are negligible or compensated. In the physical control, check the dipole of the complete module, since an omitted recoil can change the predicted distance law.

Both branches have the same mass and mass dipole. Their differing second moment is
\[
 Q_{ab}=\int (\mu_+-\mu_-)(\mathbf x)x_ax_b\,d^3x
       =2m[b_+^2-b_-^2]n_a n_b=4ma\delta\,n_a n_b ,
\tag{1}
\]
using coordinates relative to the module center. The isotropic second moment of a bead cancels in the subtraction. A spatially constant potential and a potential linear in position have no branch-dependent coupling. For two beads of equal charge, the electric dipole is also fixed, so a spatially uniform electric force is phase common even if it varies in time. This is a within-module balance. Two ordinarily translated masses could cancel a uniform force in their differential motion and still carry local branch dipoles. Normal-mode measurements of common and differential forces are established in ion traps, where electric gradients can remain visible. [Spatial noise correlations in ion motion](https://doi.org/10.1103/PhysRevA.96.033409)

## 2. Observe the signed difference of two fringe losses

Let \(f_i=\mu_{i,+}-\mu_{i,-}\) and use the Coulomb inner product defined by the Newton kernel,
\[
 \langle f,g\rangle_K=\iint f(\mathbf x)K(\mathbf x-\mathbf y)
                              g(\mathbf y)\,d^3x\,d^3y .
\]
Use \(K(\mathbf r)=1/|\mathbf r|\) on smooth physical densities. Alternatively fold matching Gaussian smearing into the point-center kernel \(K_\sigma(\mathbf r)=\operatorname{erf}(|\mathbf r|/(2\sigma))/|\mathbf r|\). Write \(S_i=\langle f_i,f_i\rangle_K\) and \(J=\langle f_1,f_2\rangle_K\). In the [repo's Diósi–Penrose convention](gravity-noise-and-one-outcome.md), a density difference \(f\) dephases at \(G\langle f,f\rangle_K/(2\hbar)\). A shared kernel for the coherent gravitational interaction and the noise is a defined version of the model. [Trillo and Navascués](https://doi.org/10.1103/PhysRevD.111.L121101)

Prepare the \((++,--)\) and \((+-,-+)\) coherences in separate interleaved runs, with normalized recovered fringe magnitudes \(C_+\) and \(C_-\), respectively. Their branch-density differences are \(f_1+f_2\) and \(f_1-f_2\). For the specified noise,
\[
 \Gamma_\pm=\frac{G}{2\hbar}(S_1+S_2\pm2J),\qquad
 \log\frac{C_-(t)}{C_+(t)}-\log\frac{C_-(0)}{C_+(0)}
       =(\Gamma_+-\Gamma_-)t=\frac{2GJt}{\hbar}.
\tag{2}
\]
Independent local dephasing with identical settings adds equally to both exponents and cancels in their difference, though it reduces both fringes. The cancellation also works for classical Gaussian force histories in the matched controls when their phase contributions are independent between sites, even if their temporal correlations are long. Measuring the log slope avoids equating zero-hold contrasts.

For matching Newtonian interaction energies \(E_{s_1s_2}=-G\langle\mu_{1,s_1},\mu_{2,s_2}\rangle_K\) define the signed dimensionless energy phase \(\Theta=(E_{++}+E_{--}-E_{+-}-E_{-+})t/\hbar\). Bilinearity gives \(\Theta=-GJt/\hbar\). Single-module energy shifts cancel in this four-energy combination. A simultaneous test of the noise and the force fixes (2) to \(-2\Theta\), independently of how much of \(J\) came from the compensator. This identity is exact when the same kernel and branch densities enter both observables. With different smearings it applies to leading order outside both source extents. Pure coherent Newtonian coupling produces the energy phase while preserving both contrast magnitudes in the fixed-path approximation.

## 3. The recoil removes the inverse-cube term

Write \(c=\mathbf n\cdot\widehat{\mathbf R}\) and \(w=(1,1,-1,-1)\) for offsets \(u=(b_+,-b_+,b_-,-b_-)\). For disjoint compact spheres the exact cross term is
\[
 J=m^2\sum_{j,k=1}^4\frac{w_jw_k}{|R\widehat{\mathbf R}+(u_k-u_j)\mathbf n|}.
\tag{3}
\]
This uses the Newtonian mean-value property for nonoverlapping spherical components, with \(R-2b_+\) greater than a bead diameter as a sufficient condition. For point centers with Gaussian smearing substitute \(K_\sigma\) in (3), which changes the inter-module expression by a term exponentially small in \((R-2b_+)^2/(4\sigma^2)\).

With \(R>2b_+\), expand the inverse distance using the Legendre generating function. The zero zeroth and first moments eliminate multipole orders below four. Inversion symmetry eliminates each odd order. The fourth-order weighted sum is \(6(\sum_j w_j u_j^2)^2\), giving
\[
 J=\frac{96m^2 a^2\delta^2}{R^5}P_4(c)+O(R^{-7}),\qquad
 P_4(c)=\frac{35c^4-30c^2+3}{8}.
\tag{4}
\]
The leading rate difference is positive at \(0^\circ\), negative at \(45^\circ\), and positive at \(90^\circ\). Its leading zeros occur at \(c^2=(15\pm 2\sqrt{30})/35\). Near a zero, use (3) for finite \(R\) because the higher orders can dominate. A model that translates uncompensated masses instead can give an inverse-cube cross term from their dipoles. This is why the support is part of the gravity calculation.

For a finite-distance error bound let \(q=2b_+/R<1\). Express the branch subtraction in each module as an integral of a derivative with respect to its \(b\) over \([b_-,b_+]\). For a Legendre term of order \(\ell\), the two derivatives bound the weighted coefficient by \(4m^2\delta^2\ell(\ell-1)(2b_+)^{\ell-2}\). With \(|P_\ell(c)|\le 1\), summing even terms \(\ell\ge6\) gives a bound on the absolute remainder in (4):
\[
 \left|J-\frac{96m^2a^2\delta^2}{R^5}P_4(c)\right|
 \le \frac{4m^2\delta^2}{R^3}
      \frac{q^4(30-34q^2+12q^4)}{(1-q^2)^3}.
\tag{5}
\]
In particular the error bound retains the quadratic displacement scaling as \(\delta\) tends to zero.

## 4. Reverse charge as a second control

Write the random relative phase in module \(i\) as \(g_i+e_i\xi_i\), with \(e_i=\pm1\) an independently set sign of the calibrated linear electric response. The \(g_i\) contain all charge-even phases, including possible gravity, and \(\xi_i\) represents the charge-linear contribution from a nonuniform electric field. With jointly Gaussian phases the log contrast difference at fixed \(t\) is exactly \(2\operatorname{Cov}(g_1+e_1\xi_1,g_2+e_2\xi_2)\). Average the **four log differences** across independent \(e_1,e_2\) to leave \(2\operatorname{Cov}(g_1,g_2)\). This also cancels mixed electric and charge-even covariance terms without requiring them to be independent. For general noise it is a second-cumulant control, valid to leading order when all applied phases are weak. Interleave the settings and verify that charge reversal leaves the geometry, noise statistics, and even responses matched. Net charge can be prepared down to zero on optically levitated beads. Permanent dipoles and polarizability can remain, so apply controlled electric gradients to calibrate these terms separately. [Levitated charge control](https://arxiv.org/abs/1704.00169) [Permanent dipole measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC9565793/)

For a numerical benchmark use \(m=10^{-14}\) kg per bead, bead radius \(1\,\mu\mathrm m\), \(a=50\,\mu\mathrm m\), \(\delta=10\,\mu\mathrm m\), and \(R=500\,\mu\mathrm m\). With uniform spherical densities and no extra actuator contribution, (3) gives \(\Gamma_+-\Gamma_-=(+1.0783\times10^{-4},-4.0723\times10^{-5},+3.3578\times10^{-5})\,\mathrm{s}^{-1}\) at \(0^\circ,45^\circ,90^\circ\). The mean model decay rate is about \(278.5\,\mathrm{s}^{-1}\). Even with perfect preparation and readout the largest absolute axial fringe difference is about \(1.42\times10^{-7}\) at \(3.59\) ms. This is a calculated benchmark, with no claim that this setup can meet that contrast resolution. In the model the difference is \(2e^{-\bar\Gamma t}\sinh(|\Gamma_+-\Gamma_-|t/2)\) for \(\bar\Gamma=(\Gamma_++\Gamma_-)/2\). This shows why a long hold that magnifies the log ratio does not necessarily improve the measured difference.

## 5. What a match or mismatch would tell us

The sign reversal, distance law, charge test, and calibrated Newtonian phase jointly test a specified gravitational covariance and its magnitude. Other charge-even and spatially correlated noise can remain. A failure of the quantitative relation with ordinary contributions controlled excludes the tested kernel normalization in this geometry. A match establishes compatibility with that gravitational contribution. Equations (1)–(5) also follow from a random gravitational potential with the same covariance and reversible phase kicks. The potential's individual histories never declare a branch. In addition, each of the two measured coherences is within one parity sector, so a parity-only record can leave both intact. To test a permanent full outcome, keep a protected reference and independently capture or reverse the field record, as in the [field erasure test](gravity-record-erasure-test.md) and [additive detector record analysis](additive-gravity-detector-records.md).

Run [the numerical check](balanced_mass_noise_check.py) with Python, NumPy, and SciPy. It verifies 248 cases including the exact kernel, finite-distance bound, Newtonian phase, charge controls with correlated sources, and optimum comparison time. The predicted gravity signal and its measurement remain a proposal.
