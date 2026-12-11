# Can collecting the reservoir charge certify that the latch is reversible?

Collecting a transferred charge and recovering the qubit phase are different measurements. I reconstructed the effective electron-mode spectra from eight published Wigner maps. Their leading spectral weights range from 0.0198 to 0.0705 before a positivity correction. I then derived the maximum possible spin contrast consistent with an independently calibrated mixed reservoir mode. The calibration supplies a sharp ceiling and leaves the lower end compatible with zero transfer coherence. A failed echo by itself therefore cannot identify a physical outcome-selection event. [Fletcher et al., Fig. 3 and Methods](https://doi.org/10.1038/s41467-019-13222-1) · [Data](https://doi.org/10.5281/zenodo.3533120).

## A mixed-mode bound

Retain the charge-conserving setup of the [latch echo](charge-latch-reservoir-echo.md). Prepare the bright branch so that its no-transfer probability is $p$. Its no-transfer component and the dark branch share the same calibrated environment state $|a\rangle$. The transferred component is $|L\rangle|\Psi\rangle$, with one reservoir hole and any additional environment retained in $|\Psi\rangle$. Relative to the no-transfer environment, define the coherent amplitude vector $w=(I\otimes\langle a|)|\Psi\rangle$ on the one-hole Hilbert space. A one-hole detector that only measures transferred trials instead calibrates $\rho=\operatorname{Tr}_{E}|\Psi\rangle\langle\Psi|$. If the preparation is mixed, its unobserved degrees can be included in $E$.

For the scaled joint block formed by no transfer and transfer, positivity gives

$$
\begin{pmatrix}1&w^\dagger\\w&\rho\end{pmatrix}\succeq0
\quad\Longleftrightarrow\quad ww^\dagger\preceq\rho.
$$

Represent the coherent collection of hole modes by a contraction $G$ from the input hole space to the receiver. The received charge probability conditional on transfer is $Q=\operatorname{Tr}(G\rho G^\dagger)$. The fringe amplitude on the spin and receiver instead comes from a cross block of norm $\sqrt{p+(1-p)\|Gw\|^2}$. As in the pure-hole case, a decoder can align this vector with the recovered spin branch within a sector of fixed total charge. Its sharp maximum, over all relative coherences compatible with the calibration, is

$$
C_{\max}^2=p+(1-p)\lambda_{\max}(G\rho G^\dagger)
\ \le\ p+(1-p)Q.
$$

To attain the bound, write $w=\sqrt{\rho}\,v$ with $\|v\|\le1$, then choose a leading right singular vector of $G\sqrt{\rho}$. For a rank-one receiver the eigenvalue reduces to its calibrated mode probability. For a receiver that collects every mode, $Q=1$ while the relevant probability is only $\lambda_{\max}(\rho)$. A decoder that retains several modes is still subject to this limit because the coherent block links the transferred subspace to one common no-transfer reference.

Both ends of the compatible range occur with completely coherent evolution of the enlarged apparatus. For $\rho=\sum_j\lambda_j|j\rangle\langle j|$, a possible transferred state is $\sum_j\sqrt{\lambda_j}|j\rangle|b_j\rangle$ with orthogonal $|b_j\rangle$. If the no-transfer environment state is chosen orthogonal to the span of all $|b_j\rangle$, then $w=0$. For a receiver capturing everything, identifying it with $|b_j\rangle$ of the leading eigenmode attains the upper bound. More generally its components in the $b_j$ basis implement the singular-vector construction above. The conditional charge, spectrum and full single-hole density matrix are identical in these cases. Direct joint phase information or access to the additional degrees of freedom is needed to tell them apart.

## Inverting an experimental electronic Wigner map

The Fletcher et al. archive stores eight measured energy–time maps, each with 359 times by 359 energies. I reconstructed the Hermitian kernels by integrating over energy at fixed midpoint time:

$$
\rho(t_1,t_2)=\int W\!\left(E,(t_1+t_2)/2\right)e^{-iE(t_1-t_2)/\hbar}\,dE.
$$

The file maps are in $h^{-1}$. I used piecewise-linear interpolation in both axes. In energy the analytic sinc-squared factor integrates the interpolation basis and suppresses copies produced by a bare discrete energy sum. I normalized the trace of the discretized kernel. Its squared Frobenius norm reproduced the direct Wigner-square integral to within 0.001. The raw inverse has negative eigenvalues, so I also projected each reconstructed operator to the nearest positive trace-one matrix in Frobenius norm. The latter is a diagnostic fit, without an uncertainty model for the detector.

| Archived scan | Wigner-square integral | Raw leading eigenvalue | Leading eigenvalue after positive fit |
|---|---:|---:|---:|
| NPL3DAE7M | 0.0369 | 0.0705 | 0.0697 |
| NPL3DB9CM | 0.0352 | 0.0667 | 0.0658 |
| NPL3DC51M | 0.0296 | 0.0552 | 0.0545 |
| NPL3DD06M | 0.0275 | 0.0553 | 0.0546 |
| NPL3DDBBM | 0.0242 | 0.0463 | 0.0457 |
| NPL3DE70M | 0.0184 | 0.0334 | 0.0328 |
| NPL3DF25M | 0.0134 | 0.0269 | 0.0264 |
| NPL3DFDAM | 0.0095 | 0.0198 | 0.0193 |

These runs reproduce the paper's scale of 0.02–0.07 for the leading weight. Increasing the grid from 1,320 to 1,584 time samples leaves the leading eigenvalues unchanged at the displayed precision. The raw spectra contain summed negative weights of 0.20–0.26 in magnitude. The detector's finite energy and time resolution and the source's technical fluctuations matter for interpretation. The measured states are solitary electrons from a different device. They are an example of effective mixedness and cannot certify a true bound on the deployed latch's reservoir-hole state. [Fletcher et al., Resolution and the quantum limit](https://eprints.whiterose.ac.uk/154333/1/s41467-019-13222-1.pdf).

If 0.070 were the true leading weight of a latch's reservoir excitation, and $p=0.20$, even a perfect unconditioned collector would permit contrast no higher than 0.506. The already-present no-transfer contrast is $\sqrt{0.20}=0.447$. In that regime most of the contrast available with a pure hole is lost by tracing additional degrees of freedom. A calibration intended to isolate a new selector must resolve the conditional phase, rather than treating all detected charges as phase-coherent inputs.

## Keep a record of the drive, then deliberately withhold it

For a positive control, randomly generate $N$ orthogonal reservoir modes at the same $p$, retaining the preparation tag $j$. The time-bin pair of the latch echo gives a concrete $N=2$ implementation. With ideal transport each trial has unit recovery when the tag is used to match the receiver. With the tag withheld, the mode density is the uniform mixture on that span and $C_{\rm blind}^2=p+(1-p)/N$ when all modes are available. This follows directly from averaging the $N$ orthogonal relative amplitudes in the spin cross block. The tag is independent of the spin and can be chosen before the charge transfer. Joint tomography with access to all collected modes can calculate both reductions from the same registered trials. A fixed single-mode receiver instead needs interleaved mode sweeps with identical loading.

If a fixed fraction of test runs undergoes sharp transfer selection before either receiver readout, its effect scales the recovered relative amplitude by a common factor $g$ in this model. Then $C_{\rm tag}^2-p=(1-p)g^2$ and $C_{\rm blind}^2-p=(1-p)g^2/N$. Repeat the calibration at each gate setting and measure false occupation and leakage with separately prepared charge states. This tests whether poor recovery tracks controllable source mixing and supplies an independent baseline for a physical selection hypothesis. Unmeasured technical phase loss can still reduce $g$. The tag and phase recovery experiment remains proposed.

Electrical-current tomography has measured an off-diagonal amplitude between no excitation and an electron–hole pair in a separate conductor. That is precedent for a relative-phase calibration that respects total charge. The latch version would measure the relative amplitude on the joint dot and hole subsystem while retaining the original logical input. [Bisognin et al., Quantum tomography of electrical currents](https://doi.org/10.1038/s41467-019-11369-5).

## Reproduce

Run `python reservoir-mode-coherence.py "Fletcher et al.zip"` with NumPy 2 and SciPy. For a finer kernel grid add `--samples 1584`. The verifier checks the extremal and zero-coherence completions for 96 random mixed states and receiver contractions. [Source archive](https://doi.org/10.5281/zenodo.3533120).
