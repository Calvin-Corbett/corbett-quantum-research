# Can the first gravitational wave choose between mirror paths?

17 December 2026 · [Closed quadrupole budget](closed-quadrupole-radiation-budget.md) · [Protected-reference erasure](gravity-record-erasure-test.md) · [Two-photon emission eraser](swapped-photon-emission-echo.md)

A conserved source can emit exactly the same leading gravitational radiation on both paths. In the mirror apparatus below, recoil preserves a radiating mass quadrupole shared by both paths. The first path-dependent outgoing mode comes from the smaller mass octupole. A detector that triggers on the first quadrupole quantum would get a time but no path label. Treating that count as a source choice requires an extra physical rule and gives a different protected-reference prediction.

## Build in the recoil that a radiating source needs

Place a mass \(m\) on the \(z\) axis between two counterweights of mass \(M/2\) each, normally at \(\pm b\). Hold the source alternatives labeled \(s=\pm1\). The controlled motion puts the center mass at \(s x(t)\) and the two counterweights at \(\pm b-s(m/M)x(t)\). The center of mass is fixed. The separation stays nonzero for \(|x|(1+m/M)<b\). A compact internal actuator supplies opposite longitudinal forces, with no external momentum input. The model takes these three masses as the leading Newtonian multipole sources, neglects actuator energy contributions at this order, and requires mirror symmetry of the complete apparatus. Motion is slow and the source is small compared with the radiated wavelength. The point masses have \(\mathbf{x}\times\mathbf{v}=0\), so their current quadrupole vanishes.

For collinear masses let \(C_j=\sum_i m_i z_i^j\). The two moments relevant here are

\[
C_{2,s}=Mb^2+m(1+m/M)x^2,
\qquad
C_{3,s}=s\big[m(1-m^2/M^2)x^3-3mb^2x\big].
\]

The STF mass moments are these coefficients times the rank-two and rank-three trace-free powers of the unit axis vector. Spatial inversion exchanges the source alternatives. It makes the leading radiating quadrupole identical on the two paths and changes the sign of the octupole. The recoil weights contribute the term linear in \(x\) in the octupole. Ignoring their motion would miss it. This scope is weak-field radiation with the mass moments of this apparatus. It does not assume that the static field becomes a propagating graviton when a path is held. [Blanchet](https://arxiv.org/abs/1310.1528) · [Belenchia et al.](https://arxiv.org/abs/1807.07015).

## Count common radiation and path-dependent radiation separately

In linearized gravity a prescribed weak source acting on the radiative vacuum displaces the outgoing modes. To mass octupole order, the conditional states are \(|\alpha_2\rangle|+\alpha_3\rangle\) and \(|\alpha_2\rangle|-\alpha_3\rangle\), up to removable source phases. Write \(N_2=\|\alpha_2\|^2\), \(N_3=\|\alpha_3\|^2\) and \(N_\Delta=4N_3\). The odd mode displacement, rather than the total radiated energy, sets the ordinary reduced source coherence. Its magnitude is \(e^{-N_\Delta/2}\). The best balanced exact report from a coherent measurement on all the emitted radiation succeeds with probability \(1-e^{-N_\Delta/2}\). An ordinary quadrupole count has the same time and label probabilities on both paths and supplies zero path information. Counting the occupations of separate multipole modes also misses the sign of a displacement. A phase-sensitive measurement is needed to use the octupole overlap. [Clarke et al., exact two-state discrimination](https://arxiv.org/abs/quant-ph/0007063).

For a quantitative closed trajectory take \(x(t)=x_0 e^{-t^2/(2T^2)}\). Define \(Q=m(1+m/M)x_0^2\), \(X=-3mb^2x_0\), and \(Y=m(1-m^2/M^2)x_0^3\). The leading energy flux terms are \(G\|I_{ij}^{(3)}\|^2/(5c^5)\) and \(G\|I_{ijk}^{(4)}\|^2/(189c^7)\). The rank-two and rank-three STF axis tensors have squared norms \(2/3\) and \(2/5\). With \(\widetilde{C}(\omega)=\int dt\,C(t)e^{i\omega t}\), divide the positive-frequency energy spectrum by \(\hbar\omega\). The Gaussian integrals give

\[
N_2=\frac{16GQ^2}{15\hbar c^5T^4},\qquad
N_\Delta=\frac{16G}{315\hbar c^7T^6}
\left[X^2+\frac{81XY}{8\sqrt3}+27Y^2\right].
\]

The static term in \(C_2\) drops out. For \(m=10^{-14}\,\mathrm{kg}\), \(M=10^{-12}\,\mathrm{kg}\), \(b=50\,\mu\mathrm m\), \(x_0=1\,\mu\mathrm m\), and \(T=1\,\mathrm{ms}\), this gives **\(N_2=2.84\times10^{-59}\)** and **\(N_\Delta=8.30\times10^{-76}\)**. Even collecting the entire model field would permit an exact path label in only about **\(4.15\times10^{-76}\)** of attempts. The shared quadrupole count has a much larger probability in the model, while both probabilities are far below a direct tabletop test. [Mass-multipole flux](https://arxiv.org/pdf/gr-qc/9506080).

## Test the proposal that the very first count makes the path actual

Consider an explicit law that projects the source path at the first radiative count from this apparatus, including common quadrupole counts. If the candidate uses rates proportional to the source weights and conditions on the observed no-count survival, the count likelihood is equal between paths in this mirror setup. The added label then has the initial Born weights. Its later observation would require a source analyzer or an extra physical path record. The emitted shared quadrupole itself has no such label.

Start the source in a Bell state with an isolated reference and unwind the known source motion and phase. If the outgoing field is discarded, ordinary evolution gives Bell fidelity

\[
F_{\rm ord}=\frac{1+e^{-N_\Delta/2}}{2}.
\]

The candidate projects on the fraction \(1-e^{-(N_2+N_3)}\) that have at least one quantum in an ideal complete count of the two multipoles. Those histories are separable across the reference, so the same recovery gives at most

\[
F_{\rm first}\le\frac{1+e^{-(N_2+N_3)}}{2}.
\]

The two predictions respond differently to a controlled common quadrupole displacement which leaves the odd field fixed. In an optical test with a shared coherent output of occupation one and a symmetric pair of weak path-dependent displacements with \(N_\Delta=0.08\), the corresponding figures are **98.04%** and **at most 68.03%**. Vary the shared displacement in the outgoing apparatus, calibrate the odd overlap on held paths, and count the common and odd modes with matched efficiencies in separate read runs. Include a source projection tied to a count as a positive control, and independently bound any extra path records from the control drive. An ordinary emission suppresses coherence only through the field difference. The hypothesis supplies an actual change of source state even when the first emitted mode is shared.

A further ordinary control keeps only the parity of the number of collected octupole quanta. The two odd coherent states differ by the sign \((-1)^n\) at number \(n\), so a source phase correction based on that parity restores the term from the collected field. With a uniform octupole collection efficiency \(\eta\) and the other odd modes in vacuum, the ordinary fidelity becomes \([1+e^{-(1-\eta)N_\Delta/2}]/2\). The shared quadrupole field may still be discarded. This gives perfect ideal recovery at \(\eta=1\) even for a large emitted octupole. The first-count projection ceiling survives parity correction because the projected fraction is separable across the reference.

## Compare radiation at the ramps with gravity during a hold

At constant nonzero \(x\), the static field can differ even though no new quadrupole or octupole radiation is produced. On the positive axis outside all masses, the path potential difference is \(-G\Delta C_3/r^4+O(r^{-6})\). The monopole and the fixed dipole agree, and the even quadrupole cancels from the path difference. This static effect is available to nearby apparatus in principle. It is distinct from the escape of a gravitational quantum.

If a flat hold is lengthened while keeping the opening and closing ramps fixed, each radiative difference spectrum is a sum of a fixed opening spectrum and a delayed closing spectrum. The ordinary occupation from that moment is uniformly bounded by twice the sum of the two separate ramp occupations. For fixed smooth ramps of finite occupation, the cross term tends to zero at long separation. This follows by using the derivative of the moment, which has no support in the static hold, and the oscillatory Fourier integral for the overlap of the two ramps. The cumulative first-count selection premise therefore has no continuing radiative trigger during the hold. A different law with nonzero source-selection rate at fixed static field difference would keep reducing the recovered visibility as the hold is lengthened. Varying hold time at fixed ramps is a control for that distinction, provided ordinary static phase drift and records are calibrated. The phase and count comparisons here are theory and experiment proposals. The graviton numbers are model estimates.

The [checker](mirror_graviton_first_event_check.py) reconstructs the recoil moments, tests the analytic radiation integrals and checks the common-radiation and varying-hold predictions. [Saved check output](results/mirror-graviton-first-event.txt).
