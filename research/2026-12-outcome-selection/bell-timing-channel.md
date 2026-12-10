# Can detector times alone carry Bell correlations?

**Result.** Two local detector clocks can show Bell correlations in their waiting times even when their path labels are never read. A calibrated difference between the two outcome-dependent rates is sufficient, with no change in the distant station's marginal timing. In an ideal maximally entangled experiment with exponential clocks, the sharp fast-to-slow rate ratio for identical, setting-independent time binning is about 24.445. A second detector instrument gives exactly the same timestamp statistics while permitting coherent reversal. A timing violation alone therefore leaves the physical moment of choice open.

## 1. Give each channel a local rate

In each Bell trial, an independently prepared herald defines the start of both local stopwatches. At one station, setting \(x\) defines orthogonal projectors \(P_{+|x},P_{-|x}\). Couple those sectors to a local ready-to-click degree of freedom with rates \(\lambda_+,\lambda_->0\), called fast and slow when \(\lambda_+>\lambda_-\). Use fixed rates during a local window \([0,D]\), no resetting after the first click, and no transition between sectors except the readout. A local quantum-jump instrument with distinct label channels gives first-event Kraus densities \(\sqrt{\lambda_j}e^{-\lambda_j t/2}P_{j|x}\). Its effect per unit time, when only the timestamp is reported, is
\[
 E_x(t)=\sum_{j=\pm}\lambda_j e^{-\lambda_j t}P_{j|x},\qquad
 E_x(\bot)=\sum_{j=\pm}e^{-\lambda_jD}P_{j|x}.
\tag{1}
\]
Here \(\bot\) is a missing timestamp by the deadline and gets its own outcome. The integral of \(E_x(t)\) plus \(E_x(\bot)\) is identity. For both stations the effects act on separate tensor factors, giving the joint law \(\operatorname{tr}[\rho(E_x(t_A)\otimes E_y(t_B))]\) and marginal laws independent of the other station's setting. This model uses local clocks and a joint quantum input. It has no rule for deciding which of the spacelike clicks comes first globally. [Quantum-jump measurement](https://doi.org/10.1103/PhysRevLett.68.580)

Write \(f_\pm\) for the timestamp probability densities including the atom \(\bot\), \(\bar f=(f_++f_-)/2\) and \(\Delta f=(f_+-f_-)/2\). For unbiased label marginals and label correlator \(C_{xy}=\mathbb E[j_Aj_B\mid x,y]\), the time law is
\[
 p(t_A,t_B\mid x,y)=\bar f_A(t_A)\bar f_B(t_B)
                        +C_{xy}\Delta f_A(t_A)\Delta f_B(t_B).
\tag{2}
\]
The total variation distance of this law from the product of its marginal clocks is \(|C_{xy}|d_A d_B/2\), where \(d_i=\operatorname{TV}(f_{+,i},f_{-,i})\). For two identical uncensored clocks the covariance is \(C_{xy}(\lambda_+^{-1}-\lambda_-^{-1})^2/4\). If the two rates are equal at either station, these timing correlations vanish. A timing-dependent detector cannot in general have independent timestamps in the actual joint experiment, even when its own marginal timestamp distribution is independent of the distant setting.

## 2. Use only locally binned times in the Bell test

At each station assign \(+1\) to a timestamp before a fixed common cutoff \(t\le D\), and \(-1\) otherwise, including the atom \(\bot\). Retain every heralded trial and use fixed time origins independent of remote clicks. There is no pairing or exclusion by coincidences. Direct analysis of Bell tests with time-tag records uses the same distinction between local time data and remote coincidence selection. [Bell inequalities for time-tag records](https://doi.org/10.1103/PhysRevA.91.032105)

Define \(\tau=\lambda_-t\), \(r=\lambda_+/\lambda_-\), \(x_s=e^{-\tau}\), \(x_f=e^{-r\tau}\), and
\[
 b=1-x_s-x_f,\qquad d=x_s-x_f .
\]
The conditional mean of the binned time at either station is \(b+dj\) for label \(j\). For a maximally entangled input with unbiased label marginals, axes at the CHSH optimum, and signs with sum 2, this gives
\[
 S_{\rm time}=2b^2+2\sqrt2\,d^2 .
\tag{3}
\]
A constant answer gives exactly 2. Both the bias term and the outcome-dependent gain have to enter the optimization.

For identical clock laws at the two stations, (3) also gives the optimum in the class of **setting-independent binary maps of time**, allowing different maps on the two sides and arbitrary choices of projective qubit axes. To see this, for any single-station bounded score let \(b_i\) be its midpoint conditional mean and \(d_i\) be its half-difference on the two inputs. The CHSH bound from the two label means is \(2[|b_Ab_B|+\sqrt2|d_Ad_B|]\). By Cauchy–Schwarz it is at most the largest identical-map score \(2(b^2+\sqrt2 d^2)\), attainable with matching maps and Bell axes. To optimize the single-station pair, linearize this quadratic in the direction of a maximizing \((b,d)\). A map that maximizes the resulting linear score has at least as large a quadratic score, again by Cauchy–Schwarz. Such a linear score is a likelihood-ratio test of \(f_+/f_-\). For exponential waiting times this ratio decreases with time, and the no-click atom has even lower ratio than the last timestamp. Thus some optimum is a time threshold, its reversal, or a constant. This argument permits randomized local time processing within the same setting-independent class.

Solving \(S_{\rm time}=2\) and its time derivative equal to zero yields the critical \(r=24.445059\) at \(\tau=0.143881\), if the spacelike window permits that cutoff. An exact one-variable characterization uses \(x=x_s\in(2/(1+\sqrt2),1)\), the positive root \(y_*(x)<x\) of \((1-x-y)^2+\sqrt2(x-y)^2=1\), and the minimum of \(\log y_*(x)/\log x\). For a fixed \(x\), the threshold score is convex in \(y=x_f\). It starts below 2 at \(y=x\) and can exceed 2 only when \(x>2/(1+\sqrt2)\) and \(y<y_*(x)\). The numerical boundary is also checked by a tangency with negative curvature. At fixed \(r>2\), \(S_{\rm time}-2\) is a sum of five distinct real exponentials and has at most four real zeros counted with multiplicity, by iterated Rolle's theorem. It vanishes at \(\tau=0\) and is negative immediately afterward and at large \(\tau\). A double zero at a local maximum inside this range leaves no room for two additional positive-time crossings. This verifies the global threshold in the chosen map class. If the map is required to be unbiased, \(b=0\), the necessary ratio instead rises to 30.536955. For a shorter window constrain \(\tau\le\lambda_-D\).

## 3. Apply the encoding calculation to real Bell outcome frequencies

For arbitrary measured label distributions, still using identical time maps, (3) generalizes to
\[
 S_{\rm time}=2b^2+b d\sum_{xy}s_{xy}\mathbb E[j_A+j_B\mid x,y]+d^2 S_{\rm label}.
\tag{4}
\]
The script reuses the checksum-verified [superconducting Bell archive reader](bell_setting_dependent_deadline_check.py) and all recorded trials. The stored binary data give \(S_{\rm label}=2.074724469\) and the signed marginal term \(-0.097832637\). Assigning the fast rate to the polarity that makes the marginal term assist the positive bias at the optimum gives a critical ratio about 369.498 at \(\tau=0.016245\), using the exact empirical frequencies in (4). With the other polarity assignment it is about 384.719. These are point predictions for a proposed timing encoder applied to the observed label statistics, with no claim that the encoded timestamps were measured. The archive does not contain the required per-outcome clock calibration or timestamp for that experiment. [Storz et al.](https://doi.org/10.1038/s41586-023-05885-0) [Public data](https://doi.org/10.3929/ethz-b-000624026)

A laboratory can calibrate the two conditional waiting laws by preparing each eigenstate separately, use a fixed causal deadline, then run a timestamp-only Bell test. A programmable local delay after an existing label measurement can first calibrate timing transfer and analysis. That implementation would test the encoding, with the original label already supplied by another detector. A clock whose physical transition rate depends directly on the two quantum sectors is needed to test the proposed stage of outcome formation. Violation using only the time record excludes local shared instructions for those records under ordinary Bell assumptions. It does not make their marginal delay a controllable signal between the stations.

## 4. Test what the physical clock left behind

Equation (1) also describes a detector with **one coherent jump channel** \(\sqrt{\lambda_+}P_{+|x}+\sqrt{\lambda_-}P_{-|x}\) on its ready subspace. The state update for a time \(t\) is a single Kraus density \(M_x(t)=\sqrt{f_+(t)}P_{+|x}+\sqrt{f_-(t)}P_{-|x}\), with the analogous map for \(\bot\). This requires the same monitored output mode for both branches, with no inaccessible record of the label. A detector with two distinguishable, subsequently ignored jump channels instead records the label in its environment, destroying the off-diagonal on a counted trial. Both have exactly the same effects (1), including on entangled inputs.

In the coherent version one can keep the timestamp and choose a heralded inverse filter
\[
 R_x(t)=\sqrt{\min(f_+(t),f_-(t))}\,M_x(t)^{-1},
\]
where the inverse is taken on the two supported sectors. The operator is a contraction and \(R_x(t)M_x(t)=\sqrt{\min(f_+(t),f_-(t))}\,I\). Its success probability, integrated over the local readout including \(\bot\), is \(1-\operatorname{TV}(f_+,f_-)\), independently of the input. For exponential clocks the total variation is the gain at \(t=\min(D,\log(r)/(\lambda_+-\lambda_-))\), because the two densities cross once. At the ideal CHSH threshold ratio with an adequate window this distance is about 0.83685. Two independent local inverse filters at that calibration succeed together on about 2.66% of all runs, including no-timestamp runs. In a separate reversal test require at least one actual timestamp and subtract the no-timestamp contribution explicitly. Keeping a normalized, postselected reversal set must not enter the Bell calculation of Section 2. [Reversing a weak quantum measurement](https://arxiv.org/abs/cond-mat/0606713)

Recovering the input entanglement on runs with an actual clock tick is allowed by the coherent detector. A permanent projection of a local phase-sector label on a tick would prevent such recovery on those runs under the local inverse controls. Thus even a Bell-violating timestamp law does not settle whether a clock transition already makes a label actual. The sensitive difference is in the state and hidden records after the transition.

Run [the reproduction](bell_timing_channel_check.py) with Python, NumPy, and SciPy from this directory. It reuses the public archive reader, compares 158 distribution and reversal cases, and verifies the threshold calculations.
