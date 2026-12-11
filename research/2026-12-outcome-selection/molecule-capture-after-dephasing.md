# Can a detector still latch after losing phase?

An always-on microwave counter uses a bright state to receive a photon, a pump to move the excitation, and decay into a dark state to leave a readable flag. A phase disturbance during capture can reduce the component that scatters coherently. It can also leave the excitation available to reach the flag. We can test those possibilities by measuring reflected microwave power and final flag populations at fixed linewidth. [Kulkarni et al., experiment and Appendix E](https://arxiv.org/abs/2608.12972).

## Which process is being tested

In the superconducting artificial molecule, the incident microwave excites the symmetric state \(|s\rangle\) from \(|g\rangle\). A driven transition couples \(|s\rangle\) to \(|b\rangle=|2_-\rangle\); decay from \(|b\rangle\) populates the long-lived anti-symmetric flag \(|a\rangle\). The continuous readout resolves changes in the flag. It also broadens the transitions from \(|g\rangle\) to the capture states. The authors report a continuous count-efficiency maximum near 47% and a decline with stronger readout.

The amplitude calculation in their Appendix E adds half widths \(w/4\) and \(w/2\) to the \(g\)-to-\(s\) and \(g\)-to-\(b\) coherences. That gives a scattering-amplitude prediction. A linewidth alone leaves open whether the suppressed amplitude represents loss out of the capture states or a phase disturbance that leaves their populations available. Phase disturbance and true population loss make different predictions for the total flag probability. The distinction between coherent and incoherent scattering under dephasing also occurs in other waveguide systems. [Correlated dephasing in single-photon scattering](https://doi.org/10.1088/1367-2630/aae73b).

## Match the amplitude and vary the population dynamics

Work on resonance at vanishing incident photon flux \(\Phi\). Let \(G\) be the return rate from \(|s\rangle\) to the input line, \(K\) the decay rate from \(|b\rangle\) to the flag, and \(\Omega\) the pump matrix element. The input drive matrix element is \(u=\sqrt{G\Phi}\). Define

\[
A=G/2+w/4,\qquad B=K/2+w/2,\qquad D=AB+\Omega^2 .
\]

The steady-state weak-drive coherences with the ground state are \(\rho_{sg}=-iuB/D\) and \(\rho_{bg}=-u\Omega/D\) to leading order. The squared amplitude for conversion, with the same widths as Appendix E, is

\[
\eta_{\rm amp}=GK\Omega^2/D^2.
\]

The same two coherences arise from diagonal Lindblad operators on \(g,s,b\). Write \(\boldsymbol\ell_g=0\), \(\|\boldsymbol\ell_s\|^2=w/2\), and \(\|\boldsymbol\ell_b\|^2=w\) for their vectors of real diagonal entries. These operators change relative phases and leave the level populations unaltered by the dephasing term. Their normalized correlation \(r\in[-1,1]\) is free at fixed ground-state linewidths. They damp the coherence between the two capture states at the rate

\[
\gamma_{sb}=\frac{\|\boldsymbol\ell_s-\boldsymbol\ell_b\|^2}{2}
=\left(\frac34-\frac r{\sqrt2}\right)w.
\]

Put \(\Lambda=(G+K)/2+\gamma_{sb}\), \(x=\rho_{ss}\), \(y=\rho_{bb}\), and \(z=\operatorname{Im}\rho_{sb}\). The stationary equations at leading order in \(\Phi\) are

\[
0=-Gx-2\Omega z+2u^2B/D,\qquad
0=-Ky+2\Omega z,\qquad
0=-\Lambda z+\Omega(x-y)+u^2\Omega/D.
\]

Since a physical flag is created at rate \(Ky\), the total probability per incident photon is

\[
\eta_{\rm flag}
=\frac{2K\Omega^2(G+2B)}
 {D[\Lambda K+2\Omega^2(1+K/G)]}.
\]

The two probabilities agree at \(w=0\). At large \(w\) and fixed \(r\), the total phase-disturbed flag probability here falls as \(w^{-2}\), while the squared amplitude falls as \(w^{-4}\). Thus their difference can be large with the same widths and pump. The dephasing model is a controlled white-noise benchmark. The experiment's readout has a finite correlation time and a non-Lorentzian spectrum, so the benchmark is not a reformulation of the experiment's microscopic noise.

## Check the scale against the plotted detector

I extracted the seven efficiencies in Fig. 3d from their vector markers. The peak is \(0.470\) at \(\Gamma_m/2\pi\simeq0.100\,\text{MHz}\). The highest readout setting gives a registered efficiency of \(0.231\) at \(\Gamma_m/2\pi\simeq1.582\,\text{MHz}\). The reported photon-number calibration maps \(\bar n=20.5\) to about \(1.581\,\text{MHz}\). The linewidth there has increased from about \(0.33\) to \(4.10\,\text{MHz}\), giving \(w/2\pi\simeq3.77\,\text{MHz}\). With the paper's independently calibrated \((G,K,\Omega)/2\pi=(7.26,1.32,2.17)\,\text{MHz}\), the benchmark gives

| Model at the highest readout setting | Flag or amplitude probability | Predicted incoherent reflection |
| --- | ---: | ---: |
| Squared amplitude with added widths | 0.169 | Widths alone leave this open |
| Diagonal white noise, anticorrelated shifts | 0.391 | 0.592 |
| Diagonal white noise, uncorrelated shifts | 0.458 | 0.525 |
| Diagonal white noise, common shifts | 0.552 | 0.431 |

These are bench predictions for capture before readout and omit other losses. They cannot be directly identified with the measured registered probability of \(0.231\). For example, an independent measurement of the flag-reporting probability at the highest setting would be needed to explain that count with a particular noise model. Matching the white-noise flag predictions to \(0.231\) by a reporting factor alone would require factors ranging from \(0.418\) to \(0.591\). The amplitude column above uses the measured linewidth as a scale, while the paper's curve uses its calculated width. The digitization reproduces displayed points, without raw records or repeat scatter. [Fig. 3d and Appendix E–I](https://arxiv.org/abs/2608.12972).

There is also a one-sided consistency check. If the added half widths are treated entirely as loss, the registered efficiency cannot exceed \(\eta_{\rm amp}\) within the paper's product model. At the highest setting, \(0.231\) requires \(w/2\pi\le2.93\,\text{MHz}\) even with perfect flag reporting, compared with the measured-width estimate of \(3.77\,\text{MHz}\). This is a central-value comparison of two calibrations and a model prediction. It carries no significance claim and depends on assigning the measured anti-symmetric linewidth increment to the capture-state widths in Appendix E.

## A direct test of what happened before the click

1. Keep the input weak, measure the coherent reflected field, and also integrate the reflected power after subtracting the calibrated input noise. Independently read the flag promptly after short capture pulses with the strong reporting tone applied after capture. Calibrate that reporting step by preparing \(|a\rangle\) directly and reproducing the same waiting and readout sequence.
2. Compare with a controlled diagonal-noise calibration. In the benchmark, all three noise correlations give the same coherent reflection \(R_{\rm coh}=|1-GB/D|^2\). In the absence of other loss, input count balance is \(R_{\rm coh}+R_{\rm inc}+\eta_{\rm flag}=1\). Here \(R_{\rm inc}\) is the total reflected photon probability beyond the coherent contribution. A matched-width loss model instead sends the missing probability to loss ports. Varying correlations between the Stark shifts of the capture states keeps the two ground-state linewidths fixed while shifting the partition between reflection and flags.
3. Record the perturbing phase or environmental signal separately when possible. An engineered random Stark phase can give the diagonal-noise equation without yielding a record of which capture state actually held the excitation. To test an outcome mechanism, the hypothesized record should discriminate calibrated capture alternatives and constrain recovery of phase in the corresponding superposition. In the device studied here, the flag is the long-lived population created by the \(b\)-to-\(a\) transition. The extent to which an earlier interaction produced an actual outcome remains a separate experimental question.

The proposed comparison measures population transfer, phase disturbance and the electronics' report independently. A gravity-noise proposal that supplies diagonal phase disturbance belongs to the same comparison. Turning that noise into a selection mechanism would require a physical record or a distinct prediction for the controlled test.

Run `python molecule_capture_after_dephasing_check.py ARXIV_PDF` with PyMuPDF and NumPy to verify the figure extraction, rates, and independent density-matrix calculation.
