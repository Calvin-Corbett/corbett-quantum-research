# Iron and other solids • 15 December 2026

[Boundary table](results/boundaries.csv) · [Wire sample data](results/wire_inputs.csv) · [Curie calculations and experimental references](results/curie_comparison_K.csv)

![Material comparisons](results/materials.svg)

## 1. Comparison across systems

The previous atlas asked whether fading interference, readout accuracy and collective order change together. These studies do not jointly measure those three observables. A universal threshold cannot be inferred. Even within one material the question needs a named physical quantity.

* **Iron.** Bulk magnetic order disappears near 1,043 K. In magnetized iron foil two coherent nuclear amplitudes can give a dark minimum at about 7 ns and return to constructive interference near 14 ns. Time since excitation and sample temperature are different control variables. The dark minimum is compatible with full coherence.
* **Electronic transport.** In the sample series near 40 mK, phase coherence times were still rising upon cooling in all four 6N silver wires and the 6N gold wire. They were nearly flat in both 5N silver and all six copper wires. The authors report copper leveling below roughly 200 mK regardless of nominal source purity and discuss surface oxide as a candidate. Small sample counts, differing geometry and fabrication prevent a universal material ranking.
* **Common relationship worth testing.** Compare the distance over which phase memory survives with the length the experiment needs. For example, the same reported estimate of 250 nm at 25 mK exceeds 145 nm but falls short of 330 nm. This ratio can organize transport measurements. Crossing one does not switch interference off. It has no automatic application to nuclear beats, magnetization or single outcomes.

## 2. Data, reconstructions and checks

### Magnetic order

[Kuz’min parametrization as tabulated in Eq. 5 and p. 12](https://arxiv.org/pdf/0705.0195). With r=T/Tc the empirical spontaneous magnetization is [1−s r^(3/2)−(1−s)r^p]^(1/3) below Tc and zero above. This describes the magnitude in a magnetized domain. Domains can cancel macroscopically. [Inputs](results/magnet_inputs.csv) and [calculated curves](results/magnetization.csv). Iron reaches half the modeled zero-temperature magnitude near 1,000 K. This differs from its Curie point. The critical shape is imposed, and digits near the endpoint are numerical only. The grids extend beyond Tc to display the zero branch and ignore structural changes.

[Independent tabulation, Table I](https://arxiv.org/pdf/1702.05011) lists 1,043, 1,388 and 633 K for Fe, Co and Ni versus 1,044, 1,385 and 631 K in the curve source. Keep each convention. Columns in curie_comparison_K preserve the paper's DLM/FM reference states, LDA/GGA and N/LSF treatment. Py here is Ni81Fe19. Experimental blanks are unavailable. These calculations and reported Curie temperatures are taken from the paper.

### Iron-57 and a surface spin

[Smirnov, Fig. 7 and pp. 570–572](https://gen-smirnov.ru/papers/Hyperfine%20Interact.%2097-98%2C%20551%20%281996%29.pdf) reports two-line beats near 14 ns in a thin foil and an outer-line component near 8.1 ns in another orientation. The [normalized interference factor](results/iron_foil.csv) is |1+exp(i2πt/P)|²/4 for equal strengths, P=14 ns. It excludes the decay envelope, detector response, thickness corrections and other lines. Using the [independent foil g-factor ratio](https://arxiv.org/pdf/1511.04933) r=−0.57100, Zeeman splittings scale as 1−r and 1−3r from the ±1/2 ground and ±1/2 or ±3/2 excited substates. Thus the second period is 14(1−r)/(1−3r)=8.11 ns. A consistency check using rounded input, not a precision prediction. Neither period measures the lifetime of coherence.

[Spin resonance review, Eq. 45](https://arxiv.org/pdf/2112.14473) gives 1/T2=1/T2(0)+pI/e for an Fe atom on two MgO layers. [Current sweep](results/surface_spin.csv) combines the reported upper example p=0.64 with T2(0)=50±6 ns as a sensitivity scenario. At about 5 pA the two modeled rates are equal. At 10 pA T2 is 16.7 ns. These parameters are tip dependent. The final column assumes exponential decay for 10 ns. This atom is distinct from bulk Fe.

### Transport in metals

[Pierre et al., Tables I–III and Eq. 4](https://arxiv.org/pdf/cond-mat/0302235). IDs retain purity and sample letter. Table II supplies low-temperature estimates inferred from weak localization. D is in cm²/s. Calculate Lφ in µm as sqrt(0.1 D τφ) with τφ in ns. [Model curves](results/transport.csv) use 1/τφ=A T^(2/3)+B T³ in inverse ns, temperature in K. Use only the five published Table III fits. The electron and phonon terms are equal at (A/B)^(3/7), 2.42–3.30 K. This is a crossover of two smooth terms. Curves from 0.04 to 6 K can include extrapolation. All five fits exceed the tabulated maximum times at exactly 40 mK. Keep this mismatch because base temperatures are approximate and the model is incomplete. No invented copper coefficients.

[Neumaier et al., Figs. 1–3 and discussion](https://arxiv.org/pdf/0809.0192). [Permalloy estimate](results/permalloy.csv) uses Lφ=250 sqrt(25/T) nm for T in mK. It predicts 140 nm at 80 mK versus approximately 150–200 from the correlation field, and 114 nm at 120 mK versus 130. The 145 nm crossing near 74 mK is illustrative. No 330 nm crossing occurs in this grid. The plot range at 80 mK is an estimate range, not a standard error.

## 3. Reuse

Run `sh run_all.sh` here with Python, NumPy, SciPy, pandas and Matplotlib. [Code](solid.py) includes the literature parameters. Two runs produced identical hashes for ten files. Five model grids contain 9,048 numerical rows. No new lab measurements. Boundary rows give the control, selected criterion and values to either side in order of increasing control. Missing at_x means no crossing in the scanned range and the endpoints are shown. Thresholds are probes of model behavior. Neither the number of crossings nor the number of grid rows counts independent experiments.

A useful next discrimination would vary length on the same wafer at fixed material, temperature and field, with phase length inferred independently. Compare the measured interference amplitude to a geometry-specific prediction before fitting new parameters. Keep oxide, impurity and heating controls.
