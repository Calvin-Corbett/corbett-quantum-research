# Could at least one detector already have a fixed result in every run?

**Result.** The five scores from the published two-photon Wigner's-friend experiment bound a model in which **either** side may hold a fixed early record, allowing which side is fixed to vary from run to run. If the records are read faithfully, the settings are independent of the early records, and the results satisfy no-signalling conditional on each early record in the accepted ensemble, at most 77.54% of the highest-contrast sample can carry such a record. The corresponding bound for two fixed early records is 76.08%. These are descriptive point bounds using the reported scores. The experiment uses optical paths as memory registers and is a laboratory simulation with selected coincidences.

## 1. An early mark and a late choice are different operations

Bong et al. store a polarization alternative in the path of a photon on each side. At setting 1, a mirror makes the path record available. At settings 2 or 3, the paths are coherently recombined and a different polarization measurement is made. Their Local Friendliness framework asks whether both earlier record values exist absolutely and give consistent statistics under independently chosen settings and the stated locality premise. Here the early process can produce a record on just one side, and its location and sign can vary between runs. [Bong et al., experimental setup and supplement](https://www.nature.com/articles/s41567-020-0990-x), [Equations and measurement conventions in the preprint](https://arxiv.org/abs/1907.05607).

Give each run a pre-setting tag \(G\) with values `unmarked`, `A+`, `A−`, `B+`, or `B−`. A marked side, if read in setting 1, must agree with its tag with probability at least \(1-\epsilon\). If both sides are allowed to have marks, a rule selecting which mark to report must also precede the settings. To bound the fraction with two marks, instead tag their pair of signs. Require the tag probabilities to be independent of the settings and require every post-tag behavior to be no-signalling on the two output marginals. This mathematical condition is appropriate for a proposal where the early record is a physical, locally consistent event outside the future light cone of the remote setting. Knowing an inaccessible hidden value in a nonlocal theory can change the conditional locality premise. The unmarked runs are given the full no-signalling set, which includes ordinary quantum behaviors as well as stronger correlations.

## 2. A witness for one or two early results

Let \(a_x,b_y\) denote the means of the binary outputs, and let \(E_{xy}\) denote their correlator. Use the published bound-subtracted scores \(S_C\) (Bell non-LF), \(S_B\) (Brukner), \(S_S\) (Semi-Brukner), and \(S_L\) (genuine LF). From Eqs. (22), (17), (18), and (13) in the preprint, define

\[
W=S_B+S_S+S_L-S_C,
\qquad W_2=S_B+S_S+S_L.
\]

Both can be bounded directly from positivity. Put \(T_{xy}=-a_x-b_y-3E_{xy}\) and \(C=E_{22}-E_{23}-E_{32}-E_{33}\). Then \(W=T_{12}+T_{21}+C-8\), and \(W_2=T_{12}+T_{21}+2C-10\). For every no-signalling behavior, \(E_{xy}\ge -1+|a_x+b_y|\), giving \(T_{xy}\le3\), and \(C\le4\). Thus \(W\le2\) and \(W_2\le4\) on unmarked runs.

If Alice's mark is read with error at most \(\epsilon\), then \(|a_1|\ge1-2\epsilon\) in that tag. The same positivity bound gives

\[
T_{12}\le 3-2|a_1+b_2|\le 1+4\epsilon+2|b_2|.
\]

The four positivity constraints for the CHSH terms give

\[
C\le 4-|a_2-b_2|-|a_2+b_3|-|a_3+b_2|-|a_3+b_3|
\le 4-2\max(|a_2|,|b_2|).
\]

For the second bound, the four absolute differences span a path from \(b_2\) to \(-b_2\) and, in a different order, from \(a_2\) to \(-a_2\). Consequently \(W\le4\epsilon\) when Alice has a mark, with the symmetric statement when Bob has a mark. When both sides have a mark, use also \(T_{21}\le1+4\epsilon+2|a_2|\) to get \(W_2\le8\epsilon\). For \(\epsilon<1/2\), mixing arbitrary marked and unmarked runs yields

\[
f_{\rm either}\le \frac{2-W}{2-4\epsilon},\qquad
f_{\rm both}\le \frac{4-W_2}{4-8\epsilon}.
\]

A single Brukner score alone constrains either-mark runs through an ordinary CHSH cap. For this dataset that gives a point bound of about 94.35% at zero error. The four-score expression takes account of independent constraints involving the other measurement settings. The paper's original joint-record Local Friendliness inequalities and its optical implementation are prior work. The partial-mark and readout-error bounds above are the specific calculations used here.

## 3. Replay the data and check how tightly they constrain a mark

I read all 30 experimental values from the public workbook and cross-checked the sign conventions against its ideal score curves. At the highest fitted source parameter, \(\mu=0.992293\), the four scores in the order \((S_C,S_B,S_S,S_L)\) are \((0.50761,0.11291,0.31353,0.53044)\). They give \(W=0.44927\), \(W_2=0.95688\), and the two point bounds in the result. At \(\mu=0.866781\), the full score table still allows an early mark on at least one side in all runs, even though the early two-mark fraction is at most 95.40%. Distinguishing these hypotheses matters if a proposed trigger can select whichever register couples more strongly on a given trial. [Source Data workbook and Fig. 4](https://www.nature.com/articles/s41567-020-0990-x).

For the full check each tag gets its own nonnegative 36-entry table of outcome probabilities, subnormalized to the tag probability. Impose both sets of no-signalling equalities on each table. The sum of the tables is normalized and has to reproduce the five published scores including \(I_{3322}\). Maximize the summed tagged fraction. The resulting linear programs attain both analytic point bounds for the highest-contrast score vector. This means they are sharp given those score summaries and the stated model. Access to the full measured probability table could strengthen the bounds. Allowing each score to vary independently within two plotted error-bar widths gives 82.10% and 79.36% for either and both at zero record error. Adding a 5% error allowance on each marked record gives 91.22% and 88.18%. The error boxes are sensitivity checks. They do not account for the covariance of the scores from the same runs and are not statistical confidence intervals.

## 4. What would make this a detector-process test?

Use two heralded registers in which the setting-1 branch survives into the actual detector under study, and retain a control in which all accessible degrees can be coherently recombined. Independently choose readout or reversal after the proposed early event. Calibrate the rate at which a known written record can be read back. Keep missed detections as outcomes and separate the setting choices from the other lab's operations by a spacelike interval. A controlled external copy of a record tests whether the analysis detects the expected loss before increasing the size of the reversible register. Ordinary uncollected branch information can also reduce the violations, so an observed decrease alone cannot establish physical collapse. [Classical records and reversal in Wigner's friend setups](https://pmc.ncbi.nlm.nih.gov/articles/PMC10606405/).

The reported probabilities are taken from table summaries of accepted optical coincidences. The experiment lacks the spacelike and no-missed-trial controls needed to apply these fractions without extra assumptions. The calculation constrains a class of local early records, even a model that tries to let only one side decide first. It supplies no physical trigger and does not determine whether or when a single result occurs in another theory. A gravity or noise model that claims an independently readable early record can be tested against the same conditional constraints.

The [checker](local_record_fraction_check.py) verifies the source file hash, matches the theory curves, replays the experimental scores, compares both analytical bounds with the linear programs, and checks readout-error sensitivity. It uses Python, NumPy, SciPy, and openpyxl with the [published workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-020-0990-x/MediaObjects/41567_2020_990_MOESM2_ESM.xlsx).
