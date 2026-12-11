# Does a scattered photon already choose an atom's path?

Chapman et al. sent sodium atoms through an interferometer and drove them to scatter about one photon each. Unconditioned atomic interference nearly disappeared around half an optical wavelength of path separation. Selecting atoms by transverse recoil recovered much of the fringe. The selected atoms carried a phase shift characteristic of the scattering direction. This experiment changes what is read out after a common atom–light interaction, so the loss of unconditioned contrast alone cannot locate an irreversible choice. [Chapman et al., Figs. 2–3](https://doi.org/10.1103/PhysRevLett.75.3783).

## Readout from the experiment

The collection slit selected atomic recoil and thereby restricted the emitted photon momentum projection. The experiment obtained this correlation from the atom detector alone. I read representative point centers in Fig. 3 of the author-hosted paper. Cases I and III favor forward and backward photon scattering, respectively. The contrast is relative to the laser-on, zero-separation setting for each slit. The selected samples used different beam velocities, which matters when comparing the two slit settings. [Author PDF, Fig. 3 and note 17](https://chapmanlabs.gatech.edu/papers/scattering_ifm_prl95.pdf).

| Recoil selection | Separation / optical wavelength | Relative fringe contrast | Fringe phase |
|---|---:|---:|---:|
| Backward III | 0.363 | about 0.60 | about 3.79 rad |
| Backward III | 0.411 | about 0.51 | about 4.10 rad |
| Forward I | 0.512 | about 0.65 | |
| Backward III | 0.505 | about 0.34 | |

The small set of checked point centers documents the scale and sign of the recovered fringe. It supplies no precision beyond the printed error bars. The first two backward points are on the opposite side of the complex phase plane from an unscattered fringe with phase zero. Thus increasing the weight of a zero-phase unscattered background cannot account for the entire measured harmonic under a matched phase calibration. The authors' fits also allow some zero- and two-photon trials. The available figure does not supply the absolute rate and momentum bins needed for the photon-count-specific bound below. [Author PDF, discussion of Figs. 2–3](https://chapmanlabs.gatech.edu/papers/scattering_ifm_prl95.pdf).

## Separate a real one-photon fringe from the background

Use units of one photon recoil and take the pump along the measured axis. One spontaneous scattering event gives a net recoil $q=1-\cos\theta$ in $[0,2]$. For two events with the same absorption momentum, assume the calibrated joint emission law is invariant under reflecting both emitted momentum projections. The two-photon recoil distribution is then symmetric under $q\mapsto4-q$. Independent, identically distributed even angular projections suffice for that symmetry. Correlated emissions can also satisfy it. For a lower acceptance interval $L\subset(0,2)$ near $q=2$, define the upper interval $U=4-L$, which lies above the single-photon endpoint.

With matched acceptance of mirror recoils, the rate of double scatters accepted in $L$ is at most the **total** measured acceptance rate $p_U$. Other species in the upper bin can only increase this bound. Symmetric recoil measurement broadening preserves the two-event symmetry. If the detection efficiency in $L$ is at most $M$ times that at the corresponding upper recoil, and a calibrated bound $\delta_{\mathrm{sym}}$ covers failure of the reflection symmetry after mapping to detection rates, then

$$
p_{2,L}\le M p_U+\delta_{\mathrm{sym}}.
$$

Use mean counts over analyzer phase, normalized per input trial, for both rates. A separate bound $\epsilon_{\ge3}$ covers three or more scatters in the lower bin. A two-kick calibration with basis-prepared atoms can test the mirror and the detector efficiency on both sides of the endpoint.

Let $h_L=p_L C_L e^{i\phi_L}$ be the **absolute** first fringe harmonic in the lower bin, in units of the original input trials. Here $C_L$ is the true sinusoidal contrast between 0 and 1. Linearity of a two-path, fixed-geometry analyzer makes $h_L$ the sum of harmonics from the different photon counts. No class contributes more harmonic magnitude than its mean detection rate. Suppose a control constrains the no-scatter fringe to the cone $K$ with phases within $\omega$ of its calibrated zero. This does not require a count bound on zero scatters. The distance to that cone is

$$
\operatorname{dist}(h_L,K)=|h_L|\sin\!\left(\min\left\{\frac{\pi}{2},\,
    \max\{0,|\arg h_L|-\omega\}\right\}\right).
$$

For any possible zero-scatter contribution $h_0\in K$, the norm of $h_L-h_0$ is at least this distance. Applying the triangle inequality to the other contaminants yields

$$
|h_{1,L}|\ \ge\
\big[\operatorname{dist}(h_L,K)-M p_U-\delta_{\rm sym}-\epsilon_{\ge3}\big]_+.
$$

The subtraction is sharp for the information in the cone and the freely oriented contamination disc alone. In the half-plane opposite the entire cone, the distance is just $|h_L|$. Neither an arbitrarily bright unscattered reference nor ordinary interference cancellation between contaminants can then replace the minimum one-photon harmonic. A positive lower bound requires that some accepted one-photon trials retained path phase after emission, provided later operations do not recreate it. Dividing the bound by $p_L$ gives a conservative minimum contrast within the accepted one-photon class, since its mean count is at most $p_L$. The same ratio lower-bounds the fraction of that class that evaded a complete phase-erasing path declaration.

At the first backward point in the table, the phase is about $-2.50$ rad when wrapped about zero. With a hypothetical calibrated $\omega=0.4$ rad, the distance in the formula equals the entire harmonic magnitude. The published relative data leave that tolerance and the multi-photon subtraction unverified. A synthetic design check with $p_L=0.30$, $C_L=0.16$, $\phi_L=3.8$, $Mp_U+\delta_{\mathrm{sym}}=0.018$ and $\epsilon_{\ge3}=0.003$ gives at least 0.027 harmonic amplitude per input trial, or at least 9% contrast in the accepted single-scatter class.

## Run the intervention at a fixed scattering point

Use a recoil-resolving detector that retains the full recoil histogram while scanning the atomic fringe phase. Keep the pump pulse and arm separation fixed. Interleave the laser-off phase reference with a matched check for the phase shift of laser-on trials with no spontaneous emission. Verify the lower and upper recoil-bin efficiencies, the reflection law in a two-kick control, and the higher-photon tail independently of the fringe fit. Narrowing recoil accepts fewer atoms, so keep both the absolute harmonic and all-bin counts. Choose the mirrored bins and phase tolerance from calibration data before evaluating the witness. Treat the statistical interval and calibration uncertainty jointly when deciding whether the witness is positive.

A zero bound leaves the one-photon claim open. A positive bound rules out a law that always projects the atom onto one path at the first photon emission for those accepted trials. Position-resolving photon detection is a separate choice of what to read from the emitted field. A later experiment can vary that readout between imaging the emission location and measuring recoil without changing where the photon was generated. This tests a detector process against a collapse synchronized to emission, while a universal selection law remains undetermined.

## Reproduce

Run `python photon-recoil-selection.py` with NumPy and SciPy. The script reproduces the plotted coordinate conversions and checks the mirror and contamination bounds with 128 randomized examples. The inputs for the figure are manual center reads, and the proposed mirrored acceptance test has not been run.
