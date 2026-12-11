# When can the sender be measured without losing the stored qubit?

Harper et al. transferred one half of a logical Bell pair from B to C on a superconducting processor while A remained in memory. B was then destructively read. The authors selected shots using the preparation records from before that transfer. Re-reading the Figure 3a vector plot gives a final Bell overlap between 0.8542 and 0.9141. Under the experiment's separation of the reference from the transfer, an event that fully destroyed the A–BC entanglement before transfer could account for at most 29.2% of the preparation-accepted shots. An exact measurement of the sender in the same basis can be harmless later in the sequence. The calculation below locates that change using the information available in the running parity record. [Harper et al., Fig. 3 and Supplement S5](https://arxiv.org/abs/2610.32347v2)

## A reference survives readout of the original carrier

The protocol first establishes an A–B Bell pair and prepares C in logical zero. It uses three rounds of B–C logical $XX$ lattice surgery, while A is maintained by local syndrome extraction. After B's final logical $Z$ readout, the parity and readout records set the Pauli frame at C. The intended setup has no additional entangling operation across A versus B–C after the initial preparation. An entanglement-breaking event on B before coupling to C would leave this cut separable, provided no earlier entangled copy remains accessible. Later operations on B and C and classical feedforward to A cannot restore the entanglement. [Circuit order and accepted preparation, Supplement S5](https://arxiv.org/pdf/2610.32347v2)

After the Pauli-frame corrections, the target $|\Phi^+\rangle$ has $XX=ZZ=+1$. The projectors onto these two properties commute. Their intersection has probability at least $(\langle XX\rangle+\langle ZZ\rangle)/2$ and at most $(1+\min(\langle XX\rangle,\langle ZZ\rangle))/2$. The vector bar yields an unordered pair of 0.8281 and 0.8802 for the two correlations. A separable state has Bell overlap at most 1/2. The rest of the shots have overlap at most 1. The lower endpoint therefore implies $q\le2(1-0.85415)=0.29170$. This applies to the preparation-accepted cohort and uses the central figure values. Figure 3a labels the yield 1.16%, and the text rounds it to 1.2%. The bounds do not provide counting uncertainty or a bound of the same size for all attempted shots. [Harper et al., Fig. 3a](https://arxiv.org/abs/2610.32347v2)

## The same projection changes effect during the transfer

Write logical Pauli operators without bars and start C in $|0\rangle$. With either exact B–C result for $P=X_BX_C$, the conditional state stores B's original logical qubit in the two-carrier parity sector. For $P=+1$ the normalized encoding is

$$
V_+|\psi\rangle=
\frac{|\psi\rangle_B|0\rangle_C+X_B|\psi\rangle_B|1\rangle_C}{\sqrt2}.
$$

The same expression with a relative minus sign works for $P=-1$. Measuring B in $Z$ and correcting with the two recorded signs decodes to C. If B is sharply measured first in direction $\mathbf n$ **after** the exact parity projection and before the usual $Z$ readout, and the result of that extra measurement is ignored, the corrected Bell overlap is

$$
F_{\rm after}(\mathbf n)=\frac{1+n_z^2}{2}.
$$

For parity $+1$ and $Z_B$ result $j$, each possible earlier projector $P_s=(I+s\mathbf n\cdot\boldsymbol\sigma)/2$ gives a Kraus operator proportional to $(P_s)_{jj}I+(P_s)_{j,1-j}X$. Only its identity term overlaps the target Bell state. The other parity has the same result after its Pauli correction. A $Z_B$ decision here is compatible with full transfer. An $X_B$ or $Y_B$ decision here has Bell overlap $1/2$. This calculation concerns a specified stage and basis, with the usual final readout and no extra access to the hidden record.

## Use a running parity record to resolve the intervening time

Model the early portion of the B–C measurement as an ideal recorder whose outcome history $h$ has probabilities $p_+(h)$ and $p_-(h)$ for definite parities. Its Kraus operator is $a_h I+b_hP$, with

$$
a_h=(\sqrt{p_+(h)}+\sqrt{p_-(h)})/2,\qquad
b_h=(\sqrt{p_+(h)}-\sqrt{p_-(h)})/2.
$$

This assumes no untracked branch-dependent phases and a measurement that preserves parity. Both initial parities have weight 1/2 since C starts in $|0\rangle$. Define $D=\tfrac12\sum_h|p_+(h)-p_-(h)|$. It is the excess distinguishability of the cumulative record, calibrated with definitively prepared parity inputs on the same detector. If the experiment stops the parity measurement there and reads B in $Z$, the two output filters on C are proportional to $\operatorname{diag}(a_h,b_h)$ and $\operatorname{diag}(b_h,a_h)$ after the bit correction. Using the sign of $b_h$ for phase correction gives

$$
F_{\rm stop}=\frac12+\sum_h |a_h b_h|=\frac{1+D}{2}.
$$

The occupancy of the original sender by itself therefore does not locate the boundary. The recorded parity information quantitatively predicts how safely its final detector can be fired.

For a second test, let an unreported sharp $Z_B$ decision occur just after that partial record on fraction $q$ of shots independently of the state, then finish with an exact B–C parity measurement and the usual B readout. Ignoring the sharp decision's result is identical to an unreported $Z_B$ phase kick with probability $r=q/2$. That kick changes the parity sign since $\{Z_B,P\}=0$. The best Pauli correction from the early history $h$ and final parity $m$ decides between likelihoods $(1-r)p_m(h)$ and $r p_{-m}(h)$. Its exact Bell overlap is

$$
F_{\rm best}
=1-\frac12\sum_{h,m}\min\bigl((1-r)p_m(h),r p_{-m}(h)\bigr).
$$

The usual B readout contributes its own known bit correction. At $q=1$ the likelihood result is again $(1+D)/2$. Giving the decoder the extra fact of whether the sharp decision happened would permit at most

$$
F\le 1-q(1-D)/2.
$$

This is a permissive bound for the hidden-event model. It recovers the 29.2% early bound at $D=0$. With a sufficiently informative record the same experimental Bell overlap would allow a decision on every shot.

For example, a quantum-limited continuous monitor with normalized integrated signal $Y\sim\mathcal N(\pm\mu,1)$ has $D=2\Phi_{\rm N}(\mu)-1$, where $\Phi_{\rm N}$ is the standard normal CDF. With $r=q/2$ and $a=\log((1-r)/r)/(2\mu)$, the exact residual error is

$$
1-F_{\rm best}=(1-r)\Phi_{\rm N}(-a-\mu)+r\Phi_{\rm N}(a-\mu).
$$

The limits at $q=0$ and $\mu=0$ follow by continuity. Using the observed lower-endpoint overlap as a target, the optimal-decoder model would permit at most about 30.3% sharp events at $\mu=0.5$ or 67.8% at $\mu=1$. Every-shot selection becomes compatible at $\mu\simeq1.0544$. The published logical transfer has no reported calibration of the prefix $D$ in this model. These are controlled-measurement predictions, not reconstructed rates inside the IBM surgery.

To test the time dependence, keep the reference insulated and calibrate prefix distributions with known $XX$ eigenstates. On otherwise identical transfer runs insert a scheduled sharp read of the sender or wait for a candidate intrinsic event, finish the syndrome and data readouts, and compare Bell recoveries using the early record as well as the final parity. Vary the prefix strength while holding the terminal readout and data preparation fixed. A reference test before the parity record begins establishes what the same sender measurement does before the qubit is shared. Intermediate and late readouts probe progressively different physical stages, even with equally strong local amplification.

Run `python teleportation_record_clock_check.py logical-phoenix.pdf` with PyMuPDF, NumPy and SciPy. The checker reads the public PDF vector plot and verifies the formulas against explicit Kraus evolution for 60 axes and 80 prefix instruments and against quadrature for 16 Gaussian cases. [Archived manuscript v2](https://arxiv.org/pdf/2610.32347v2)
