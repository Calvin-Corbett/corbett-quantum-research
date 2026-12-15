# Can silver reproduce gold's coherence response?

## 1. Intervention and limits

We matched two outputs in a model and changed temperature without further adjustment. No material was transformed in a laboratory. Published fitted curves are the targets. Their later values were already available. This is a retrospective engineering exercise.

[Two-control comparison](results/dual.csv) · [16 ordered pairs](results/pairs.csv) · [Impurity sweeps](results/transfer.csv) · [Independent sample comparison](results/geometry_check.csv)

Start from Ag6c, target Au6 at 0.100 K, with a fitted 6.924 ns coherence time. Compare time and phase length, L=sqrt(D τ). These are linked by construction. Matching both requires matching diffusion D. Material identity and the rest of the dynamics remain unconstrained.

| Model change | Time error at 0.05 K | 0.1 K | 1 K | 3 K |
|---|---:|---:|---:|---:|
| Spin scattering only | −25.3% | 0% | +65.3% | +58.2% |
| Diffusion and spin scattering | −22.6% | 0% | +52.7% | +52.1% |
| Diffusion and cross section | −0.012% | 0% | +3.05% | +22.3% |

Across four starting silver wires and four other targets each, nine matches admit positive added scattering at 0.1 K. None stay within the exploratory 5% time tolerance on all nine other temperatures. Negative coefficients mean adding that channel cannot reach the target. Removing a real channel requires verifying that it exists.

The two matched designs set D from 185 to 135 cm²/s. The first adds 0.0362 effective ppm of spin scattering. The second reduces cross section from 5775 to 2774 nm², equivalent to a width near 50.4 nm if thickness stays 55 nm. D and geometry may covary in real fabrication. No claim of independent physical control. The model preserves the initial phonon coefficient. Its difference from gold becomes important as T increases. For fixed D, matching the entire two-term rate over a continuous range requires matching both coefficients. Fitting at a single temperature cannot identify the mechanism.

**Check on real sample differences.** Using only Ag6c to normalize the geometry law and reported diffusion and dimensions for three other silver wires, predicted electron interaction coefficients differ from published fits by −6.53%, +2.39%, +2.82%. This small comparison supports testing the scaling. It does not validate the proposed device. Next test would measure D and actual widths independently, fix designs before measuring lifetime, and repeat at 0.05, 0.1, 1 and 3 K. Correlated changes in disorder, heating or phonon coupling could invalidate the transfer.

## 2. Evidence and equations

[Pierre et al., Tables I–III, Eqs. 3–8 and Fig. 5](https://arxiv.org/pdf/cond-mat/0302235). Base rate A T^(2/3)+B T³ in inverse ns. At fixed silver density of states, Eq. 3 and the Einstein relation give A proportional to D^(−1/3) S^(−2/3), S the cross section. Scaling the fitted coefficient with this law is our approximation. Extra rate is c/(πℏν) times q/[q+ln²(T/TK)], q=π²s(s+1), s=1/2, TK=0.04 K and ν=1.03×10⁴⁷ J⁻¹m⁻³. Convert effective ppm to number density c using [silver density and atomic mass](https://pdg.lbl.gov/2024/AtomicNuclearProperties/HTML/silver_Ag.html). Use above TK and the paper's approximate spin relaxation bound. Literature values of A and B are read from the companion solids table. Extra scattering is phenomenological and can double count impurities embedded in fitted A and B.

The authors introduced nominal Mn doses of 0.3 and 1 ppm into two of three simultaneously prepared wires. They report about sixfold shortening at the higher dose. The fitted concentrations including the undosed control were 0.13, 0.39 and 0.96 ppm. Applying the Ag6c baseline gives 3.68 vs 0.59 ns at 0.05 K. This reuses fits to the experiment. Deleting the extra rate in code is a counterfactual only.

[Wire conditions](results/wires.csv) cover 15 samples. S is Saclay, oxidized Si with 500 nm oxide and electron gun evaporation. M is MSU, native oxide and thermal evaporation. Pressure describes deposition. All used patterned masks, dilution refrigeration, filtered four-terminal AC measurements at 100–300 Hz, 1.5 nV/√Hz input noise and perpendicular magnetic sweeps. The kBT/e voltage and corresponding V²/R are reference scales at 40 mK, not actual dissipated power. Blank fields mean unavailable in this extraction. No whole-system energy balance or local gravity measurement is inferred.

## 3. Other changes of conditions

* [Iron pressure windows](results/iron_intervals.csv) use [Mathon et al., pp. 2–3](https://arxiv.org/pdf/cond-mat/0405439). Room-temperature 4 µm high-purity foil, Cu-Be diamond anvil cell, oil pressure medium, ruby calibration, 0.4 T longitudinal field, 200 absorption spectra per magnetic spectrum. Compression changes an existing iron lattice. Magnetic signal drops over 13.5–15.7 GPa, bcc to hcp over 13.8–16.2 GPa. Relative uncertainty about 0.1 GPa, absolute about 1 GPa. Different pressure gradients and stress histories can broaden reported windows. Grid labels only. No interpolated measurements or collapse inference.
* [Gravity scenarios](results/gravity.csv) use [Xu et al., Fig. 2 and methods](https://arxiv.org/pdf/1907.03054). Cesium near 300 nK, magnetic sublevel mF=0, lattice wavelength 866 nm, waist 724 µm, alignment within 100 µrad. At nine sites Δz=3.897 µm. Standard gravity as a reference gives ΔU=mgΔz≈8.43×10⁻³⁰ J and ΔU/h≈12.73 kHz versus reported 12.7 kHz. Phase is ΔU t/ℏ. The fitted nine-site contrast 0.5 exp(−t/8.4 s) uses the reported 8.4±0.4 s. Gravity changes phase in this calculation. Contrast is held fixed as a control across gravity settings. Zero and half gravity are sensitivity cases with fixed trajectories, not observations or predictions of apparatus operation. Changing gravity could require trap redesign.

Run sh run_all.sh with Python, NumPy, SciPy and pandas from this folder in the repo. Two runs matched for all seven CSVs. The earlier solids inputs must be present.
