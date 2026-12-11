# Can random magnetic rotations explain the jumps made during spin readout?

Vaartjes et al. read an eight-level antimony nuclear spin by temporarily removing an electron. The outgoing electron makes a real current blip. Removing it also changes the nuclear Hamiltonian. I used the published transition counts to test whether randomly rotating the spin could explain what happens during readout. In the two outermost states combined there are 84 one-step and 77 two-step jumps, with no three-step jumps. A mixture of ordinary magnetic rotations matching those two rates would require about 39 three-step jumps in the same exposure. This is a mismatch for the displayed, filtered transition rates. A direct coupling that changes the nuclear level by two steps can explain the main excess. [Vaartjes et al., Fig. 2](https://doi.org/10.1103/jtn1-wzyl) · [Archived analysis](https://doi.org/10.5281/zenodo.18522131)

## A constraint that includes rare large rotations

A Hamiltonian linear in the spin operators, $\mathbf B(t)\cdot\mathbf I$, gives a spin rotation for any magnetic field history during a single run. Products of such rotations are rotations even when their axes change. For $I=7/2$, an initial extremal state is a symmetric product of seven aligned spin-half states. A rotation through polar angle $\theta$ gives a binomial number of reversed constituents, with $u=\sin^2(\theta/2)$. Since the symmetric subspace has one state at each magnetic quantum number, this is also the probability distribution of the net number $k$ of level steps from that extremal state. Averaging over arbitrary angles gives

$$
p_k=\binom7k\mathbb E[u^k(1-u)^{7-k}].
$$

In particular $\mathbb E[u^2(1-u)^5]^2\le\mathbb E[u(1-u)^6]\mathbb E[u^3(1-u)^4]$ by Cauchy–Schwarz, and

$$
p_3\ge\frac{5}{9}\frac{p_2^2}{p_1}.
$$

This is sharp for a fixed nonzero rotation probability $u$ with an optional probability mass at $u=0$. It holds for rare strong pulses as well as weak Gaussian or colored fields. It applies to a mixture of spin rotations between two calibrated $I_z$ measurements. In the device the prepared and read states are dressed eigenstates labeled by their dominant $m$. The correction from those labels to ideal $I_z$ statistics must be included in a precision test. Unconditioned dephasing in $I_z$ is itself an average of $z$ rotations and can be included if its choice is independent of the state. Preparing or filtering records by their outcome, nonlinear nuclear couplings, and changes introduced by the transition estimator can alter the visible statistics.

The saved Fig. 2 notebook prints 495,008 ordered transitions from the readout traces after a five-sample latching filter. I normalized the raw counts by the total for the initial label. The archived `transition_matrix_meas.npy` uses a column-broadcast divisor, which instead divides by the total for the index of the final label. For the displayed percent matrix that gives row totals from 99.9593% to 100.0759%. The correction leaves the diagonal entries unchanged and makes the off-diagonal probabilities conditional on the initial state. [Archived notebook and saved matrix](https://doi.org/10.5281/zenodo.18522131)

| Starting label | Transitions | One step | Two steps | Three steps | Three-step expectation required by the measured one- and two-step rates |
|:---|---:|---:|---:|---:|---:|
| $-7/2$ | 59,244 | 36 | 37 | 0 | 21.13 |
| $+7/2$ | 59,539 | 48 | 40 | 0 | 18.52 |
| Pooled exterior labels | 118,783 | 84 | 77 | 0 | 39.21 |

For the pooled calculation the inequality would cease to rule out a rotation fit if the one-step rate were raised by 0.01560 percentage points, the two-step rate lowered by the same amount, and the three-step rate raised by that amount. This small scale makes calibration important. The archived count matrix alone gives no per-transition systematic allowance at that level. Neighboring labels share samples and depend on the latching filter, so the counts do not give an independent-trial confidence level. The 43-second trace in Fig. 2 is a sequence of finite readout cycles, and the inferred jumps cannot be assigned to an individual electron departure in that trace. The authors separately report an average of 4.47 tunnel events per QND cycle. [Vaartjes et al., Fig. 2 and Supplemental Fig. S4](https://arxiv.org/abs/2511.10978)

## What interaction can make a two-step jump?

With the electron present the nuclear eigenstates include hyperfine terms. Once it leaves, the quadrupole coupling plays a larger role. A term proportional to $I_+^2+I_-^2$ directly mixes levels two steps apart. With $k=m+7/2$ the squared upward matrix element is $(7-k)(6-k)(k+1)(k+2)$. A linear raising term has squared element $(7-k)(k+1)$ and couples only adjacent levels at first order. The authors model the readout disturbance through the overlap of nuclear eigenstates before and after ionization. Independent experiments have already driven coherent two-step transitions electrically in this donor. [Vaartjes et al., coupled and ionized eigenstates](https://doi.org/10.1103/jtn1-wzyl) · [Electrical control of $^{123}$Sb](https://doi.org/10.1038/s41586-020-2057-7)

For a compact rate comparison, build two symmetric jump generators with those squared matrix elements and zero row sums, then fit their matrix exponential to the archived counts. The fitted dipole and quadrupole coefficients are $6.64\times10^{-5}$ and $7.04\times10^{-6}$ per displayed interval. These are phenomenological coefficients, with matrix elements factored out. Together they predict 697 one-step and 888 two-step jumps against 690 and 865 observed. A fit with only adjacent jumps predicts 3.51 two-step jumps even while overpredicting adjacent jumps at 2,471. The two-channel fit still underpredicts jumps beyond two levels. It checks the order of the observed disturbance and does not replace the paper's hyperfine and ionization model.

## Keep the blip and test what it did to the state

Use two nuclear states two levels apart and prepare an entangled reference before the electron is removed. For this comparison drive both nuclear alternatives to the same electron readout setting, so the current blip can be generated by either input. Calibrate both tunneling probabilities and any branch information in the emitted charge carrier. Hold the donor ionized for a recorded interval $t$. In an isolated pair, approximate the changed Hamiltonian by $H/\hbar=\Delta Z/2+gX$. A bare pulse gives

$$
P_{\rm flip}(t)=\frac{g^2}{\Omega^2}\sin^2(\Omega t),
\qquad\Omega=\sqrt{(\Delta/2)^2+g^2}.
$$

An exponential, unrecorded dwell of mean $\tau$ instead gives $2g^2\tau^2/(1+4\Omega^2\tau^2)$. To check whether the blip left a recoverable phase, calibrate the two-level Hamiltonian and apply its inverse over a matched interval. In the static two-level approximation, a $Y$ swap conjugates $H$ into $-H$, allowing a matched echo. Coherent electrical rotations on selected two-step pairs are an available control, with leakage and switching transients to be calibrated. [Coherent rotations on the antimony qudit](https://doi.org/10.1038/s41467-024-45368-y)

The current record stays available to the detector. If the phase loss came from the coherent change of Hamiltonian, conditioning on dwell and reversing it can restore the reference coherence. If a sharp choice of the nuclear state had already destroyed that coherence on a fraction $q$ of the accepted events, local reversal could contribute Bell overlap at most $1/2$ on that fraction. The corrected overlap then bounds $q\le2(1-F_{\rm Bell})$ when no coherent copy bypassed the event. This separates the measured physical origin of spin changes from the question of whether the tunnel event also made an irreversible choice.

Run `python nuclear_rotation_jump_check.py` with NumPy and SciPy. Providing the extracted archive files with `--notebook fig2.ipynb --saved-matrix transition_matrix_meas.npy` verifies their checksums, the transition counts and the saved normalization before repeating the calculation. The script checks 128 mixtures of rotations and 30 random-dwell cases. [Archived data and executable analysis](https://doi.org/10.5281/zenodo.18522131)
