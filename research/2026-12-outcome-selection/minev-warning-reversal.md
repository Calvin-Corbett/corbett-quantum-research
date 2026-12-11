# When a detector warning still leaves the outcome reversible

A superconducting experiment already shows one physical process that can push a system toward a definite outcome. A readout of an auxiliary bright level keeps testing whether the atom is in the ground branch. A quiet interval makes the dark branch increasingly likely. Tomography and phase-dependent feedback show that the ground and dark branches can still interfere during that interval, including after the direct drive between them has been turned off. The warning therefore cannot mark a universally final ground-or-dark choice in this apparatus. See Minev et al., [To catch and reverse a quantum jump mid-flight](https://doi.org/10.1038/s41586-019-1287-z), Figs. 3–4 and Extended Data Fig. 3.

## What the detector does

The artificial atom has a ground state $G$, a dark excited state $D$ and an auxiliary bright state $B$. The apparatus drives $G\leftrightarrow B$ and monitors $B$ through a dispersively coupled readout cavity. A click is a thresholded transition in the monitored $B$ record. The advance warning is a period without another click after a click. It need not be a direct readout of $D$. The direct $G\leftrightarrow D$ drive initially prepares amplitudes with a phase reference. In the drive-off version the paper sets its timing parameter $\Delta t_{\rm on}=2\,\mu\mathrm{s}$ and continues monitoring during the remainder of the no-click window.

In an idealized drive-off interval, let $h_G(t)$ and $h_D(t)$ be the no-click probabilities for the two basis inputs. A conditional diagonal filter multiplies the two amplitudes by $\sqrt{h_G}$ and $\sqrt{h_D}$, up to phases. With negligible population transfer and $Z=p_D-p_G$ on the normalized $GD$ subspace, the conditional odds obey

$$
\frac{1+Z(t)}{1-Z(t)}
=\frac{h_D(t)}{h_G(t)}\frac{1+Z(0)}{1-Z(0)}.
$$

Here the time origin is the start of the modeled drive-off interval. Different constant click hazards give a straight line in log odds with slope $\Gamma_G-\Gamma_D$. The central drive-off markers with $|Z|\leq 0.5$ give a descriptive slope of $0.816\,\mu\mathrm{s}^{-1}$ and an RMS residual of $0.037$ in log odds. The same odds equation also holds if a definite hidden label was assigned at the start and quieter runs were selected. The phase coherence is what distinguishes a conditional quantum filter from an ensemble of already projected $G/D$ states. The slope is a summary of the selected markers. Population transfer, dephasing and imperfect monitoring are relevant in the full experiment.

## What an early final choice would imply

Let $f$ be the fraction of the warning-selected, normalized $GD$ subensemble whose state had already undergone an exact $G/D$ projection after direct-drive switch-off and by the time of tomography. Assume any such projected component remains diagonal in $G/D$ until tomography, with any allowed leakage or return preserving this diagonality. The measured state $\rho$ then contains a diagonal positive term of trace $f$. If $c=\rho_{GD}$, positivity of the remainder implies

$$
2|c|\leq 1-f.
$$

The bound follows from $|c|^2\leq ab$ for the two remaining populations $a,b$, and $2\sqrt{ab}\leq a+b$. The exact maximum for known populations $p_G,p_D$ is $1-2|c|$ when both populations are at least $|c|$. Otherwise the smaller population $p$ is retained in the remainder and its larger partner must be at least $|c|^2/p$, giving $1-p-|c|^2/p$. For $c=0$, the entire state can be diagonal. Conditioning can reweight the already-projected histories and the other histories differently, so this bound refers to the histories that enter the stated tomography sample.

I digitized the measured vector markers in Fig. 3c. At the closest sampled time to $Z=0$, $\Delta t_{\rm catch}\approx4.54\,\mu\mathrm{s}$, they give $(X,Y,Z)\approx(0.569,0.007,0.007)$. In the physical model just stated, at most about **43%** of that sampled subensemble can have been sharply projected during the drive-off interval. At the largest observed transverse coherence, the separate $3.76\,\mu\mathrm{s}$ sample gives about **38%**. The midpoint is the primary comparison, and the earlier sample was selected by its observed coherence. These percentages are algebraic limits on the plotted central values. The paper makes the underlying observations available upon reasonable request, so the digitization does not supply formal confidence limits.

For the coherent-control cross-check, a calibrated phase-scanned $\pi/2$ rotation makes the first harmonic of $P_G-P_D$ have amplitude $2|\rho_{GD}|$ in the ideal analyzer. An exactly diagonal $GD$ state contributes zero. The marker fits in Fig. 4b, with the direct drive on before the reversal, give amplitudes of $0.330$ and $0.330$ for $P_G$ and $P_D$, respectively. They oppose one another ($0.660$ in the difference, $0.0004$ in the sum). The filled markers in the random-time control give only $0.004$ for $P_G$. Extended Data Fig. 3 independently reports the phase-dependent feedback with the direct drive switched off. The numeric drive-off projection bound above comes from the calibrated tomography in Fig. 3c.

## What a continuous selection clock would need

An independent Poisson clock is one concrete law to test. Suppose an event on that clock projects exactly in $G/D$, is independent of the initial state and detector, and leaves the probabilities of the later no-click and $GD$ acceptance flags unchanged. The last assumption holds for an ideal diagonal filter, since projection changes only the off-diagonal entry of the unread state and such a filter's success depends only on the populations. Under these assumptions the event fraction in the selected sample is $1-e^{-\Lambda}$, where $\Lambda$ is the integrated hazard during the drive-off interval. The midpoint bound therefore requires $\Lambda\lesssim -\ln(0.569)\approx0.565$. In the idealized model with constant rate and a $2.54\,\mu\mathrm{s}$ drive-off interval, this is about $0.22\,\mu\mathrm{s}^{-1}$. This is a central-value calibration target for that model. A different selection clock can change which runs reach the warning or how they evolve. Equating selected and unselected clock fractions then requires a separate calibration of acceptance.

## The experimental discriminator

A repeat can explicitly calibrate regeneration. Prepare $G$ or $D$ at the start of the drive-off interval, use the same readout, selection and analyzer, and upper-bound the conditioned transverse coherence produced from either input by $r$. A proposed exact projection anywhere later in the window calls for repeating these controls at the proposed projection times, with the detector and controller in the corresponding states. If $r$ bounds every projected component admitted by the model and $V_{\rm low}$ is a lower confidence limit on the measured coherence, then

$$
f\leq \min\!\left(1,\frac{1-V_{\rm low}}{1-r}\right), \qquad r<1 .
$$

This follows because the two components contribute at most $rf$ and $1-f$ to the transverse coherence by the triangle inequality. A working physical account of finality still needs to say what event makes recovery fail when the detector record itself is included in the controlled system. The no-click state update explains the monitored flight and constrains the timing of a putative exact $G/D$ selection. This data set provides neither a rate for unconditioned irreversible events nor a new law for what makes a final record definite.

## Reproduction

Download the [Yale-hosted Nature PDF](https://rsl.yale.edu/sites/default/files/2024-08/2019-Z.%20Minev-To%20catch%20and%20reverse%20a%20quantum%20jump%20mid-flight-s41586-019-1287-z.pdf). Run `python minev_warning_reversal_check.py path/to/paper.pdf` with PyMuPDF and NumPy. The checker validates the PDF hash, extracts marker centers by path size and fill color, calibrates to the printed axes, and excludes the plotted continuous curves. The vector inputs are 38 points per axis in Fig. 3c and 31 points per series in Fig. 4b. The fitted amplitudes and projection limits are rounded to reflect the supporting figures.
