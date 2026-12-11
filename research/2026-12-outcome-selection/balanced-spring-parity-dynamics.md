# Can a moving mass pointer record only the joint result?

**Result.** The single-spring parity meter hides the individual configurations in its final position but exposes them in its transient motion. Two oppositely adjusted springs remove this ambiguity in the effective mechanical Hamiltonian. The entire pointer output then depends only on parity, including its motion and position uncertainty. The same motion can drive a coherent field which an optical receiver can later turn into an exact parity click or use to restore the source coherence.

## 1. A position that matches at the end can disagree throughout the write

The [mechanical equilibrium model](mechanical-parity-mass-record.md) uses detector cell signs \(s_1,s_2=\pm1\) and parity \(q=s_1s_2\). Its single variable spring has stiffness \(k+\kappa s_2\), \(k>|\kappa|\), while its calibrated equilibrium is \(x=\eta q\). Suppose a sudden write starts at \(x=0\) and the coordinate is overdamped with friction \(B>0\). Then
\[
 x(t;s_1,s_2)=\eta q\bigl(1-e^{-r_{s_2}t}\bigr),\qquad r_\pm=(k\pm\kappa)/B .
\tag{1}
\]
Two paths in the same parity sector have the same final \(x\), but different relaxation rates. For a calibrated linear white position record \(dY=gx\,dt+dW\), its root overlap between those paths, integrated over the entire relaxation, is
\[
 V_\infty=\exp\!\left[-\frac{g^2\eta^2}{8}
                \frac{(r_+-r_-)^2}{2r_+r_-(r_++r_-)}\right] .
\tag{2}
\]
Indeed Gaussian records with deterministic drifts \(d_0,d_1\) have root overlap \(\exp[-\int(d_0-d_1)^2dt/8]\). The integral of the squared difference in (1) is \(\eta^2(\frac{1}{2r_+}+\frac{1}{2r_-}-\frac{2}{r_++r_-})\). Waiting longer does not remove information already released in those records. The numerical formula here is for the overdamped, linearized calibration. In the quantum pointer, different spring curvatures can also encode \(s_2\) in the pointer's position uncertainty or oscillation spectrum.

## 2. Cancel the unwanted configuration from the full pointer Hamiltonian

Use two springs with stiffnesses \(k+\kappa s_2\) and \(k-\kappa s_2\) and rest coordinates \(+\alpha(t)s_1\) and \(-\alpha(t)s_1\), respectively. Their total potential is
\[
\begin{split}
 U(x;s_1,s_2)
 &=\tfrac12(k+\kappa s_2)(x-\alpha s_1)^2
   +\tfrac12(k-\kappa s_2)(x+\alpha s_1)^2\\
 &=kx^2-2\kappa\alpha(t)q\,x+k\alpha(t)^2 .
\end{split}
\tag{3}
\]
The same algebra holds for commuting source operators \(Z_1,Z_2\) in place of the signs. The pointer \(x,p\) commutes with them. All the curvature and branch-independent terms match exactly, and the only force controlled by the source is proportional to \(Z_1Z_2\). If the pointer and its readout start in a common state and interact with the source solely through (3), the evolution within a parity sector is identical for its two source configurations, for any initial pointer temperature and any write shape. This statement applies to all temporal records and collective readouts of \(x\) and of environments coupled identically to it. It treats the conditional stiffness and rest shifts as effective controls. The actual actuator, springs, supports, and original source masses can themselves store configuration information and require separate calibration. An equality in (3) for one coordinate supplies no cancellation of those separate records.

For two equal beads at positions \(\pm(a+x)\mathbf n\), the center of mass remains fixed. Its varying quadrupole drives an external field with the same parity dependence in this model. The second-moment difference between the two histories \(x=\pm R(t)\) along the module axis is \(8maR(t)\), where \(m\) is the mass of one bead. This is the [balanced mass geometry](balanced-mass-noise.md) with a switched force proportional to parity. An optical position transducer supplies a direct engineering control. Nonlinear mechanical readout and quantum parity readout have been demonstrated separately. [Leijssen et al. on nonlinear optomechanical readout](https://www.nature.com/articles/ncomms10988). [Ristè et al. on coherent parity measurement](https://arxiv.org/abs/1306.4002).

## 3. A mismatch tolerance that can be measured before the experiment

As one error model, let the two spring constants be \(k+\epsilon+\kappa s_2\) and \(k-\epsilon-\kappa s_2\), with \(|\epsilon|+|\kappa|<k\). Equation (3) then gains the force \(2\epsilon\alpha(t)s_1\). The curvature stays fixed, so for a linear pointer the two responses are exactly proportional for any write profile. With \(r=\epsilon/\kappa\) and \(R(t)\) the calibrated motion per unit parity, the mean position is \(R(t)(q+r s_1)\). In a white linear reader define \(\mathcal A=g^2\int R(t)^2dt\). The matched filter outputs a unit normal statistic with mean \(\sqrt{\mathcal A}(q+r s_1)\). For equal weights within each parity and \(|r|<1\), the optimum decision is the sign of that statistic, since both component means for \(q=+1\) are positive and the two parity distributions are mirror images. Thus
\[
 P_{\rm err}=\frac{\Phi(-(1+r)\sqrt{\mathcal A})+
                        \Phi(-(1-r)\sqrt{\mathcal A})}{2},\qquad
 V=\exp(-r^2\mathcal A/2).
\tag{4}
\]
The visibility is the within-parity record overlap in an efficient direct Gaussian monitor. Any other leaks can make it smaller. At fixed nonzero \(r\), increasing exposure improves the parity decision but damages within-parity coherence. Combining \(V\ge0.99\) and \(P_{\rm err}\le0.01\) gives \(|\epsilon/\kappa|\le 0.0603453\) in this ideal calibration. The allowed exposure is at most \(-2\log(0.99)/r^2\), and the error decreases monotonically with exposure for \(|r|<1\). Mismatch in the total curvature or nonlinearities generates other temporal shapes. Fit those shapes against the four input calibrations.

## 4. Return the mass to its initial state and choose how to read its field

In the isolated harmonic model with effective mass \(M\), \(\omega^2=2k/M\), and a constant parity force \(qF_0\), the conditional shift from unforced motion is \(qR(t)\) with \(R(t)=F_0(1-\cos\omega t)/(2k)\). After one period \(T=2\pi/\omega\), the displacement and momentum shifts vanish. The harmonic quantum propagator returns any initial pointer state up to a common phase, since the force-dependent phase is proportional to \(q^2\). The same holds for a smooth force \(F(t)=M\ddot R+2kR\) whose specified \(R\) and \(\dot R\) vanish at both ends. For the constant-force cycle the integrated squared response is \(3T[F_0/(2k)]^2/2\). Thus an external sensor can acquire a finite record during the cycle even though no pointer position difference remains at the end. The exact pointer return is for the isolated controlled oscillator, with sensor backaction negligible or independently reversed. The calibrated field output and pointer closure are distinct experimental tolerances.

For a specific late readout control, suppose a coherent transducer has released a field in state \(\lvert q f\rangle\), where \(f\) is its calibrated temporal amplitude, with no other branch mark. Capture that field and delay the readout choice until after closing the pointer motion. After a balanced splitter and opposite displacements, the outputs for the two parities are \(\lvert\sqrt2 f,0\rangle\) and \(\lvert0,-\sqrt2 f\rangle\). A first count in either output is then an exact declaration of parity in the ideal receiver, with conclusive probability \(1-e^{-2\|f\|^2}\). This is the optimum equal-prior conclusive probability for those two pure field states. The absolute overlap \(e^{-2\|f\|^2}\) lower-bounds the common failure probability by Cauchy–Schwarz on the failure outputs. The balanced procedure has that failure probability independent of parity. It therefore produces exact outcome records with Born proportions on conclusive trials, while the two configurations of each parity remain coherent in the ideal model. [Banaszek on optical discrimination of two coherent states](https://arxiv.org/abs/quant-ph/9901067). Classical Gaussian force data as in (4) have overlapping likelihoods and do not themselves implement this receiver. Dark counts, missed modes, or miscalibrated displacements also spoil the exact optical declaration.

In a separate late choice, measure the conjugate quadrature of the same normalized mode \(f/\|f\|\) in a phase convention with real coherent amplitudes. Its densities under \(q=\pm1\) are equal and its known relative phase can be removed by source feedback. With full control of the output and the pointer returned, this can recover a Bell pair with an isolated reference while preserving the conjugate readout record. If an extra intrinsic event had irreversibly projected parity on a fraction \(p\) of those trials before the late choice, their recovered Bell fidelity would be at most \(1-p/2\). Ordinary inaccessible channels can also lower recovery, so the experiment requires a leakage calibration. In this optical control the first click has a specified physical receiver. Transfer to gravity would require an independent demonstration of the same coherent field coupling and accessible readout. Neither the closed mass motion nor a calibrated optical click establishes an intrinsic gravitational event.

Run [the numerical check](balanced_spring_parity_check.py) with Python, NumPy, and SciPy. It verifies 144 cases for the transient, balanced potential, pointer return, Gaussian inference, and coherent counts.
