# Can an optical reset erase the electron while its quantum state survives elsewhere?

Appel et al. transferred an electron-spin state into a collective excitation of about 13,000 gallium nuclei. Their sequence optically reset the electron after writing and again before retrieving. In the published data the retrieved phase depended on the nuclear precession and the electron state during storage. The full write and read sequence gave 68.6(4)% six-state fidelity. I reproduced the approximately 0.50 MHz precession shift from the plotted markers and calculated how much of the recovered state could instead have stayed on a qubit that was only imperfectly reset. [Experiment and Fig. 4](https://doi.org/10.1038/s41567-024-02746-z)

## A reset needs a correlation calibration

The direct physical question is whether the electron can carry the input across the storage interval while every other retained record is classical. A perfect replacement of the electron by its reset state rules out that route. An imperfect replacement could leave some electron coherence, even if its measured population is almost entirely in the desired state. The following bound makes the remaining route quantitative for a two-level electron and an isolated reference.

Represent a local reset as a quantum instrument $\{\mathcal{R}_h\}$, with $h$ including every reset outcome made available to future controls. With the normalized Bell state $\Phi$ as input, let $J_h=(I\otimes\mathcal{R}_h)(\Phi)$ be its unnormalized Choi states. Define the reset's residual concurrence budget by

$$
b=\sum_h C(J_h).
$$

Here $C$ is the homogeneous two-qubit concurrence, so each term is the outcome probability times the concurrence of the normalized state. For a normalized pure input, write its state vector as $(A\otimes I)|\Phi\rangle$ for a filter $A$ on the reference. Concurrence scales by $|\det A|$ under this unnormalized transformation, which commutes with every reset branch. Singular $A$ gives zero. For a mixed input the convex roof then bounds the average output concurrence by $b$ times the input concurrence. This is the one-sided concurrence factorization applied to all the accessible instrument outcomes. [Konrad et al.](https://doi.org/10.1038/nphys885)

If only post-reset population is calibrated, let $\epsilon$ be the wrong-state population when the electron input is maximally mixed and all reset reports count. For any pure bipartite state of respective electron populations $p_0,p_1$, its homogeneous concurrence is at most $2\sqrt{p_0p_1}$. The convex roof and Cauchy–Schwarz extend this to each mixed $J_h$ and then sum it over flags. Thus

$$
b\leq 2\sqrt{\epsilon(1-\epsilon)}.
$$

This bound is sharp when reset flags are retained. Kraus operators $\operatorname{diag}(\sqrt{1-\epsilon},\sqrt\epsilon)$ and $\left(\begin{smallmatrix}0&\sqrt{1-\epsilon}\\\sqrt\epsilon&0\end{smallmatrix}\right)$ form a trace-preserving instrument and attain it. It covers a reset that inadvertently leaves a weak, recoverable quantum signal. A true replacement channel has $b=0$, regardless of its final population.

## What the second reset buys

Assume each reset acts only on the electron with a calibrated concurrence budget, uniformly over any allowed classical feedback history. Assume the reference is protected and that the only other information crossing the two reset boundaries can be a classical record under the hypothesis. In particular, quantum outputs from the optical resets must be isolated from retrieval if the hypothesis is to describe an electron-only bypass. Arbitrary intervening local operations and classical feedback cannot increase the averaged concurrence. Thus

$$
C_{\rm returned}\leq b_1b_2,
\qquad
F_{\rm Bell}\leq\frac{1+b_1b_2}{2},
\qquad
F_{6}\leq\frac{2+b_1b_2}{3}.
$$

The Bell overlap bound follows on each pure-state component by optimizing over its Schmidt bases and extends by the convex roof. The six-state conversion uses the usual qubit identity-channel fidelity relation for one common trace-preserving channel. The test can instead measure the Bell overlap directly. If an early exact choice destroys every quantum path except the imperfectly reset electron on a fraction $f$ of runs, the same argument bounds $f\leq 2(1-F_{\rm Bell})/(1-b_1b_2)$ for that model. The reset bounds must also apply to the claimed subensemble. A shared quantum bypass, correlations between reset devices and postselected retrieval all need separate treatment.

Using the reported electron initialization of at least 99.07% as the value of a possible matched per-reset calibration, the population-only ceiling is **73.07%** for one reset or **67.90%** for two in six-state fidelity. The measured contrast numbers in Fig. 4 give $(1+(0.348+0.344+0.423)/3)/2=68.58\%$, agreeing with the quoted 68.6%. At this central value, the required wrong-state population for two equally calibrated independent reset pulses is below 1.46% each. The paper estimates its initialization from optical pumping of a bright input. That procedure does not independently establish the full in-sequence reset calibration, including the spectrum of any optical outputs reused later. This is a conditional comparison at central values. It supplies no model-independent new confidence interval or bound on an absolute outcome.

## Trace the phase to the nuclei

The physical phase check comes from Fig. 3. Between resets, the experiment switches the electron's spin to shift the precession frequency of the collective nuclear excitation. I extracted 99 measured markers per setting from the two displayed time windows and fit sinusoids with one frequency and phase per setting and separate offsets for the two windows. On the frequency branch reported by the authors, the results are 58.561 MHz and 59.059 MHz, giving a difference of 0.498 MHz. The separation of the displayed windows creates near-1 MHz aliases. Shifting both fits to the adjacent paired aliases gives differences of 0.497 and 0.500 MHz. The digitized windows alone do not select the absolute frequency branch. The authors' apparatus and calibration identify the branch near the known gallium precession.

This intervention lets the electron's spin change the rate of a stored phase without requiring it to retain the initial electron state. It gives a physical carrier for the recovered information even when local reset has taken place. A prospective detector version would calibrate both optical reset instruments on all electron inputs while the storage register is populated, route reset radiation away from retrieval, and then repeat the phase and Bell-pair return tests. An additional test can reset the nuclear register itself after the first swap. That would distinguish a nuclear quantum memory from an uncontrolled bypass through the rest of the apparatus.

Run `python double_reset_memory_check.py path/to/paper.pdf` with NumPy, SciPy and PyMuPDF. Use the [arXiv source PDF](https://arxiv.org/pdf/2404.19680). The checker verifies the PDF hash, reads the Ramsey markers, reproduces the reported six-state average from the published contrasts, and verifies the flagged and sequential bounds on randomly generated qubit instruments.
