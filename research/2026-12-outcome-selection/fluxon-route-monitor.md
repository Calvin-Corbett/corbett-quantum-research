# Does a two-flux transfer leave a record of the intermediate state?

**Result.** A published phase-slip circuit has two ways to connect fluxoid numbers $+1$ and $-1$. The fitted Hamiltonian has a direct two-flux matrix element as well as two one-flux matrix elements through $m=0$. The measured spectrum supports the added coupling. For a proposed localized transfer on that circuit, the dressed Hamiltonian predicts 99.8% transfer in 6.83 ns, with only 13.2 ps of mean accumulated zero-flux occupancy. Under the minimal Bell jump law, at least 40.1% of all prepared runs reach the opposite flux sector without any actual visit to $m=0$. A separate calculation shows how a detector for that intermediate occupation changes the transfer it tries to record. [Purmessur et al., Fig. 2 and Supplementary Information sections II–IV](https://doi.org/10.1038/s41467-025-66348-w)

## What the measured spectrum establishes

The phase-slip circuit consists of a superconducting loop with a constriction. The integer $m$ labels its fluxoid sector. The authors fit the near-zero-flux splitting between two excited states whose weight is concentrated in the $m=\pm1$ sectors. They use half-flux spectroscopy to calibrate the one-flux coupling and show that it substantially underestimates the near-zero splitting when used alone. The term proportional to $E_{s,2}$ couples states differing by two flux quanta. This is a coherent matrix element in the fitted effective Hamiltonian. Measuring it does not identify a corresponding individual real-time trajectory. [Purmessur et al.](https://doi.org/10.1038/s41467-025-66348-w)

In GHz, let $\varphi=\Phi_{\rm ext}/\Phi_0$, $M|m\rangle=m|m\rangle$, and $S|m\rangle=|m+1\rangle$. The full spectroscopic calibration includes the inductively coupled readout resonator with annihilation operator $a$.

$$
 \frac{H}{h}=\frac{E_L/h}{2}(M-\varphi)^2
 -\frac{E_{s,1}/h}{2}(S+S^\dagger)
 +\frac{E_{s,2}/h}{2}(S^2+S^{\dagger 2})
 + f_r a^\dagger a+g(M-\varphi)(a+a^\dagger).
$$

The reported $(E_L/h,E_{s,1}/h,E_{s,2}/h,f_r,g)$ in GHz are $(34.4,1.03,0.05,5.264,1.146)$. At zero flux this dressed model gives a pair splitting of 73.25 MHz. Setting only $E_{s,2}=0$ leaves 27.84 MHz from the one-flux coupling. The resonator dressing matters even in the absence of a driven readout. For example, its oscillator displacement lowers the $|m|=1$ diagonal energy by approximately $g^2/f_r=0.2495$ GHz.

The [checker](fluxon_route_monitor.py) reconstructs 16,541 plotted color cells from [the arXiv vector Fig. 2(a)](https://arxiv.org/pdf/2502.07043), using the plotted axes and ignoring the fitted-line overlay when extracting signal peaks. Fits to the measured left-side ridges with a common center, free flux slope and a gapped two-branch dispersion give a 57.5–60.6 MHz gap across twelve choices of smoothing and upper-branch cut. The upper transition becomes dark near zero flux, so this independent extrapolation is sensitive to the line shape and fitting assumptions. The authors' plot overlay gives 73.55 MHz at zero. The dressed matrix reproduces that gap to 0.31 MHz and places its center about 3.9 MHz below the digitized tracks. The color-based estimate supports an excess over the 27.84 MHz nearest-neighbor-only result, while giving a smaller gap than the authors' fit. This range is a sensitivity check on a published figure, not a statistical interval from the original shots. The authors provide a separate [data archive](https://doi.org/10.13012/B2IDB-0982994_V2).

## A transferred flux quantum and a visit to zero flux are different facts

For the proposed time-domain test, prepare $m=+1$ and the corresponding displaced resonator vacuum, then evolve at zero external flux with the readout drive off. Measure the population of the $m=-1$ sector after $T=h/[2(E_f-E_e)]$, about 6.83 ns from the dressed splitting. Preparation and sector-resolved readout would have to be calibrated independently. The numerical evolution assumes perfect preparation and no additional dissipation. It gives $P_-(T)=0.9979997$, a maximum intermediate population of 0.0038685 and

$$
 D_0=\int_0^T P(m=0,t)\,dt=13.1844\ \mathrm{ps}.
$$

Suppose a model gives each run an actual flux label $X_t$ with these Born occupations. The expected accumulated time with $X_t=0$ equals $D_0$. If every run that ends at $-1$ must first reside at zero for at least $d$, then $dP_-(T)\le D_0$. In this example that proposed compulsory residence can last at most **13.21 ps**. More generally the fraction of successful transfers with residence at least $d$ is at most $D_0/[dP_-(T)]$. This bound permits arbitrarily many rapid visits or paths with zero residence. It constrains a model that requires a physical process with appreciable duration at the intermediate flux value.

To test the actual configuration law used in the [one-click detector](one-click-detector-and-record.md), take the flux projectors $\Pi_m$ tensored with the identity on the resonator. In the minimal Bell process the expected number of jumps into $m=0$ by $T$ is the integral of the positive incoming quantum currents.

$$
 \mathbb E[N_0(T)]=\int_0^T\sum_{m\ne0}
 \left[\frac{2}{\hbar}\operatorname{Im}\langle\psi_t|\Pi_0 H\Pi_m|\psi_t\rangle\right]_+dt.
$$

Each trajectory visiting zero contributes at least one incoming jump because the initial sector is $+1$. The computed expected count, 0.59736, therefore bounds the visit probability above. Subtracting it from $P_-(T)$ gives the 0.40064 lower bound on transfer without a visit. Equivariant processes with additional bidirectional traffic may have more visits at the same one-time populations. The 40.1% bound is a prediction of the minimum-current law, while the duration bound applies to any Born-equivariant flux history. Neither is a history measurement from the spectroscopy. [Dürr et al., minimal jump rates](https://arxiv.org/abs/quant-ph/0303056)

## Add a detector whose response is specific to zero flux

Use an independently calibrated monitor that clicks on $m=0$ with rate $\gamma$ and responds equally to $+1$ and $-1$. An ideal vacuum output with jump operator $L=\sqrt{\gamma}\Pi_0$ has no-mark amplitude $\exp[(-iH/\hbar-\gamma\Pi_0/2)T]|\psi_0\rangle$. For weak monitoring the probability of a mark is $\gamma D_0+O(\gamma^2)$. Keep all trials and report two probabilities at each strength, any monitor mark and transfer to $-1$ without a mark. The no-mark transfer is a joint probability, not a transfer efficiency computed only inside the surviving sample. A monitor that responds differently to the signs of the flux can erase the desired superposition directly. Calibrate that distinction with localized $+1$, $0$ and $-1$ preparations and compare with a blind control that matches ordinary circuit noise.

| Ideal monitor strength per ns | Probability of a mark by 6.83 ns | Probability of transfer without a mark |
| ---: | ---: | ---: |
| 0.1 | 0.00114 | 0.99729 |
| 1 | 0.00752 | 0.99128 |
| 10 | 0.06316 | 0.93503 |
| 100 | 0.35102 | 0.61190 |
| 1000 | 0.21529 | 0.55196 |

The strongest rows are model limits and need not be attainable by an existing readout. The downturn shows why a stronger monitor cannot be assumed to improve the fraction of original paths detected. At large rate it changes the dynamics and suppresses occupation of the monitored sector, while the direct coupling can still transfer flux. By comparison a passive classical mark with rate $\gamma$ along unchanged Born-equivariant histories has probability at most $1-\exp(-\gamma D_0)$ by Jensen's inequality. Achieving 90% passive detection would require at least 174.6/ns even before considering the impact of a real readout.

This distinguishes a measured change in flux from a detector record of how that change happened. A reproducible early mark with a higher calibrated probability at the same occupation and transfer would challenge the local residence model of that mark. A missed mark alone leaves both brief visits and a direct transition possible. The [absorption echo](jpm-absorption-echo.md) addresses a complementary stage of a Josephson counter, where later phase recovery can test whether the first absorbed excitation already selected an outcome. Here the phase-slip device supports a controlled test of whether a tunneling history has become physically readable.

The checker compares two flux and oscillator truncations, two time grids, the extracted spectral splitting, and the weak-rate derivative against the unmonitored occupation integral. It uses NumPy, SciPy and PyMuPDF and checks the source PDF by SHA-256. The archive landing page was inaccessible from the analysis environment, so the empirical recheck uses the paper's plotted data.
