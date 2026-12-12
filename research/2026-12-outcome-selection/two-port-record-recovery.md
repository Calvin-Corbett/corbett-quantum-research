# Where does a two-port detector lose the information needed for reversal?

Wang et al. built a superconducting qubit readout that separately tapped the transmitted and reflected signals and interfered the remaining halves. In their measured spectra the constructive output concentrates about **98.7% of the two hybrid inputs' difference power** at the best sampled frequency. The cavity's independent linewidth calibration says that about **35.2% of the total radiated difference power** leaves via internal loss instead of the transmission line. Together these numbers separate two physical contributions to missing coherence. The experiment measured output fields from prepared basis states. The phase-recovery comparison developed here remains prospective. [Wang et al., Fig. 3 and Table S1](https://doi.org/10.1088/0256-307X/38/11/110303)

## Record power at finite time

In a linear dispersive readout with a coherent probe and vacuum baths, write $a_g(t)$ and $a_e(t)$ for the two classical cavity amplitudes conditional on the qubit basis states. For each Markov output $j$ of decay rate $\kappa_j$, the difference between its two outgoing waves is $\delta_j(t)=-\sqrt{\kappa_j}[a_e(t)-a_g(t)]$ up to a fixed port phase. The incident probe cancels in this difference. Define the contribution of a port to loss of fringe contrast through time $T$ as

$$
W_j(T)=\frac12\int_0^T|\delta_j(t)|^2\,dt .
$$

This is the negative logarithm of the overlap magnitude of the port's two coherent waveform states. The cavity itself contributes $W_{\rm cav}(T)=|a_e(T)-a_g(T)|^2/2$ if its state is left uncontrolled at that time. If $V_0$ is a matched no-write Ramsey visibility, the linear vacuum model gives $-\ln(V_{\rm raw}/V_0)=W_{\rm cav}+\sum_j W_j$ before any field erasure. Added qubit noise or a proposed sharp projection supplies a separate residual factor. The identity $W_{\rm int}/W_{\rm ext}=\kappa_i/\kappa_c$ follows from the common amplitude difference, where $\kappa_c$ includes both external directions. It holds for any probe shape in this single-mode, constant-coupling model, and includes the emitted ringdown if that interval is recorded. Loss inferred from linewidth therefore supplies a calibration even for a port the receiver cannot directly access. A thermal bath, qubit transitions during readout or multimode loss needs a more complete model.

## A check that holds the write fixed

For the two observable waveforms $\delta_T,\delta_R$ after any calibrated cable delays, put

$$
C=\frac12\int_0^T \delta_T(t)^*\delta_R(t)\,dt.
$$

A balanced hybrid with relative phase $\phi$ gives the two output weights

$$
W_\pm(\phi)=\frac{W_T+W_R}{2}\pm\operatorname{Re}(e^{i\phi}C).
$$

This changes where the record can be accessed at fixed qubit probe. If the two waveforms differ only by a complex factor, a lossless hybrid with the matched splitting can put all their difference power in one output. For general waveforms, the largest weight collectible in one output of any frequency-independent lossless two-port mixer is the top eigenvalue of $\left(\begin{smallmatrix}W_T&C\\C^*&W_R\end{smallmatrix}\right)$. That follows by maximizing its Rayleigh quotient over the normalized combining vector. Residual distinguishability in the other output can therefore come from a calibrated waveform mismatch even when the receiver phase has been optimized.

With phase-sensitive homodyne detection of a coherent output mode along the quadrature conjugate to its displacement difference, the basis branches have identical outcome densities. The voltage reports a phase that can be corrected. This removes that port's overlap exponent from the remaining coherence loss, as in the [amplifier loss calculation](amplifier-preloss-eraser.md). If $V_+(\phi)$ applies this correction on one output and $V_{\rm both}$ on both outputs of the same hybrid, the complement yields

$$
\log V_+(\phi)+\log V_+(\phi+\pi)=\log V_{\rm raw}+\log V_{\rm both}.
$$

The relation holds with equal calibrated efficiency for the two outputs and the same other losses in all settings. It tests whether the missing phase follows the observable split. A common upstream dephasing factor cancels from this comparison. To test an extra loss one must also measure the absolute $-\log(V_{\rm both}/V_0)$ and compare it with the independently calibrated ordinary terms, including internal loss, any cavity field still present, all taps and receiver inefficiency.

## What the device parameters and measured curves imply

I extracted the 93 vector vertices in each of the three basis-state separation curves in Fig. 3. At the common drive frequency where the constructive separation is largest, about 7.97520 GHz, the plotted distances are $D_T=3.230$, $D_R=3.443$ and $D_+=4.689$ in the paper's calibrated I/Q units. The corresponding balanced-mixer estimate is $D_+^2/(D_T^2+D_R^2)=0.9867$ for the power in the monitored hybrid output. Using the individual spectral maxima instead reproduces the paper's enhancement convention, giving amplitude ratio $2D_+^{\rm max}/(D_T^{\rm max}+D_R^{\rm max})=1.391$. A weighted cosine fit to the five measured points in the inset gives peak amplitude 1.398 and phase offset $-0.057$ rad. The reported bars were used as weights. These are digitized central values. In particular the inferred unmonitored hybrid power uses the paper's relative calibration and a balanced lossless hybrid model; that output was terminated in the actual experiment.

For the same cavity, Q2 in Table S1, $Q_i=10502$ and $Q_c=5704$. The linewidth is $\kappa/(2\pi)=2.158$ MHz, corresponding to a cavity energy lifetime of 73.8 ns. The calibrated internal loss fraction is

$$
\frac{\kappa_i}{\kappa_i+\kappa_c}=\frac{Q_c}{Q_c+Q_i}=0.3520 .
$$

This percentage quantifies the emitted overlap exponent. It survives an ideal erasure of both external outputs in the specified model. The actual Fig. 2 wiring also sends half of each external signal to direct taps before the hybrid. If only its bright output is phase-corrected with ideal detection, the bookkeeping above allows recovery of about 32.0% of the total emitted exponent. If the bright output and both direct taps are phase-corrected, the corresponding ideal share is 64.4%. These model numbers refer to the calibrated narrowband response after ringdown. One must integrate the pulsed complex traces for an actual recovery prediction. The fast qubit relaxation reported for Q2 also calls for short pulses or an independent population-transfer control.

An experiment on this geometry can test the phase sum rule by swapping the hybrid outputs after the same write. A second control can vary $\kappa_i/\kappa_c$ while keeping the measured external difference energy fixed. The ordinary internal log loss then varies as $(\kappa_i/\kappa_c)W_{\rm ext}$. An extra selection law would need a calibrated contribution beyond this relationship to be identifiable with that control. Both comparisons require protected phase tomography or a protected reference, alongside ordinary readout. The published spectra demonstrate where external record information goes. They supply no observation of the additional loss that would be needed to establish a new physical process.

Run `python two_port_record_recovery_check.py path/to/paper.pdf` with NumPy, SciPy and PyMuPDF. Use the [arXiv source PDF](https://arxiv.org/pdf/2111.00736). The checker verifies its hash, reconstructs the spectral curves and measured inset points, and verifies the complementary-port sum rule on complex waveforms.
