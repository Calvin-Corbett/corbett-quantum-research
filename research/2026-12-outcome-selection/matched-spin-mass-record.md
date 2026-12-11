# Can equal mass density hide a spin outcome from gravity?

Two atoms can each stay in their own trap while their spin assignments are in a superposition. A detector that reads spin can distinguish the two assignments. In a spin-independent mechanical trap the total nonrelativistic mass density is the same for both. This gives an exact case where a mass-density monitor has no access to a candidate outcome, even if it can monitor the entire system rather than just its exterior. The published parity scan of separated rubidium atoms lets us put a numerical limit on a compulsory early spin choice.

## Equal density as an operator

After separation, take one atom at \(L\) and one at \(R\), with spin states
\[
|0_{\rm log}\rangle=|\uparrow_L\downarrow_R\rangle,\qquad
|1_{\rm log}\rangle=|\downarrow_L\uparrow_R\rangle .
\]
If both spin assignments share the same motional state space in spin-independent, separated traps, the mass-density operator on this space is
\[
\widehat\mu(\mathbf x)
=I_{\mathrm{spin}}\otimes m\bigl[g(\mathbf x-\widehat{\mathbf x}_L)
+g(\mathbf x-\widehat{\mathbf x}_R)\bigr].
\]
Here \(g\) is the regulator used to define the density. The factorization does not require the positions to be sharp. It assumes the dynamics during the tested hold keep each atom in its own trap, with no spin-controlled motion or exchange. The statement is about the operator and all of its motional fluctuations. Equality of mean densities alone would be weaker. Using one occupied mode at each site already incorporates indistinguishable-particle exchange symmetry.

For a spin spectator over the hold, the interaction of this density with any field acts as the identity on the spin bit, up to independent calibrated spin evolution. This includes a field with memory. A measurement of that field has motional Kraus operators tensored with the spin identity. Starting with the same motional state on both branches gives the same probability for the whole field record for either spin label. The field can disturb or acquire information about motion. It cannot obtain the spin label or erase its relative phase under this factorization. An event law that selects one of the spin labels inside the degenerate density sector needs a further physical coupling or an added rule specifying that label. This extends the repo's [additive mass-record comparison](additive-gravity-detector-records.md) to a matched-density example where the full hold dynamics have the tensor factor, and differs from the frozen-current comparison where transient motion can reveal more. [Current latch comparison](current-latch-gravity.md) · [Trapped-ion memory protected from shared dephasing](https://doi.org/10.1126/science.1057357).

Finite internal energy provides one correction. If the hyperfine energy is represented as a mass defect at the atom, its scale is \(\Delta m=h(6.8347\,\mathrm{GHz})/c^2=5.04\times10^{-41}\,\mathrm{kg}\). Swapping the two spin labels swaps this tiny excess mass between the sites. Taking the point-mass Gaussian-smearing model at \(R_0=4.5\times10^{-10}\,\mathrm m\), the source contrast of point centers \(d=1.57\,\mu\mathrm m\) gives
\[
\Gamma_{\rm defect}=\frac{G(\Delta m)^2}{\hbar}
\left[\frac1{\sqrt\pi R_0}
-\frac{\operatorname{erf}(d/(2R_0))}{d}\right]
\simeq 2.01\times10^{-48}\,\mathrm s^{-1}.
\]
This is a coarse mass-equivalent estimate, using the same normalization as the repo's [free-fall bound](free-fall-gravity-selection-budget.md). The Gaussian-smearing small-scale limit used here comes from [XENONnT](https://doi.org/10.1103/2jm3-4976), and the unperturbed hyperfine scale from [NIST](https://www.nist.gov/pml/special-publication-330/sp-330-appendix-1). Zeeman shifts, trap fields and spin-dependent displacement can add other contrasts. The number concerns the chosen hyperfine mass defect only, and an extended motional wavepacket would reduce the point-center contrast. A law coupled to current, stress or an electromagnetic measurement channel would need its own test.

## What the separated-atom data permit

[Kaufman et al.](https://doi.org/10.1038/nature16073) merged two individual rubidium atoms to generate spin exchange and separated them before the magnetic gradient and parity analyzer. Fig. 3c reports a peak-to-peak parity contrast \(C=0.49(4)\). The supplement gives a one-atom-per-tweezer fraction \(f=0.69(2)\) for those data. To check the numerical contrast, the verifier extracts 25 plotted point centers from the native Fig. 3c raster in [arXiv v2](https://arxiv.org/pdf/1507.05586) and fits an offset and a sinusoid. The recovered contrast is about \(0.49\), with a gradient period about \(3.81\,\mathrm{ms}\). This is a digitization of figure coordinates, not a refit of the underlying shots. The numerical uncertainty used here comes from the paper.

Under the experiment's analysis, same-site failures contribute a gradient-independent offset. Coherences between unequal total spin projections were suppressed before the separated phase analysis. The gradient and local analysis convert the successful anti-aligned off-diagonal entry \(\epsilon\) into the varying parity, with \(C=4f|\epsilon|\). Suppose a fraction \(q\) of the successfully separated pairs had already undergone a complete irreversible choice of the two local spin assignments at the end of separation, before the gradient and parity analysis. Those pairs contribute zero to \(\epsilon\) provided the separated evolution cannot rebuild that coherence. For the remaining subnormalized density matrix positivity gives \(2|\epsilon|\le1-q\). Thus
\[
 q\le 1-\frac{C}{2f}.
\]
The central estimate for this upper bound is \(0.645\). Using the reported errors as Gaussian standard errors and giving \(C\) a one-sided lower limit and \(f\) a one-sided upper limit, each with a 2.5% tail, raises it to about \(0.72\). This is a conservative approximate interval calculation and does not establish how many choices actually occurred. It excludes a compulsory sharp selection on every separated pair under the calibrated analysis assumptions. It cannot time a proposed selection during the earlier exchange, where the interaction itself can rebuild spin coherence, or after the final amplification and readout.

For a future fixed-duration hold, an exchange leakage test can quantify permitted rebuilding. If the norm of the transverse logical Hamiltonian is at most \(\hbar|\Omega(t)|/2\), a definite logical spin assignment can gain at most \(\tfrac12\sin(\min(\int|\Omega|dt,\pi/2))\) coherence. This follows because its Bloch polar angle can change at speed at most \(|\Omega|\), regardless of diagonal gradient terms. An isolated two-phase analysis then replaces the loss coefficient of \(q\) by \(1-\sin(\min(\int|\Omega|dt,\pi/2))\). As an illustration, a 1 Hz upper bound on \(|\Omega|/(2\pi)\) over 10 ms would change the central bound from \(0.645\) to \(0.688\). That exchange bound is a proposed calibration, not a result of the historical experiment.

## Put a detector memory inside the same symmetry

A proposed extension is to copy a source bit coherently into several separated spin pairs. Each pair stores one of the anti-aligned assignments and can be read locally, while keeping both trapped atom occupations fixed. Reverse the copies before the final source phase analysis on the recovery trials. Check the copied labels on separate runs with terminal spin readout. Include a second setting in which a selected tag controls an independently calibrated neutral displacement during the hold and the same spin copies are made. This would compare a readable spin record at matched mass density with the same record plus a designed mass-density contrast. The gates, supporting fields and any uncontrolled optical or electronic records must be included in the calibration; a model based on whole-apparatus density can respond to those. The rubidium data constrain a sharp choice in the separated spin hold. The proposed extension asks when a reversible detector record becomes an irreversible outcome.

**Verification.** Run `python matched_spin_mass_check.py` with NumPy and SciPy. Passing the linked Kaufman v2 PDF also checks the Fig. 3c fit with PyMuPDF.
