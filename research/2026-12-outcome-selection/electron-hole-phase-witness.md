# Can transferred charge interfere with no transfer?

An electrical-current experiment detected phase between the no-hole and one-hole sectors of an outgoing conductor. The experiment's five measured electron–hole coherences at 60 mK imply that at least **62.5%** of the reconstructed reduced state lies outside any component with a sharp value for the selected hole's occupation. At 100 mK the central lower bound is **48.3%**. These bounds use the plotted experimental moments, with no model of thermal purity. The same type of coherence can be isolated after a detector's charge latch by changing the phase of a charge-conserving reversal. [Bisognin et al., Fig. 4](https://doi.org/10.1038/s41467-019-11369-5).

## The outgoing charge sectors are still connected

Work with a fixed hole mode $h$ and orthogonal electron modes $e_l$ in translated periods. Here $a_h$ annihilates an electron in the originally filled mode, and $N_h=1-a_h^\dagger a_h$ counts its hole. The article constructs orthonormal electron and hole wavepackets in its Floquet analysis. Up to conjugation or sign convention, the reported $g^{(\mathrm{eh})}(l)$ is $z_l=\langle a_{e_l}^\dagger a_h\rangle$. This operator preserves total electrical charge and connects sectors with different $N_h$. Every state with a sharp $N_h$, and every classical mixture of such states, gives zero for this operator. Spectator modes and incoherent electron-only or hole-only excitation populations cannot change that fact. [Wavepacket extraction, arXiv Eqs. 15 and 17–18](https://arxiv.org/abs/2003.10748).

Let $r=\sqrt{\sum_l|z_l|^2}$ for the measured periods. Since the electron modes are orthogonal, a normalized coherent combination of their fermionic creation operators is itself a creation operator $a_u^\dagger$. Choose its coefficients to give $|\langle a_u^\dagger a_h\rangle|=r$. Relative phases are needed to build this mode in a new experiment. The plotted moduli alone suffice to calculate the magnitude it can attain.

Suppose a subnormalized part $\rho_{\rm c}$, with trace $s$, carries the entire observed $r$, and the leftover state is block diagonal in $N_h$. Write $q_h=\langle N_h\rangle$ and denote the populations in the two hole-number blocks of $\rho_{\rm c}$ by $a$ and $b$. Then $a\le1-q_h$, $b\le q_h$, and $a+b=s$. The operator $a_u^\dagger a_h$ is a contraction that acts between these two blocks. Positivity and Cauchy–Schwarz therefore require $r^2\le ab$. Minimizing $a+b$ with those conditions gives

$$
s_{\min}=
\begin{cases}
2r,&r\le m,\\
m+r^2/m,&r>m,
\end{cases}
\qquad m=\min(q_h,1-q_h).
$$

For the second case, all of the smaller hole-number population must be available to the minimizing coherent block. The bound is sharp for the listed information $(q_h,\{z_l\})$. Use a two-state block spanned by a reference with mode $h$ filled and its neutral electron–hole excitation in the matched mode $u$. Put the minimizing $a,b$ on the diagonal of this block and the observed amplitude off diagonal. Fill the remaining populations with diagonal states. Constraints from other measured modes or separate joint probabilities can strengthen the bound. This is a bound on mathematical ensemble weight, without identifying which individual trials were coherent.

## Extract the experimental values

I read the centers of the open experimental circles from the vector paths in arXiv Fig. 4b. The colored filled bars are simulations. The experimental $|z_l|$ at 60 mK for $l=-2,-1,0,1,2$ are approximately $(0.0441,0.2116,0.2116,0.0441,0.0259)$, and the hole occupation is 0.2538. The largest terms correspond to a hole mode correlated with electron modes in two periods.

| Dataset | Hole population $q_h$ | Single-period lower bound | Two largest coherences | All five coherences |
|---|---:|---:|---:|---:|
| 60 mK, 31 μV | 0.2538 | 0.4232 | 0.6066 | 0.6245 |
| 100 mK, 33 μV | 0.2657 | 0.3312 | 0.4684 | 0.4830 |

The drive amplitude also differs between the two datasets. The table gives central-value bounds on the reconstructed moments. The original article makes its underlying data available on request, and the figure does not supply a joint covariance for the plotted moments. These values are therefore not statistical confidence limits. The current experiment measures the surviving phase in the outgoing conductor. It does not show that a particular detector's latch retains that phase, and its moments cannot time an earlier selection if later operations coherently prepare the superposition again. [Vector figure and extraction methods](https://arxiv.org/abs/2003.10748).

## Measure the transferred amplitude in the latch

Start with the isolated reference and the logical dot prepared together. Let $|D\rangle$ denote the encoded dark branch, $|B\rangle$ the untransferred bright branch and $|L_u\rangle$ the latched branch with the hole collected in a specified receiver mode $u$. The receiver mode is chosen by separate calibration. The previous reservoir calculation gives the possible size of this term. The new control distinguishes it from phase that simply remained in the untransferred branch.

In the span of $|B\rangle$ and $|L_u\rangle$, apply a reversible charge exchange of angle $\theta$ and phase $\phi$. Both states have the same total electrical charge. Fix the phase of $|D\rangle$ and let the exchange take $|L_u\rangle\mapsto\cos\theta\,|L_u\rangle-i e^{-i\phi}\sin\theta\,|B\rangle$. Phase-control of this pulse is the engineering assumption the experiment needs.

Let $a$ represent the untransferred coherence between $|0_R D\rangle$ and $|1_R B\rangle$, and $b$ the transfer coherence between $|0_R D\rangle$ and $|1_R L_u\rangle$, each in units where the ideal initial Bell coherence is one. A pair of reference–code parity measurements reads their complex combination. Use $X_{\rm code}=|D\rangle\langle B|+|B\rangle\langle D|$ and take zero outcome weight outside the code, with full original-trial normalization. Then

$$
Z(\phi)=\langle X_R X_{\rm code}\rangle+i\langle Y_R X_{\rm code}\rangle
=a\cos\theta-i e^{-i\phi}b\sin\theta.
$$

Interleaving receiver phases $\phi$ and $\phi+\pi$ gives

$$
b=\frac{i e^{i\phi}\big[Z(\phi)-Z(\phi+\pi)\big]}{2\sin\theta}.
$$

The subtraction cancels the untransferred term even when it is larger than the returned signal. At $\theta=\pi/4$, the regenerated transferred contribution is of order $|b|/\sqrt2$ in each setting and changes sign under the phase reversal. Use prepared input and charge states to calibrate exchange angle, phase, mode loss and branch-dependent acceptance. If a mismatched phase also changes the amplitude or phase of $a$, measure and bound that offset with the reservoir channel disabled. An independently verified $b\ne0$ would exclude a rule where loading always makes the transferred branch irreversibly incoherent with the original logical reference. Zero $b$ still has the technical explanations quantified in the [mixed reservoir analysis](reservoir-mode-coherence.md). This receiver-phase intervention remains unrun.

## Reproduce

Run `python electron-hole-phase-witness.py 2003.10748.pdf` with NumPy and PyMuPDF, using the arXiv PDF linked above. The verifier checks 128 saturating population allocations and 128 phase-reversed charge decoders.
