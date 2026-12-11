# How many outcomes could a photon receiver have fixed halfway through its pulse?

**Result.** A published feedback detector distinguishes opposite-phase superpositions of vacuum and one photon. When its first stage receives 30% of the pulse, the reconstructed whole-detector error is about 5.25%. That accuracy excludes a photon-number projection of the remaining field on more than **15.4%** of runs if the projection occurs independently of the first detector record. If its occurrence can depend on that record, the sharp bound is **38.1%**. Both statements concern a physical projection that erases the number coherence of the still-unmeasured pulse, with only classical feedback from the consumed prefix. The different bounds quantify why an average click curve alone cannot test a history-dependent selection law. [Izumi, Neergaard-Nielsen and Andersen](https://doi.org/10.1103/PhysRevLett.124.070502)

## What was actually measured

The receiver displaces an optical pulse and counts photons in an initial time bin. Depending on that binary record it changes the displacement of the rest of the pulse, counts again, and reports the parity of the two registered results. The authors use coherent probe states to reconstruct the detector's outcome effects and infer the discrimination error for $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. A photon-number projection removes the distinction between these two input states. The order of the physical operations means that a projection **after** the first stage can leave the phase information already present in its classical record.

The [checker](adaptive_detector_cut_check.py) extracts the seven experimental markers and error bars from the vector [arXiv Fig. 3(a)](https://arxiv.org/pdf/1910.03852). At the 0.30 split it reads $P_{\rm err}=0.05251$ with plotted half-bar 0.00228. These are digitized tomography estimates. They are neither separately prepared single-rail shots nor a new confidence interval. Use $x$ for the fraction of a single photon's wavepacket already sent into the first stage. The nominal pulse-duration fraction gives $x$ for a flat pulse. In a new test, calibrate the integrated pulse intensity directly, including the feedback delay.

## The part of the outcome that a first click could have settled

The prefix $P$ and suffix $S$ are distinct temporal modes. Before the first measurement, the two input states can be written as

$$
 |\psi_\pm\rangle=\frac{
 |0_P0_S\rangle\pm\sqrt{x}|1_P0_S\rangle
             \pm\sqrt{1-x}|0_P1_S\rangle}{\sqrt2}.
$$

The first measurement consumes the prefix and passes its classical outcome $r$ to the second stage. Let its positive effect on the prefix vacuum and one-photon subspace be $E_r=\begin{pmatrix}a_r&c_r\\c_r^*&b_r\end{pmatrix}$. These effects sum to the identity, and $|c_r|^2\le a_rb_r$. Residual control of a coherent quantum output of the first meter is outside the model. The difference between the two unnormalized conditional states of the suffix, before any extra event, is

$$
 \Delta_r=\begin{pmatrix}
 2\sqrt{x}\operatorname{Re} c_r&\sqrt{1-x}\,a_r\\
 \sqrt{1-x}\,a_r&0
 \end{pmatrix}.
$$

The diagonal difference is phase information already available in the prefix record. A projective number event in the suffix removes the off-diagonal term. If it physically acts with probability $f$ independently of $r$ and the remaining input, and its occurrence and result are unavailable to the decoder, the off-diagonal term is multiplied by $1-f$. The optimal subsequent receiver, even with unrestricted conditional quantum measurements on the suffix, obeys the binary state-discrimination bound

$$
 \chi:=2P_{\rm success}-1
 \le \frac12\sum_r\|\Delta_r^{(f)}\|_1
 \le\sqrt{x+(1-x)(1-f)^2}.
$$

The last inequality uses $|c_r|^2\le a_rb_r$ and Cauchy–Schwarz with $\sum_r a_r=\sum_r b_r=1$. A two-outcome ideal phase measurement in the prefix and the corresponding conditional optimum in the suffix saturate this bound. If $\chi^2>x$, then $f\le1-\sqrt{(\chi^2-x)/(1-x)}$. In particular even a perfect suffix number projection on every trial allows at most $(1+\sqrt{x})/2$ correct guesses. The remaining distinction comes entirely from the classical prefix record. [Helstrom discrimination formula and experimental setting](https://doi.org/10.1103/physrevlett.124.070502)

## A first-click rule can select some histories more often

If the occurrence rate can depend on the first record, allow the decoder to learn whether the projection occurred. This relaxation also covers the case with a hidden flag. Any prefix record with a probabilistic flag can be split into two effects weighted by the flag probabilities, one projected and one unprojected. Let $A=\sum_{\rm flag}a_r$ and $B=\sum_{\rm flag}b_r$. The total projected fraction across the equal input priors is

$$
 f=(1-x/2)A+(x/2)B.
$$

The largest discrimination bias for those values is

$$
 \chi \le \sqrt{x AB}+
 \sqrt{(1-A)\{x(1-B)+(1-x)(1-A)\}} .
$$

The first term is the best information in the projected group's prefix. The second retains the suffix coherence in the unprojected group. The same positivity and Cauchy–Schwarz argument applies to each group. Sharpness is explicit. Use the two prefix effects constructed from vectors $(\sqrt A,\pm\sqrt B)/\sqrt2$ for the projected group and the two vectors $(\sqrt{1-A},\pm\sqrt{1-B})/\sqrt2$ for the other group. Their effects sum to the identity and achieve the two terms with the best conditional final measurement. This class permits the flag to depend on a physical prefix measurement, while assuming a given prefix effect and reported flag govern both possible inputs. It does not model an extra rule that is allowed to know the prepared symbol.

Maximizing the displayed bound over the one remaining variable at fixed $f$ and inverting it gives the record-dependent cap. The arithmetic uses the same detector data in both columns.

| Nominal prefix fraction | Reconstructed error | Independent unreported projection cap | Record-dependent projection cap |
| ---: | ---: | ---: | ---: |
| 0.10 | 0.06205 | 13.90% | 27.80% |
| 0.30 | 0.05251 | 15.40% | 38.05% |
| 0.50 | 0.05504 | 23.59% | 50.06% |
| 0.70 | 0.06293 | 53.76% | 82.14% |
| 0.90 | 0.07720 | 100% | 100% |

At the 0.30 split increasing the error by one plotted half-bar changes the two caps to 16.09% and 39.27%. The deterioration near the end is physical. Most usable phase information may have entered the prefix record already, so final discrimination no longer tells us much about events in the suffix. The split scan changes the receiver settings with the split, so its rows are separate intervention bounds rather than observations of one universal time-dependent fraction.

## Check a physical midpoint event directly

Keep the first-bin click record and predeclare separate analyses for its click and no-click classes. Characterize the prefix effects $E_r$ with calibrated probes, then repeat the discrimination with a controlled suffix dephaser at the stage boundary. A random $0$ or $\pi$ phase on the suffix with the flag ignored realizes the same unconditioned channel as number projection on the vacuum–one-photon subspace. A control arm keeps the random phase bit and reverses that phase before the second counter. This holds the pulse intensity and timing schedule fixed while changing the available phase information. The projection interpretation is a hypothesis about an actual irreversible write. Random phase and reversal calibrate the ordinary noise channel without assuming such a write occurred. If the physical selector claims to act only when an early photon is reported, the click-conditioned data and the calibrated $E_r$ are needed to make the sharper history-specific test.

The [adaptive confidence analysis](adaptive-count-phase.md) separated readout confidence from conditional phase. Here published detector tomography supplies information about phase sensitivity at a specific timing boundary, and the calculation bounds how much early loss of phase could fit it. The [verification script](adaptive_detector_cut_check.py) checks the PDF hash, both exact attainment constructions and their trace norms in 500 seeded cases, and reproduces the numerical split scan. The controlled-dephaser comparison remains prospective.
