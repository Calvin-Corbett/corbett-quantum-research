# Mixed Gaussian output restores exponential calibration waiting

The [vacuum-output receiver](selector-driven-pointer-delay-buffer-quantum-receiver.md) gives a polynomial mean wait for calibrating the pending parity from the full quantum field. A fixed amount of mixed Gaussian output noise changes the optimal wait back to exponential, even with an arbitrary causal quantum receiver. A pure squeezed output and a thermal output can have identical homodyne records while lying on opposite sides of this distinction.

## Output model and result

Keep the same diagonal pointer, Poisson clocks, report delay, and fixed response cascade. Let $m(t)=\sqrt U Q_r(t)$ be the mean of the signal quadrature, where $Q_r$ is the normalized response after $r$ stages of fixed rates $\lambda_j>0$. Set $k=2r+1$, $P=\prod_j\lambda_j$, and use the empty cascade for $r=0$. The new noise is on the available detector output. The clocks and signal response are unchanged.

Use quadratures with vacuum covariance $I$ and commutator $[X,P_{\rm quad}]=2i$ per normalized real temporal mode. Given the genuine path, the output is Gaussian with quadrature means $(m,0)$ and white covariance
$$
 V=\begin{pmatrix}a&c\\c&b\end{pmatrix},\qquad
 b>0,\quad \det V\ge1 .
$$
White means that every finite orthonormal set of real temporal modes has the same covariance $V$ independently in each mode. For the continuum statement take the corresponding regular Gaussian state on the canonical field algebra, with the ordinary causal output algebras. Neither a purification of the output noise nor an additional detector port is available to the receiver. This is the white Gaussian readout model, which includes white thermal and squeezed Gaussian noise. [Simon, Mukunda and Dutta, covariance and the uncertainty relation](https://doi.org/10.1103/PhysRevA.49.1567). [Gough, Gaussian quantum white noise](https://arxiv.org/abs/quant-ph/0309103).

Define
$$
 h=a-\frac{c^2}{b},\qquad v=h-\frac1b=\frac{\det V-1}{b},\qquad
 C_r=\frac{\alpha^k\mathcal E(\boldsymbol 0)}{2U P^2}.
$$
Here $\alpha$ is the delayed clock rate per bin, $\mathcal E(\boldsymbol 0)$ is the [fixed-cascade coefficient](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#experiment-and-result), and $\mathcal E(\varnothing)=1$ in the [direct case](selector-driven-pointer-delay-buffer-sharp-calibration.md#result). For fixed $V$ with $v>0$, the optimal mean wait $W_V$ among causal quantum receivers obeys
$$
 C_r v\ \le\ \liminf_{\varepsilon\downarrow0}
     \varepsilon^k\log W_V(\varepsilon)
 \ \le\ \limsup_{\varepsilon\downarrow0}
     \varepsilon^k\log W_V(\varepsilon)
 \ \le\ C_r h .
 \tag{1}
$$
The bounds establish the exponential order. They leave a gap in the leading constant at finite mixedness. If $\det V=1$, inverse squeezing reduces the problem to the vacuum receiver and $W_V(\varepsilon)=\Theta(\varepsilon^{-k})$.

For example, choose $\gamma>1$ and compare
$$
 V_{\rm pure}=\operatorname{diag}(\gamma,\gamma^{-1}),
 \qquad V_{\rm th}=\operatorname{diag}(\gamma,\gamma).
$$
Both models have the same full $X$-homodyne record, jointly with the same report counts. The first allows polynomial waiting. The second has exponential waiting, with coefficient bracket $C_r(\gamma-\gamma^{-1})$ to $C_r\gamma$. In the thermal case $\gamma=2\bar n+1$, where $\bar n$ is the thermal occupation of a normalized mode. The ratio of the bounds tends to one at large $\bar n$.

## A Gaussian record that can simulate any receiver

The shear $X\mapsto X-(c/b)P_{\rm quad}$ keeps the mean and changes the covariance to $\operatorname{diag}(h,b)$. This quadrature is accessible by scaling an appropriate homodyne signal, so the receiver can attain the classical homodyne coefficient at variance $h$.

For a lower bound, decompose the sheared covariance as
$$
 \begin{pmatrix}h&0\\0&b\end{pmatrix}
 =\begin{pmatrix}1/b&0\\0&b\end{pmatrix}
   +\begin{pmatrix}v&0\\0&0\end{pmatrix}.
 \tag{2}
$$
The first term is the covariance of a pure squeezed field. The second is independent classical displacement in the signal quadrature. Suppose an observer gets the entire record
$$
 dZ_t=m(t)\,dt+\sqrt v\,dB_t
 \tag{3}
$$
and the public counts. For finitely many temporal modes, prepare the fixed pure packet and give it quadrature displacements $\int f_j\,dZ$ in those modes. Averaging recovers the stipulated output field, since means and covariance determine the Gaussian state. This simulates the joint statistics of every measurement on those modes. The variance $v$ in (2) is the largest possible for such a scalar Gaussian record with a fixed packet and a displacement in the signal direction. Subtracting any larger real variance along $X$ would give a packet of determinant below one by the uncertainty relation. This argument also rules out a non-Gaussian fixed packet with those moments.

The continuum comparison can be made without treating a white trajectory as an $L^2$ coherent displacement. On a finite time horizon let the centered record (3) have reference Wiener law. For a real test pair $(f,g)$, represent each output Weyl operator on the tensor product of the classical Wiener space and the pure squeezed representation as
$$
 W(f,g)\ \mapsto\ M_{\exp(iZ(f))}\otimes W_{\rm p}(f,g),
 \qquad Z(f)=\int f\,dZ .
$$
The classical factors multiply and commute, so this is a representation of the same Weyl relations. In the reference vector its characteristic functional is precisely (2). Changing the classical Wiener law to drift $m$ adds $e^{i\langle f,m\rangle}$ to that characteristic functional. The shift is normal on each finite horizon because the bounded drift is square-integrable. [Cameron and Martin, translations of Wiener integrals](https://www.jstor.org/stable/1969276).

Each output effect in the represented field algebra acts as a measurable family of bounded operators in the pure-field factor. Its expectation in the pure reference vector, at fixed classical path, is a test function between zero and one. On the cyclic reference space of the Gaussian field this defines the same expectation: any positive effect of zero reference expectation has zero conditional expectation almost everywhere, and the drifted classical laws are absolutely continuous with respect to that reference. An effect using field operators only through a decision time needs only the classical path through that time. The same construction includes private receiver ancillas in a fixed state. For a sequential rule, use the sub-POVM of first stopping times and parity labels after each public report prefix. Taking the pure-field expectation preserves positivity and all probability sum relations, so an independent random number implements the corresponding causal classical decisions. This gives (3) as a more informative experiment for arbitrary normal receivers, including joint measurements across time.

Rescaling either classical record to unit white variance replaces $U$ by $U/v$ or $U/h$. The sharp homodyne laws applied to (3) and to the sheared homodyne measurement give (1). For a pure output the same shear and the quadrature scaling $X\mapsto\sqrt b X$, $P_{\rm quad}\mapsto P_{\rm quad}/\sqrt b$ transform the optical experiment to vacuum with signal strength $bU$. This transformation preserves causal time supports. The photon receiver needs inverse squeezing only on the finite number of modes it measures at any finite decision time. The [vacuum photon-counting result](selector-driven-pointer-delay-buffer-quantum-receiver.md#setting-and-result) gives the polynomial order. Equation (2) also exhibits the mixed output as this pure receiver's output plus independent real displacement noise, so (uniformly for bounded $b$) the pure-receiver lower bound remains available.

## Mixedness that decreases with target error

A uniform lower bound follows from (3) directly, even when $v=v(\varepsilon)$ tends to zero. There are constants $d_1,d_2>0$, depending only on the fixed clocks and signal response, such that for all sufficiently small $\varepsilon$,
$$
 \log W_V(\varepsilon)\ \ge\ d_1\,v/\varepsilon^k-d_2.
 \tag{4}
$$
In particular polynomial waiting requires $v=O(\varepsilon^k\log(1/\varepsilon))$. This bound uses late hidden flips to obstruct high confidence and is independent of any uniformity of the fixed-noise law (1).

For a proof, reveal the past hidden trajectory through the start of the last $s$ of a candidate bin and all immediate flips therein. Count reports in that bin give no further information about the fresh delayed clock. The least of the two remaining parity probabilities is $p_s=(1-e^{-2\alpha s})/2\ge c_\alpha s$ for $0<s\le1$, with $c_\alpha=\alpha e^{-2\alpha}$. Any two remaining histories give classical means in (3) that differ in $L^2$ norm by at most $2Ds^{k/2}$, where $D=\sqrt U P/(r!\sqrt{k})$ as in the [quantum receiver bound](selector-driven-pointer-delay-buffer-quantum-receiver.md#a-bound-for-every-quantum-receiver).

For the Gaussian laws $\mathbb P,\mathbb Q$ of two such histories, the log likelihood $\ell=\log(d\mathbb P/d\mathbb Q)$ under $\mathbb P$ has mean $M/2$ and variance $M$, with $M\le 4D^2s^k/v$. For any randomized stopping-and-guessing event $A$, if $4D^2s^k/v\le1$,
$$
 \mathbb Q(A)\ \ge\ e^{-1}\big[\mathbb P(A)-\mathbb P(\ell>1)\big],
 \qquad
 \mathbb P(\ell>1)\ \le\ p_*=\exp[-v/(32D^2s^k)] .
$$
Use this with opposite-parity histories and average over the revealed past and both guesses. If $A_n,B_n$ denote the correct and wrong first-stop probabilities in bin $n$, then $B_n\ge e^{-1}p_s(A_n-2p_*)$. For a rule with mean wait $W$, take $N=\lceil4W\rceil$. Then $\sum_{n\le N}A_n\ge1/2$ at error $\varepsilon\le1/4$. Choose $s=8e\varepsilon/c_\alpha\le1$ so $e^{-1}p_s\ge8\varepsilon$. Summing gives $N p_*\ge3/16$, hence (4). If $v<4D^2s^k$, the right side of (4) can be made nonpositive by the choice of $d_2$ and $W\ge1$ suffices.

A sufficient condition for retaining the vacuum polynomial order is $v=o(\varepsilon^{k+1})$ when $b$ stays bounded above and away from zero. After undoing the pure packet's squeeze, the selected temporal mode has coherent amplitude $\beta+Z_0$ with independent real $Z_0$ of variance $bv/4$. Choose a terminal window of length $s$ proportional to $\varepsilon$. In a window free of flips the two-arm receiver is calibrated at $\beta=\pm a_s$ with $a_s^2\asymp bU s^k$. The nominally nulled arm has expected photon count $bv/8$, an upper bound on wrong-click probability for that window. The bright arm gives correct acceptance at least a constant times $a_s^2$ when $bv=o(a_s^2)$, by restricting to $|Z_0|\le a_s/2$. In all histories the click probability is $O(a_s^2+bv)$, by the same bound on the undisturbed transient-free signal as in the vacuum calculation. The probability of a clock flip in the final window is $O(s)$. Thus accepted error is $O(s)+O(v/s^k)$ before the logarithmic sign-reference training contribution. The second term is $o(\varepsilon)$ and the length constant can make the first smaller than the target. The no-flip acceptance lower bound gives $O(\varepsilon^{-k})$ mean wait. The two conditions on varying mixedness leave an intermediate range without a matched power law.

## Independent numerical checks

For $(a,b,c)=(1.7,1.4,0.45)$, the sheared homodyne variance is $h=1.5553571429$ and the classical simulation variance is $v=0.8410714286$. Gauss–Hermite integration of the displacement mixture reproduced the target characteristic function at four quadrature pairs to $1.2\times10^{-16}$. The same quadrature applied directly to the displaced photon-count probabilities agreed with their closed Gaussian integrals to relative error below $10^{-11}$.

For $b=U=1$, take $v=s^{k+1.5}$. The no-flip wrong accepted fraction divided by $s^{1.5}$ tends to $0.25$ for the direct signal and to $0.52083333$ for one cavity with $\lambda=2.4$. This follows from the leading false count $v/8$ and the leading acceptance $2a_s^2$. At $s=0.0025$, the quadrature gave $0.24982816$ and $0.52076740$, respectively.
