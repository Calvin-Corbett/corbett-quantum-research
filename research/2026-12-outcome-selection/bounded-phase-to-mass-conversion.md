# How fast must a detector move before mass noise erases its phase?

**Result.** For a detector with an unread, Markovian mass monitor, the best conversion of phase into a later position record uses the fastest permitted local rotation up to its first population peak. A slower or shaped local pulse cannot do better. With several independently monitored cells, the remaining contrast multiplies across the cells. An interaction that mixes the two entire detector configurations can beat that product, and spatially correlated noise changes how strongly that interaction is damped.

## 1. Let the position monitor act during a pulse of finite duration

The [finite-resolution calculation](finite-resolution-mass-flash.md) used an idealized instantaneous conversion between an early and late readout window. Now leave the unread mass monitor on throughout the pulse, with its configuration basis fixed to \(Z\). For a single cell take the two candidate initial states \(X=\pm1\). Write \(\boldsymbol r\) for **half** the difference of their Bloch vectors. This removes any affine population bias, including the shift toward a thermal ground state. It obeys
\[
 \dot{\boldsymbol r}=\boldsymbol\omega(t)\mathbin{\times}\boldsymbol r
              -{\rm diag}(a,a,b)\boldsymbol r,\qquad
 \|\boldsymbol\omega(t)\|\le\Omega,\qquad \boldsymbol r(0)=(1,0,0).
\tag{1}
\]
Here \(a\) damps transverse differences and \(b\) damps longitudinal differences. In a pure position dephaser \(a=\gamma,\ b=0\), with Lindblad term \(\gamma(Z\rho Z-\rho)/2\). For a physical two-level system with population relaxation \(b\), the transverse decay includes at least \(b/2\) in the model considered here. A final \(Z\) readout has total variation \(|r_z|\) between the preparations. The open observable is that readout, with the noise records during the drive excluded. The damping and driving in (1) are standard. Local state transfer under dissipative Bloch dynamics has a substantial control literature. The quantity optimized here is the retained difference between two preparations, to be read by a fixed population measurement. [Sugny, Kontz and Jauslin on dissipative two-level control](https://arxiv.org/abs/0708.3794). [Ficheux et al. on monitored relaxation and dephasing](https://arxiv.org/abs/1711.01208).

## 2. An exact bound for any locally shaped drive

Let \(R=|\boldsymbol r|\), \(w=|r_z|\), and let \(\alpha\in[0,\pi/2]\) be the angle from the equator so \(w=R\sin\alpha\). The rate of change of \(\alpha\) due to Hamiltonian control is bounded in magnitude by \(\Omega\), even with all three rotation axes available. Consequently
\[
 \dot{\log R}=-g(\alpha),\quad
 g(\alpha)=a\cos^2\alpha+b\sin^2\alpha,\qquad
 \dot\alpha\le f(\alpha)=\Omega+(a-b)\sin\alpha\cos\alpha .
\]
These inequalities hold almost everywhere, including paths that switch the sign of \(r_z\). Put \(\alpha_*=\arctan(\Omega/b)\), with \(\alpha_*=\pi/2\) for \(b=0\). Then \(f>0\) on \([0,\alpha_*]\). For \(a\ge b\) this is immediate. If \(b>a\) and \(b<2\Omega\), use \(\sin\alpha\cos\alpha\le1/2\). For the remaining case \(\alpha_*<\pi/4\), and \(f(\alpha_*)=\Omega(\Omega^2+ab)/(\Omega^2+b^2)>0\), the minimum on that interval.

Define the travel and loss integrals \(S(\alpha)=\int_0^\alpha dv/f(v)\) and \(W(\alpha)=\int_0^\alpha g(v)dv/f(v)\), clipping their arguments at \(\alpha_*\). Along every trajectory \(dS/dt\le1\) and \(d[\log R+W]/dt\le0\). For \(\alpha\le\alpha_*\), this gives \(w\le e^{-W(\alpha)}\sin\alpha\), an increasing function of \(\alpha\) since its derivative has the sign of \(\Omega\cos\alpha-b\sin\alpha\). For \(\alpha\ge\alpha_*\), \(\dot w\le R(\Omega\cos\alpha-b\sin\alpha)\le0\). Thus going beyond the first peak cannot improve the value. A constant drive of magnitude \(\Omega\) tilting the initial vector directly toward the pole saturates the inequalities until \(\alpha_*\).

For this drive the signed longitudinal component solves
\[
 z''+(a+b)z'+(ab+\Omega^2)z=0,\qquad z(0)=0,\quad z'(0)=\Omega .
\tag{2}
\]
Write \(s=(a+b)/2\), \(k=(a-b)/2\). If \(\Omega>|k|\), put \(\nu=\sqrt{\Omega^2-k^2}\). The solution is \(z(t)=\Omega e^{-st}\sin(\nu t)/\nu\) and \(t_*=\arctan(\nu/s)/\nu\), with the continuous value at \(s=0\). If \(\Omega<|k|\), use \(q=\sqrt{k^2-\Omega^2}\), replace \(\sin(\nu t)/\nu\) by \(\sinh(qt)/q\), and \(t_*=\operatorname{atanh}(q/s)/q\). At critical damping \(t_*=1/s\). The peak and the optimum by a deadline \(T\) are
\[
 v_*=\frac{\Omega}{\sqrt{\Omega^2+ab}}e^{-s t_*},
 \qquad v(T)=z(\min(T,t_*)).
\tag{3}
\]
“By” allows a final readout and storage earlier than \(T\). When \(b=0\), switching the drive off at the peak also preserves the contrast continuously until the scheduled final readout. When \(b>0\), waiting to read may incur additional relaxation. For pure dephasing, \(v_*=1-\pi\gamma/(4\Omega)+O((\gamma/\Omega)^2)\) for weak noise, \(v_*=e^{-1}\) at \(\gamma=2\Omega\), and \(v_*\sim\Omega/\gamma\) for strong noise.

## 3. How much of the encoded outcome can reach the pointer?

Take source alternatives \(\lvert\chi_j\rangle=(\lvert 0^N\rangle+(-1)^j\lvert1^N\rangle)/\sqrt2\). Independent local channels \(\mathcal E_i\) act during the pulse. Write \(q_i=\langle0|\mathcal E_i^\dagger(Z_i)|1\rangle\), allowing arbitrary local output bias due to relaxation. Expanding the product of the \(N\) final position effects gives
\[
 {\rm TV}_{\rm local}=\left|\Re\prod_i q_i\right|\le\prod_i v_i(T).
\tag{4}
\]
In detail, the two cats differ only in the off-diagonal term. The difference of the probabilities for any sign string is \(2^{1-N}\Re(\prod_i q_i)\) times its parity. Summing absolute values yields (4). For each cell \(|q_i|\) is the maximum difference coefficient on an equatorial preparation axis and obeys (3) even if \(\mathcal E_i^\dagger(Z_i)\) has a multiple of the identity. The optimal drives can all be given a calibrated phase so their \(q_i\) are real and the product bound is reached. If a separate late readout distinguishes the fixed position signs with contrasts \(D_i\), the corresponding right side is multiplied by \(\prod_i D_i\). Preparation before the pulse can also reduce the incoming phase contrast, as in the [early monitoring calculation](finite-resolution-mass-flash.md). Those factors describe separate windows with their own calibrations.

There is a distinct collective route. On \({\rm span}\{\lvert0^N\rangle,\lvert1^N\rangle\}\), the dimensionless product \(Y_1X_2\cdots X_N\) acts as logical \(Y\). A Hamiltonian with this product and coefficient \(\hbar\Omega/2\) rotates the encoded phase into the population of the whole detector words. Under independent pure dephasing the logical transverse decay is \(\sum_i\gamma_i\), so the exact conversion contrast is \(v(T)\) from (3) with \(a=\sum_i\gamma_i,\ b=0\). For \(N\) identical cells and strong independent noise, this gives approximately \(\Omega/(N\gamma)\), whereas separate local rotations give \((\Omega/\gamma)^N\). For four cells at \(\gamma=2\Omega\), the ideal peak contrast is \(0.118706\) with the collective interaction and \(0.018316\) with local rotations. The local budget is \(\hbar\Omega/2\) per cell and the collective budget is \(\hbar\Omega/2\) for the stipulated direct joint term. Its physical realization and locality are separate requirements. A sequence of gates or a signal travelling across a large detector need not achieve that ideal term.

## 4. An experimental comparison for shared gravitational noise

For a common class of correlated dephasing generators \(L_\ell=\sum_i l_{\ell i}Z_i\) with real coefficients, define the dephasing matrix \(G_{ij}=2\sum_\ell l_{\ell i}l_{\ell j}\). A word with site signs \(\boldsymbol s\in\{\pm1\}^N\) and its complement have a logical transverse decay
\[
 \gamma_{\rm L}(\boldsymbol s)=\boldsymbol s^\mathsf T G\boldsymbol s .
\tag{5}
\]
A joint drive oriented for this pair and restricted to its span obeys (3) with this rate. This follows from the squared difference of the two eigenvalues for each \(L_\ell\). Independent noise only depends on the diagonal of \(G\) and is blind to the sign pattern. Fully shared uniform noise has \(\gamma_{\rm L}\) proportional to \((\sum_i s_i)^2\): a balanced pair has zero logical decay from that channel, while a uniform pair has enhanced decay. The position receiver in this comparison must read spatially resolved final configurations. A common monitor blind to the balanced pair cannot simultaneously serve as its final readout.

A laboratory comparison can therefore calibrate local oscillations, vary the maximum rotation rate, and repeat the collective pulse on uniform and balanced configuration pairs. Position dephasing by a gravitational candidate would need to respect the independently calibrated pattern dependence. A classical random-phase process with the same \(G\) also reproduces these contrasts when its record is ignored. Access to a candidate mass record or a protected-reference reversal is still required to distinguish a selection process from that random-phase control. The result constrains phase conversion at finite detector bandwidth.

Run [the numerical check](bounded_phase_to_mass_check.py) with Python, NumPy, and SciPy. It verifies 1,577 cases for the analytic pulse, shaped controls, final parity effects, and the logical dephasing and drive operators.
