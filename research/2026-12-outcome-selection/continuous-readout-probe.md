# Can a microwave readout make the state it reports?

**Detector process.** Dispersive readout starts when a qubit state shifts a microwave resonator. The outgoing microwave field then carries information about the state. At high drive, the same interaction can transfer the circuit to a different flux well and change the qubit being read. Hassani et al. observed a separate maximum in the distant-well readout region and attributed it to this leakage. Counting agreement between consecutive readouts can make such changes look like faithful reports about the prepared state. In their archived traces, two binary reports agreed on the opposite of the prepared label in 124 of 1,000 trials at one drive setting. The data support a test of drive-induced state changes and of whether phase survives them. [Published experiment, Fig. 7 and Supplementary Fig. 5](https://doi.org/10.1038/s41467-023-39656-2).

## Replay of 13,000 traces

I used the 26 regular paired-preparation files in the archive's Fig. 7b folder. The preparation condition was the wait or the wait followed by an excitation pulse. Each trace contains the quadratures of two nominal 500 ns readout pulses. The file has 501 rows for each condition. To match the published sample count, I kept the first 500 rows and then reran with all 501. The native sampling grid runs from 0 to 3,200 ns in 64 samples. I averaged the two raw quadratures over the archived notebook's first and second one-based windows, 22–32 and 41–50 inclusive. A separate two-label linear discriminant for each pulse and drive setting was trained on four acquisition folds and applied to the fifth. The five held-out groups partition all rows. The notebook's fixed phase rotation for each setting has no effect on this linear classification. These are independent analysis counts using the same acquisition, so the published classification numbers can differ. [Data and original analysis notebook](https://doi.org/10.5281/zenodo.8004359).

| Archived drive label | Both match preparation | Agree on opposite label | Same report | Opposite under conditional independence |
|---:|---:|---:|---:|---:|
| −21 | 755 | 59 | 814 | 23.17 |
| −18 | 830 | 58 | 888 | 15.51 |
| −16.5 | 863 | 51 | 914 | 10.32 |
| −14 | 703 | 124 | 827 | 42.73 |
| −13.5 | 628 | 150 | 778 | 66.72 |
| −13 | 467 | 137 | 604 | 109.35 |

The independence benchmark multiplies the two empirical opposite-label rates separately within each preparation group. At −14 the four counts in order (both match, only the first matches, only the second matches, neither matches) were (351, 53, 12, 84) for ground preparation and (352, 79, 29, 40) for excited preparation. In total, opposite agreement accounts for 124 of 827 agreements, or 15.0%. Holding out contiguous blocks gives 124 versus 42.49. Holding out contiguous blocks with all 501 rows gives 125 versus 42.74. Shifting both integration windows by two samples in either direction gives 107 versus 36.03 and 131 versus 47.77. These are point estimates conditional on the preparation command. Preparation errors, relaxation, changes in the cavity or circuit that persist across the pair, and slow drift can all elevate the count. The expected count under the benchmark has no interpretation as a causal leakage rate.

The quadrature distributions also change shape. A three-component Gaussian mixture improved held-out log density over a two-component mixture by 0.027 and 0.033 nats per trace for the two pulses at −14 and by 0.062 and 0.053 at −13. At −21 it performed slightly worse for both. Contiguous acquisition folds gave improvements of 0.028 and 0.034 at −14 and 0.065 and 0.054 at −13. This comparison measures the need for extra shape in the high-drive readout distribution. An independent spectroscopic label is needed to assign individual trials to the neighboring flux well.

## What the voltage record leaves open

Let $q(r\mid i)$ be the entire recorded trajectory distribution for preparation $i=0,1$, treating a pair of digitized trajectories as a single record $r$. Two instruments compatible with every such calibration are

$$
K_r=\sum_i\sqrt{q(r\mid i)}\,|i\rangle\langle i|,
\qquad
L_{r,i}=\sqrt{q(r\mid i)}\,|i\rangle\langle i|.
$$

The $K$ instrument retains $\sqrt{q(r\mid0)q(r\mid1)}\,\rho_{01}$ in its subnormalized conditional output. The $L$ instrument erases it. Both reproduce the frequencies in every finite window, every threshold crossing, and every joint statistic of the two pulses on the preparation states. They also give equal record probabilities for any qubit input. The record can be released in acquisition order by factoring $q$ into sequential conditional probabilities. The construction extends to continuous records using densities relative to the same dominating measure. A time series of voltages alone therefore cannot tell when, or even whether, the underlying phase was erased. A physical selector must supply that additional claim about what happens to a coherent input.

## A population-calibrated bound on early selection

Use a protected reference initially maximally entangled with the driven qubit. For every acquired prefix $r$, let $J_r$ be the subnormalized state of the reference and the final calibrated output, with output labels $0,1,L$ for the two computational states and leakage. The trace of $J_r$ is the probability of that prefix. Write $a_{i,y}=\langle i,y|J_r|i,y\rangle$, using a separate set for each $r$. When leakage is a subspace, its populations can be collected into one flag. Assume ordinary completely positive operations and keep all shots in the normalization. The two coherences in the code are $c_+=\langle00|J_r|11\rangle$ and $c_-=\langle01|J_r|10\rangle$. The second term detects coherence carried by a population flip, which a same-label fidelity misses.

An early exact declaration of the *input* basis value, on some fraction of trials, sets the off-diagonal reference blocks of that component to zero. Later local operations or classical feedback on the detector side leave those blocks zero. Let $u,v$ be two diagonal entries remaining in the component that retains an observed $c$. Positive semidefiniteness imposes $uv\ge |c|^2$, $u\le a$, and $v\le b$. The smallest feasible $u+v$ is

$$
m(a,b,c)=
\begin{cases}
2|c|, & |c|\le\min(a,b),\\
\min(a,b)+|c|^2/\min(a,b), & |c|>\min(a,b).
\end{cases}
$$

For $c=0$ this gives zero, including when a diagonal population is zero. The first case puts $u=v=|c|$. The second uses the smaller population in full and assigns the other diagonal entry $|c|^2/\min(a,b)$. A rare transition can require appreciably more surviving weight than a bound based on $|c|$ alone. The two principal blocks use disjoint populations, so the largest compatible fraction of early exact input declarations is

$$
f_Z^{\max}=1-\sum_r\left[m(a_{0,0},a_{1,1},c_+)+m(a_{0,1},a_{1,0},c_-)\right].
$$

This is sharp for the listed populations and coherences. Take the minimizing positive blocks as the residual instrument and the leftover populations, including all leakage populations, as a separate diagonal declaration instrument. The resulting maps have the observed populations and coherences. The summed marginal on the reference is $I/2$ because both retained coherences join different output labels, so the total map is trace preserving. Additional measured coherences can tighten the bound. For continuous $r$, the sum is an integral over a common measure because $m$ is homogeneous in $(a,b,c)$.

To challenge an irreversible selection of **any** local basis, test whether reference-output entanglement survives. A positive partial transpose requires $|c_+|\le\sqrt{a_{0,1}a_{1,0}}$ and $|c_-|\le\sqrt{a_{0,0}a_{1,1}}$. A violation rules out entanglement-breaking on the full detector side in every trial of that prefix class, assuming the protected reference can only interact with the detector through classical communication after preparation. In an illustrative channel with normalized diagonals $(0.40,0.05,0.05,0.12,0.04,0.34)$ in the order $(00,01,0L,10,11,1L)$ and $c_+=0.11,\ c_-=0.03$, at most 59.75% of trials admit an early exact input declaration. The arbitrary-basis test also detects surviving entanglement because $0.11>\sqrt{0.05\cdot0.12}$. These example values are synthetic. The archive has no reference coherences.

## Intervene at the suspected selection time

1. Randomly end the first drive at calibrated times $\tau$ during resonator buildup and at the end of the drive. Compare with a longer drive that is identical until $\tau$, and use a common later time for a separate, weak well-sensitive probe. Record all prefix voltages and digitize the leakage flag with presets for both wells. Bound or actively deplete residual photons, and verify the same probe response with both drive histories on prepared wells. If the flag's systematic error is at most $\epsilon$ in each arm, an observed occupancy difference above $2\epsilon$ plus statistical uncertainty proves that continuing the drive changes the physical well occupancy. This measures occupancy at the probe time. A variable delay checks returns from the leaked well.
2. Repeat the cutoff schedule on the entangled input, with phase and population tomography substituted for the second high-power pulse. Prespecify the prefix bins using separate calibration data, include the leakage outcomes and retain the full original denominator. Compare the time course of drive-induced occupancy with the partial-transpose criterion and $f_Z^{\max}$. A range with drive-induced transfer and surviving entanglement would establish that evidence of a disturbance can arrive while part of the original quantum coherence still survives. Entanglement recovered in one prefix class does not locate it in each individual leaked trial. Testing whether leakage itself always makes the selection requires phase-sensitive access to the leaked sector or an independently calibrated operation that coherently returns it to the code.
3. If phase cannot be recovered, vary the fraction of the emitted microwave field collected by the receiver and verify the idle reference and probe errors. Ordinary loss, inaccessible records and an exact early declaration can all give zero recoverable phase. A proposed universal selection law needs an excess loss or a distinct timing prediction against these controls. Photon-assisted transfer is a circuit-level mechanism with a drive intervention. A universal source of outcome selection remains open.

## Reproduce

Extract the regular paired Fig. 7b MAT files from the archive into one directory. Use Python with NumPy, SciPy and scikit-learn. The positional argument can also point at a subset containing both preparations per setting. [Source archive](https://doi.org/10.5281/zenodo.8004359).

```text
python continuous-readout-probe.py path/to/fig7b --mixtures --verify-bounds
python continuous-readout-probe.py path/to/fig7b --blocked --rows 501
python continuous-readout-probe.py path/to/fig7b --window-shift -2
python continuous-readout-probe.py path/to/fig7b --window-shift 2
```

The verifier checks 576 block minima against scalar numerical optimization, reconstructs 96 positive trace-preserving instruments with random Kraus inputs, and checks the illustrative partial transpose.
