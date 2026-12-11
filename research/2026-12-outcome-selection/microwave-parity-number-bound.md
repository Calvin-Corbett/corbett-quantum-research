# A registered parity leaves coherence between different photon energies

Besse et al. used a cavity-coupled transmon to record whether a passing microwave field had an even or odd photon number. They then reconstructed the outgoing field. The published even-conditioned matrix has $\operatorname{Re}\rho_{02}=0.417$; the odd-conditioned matrix has $\operatorname{Re}\rho_{13}=0.308$. These are coherences across different total photon energies in ensembles with a registered detector result. A robust witness applied to the two published matrices allows at most 3.61% and 1.95%, respectively, of their weight to be already photon-number diagonal, conditional on the reconstruction and its rounding. The detector can settle a binary record while leaving different energies coherent within that record. [Besse et al., Fig. 3 and experimental description](https://doi.org/10.1103/PhysRevX.10.011046), [ETH source data](https://doi.org/10.3929/ethz-b-000432919).

## What the apparatus couples to

In the ideal gate the outgoing field obtains a phase $\pi$ per photon if the transmon is excited and no phase if it is in the ground state. In the transmon basis the interaction is

$$
U=|g\rangle\langle g|\otimes I + |e\rangle\langle e|\otimes e^{i\pi \hat n}.
$$

Prepare the transmon in $(|g\rangle+|e\rangle)/\sqrt2$. The final Ramsey rotation and readout convert the two relative phases into classical even and odd signals. The ideal field Kraus operators are $P_\pm=(I\pm e^{i\pi\hat n})/2$. Numbers differing by two have exactly the same transmon state. The binary record thus resolves parity and preserves phase between different number states in each parity sector. The experiment separately reconstructed the outgoing field by heterodyne measurements. [Besse et al., Fig. 1, Fig. 3 and Appendix D](https://arxiv.org/abs/1912.09896).

An additional exact selection of photon number would leave the field number-diagonal if subsequent operations did not recreate number coherence. The test below allows that contribution to be more common at some photon numbers than at others. Its scope is the conditioned field after the actual parity readout. The transmon readout can itself settle on one bit in each run. The available data do not identify a process that produces that individual value.

## How much exact number selection fits the data?

The ETH archive contains the real parts of the reconstructed states in the first six number levels. Selected entries are shown below. The normalization compares the measured coherence with the maximum allowed by its two populations. Each entry is treated as rounded to three decimal places.

| Recorded parity | Number pair | Published coherence, real part | Published populations | Lower bound on normalized coherence |
| --- | --- | ---: | --- | ---: |
| Even | 0 and 2 | 0.417 | 0.516, 0.354 | 0.9734 |
| Even | 0 and 4 | 0.131 | 0.516, 0.037 | 0.9377 |
| Odd | 1 and 3 | 0.308 | 0.809, 0.119 | 0.9887 |
| Odd | 1 and 5 | 0.079 | 0.809, 0.008 | 0.9463 |

Let $D$ be any nonnegative diagonal block of weight $w=\mathrm{Tr}\,D$ with $D\preceq\rho$. Any ensemble of exact photon-number selections that cannot regenerate coherence has this form. Take a real symmetric witness $Y\succeq0$ with every diagonal entry at least one. Then

$$
w\le\mathrm{Tr}(YD)\le\mathrm{Tr}(Y\rho).
$$

The unperturbed optimization is the dual witness for the known weight of coherence. The application here uses the published real matrix and propagates entry uncertainty without projecting that matrix onto a positive estimate. If all real entries of $\rho$ differ from the reported matrix $R$ by at most $u$, then

$$
w\le\sum_{n,m}Y_{nm}R_{nm}+u\sum_{n,m}|Y_{nm}|.
$$

The imaginary entries cancel in this trace. Minimizing the right side over feasible real witnesses gives the following conditional bounds. The verifier adds a positive diagonal margin to the numerical solution and checks its positivity and diagonal before evaluating the bound. [Bu, Anand and Singh, weight of coherence](https://doi.org/10.1103/PhysRevA.97.032342).

| Assumed absolute error per real matrix entry | Even-conditioned maximum | Odd-conditioned maximum |
| ---: | ---: | ---: |
| 0.0005 | 3.610% | 1.943% |
| 0.0020 | 6.677% | 5.281% |
| 0.0050 | 10.569% | 11.339% |
| 0.0100 | 16.327% | 20.562% |

The 0.0005 row is a rounding allowance on the reconstructed states. The rounded matrices themselves have small negative eigenvalues. The witness only uses positivity of the underlying physical state and the stated entry error. The public files do not give shot-level confidence intervals for these matrix entries. The other rows show sensitivity to additional reconstruction error. The bounds apply to the reported, parity-conditioned truncated states. If the population outside that number range were independently bounded by $L$, the full-state fraction would be at most $L+(1-L)w_{\max}$. A selection followed by a coherent field drive that prepares new number coherence is outside this inference. [ETH source archive, Fig. 3 tables](https://www.research-collection.ethz.ch/entities/researchdata/6d51ba08-c165-4232-a27b-385b2c794eb6).

The general distinction between a mixture containing a selected component and a selector that acts with a state-independent rate is also treated in the repository's [calibration audit](../2026-12-11-gravitational-selector/source-filtering-and-event-independence.md). The present witness concerns a six-level field state conditioned on a specific recorded parity.

## A differential test of the physical phase loss

The same number pairs sample different energy separations. In a fixed herald branch, assume an extra, independent number-diagonal Gaussian phase accumulation $U_\phi=e^{i\phi\hat n}$ of variance $2\kappa$, with a fixed calibrated readout map and no coherent repumping. This multiplies the coherence of a pair $n,m$ by $e^{-\kappa(n-m)^2}$ and leaves populations unchanged. The normalized initial coherence cannot exceed one. From the 0–4 pair the even state then implies $\kappa\le0.004021$; the 1–3 pair gives $\kappa\le0.002848$ in the odd state, using the rounded central reconstruction. These are dimensionless integrated coefficients for the assumed channel. The runs do not provide a separately calibrated duration for a rate limit on an additional mechanism.

An experiment can prepare the same-parity levels $0,2,4$, measure their complex coherences at an idle reference, and repeat at a matched active detector setting over several interaction times. Readout settings and the field input should be held fixed across those comparisons. Prepare individual number states on separate trials to check that the detector and tomography rotations do not synthesize an apparent input phase. Calibrate gain, actual field modes, register errors and no-readout trials. Gaussian phase accumulation predicts the same multiplier for 0–2 and 2–4, and a double-spacing modulus equal to the fourth power of the single-spacing modulus. A state-independent probability of exact number projection instead multiplies all nonzero spacings by the same factor.

A more general scalar random phase has multipliers $c_j=\mathbb E[e^{ij\phi}]$. The first two measured even spacings must satisfy $|c_4-c_2^2|\le1-|c_2|^2$. This follows by taking $X=e^{2i\phi}$ and bounding $|\mathbb E[(X-\mathbb E X)^2]|$ by $\mathbb E[|X-\mathbb E X|^2]$. An undetected uniform phase reset produces exactly the same flat factors as the state-independent exact number projection. A measured recovery conditional on the physical noise record could distinguish those mechanisms. Multipliers alone retain this ambiguity.

A separate intervention addresses when parity information is lost. In the same Ramsey setup, choose at the last stage whether to read the transmon in the interference basis, which supplies the parity bit, or its energy basis, which gives $I$ or $e^{i\pi\hat n}$ on the field with equal probability. In the latter setting the recorded energy result permits a conditional inverse phase. It should restore coherence between even and odd field components if the interaction has left it accessible in the transmon. A prior exact parity projection removes that cross-parity phase regardless of the choice. This intervention can vary the time until final readout without changing the initial field–transmon interaction. The proposed delayed choice is distinct from the published measurements of within-parity coherence.

## Reproduce

Download SourceData.zip from the ETH data record and pass it to the verifier.


```text
python microwave-parity-number-bound.py SourceData.zip
```

The verifier uses NumPy, CVXPY and Clarabel. It checks the two certificates against 500 synthetic positive mixtures with noisy real entries.
