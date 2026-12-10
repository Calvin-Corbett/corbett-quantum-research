# How sharply can the apparatus state select a spin basis?

A fixed detector can use its own quantum state to choose a spin measurement. For two pure setting states, the attainable symmetric readouts form an ellipse whose width is fixed by the overlap of the states. This gives the exact optimal error over all spin inputs. Testing only the intended eigenstates can understate that error by almost an order of magnitude. The same optimal readout can be implemented by reading the setting first or by a joint measurement. For nearby spin directions the joint measurement can preserve the setting better than any optimal implementation that reads it first.

## 1. What counts as the physical setting?

The [autonomous pointer example](autonomous-record-timing.md) hard-wired the outcome basis into the Hamiltonian. Here fix the detector interaction and its two output labels. The setting is one of two pure states $|p_\eta\rangle$, with $\eta=\pm1$, placed in an ancillary register independently of the input spin. Let $c=|\langle p_+|p_-\rangle|$ and $u=\sqrt{1-c^2}$. The desired spin observables are $tZ+\eta sX$ in a common coordinate system, where $t=\cos(\theta/2)$, $s=\sin(\theta/2)$ and $0\le\theta\le\pi$ is the angle between the two labelled directions. At $\theta=\pi$ the labels are exchanged on a common unlabelled basis. A setting label sent on a separate classical wire, or known to the reader for outcome relabelling, would change the task. No inconclusive result or postselection is used.

Exact no-programming for two distinct sharp observables with fixed labels is established, as are approximation schemes for universal programmable meters. The two-setting problem below uses specified overlaps and the worst error over arbitrary spin inputs. [Heinosaari and Tukiainen, deterministic programming of observables](https://arxiv.org/abs/1412.0419). [D'Ariano and Perinotti, universal programmable detectors](https://arxiv.org/abs/quant-ph/0410169). [Soubusta et al., optical programmable measurements](https://arxiv.org/abs/quant-ph/0401166).

Any fixed quantum interaction, ancilla and binary readout gives a positive effect $E$ on the joint spin and setting input. Its centered observable $M=2E-I$ is a Hermitian contraction. Conversely every such contraction specifies a binary measurement. Only the span of the two setting states contributes to its probabilities, so choose the program coordinates
$$
 |p_\eta\rangle=\sqrt{(1+c)/2}\,|0\rangle
                 +\eta\sqrt{(1-c)/2}\,|1\rangle .
$$
Let $M_\eta=\langle p_\eta|M|p_\eta\rangle$ be its compression to the spin. Write
$$
 \varepsilon_{\rm all}=
  \inf_{-I\le M\le I}
  \max_{\eta=\pm1}\frac12\|M_\eta-(tZ+\eta sX)\|_\infty .
 \tag{1}
$$
This is the largest absolute error in probability of either output label, with a supremum over all input spin states and the two settings, minimized over detectors.

## 2. The exact attainable region and error

The spin/setting transformation $Z\otimes Z$ exchanges the settings and reflects the spin targets. The transformation $M\mapsto-(Y\otimes I)M(Y\otimes I)$ flips the output label after a spin rotation that also reverses the targets. Complex conjugation in the chosen bases leaves the targets and program states real. Each transformation preserves (1). Average over these symmetries. The objective is convex and the contraction constraints are preserved. Expanding the resulting fixed point in Pauli operators gives
$$
 M=aZ\otimes I+bZ\otimes Z+dX\otimes X,\qquad a,b,d\in\mathbb R .
$$
Here $Z\otimes Z$ commutes with both other terms. On either of its parity sectors the other two Pauli operators anticommute. Thus
$$
 \|M\|_\infty=|b|+\sqrt{a^2+d^2},\qquad
 M_\eta=(a+cb)Z+\eta u dX .
$$
Replacing $a$ by $a+cb$ and setting $b=0$ reproduces both effective observables while preserving the contraction, since
$\sqrt{(a+cb)^2+d^2}\le\sqrt{a^2+d^2}+c|b|$.
Consequently, for $u>0$, the jointly attainable symmetric Bloch coefficients $z,x$ are exactly
$$
 M_\eta=zZ+\eta xX,\qquad z^2+x^2/u^2\le1 .
 \tag{2}
$$
For $u=0$ this reduces to $x=0,\ |z|\le1$. Nothing is gained in (1) by going outside this symmetrized problem. Hence the minimum is the distance from $(t,s)$ to (2), divided by two.

When $0<c<1$ and $0<\theta<\pi$, there is a unique $\lambda>0$ such that
$$
 \frac{t^2}{(1+\lambda)^2}+\frac{u^2s^2}{(u^2+\lambda)^2}=1 .
$$
The left side decreases from a value above one to zero. The nearest ellipse point and error are
$$
 z_*=\frac{t}{1+\lambda},\qquad
 x_*=\frac{u^2s}{u^2+\lambda},\qquad
 \boxed{\varepsilon_{\rm all}=\tfrac12\sqrt{(z_*-t)^2+(x_*-s)^2}.}
 \tag{3}
$$
This follows from the stationarity equations for Euclidean projection onto the ellipse. Orthogonal programs give zero error. Identical programs give $s/2$. Coincident targets give zero error and opposite labelled directions give $(1-u)/2$. At small $c$ for a fixed nonzero angle, expansion gives $\varepsilon_{\rm all}=s^2 c^2/4+O(c^4)$. With $N$ freshly prepared copies of a pair of setting states with overlap $c$, the two joint program states have overlap $c^N$ and the leading error is $s^2 c^{2N}/4$.

At generic $c,\theta$ the optimal joint effect is unique on the populated input span. The nearest ellipse point is unique. Its boundary condition, together with $c<1$ in the norm estimate, forces $b=0$. The optimal twirled observable $M_*=z_*Z\otimes I+(x_*/u)X\otimes X$ satisfies $M_*^2=I$. Such a Hermitian contraction is extreme in the unit ball. Indeed, a pure vector in either eigenspace has extremal expectation $\pm1$, forcing every contraction in an averaging decomposition to act on that vector with the same eigenvalue. If an unsymmetrized optimizer averages to $M_*$, it must already equal $M_*$ on this span. This uniqueness refers to the effects and leaves room for different post-measurement operations.

### How calibration on eigenstates can miss the error

If only the four target eigenstates (two per setting) are used, the same symmetries reduce the objective to maximizing $tz+sx$ over (2). This is the ellipse support function $\sqrt{t^2+u^2s^2}$. The optimal largest calibration error is
$$
 \varepsilon_{\rm eig}=\tfrac12\bigl(1-\sqrt{1-c^2s^2}\bigr).
 \tag{4}
$$
It has the Helstrom form for two contradictory labelled input states from different programs, whose joint overlap has modulus $cs$. [Helstrom, binary quantum detection](https://ntrs.nasa.gov/citations/19710027625).
For generic interior parameters (3) is strictly larger. A radial displacement would place the nearest ellipse point on the ray through $(t,s)$. The ellipse normal on that ray is proportional to $(t,s/u^2)$, so it cannot be parallel to $(t,s)$ in the interior regime. Therefore the Euclidean distance is strictly larger than its component along $(t,s)$, itself bounded below by the distance to the support line that gives (4). For $c=0.97$, $\theta=12^\circ$, the two optimized errors are about $2.506\%$ over all spin inputs and $0.258\%$ on the target eigenstates. A tomographic check with superpositions tests the difference.

## 3. Same optimal readout, different retention of the setting

Put $a=z_*$ and $d=x_*/u$, so $a^2+d^2=1$. Since $M_*$ commutes with $I\otimes X$, one implementation first measures $X$ on the setting and then, for the value $k=\pm1$, measures $O_k=aZ+kdX$ on the spin. The first step is the equal-prior Helstrom measurement for the two provided settings. Choosing the spin axis by (3) matters. Measuring the exact target associated with the guessed setting instead yields error $(1-u)s/2$. The optimized sequential implementation reaches the global minimum for the readout probabilities.

A different implementation stores only the outcome $\sigma=\pm1$ of the joint sharp observable $M_*$. Let $E_\sigma=(I+\sigma M_*)/2$. A finite-duration interaction can write that label to a fresh two-level record initially in $|0\rangle$. Apply the positive Hamiltonian $(\pi\hbar/\tau)E_-\otimes(I-X_{\rm rec})/2$ for duration $\tau$, then read that register in its $Z$ basis. The resulting unitary at $\tau$ is $E_+\otimes I+E_-\otimes X_{\rm rec}$. The conditional spin-and-setting operation is $\rho_{\rm joint}\mapsto E_\sigma\rho_{\rm joint}E_\sigma$ before normalization. In the setting's $X$ eigenbasis each $E_\sigma$ contains the two spin projectors $\Pi_{\sigma,k}=(I+\sigma O_k)/2$. Tracing out the setting after the read gives
$$
 \mathcal I_{\sigma,\eta}(\rho)=
 \sum_{k=\pm1} \frac{1+\eta k u}{2}\,\Pi_{\sigma,k}\rho\Pi_{\sigma,k}.
$$
This is also the spin operation of the sequential implementation. The joint operation retains coherences between the $k$ blocks within the same output label. Specifying the readable output and even its conditional state on the spin alone does not specify what happened to the setting. This is the same distinction between effects and full instruments tested by the [Weyl probe](../2026-12-readable-diffusion/weyl-record-instrument.md).

To compare setting preservation, hold the spin input fixed across the two equally likely settings and average over detector outputs. Setting fidelity means the overlap of the returned density matrix with the corresponding original pure setting. For the joint construction, the unread update of spin and setting is $\rho_{\rm joint}\mapsto(\rho_{\rm joint}+M_*\rho_{\rm joint}M_*)/2$. The setting's $X$ component is unchanged. Its $Z$ component is multiplied by $a^2$. To see the second claim, the $a^2$ and $d^2$ terms of the conjugation contribute $(a^2-d^2)c$, while the cross term has zero expectation because the input setting has no $Y$ component. Averaging this conjugated setting expectation with the original gives $a^2c$. The resulting fidelity for each setting and any spin input is
$$
 F_{\rm joint}=1-\frac{c^2d^2}{2}. \tag{5}
$$

There is a sharp comparison for detectors that read the program first and complete the optimal spin readout using only that classical setting record. Let $R_k$ be an arbitrary first POVM on the program, and write the centered spin effect selected by $k$ as $C_k$. On the populated span the joint observable must be $\sum_k C_k\otimes R_k=M_*$ by uniqueness. Compressing to the two $X$ eigenvectors of the program gives $O_+$ and $O_-$. Each is an extreme spin contraction. Since $O_+\ne O_-$, any first outcome with positive probability on one of these eigenvectors must have zero probability on the other. Thus the first POVM must refine the sharp $X$ measurement. For continuous records the same conclusion holds almost everywhere by applying extremality to the integrated contractions. Each nonzero first effect has rank one on the two-dimensional program span. Any instrument for that effect leaves, conditional on that first result, a state independent of the original program within the span. This follows by writing each Kraus operator on the span as an output vector times the same rank-one input bra. Any later spin readout on the common spin input therefore adds no information about the original setting.

The optimal way to return a setting in this class is to prepare the highest-eigenvalue state of the posterior mean program density matrix. Given the sign $k$, its Bloch vector is $(k u^2,0,c)$. The largest return fidelity in the class, averaged over the original settings, is consequently
$$
 F_{\rm first}^{\rm max}=\frac{1+\sqrt{1-c^2u^2}}2 . \tag{6}
$$
For sufficiently small positive target separation, $d$ approaches zero and (5) exceeds (6) at fixed $0<c<1$. At $c=0.8$ and $\theta=20^\circ$, both strategies can attain a worst readout error of $1.241\%$. The joint construction returns the program with fidelity $0.97636$, above the first-read ceiling of $0.93863$. At $90^\circ$ this particular joint construction gives lower fidelity than the first-read ceiling. The comparison claims a joint advantage in the first regime and gives a construction, without claiming its globally optimal fidelity.

Perfect reuse imposes a stronger restriction. If a fixed detector returns each of two nonorthogonal pure setting states unchanged for a fixed spin input, any isometric description of the detector maps the input with setting $\eta$ to a product of $|p_\eta\rangle$ and a pure vector of everything else. Preservation of the nonzero program overlap forces the two latter vectors to coincide. The emitted records for that input are therefore identical. If this holds for every input spin, the best worst-case accuracy possible is that of a common effect, with error $s/2$ by the triangle inequality and the midpoint construction. This is an instance of no information without disturbance. [Koashi and Imoto](https://doi.org/10.1103/PhysRevA.66.022318).

## 4. Checks and measurement scope

An independent semidefinite program minimized (1) over the unrestricted complex Hermitian $4\times4$ effect, with no symmetry constraints, on ten cases including coincident and opposite targets and identical and orthogonal programs. All values were within $6\times10^{-9}$ of (3) or its boundary limits. A separate eigenstate-only optimization matched (4) to the same tolerance. The $c=0.8$, $90^\circ$ case gave $\varepsilon_{\rm all}=0.1255318435$, $\varepsilon_{\rm eig}=0.0876894374$, and $0.1414213562$ for guessing the setting and measuring its exact target.

For each of $20^\circ$ and $90^\circ$, direct application of the two joint Kraus projectors to 128 reproducibly sampled complex spin states (seed 20261209) and both programs agreed with the spin operation above to $1.2\times10^{-16}$ in each matrix entry. The returned program fidelities matched (5) to $4\times10^{-15}$. Independently diagonalizing the two posterior program density matrices checked (6).

The result constrains how the physical setting can encode a sharp basis and how much setting information a reader can access. The label probabilities and recovered states are predictions of the fixed apparatus instrument for that setting. The account of why one label becomes an actual result remains the measurement question.
