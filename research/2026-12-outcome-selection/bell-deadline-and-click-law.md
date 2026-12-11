# Can the detector commit before a late setting choice?

**Result.** NIST's time tags still exclude a shared classical source and independent local outcome rules when both stations close their acceptance windows one laser pulse earlier. The pooled bound is \(p \leq 0.00762\) over 49 deadline pairs. A continuous candidate uses local detector trigger times and a joint law for the outcome labels. A reversible early detector interaction gives that candidate a physical test. If the interaction makes a sharp outcome actual before it is reversed, the reversal leaves a specific deficit in the later Bell correlation.

## Fixed local deadlines in the archived experiment

[Shalm et al. (2015)](https://doi.org/10.1103/PhysRevLett.115.250402) operated with 12.6 ns pulse spacing. Their centered seven-pulse window spans slots 3–9 and has a calibrated minimum spacelike timing margin of \(25.7\pm3.7\) ns. For each station, independently, accept slots 3 through an integer deadline between 3 and 9 inclusive. A trial with no click in the accepted slots has outcome 0. A later click cannot change that outcome. All rows in each processed click-word span enter the calculation, including trials where neither detector clicks. There is no condition on the partner's click or on the two clicks coinciding. The exercise tests when the accumulated records suffice to reject a local rule. The pulse index is a source slot and does not resolve the detection time within that slot or the time of a physical collapse.

Use the published Clauser–Horne score. With setting codes 00, score \(+1\) for \(++\). Score \(-1\) for \(+0\) at 01, \(0+\) at 10, and \(++\) at 11. All other scores are zero. A deterministic local response table that scores \(+1\) on 00 also scores \(-1\) for at least one of the other setting pairs. If the two setting bits are independent conditional on the trial's past and the model's hidden information, and each conditional bit probability lies in \([(1-\epsilon)/2,(1+\epsilon)/2]\), then the probability of a positive score conditional on a nonzero score is at most

\[
p_0=\frac{(1+\epsilon)^2}{(1+\epsilon)^2+(1-\epsilon)^2}.
\]

Use Shalm et al.'s conservative excess predictability \(\epsilon=0.003\) as an assumption. The archived frequencies alone do not establish conditional setting independence or this bound. Randomized local response tables are covered by averaging the deterministic ones. For any \(p>p_0\), multiply the running test statistic by \(p/p_0\) after a positive score, by \((1-p)/(1-p_0)\) after a negative score, and by 1 otherwise. The conditional expected multiplier is at most 1, even when the detectors remember earlier trials. Average eight such processes, with \(p=p_0+0.001\,2^j\) for \(j=0,\ldots,7\). The reciprocal of the final average, capped at 1, bounds the tail probability for each fixed pair of deadlines. Multiply by 49, capped at 1, for the pooled deadline scan. This is an exploratory analysis of archival records using a different statistic and endpoint from Table I of the published experiment.

| Both stations' last included pulse | Positive scores | Negative scores | Scan-adjusted upper bound |
| --- | ---: | ---: | ---: |
| 3 | 7,536 | 7,157 | 1 |
| 4 | 15,125 | 14,405 | 1 |
| 5 | 22,665 | 21,653 | 0.610 |
| 6 | 30,130 | 28,845 | 0.212 |
| 7 | 37,558 | 36,081 | 0.234 |
| 8 | 45,095 | 43,186 | 0.00762 |
| 9 | 52,665 | 50,401 | 0.000742 |

The pool contains **1,032,279,220** trials. Giving only one station access to pulse 9 adds two positive scores and more than 11,000 negative ones relative to the shared pulse-8 deadline. Outcomes from the extra pulse can now register on only one side, a check that a local deadline does not simply discard pairs of late outcomes. The three XOR-setting files still pass at pulse 8 when pooled on their own (\(p\leq0.0154\) with the same 49-pair adjustment). The evidence is concentrated in 02:31. Dropping that run raises the best bound across all 49 remaining pooled pairs to 0.503. Earlier prefixes that fail this test leave the onset unresolved.

### Archive and reproduction

Run `python bell_deadline_check.py <file1.hdf5> ... <file6.hdf5>` with NumPy, SciPy, h5py, and Python 3.11 or later. The script outputs all 49 tables for each run, their pooled tables, and centered-window controls. The table above only uses the pooled deadline family. In the [NIST data archive](https://www.nist.gov/pml/applied-physics-division/bell-test-research-software-and-data), use `belldata/processed_compressed/hdf5`. Trial counts and file hashes are given below. The archive uses bit \(k-1\) for slot \(k\). Fifteen ambiguous setting rows map to setting 0 as in the [official processing notes](https://s3.amazonaws.com/nist-belltestdata/belldata/code/analysis/DataProcessingDescription.pdf). The 02:54 run is analyzed over the common click-word span because its setting arrays include about 9.8 million additional entries. The scan includes all rows in the processed spans and does not attempt to reconstruct the paper's quality exclusions or stopping rule. The count and format comparison in Kadri's recent analysis independently describes the same files and alignment difference. [File formats and collection notes](https://s3.amazonaws.com/nist-belltestdata/belldata/File_Folder_Descriptions.pdf) · [Kadri, 2026 preprint](https://arxiv.org/abs/2612.10051)

| Archive folder | File name starts with | Trials | SHA-256 |
| --- | --- | ---: | --- |
| 2015_09_18 | 02_54_CH_pockel_100kHz.run4.afterTimingfix2. | 203,681,462 | c24da944771422a0164149082755f99fc33d5b52fc61680c4c44afe9da961798 |
| 2015_09_18 | 03_43_CH_pockel_100kHz.run4.afterTimingfix2_afterfixingModeLocking. | 107,109,596 | 94af31f6f8cadda9ed21fdf1adb7d6154a05a33bba551c11619e5df70b800f06 |
| 2015_09_18 | 19_45_CH_pockel_100kHz.run.nolightconeshift. | 182,659,855 | 3c53402c093cd65ea1492a44ee37ec0475be47d89cfba09aab32092502aa32c9 |
| 2015_09_18 | 23_55_CH_pockel_100kHz.run.ClassicalRNGXOR. | 178,801,331 | a2881ba51ee35988cc69b215c00926c7137606bbde8d0cb87226585beef0dfe6 |
| 2015_09_19 | 00_25_CH_pockel_100kHz.run.ClassicalRNGXOR_2. | 177,865,761 | 4be033519f7e3b2254a6394c41d48991837bb718a3d5f3f7337a2429e60cd785 |
| 2015_09_19 | 02_31_CH_pockel_100kHz.run.ClassicalRNGXOR_3. | 182,161,215 | cb1fa8c4a87aa30b31aceead20b045e035c69dc26fa427d1ad90257c9d76fb76 |

## The trigger law and what it leaves open

Suppose a local ready detector has a calibrated trigger density \(f_i(t)\) and survival \(Q_i(t)\). Its no-click map to time \(t\) is \(\rho\mapsto Q_i(t)\rho\). Its outcome map when it fires is \(\rho\mapsto f_i(t)P_{i,a(t)}^j\rho P_{i,a(t)}^j\,dt\). Here \(a(t)\) is the local setting active at the measurement interaction and the \(P^j\) are its orthogonal outcome projectors. The total ready hazard is \(f_i/Q_i\). With one firing per station and independent trigger times conditional on source preparation, this gives the joint marked density

\[
d\mathsf P(j,k,t_A,t_B)
=f_A(t_A)f_B(t_B)
\operatorname{tr}\!\left[
(P_{A,a(t_A)}^j\otimes P_{B,b(t_B)}^k)\rho
\right]dt_A\,dt_B .
\]

The projectors commute across stations. Summing the other station's outcomes, including the probability it never fires, leaves the local distribution independent of its setting. No frame-dependent ordering is required to calculate the law. Common source pulses can correlate the two waiting times after averaging over preparations. This construction shows that a Bell violation within the deadlines does not force a signal between the physical clocks. The assumption that an actual pair of labels is drawn from the joint distribution is still an extra physical postulate. The independent local trigger model supplies no underlying process for that draw. The separated-instrument construction is in the spirit of [Fewster and Verch's relativistic measurement framework](https://arxiv.org/abs/2304.13356).

## A late Bell measurement after an early detector interaction

Prepare a singlet. Before Bob's final setting is generated, couple Bob's qubit in the \(Y\) basis to a detector pointer initially in \(|r_0\rangle\). The early unitary \(U\) makes pointer states \(|r_\pm\rangle\) controlled by Bob's \(Y\) eigenvalue. \(|r_+\rangle\) and \(|r_-\rangle\) can be made perfectly distinguishable while the qubit and pointer remain jointly reversible. Isolate the apparatus so all trial-wise records of \(Y\) remain inside the part being reversed. After a variable hold time apply \(U^\dagger\) on one randomly interleaved arm and omit it on the other. Set the timing so Bob's late setting and Alice's measurement are spacelike, and Alice's setting and Bob's final measurement are spacelike. Bob chooses one of \((Z+X)/\sqrt 2,(Z-X)/\sqrt 2\) after the hold, and Alice chooses \(Z,X\). Compare the Bell scores to a matched sequence with no early pointer coupling. Code each no-click outcome as 0 for the CHSH score. A setting-independent detection efficiency \(\eta_A\eta_B\) scales the ideal score. Calibrate losses and run a \(Y\)-axis control, for which a projection onto \(Y\) preserves the singlet's opposite outcomes.

Let \(h\) be the probability that the early detector makes a sharp \(Y\) record by an actual irreversible projection during the hold, independent of the later settings. This model implements dephasing on Bob's \(Y\) blocks before the inverse. The controlled \(U\) commutes with the two \(Y\) projectors. Thus \(U^\dagger\) returns the pointer to its initial state even on the projected component, while the qubit pair on that component remains dephased. Its \(X\) and \(Z\) Bell correlations are zero. The predicted CHSH magnitude after reversal is

\[
|S_{\rm reverse}|=2\sqrt2\,\eta_A\eta_B(1-h).
\]

Choose the pointer phases so their overlap \(D=\langle r_-|r_+\rangle\) is real and nonnegative. Without reversal the corresponding score is \(2\sqrt2\,\eta_A\eta_B(1-h)D\). With ordinary coherent coupling and \(h=0\), even orthogonal pointer states give the full restored score. With a sharp irreversible projection on every early interaction, \(h=1\) and the restored score is zero. The same model applies to a candidate hazard \(\Gamma\) during the hold by taking \(1-h(T)=\exp(-\int_0^T \Gamma(s)\,ds)\) and fitting the normalized restored score as the duration or pointer coupling is varied. This tests an actual physical change of the state. A history theory that assigns an early hidden label and keeps the reversible interference intact can agree with the coherent prediction. [Kwiat et al., quantum erasure](https://doi.org/10.1103/PhysRevA.45.7729) · [Bong et al., reversible observer records](https://doi.org/10.1038/s41567-020-0990-x)

**Checks.** Every window preserved the trial total in every archived run. Checked all 16 deterministic response tables at all four corner setting biases and all eight bets, plus 2,541 explicit density-matrix cases for the pointer overlap, early projection probability, and losses. The archive supplies the fixed-setting deadline test. The early pointer and late settings are a proposed physical experiment.
