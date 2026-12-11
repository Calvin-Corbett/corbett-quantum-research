# Had any of the four sound modes already picked a vibration count?

A sound wave can grow measurable quantum correlations as it leaves a driven resonator. I recovered the four-mode covariance from a published acoustic experiment and tested two possible early-choice rules. The data constrain a claim that all four modes had already settled on definite excitation counts. At an explicitly stated measurement tolerance, the same correlations can coexist with one definite count on every run if the selected mode can vary. A phase measurement involving all four modes distinguishes that mechanism from continued coherence.

## What the acoustic experiment measured

Andersson et al. used a driven superconducting mirror to create pairs of surface acoustic wave excitations. Their four-tone configuration mixed four observed output modes around 3.85–3.87 GHz. The first moments and second moments describe average displacements and their correlations. The authors measured the latter using phase-sensitive microwave detection after transduction and calibrated the readout with Planck spectroscopy. This is a driven four-wave mixing experiment. The separate bismuth experiment observes natural anharmonic energy transfer from a driven optical lattice vibration to acoustic pairs, at thermal occupations. The quantum-acoustic covariance provides the phase and noise calibration used in the count-selection test. [Andersson et al., Figure 4 and Appendix F](https://arxiv.org/pdf/2007.05826v3#page=5) · [Teitelbaum et al., bismuth](https://doi.org/10.1103/PhysRevLett.121.125901)

I inverted the vector colors in Andersson et al.'s measured Fig. 4(b), using the published color scale and 256-color mapping. In the paper's normalization the vacuum covariance is the identity. The palette half-bin is 0.008693 of a vacuum variance. The smallest eigenvalue of the quantum uncertainty matrix at the digitized cell centers is −0.009055, so the centers cannot be used as an exact state. The paper discusses calibration and reconstructs physical states for its own entanglement analysis. The numbers below use a range of tolerances on the digitized entries, since the figure alone supplies no joint confidence region for these entries.

## Definite counts across all the output modes

Use the ordered quadratures $R=(I_1,Q_1,\ldots,I_m,Q_m)$ and commutator $[R_j,R_k]=2i\Omega_{jk}$, with $\Omega$ the direct sum of canonical two-by-two blocks. A physical covariance $V$ satisfies $V+i\Omega\succeq0$. After a sharp projection onto an excitation count in each mode, the conditioned covariance is a direct sum of blocks $(2n_j+1)I_2$. The product count states have zero means. This property also holds for a mixture of count states, with $n_j$ the mean occupancy.

Suppose a fraction $q$ has already been selected in all modes and remains number-diagonal at the readout. The covariance contribution from that fraction is at least $qI$. The unselected covariance contribution $V_u$ obeys $V_u+i(1-q)\Omega\succeq0$. The contribution from a spread in conditional means is positive semidefinite. Together they imply

$$
V+i\Omega-q(I+i\Omega)\succeq0.
$$

For $q<1$ the bound is sharp when only the covariance is fixed. Assign the selected fraction to vacuum and the remainder to a centered Gaussian state with covariance $(V-qI)/(1-q)$. If the selected events are required to contain one or more excitations, the vacuum construction can overestimate the allowed fraction. At $q=1$, the actual covariance of a fully selected state must be a direct sum of isotropic blocks. The inequality alone can admit the limiting case of vanishing unselected weight with unbounded energy per unselected run.

For the symmetric two-mode case with equal local mean occupancy $n$ and pair moment $m=\langle a_1a_2\rangle$, this gives $q\le\min(1,1+n-|m|^2/n)$ for $n>0$ when the other second moments have the two-mode squeezed form. Equivalently, the squeezed and antisqueezed variances $S=1+2n-2|m|$ and $A=1+2n+2|m|$ must satisfy $(S-q)(A-q)\ge(1-q)^2$ when $q<1$. This bound allows selected and unselected runs to have different energies.

For the figure, let $\widehat V$ be the matrix of digitized midpoints and $\epsilon$ bound the absolute error of every entry. For any positive semidefinite test matrix $Z$ with $\operatorname{Tr}[Z(I+i\Omega)]>0$, a certificate valid for the entire entrywise error range is

$$
q\le
\frac{\operatorname{Tr}[Z(\widehat V+i\Omega)]
    +\epsilon\sum_{j,k}|\operatorname{Re} Z_{jk}|}
     {\operatorname{Tr}[Z(I+i\Omega)]}.
$$

The script obtains $Z$ from the covariance optimization and verifies this upper bound separately from the solver objective. Rounding the certificates up gives the following limits.

| Assumed maximum error per covariance entry | Upper bound on fraction with all four counts fixed |
| ---: | ---: |
| 0.01 | 0.358 |
| 0.02 | 0.613 |
| 0.04 | 0.813 |
| 0.08 | 0.958 |

The tolerance includes both digitization and any other difference between the plotted central entries and the true covariance. The 0.01 row is close to palette precision and should only be used if the full measurement calibration justifies it. These are conditional limits from a figure, with no inferred confidence level. The largest intermode covariance has magnitude about 1.10 vacuum units. If every run had all counts fixed and the measurement chain created no such cross correlations, the intermode covariances would all be zero.

## One selected mode on every run

Now allow a separate fraction $w_j$ with a fixed count in mode $j$ and arbitrary states in the other modes. For each group of runs the *subnormalized* covariance $M_j$ has no cross entries connecting mode $j$ to the rest and its local block is isotropic. Its physical condition is $M_j+i w_j\Omega\succeq0$. If $w_j>0$, a thermal count mixture on the isolated mode and a Gaussian state of the other modes realize the normalized block. Within the thermal mixture each number can be assigned as a definite outcome. This construction can have centered states throughout.

The checker constructs such a mixture with weights 0.483, 0.311, 0.205 and 0.001. The sum matches every digitized covariance entry to within 0.014 vacuum units, with no fully unselected runs. At the illustrative tolerance 0.02, the same measured covariance rules out all four counts having been fixed on every run and permits one count to have been fixed on every run. The construction fits covariance data without claiming the particular mixture is the device's state or matches its higher-order statistics.

## Read a phase that every single-mode choice would destroy

The coherence between $|0000\rangle$ and $|1111\rangle$ differs by one excitation in every mode. A projection onto a count in any one of them removes this matrix element. Let $q_{\mathrm{any}}$ be the fraction of runs with at least one such projection, and use the all-trial signal

$$
W=2|\langle0000|\rho|1111\rangle|.
$$

If no later interaction recreates number coherence on the selected modes, the selected fraction contributes zero. Positivity bounds the signal from the remaining subnormalized state by $1-q_{\mathrm{any}}$. Thus $q_{\mathrm{any}}\le 1-W$ even if the selected mode is different on each run. This uses the actual all-trial matrix element. Renormalizing inside the zero-or-one subspace would change the inference.

A concrete test prepares two independent pairs entangled in their zero and one excitation alternatives, then turns off the pair drives. An ideal pair on each side is $(|00\rangle+|11\rangle)/\sqrt{2}$ so the initial four-mode signal is $W=0.5$. Hold the phonons for a variable time with the drives off. Calibrate residual frequency conversion and count-changing drives during the hold, as well as ordinary loss. In a calibrated logical zero-or-one preparation, independent pure loss of survival probabilities $\eta_j$ multiplies the signal by $\sqrt{\prod_j\eta_j}$. Using $\eta_j=0.7$ as a design point gives $W=0.245$. Higher Fock populations need to be measured or controlled, including leakage into the analysis receiver. Coherent routing and number-resolved detection of sound have been demonstrated separately. Preparing both pairs and reading the indicated four-mode matrix element after a controlled hold are additional requirements. [Qiao et al., acoustic phonon phase and number readout](https://www.nature.com/articles/s41567-025-03027-z)

Measure the zero-to-one Pauli operators $X_j,Y_j$ on each acoustic mode, with outcomes outside that subspace contributing zero. The product $\bigotimes_j(X_j+iY_j)/16$ is $|0000\rangle\langle1111|$. For a phase chosen in advance, pick uniformly among the eight settings with an even number of $Y$ measurements and multiply the four readouts by $(-1)^{\#Y/2}$. The mean is $2\operatorname{Re}\langle1111|\rho|0000\rangle$. The complementary settings give the imaginary part. Across $N$ independent trials, the real signal has one-sided lower confidence limit $\overline{Y}-\sqrt{2\log(1/\alpha)/N}$ at confidence $1-\alpha$, by bounded outcomes in $[-1,1]$. At the design point $W=0.245$ with its phase calibrated in advance, 400 ideal independent readouts suffice for at least 95% power against a zero signal using the conservative 95% Hoeffding limit. This is a design calculation with exact readout and no calibration uncertainty.

A nonzero signal after the hold rules out every trial already having a definite count somewhere in the tested modes during that hold. The test addresses acoustic occupation selection. The [source-reference reversal](phonon-daughter-eraser.md) tests the different possibility that the source site was selected even while the outgoing excitations retained their own number coherence. Loss or a fluctuating phase can suppress either signal. To ascribe extra suppression to a new outcome-selection law requires a physical prediction that distinguishes it from those calibrated channels.

Run [the checker](acoustic_number_selection_check.py) with the [February 2022 arXiv v3 PDF](https://arxiv.org/pdf/2007.05826v3) as its positional argument. The checker requires Python with NumPy, PyMuPDF, Matplotlib, and CVXPY with CLARABEL.

