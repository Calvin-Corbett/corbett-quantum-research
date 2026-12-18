# Does the gravity record still choose an exact position as the grid becomes finer?

17 December 2026 · [Three paths and two counts](three-path-gravity-record.md) · [Static mirror hold](mirror-dp-hold-selector.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

At a fixed hold time, a coherent field can identify an exact position from a finite list. That ability vanishes rapidly as the list fills a fixed interval. With the illustrative mirror profiles and a \(2.24\,\mathrm{s}\) hold, the optimal equal-probability exact report falls from about \(1.25\%\) for three possible positions to \(0.000226\%\) for five. This is a limit on the physical output available to any receiver. A rule that adds a faster, exact path choice has to change what the protected reference can recover.

## Fix the physical coupling and vary the position spacing

Take a held pointer coordinate \(q\). Use the tangent to the recoiling mass profiles in the [static DP model](mirror-dp-hold-selector.md) and suppose the pointer has an accessible pure coherent output of that dephasing. In the exactly affine model the dephasing rate between \(q\) and \(q'\) is \(g(q-q')^2\), where \(g>0\) is fixed. The normalized output at hold time \(H\) is the coherent state with real amplitude \(\sqrt{2gH}\,q\) after removing common displacements and known phases. Equivalently, the pointer has a Hermitian vacuum coupling proportional to \(q\) and its entire output over a static hold occupies one temporal mode. This specifies an ideal output for a restricted Newtonian mass-density channel. The DP master equation does not establish that this coherent mode is physically accessible. The same channel is also produced by random phases that leave all path weights fixed. [Diósi's gravitational master equation](https://doi.org/10.1016/0375-9601%2887%2990681-5).

For \(N=m+1\) equally spaced values \(q_j=q_0+jh\) with \(j=0,\ldots,m\), write

\[
C_{jk}=\exp[-\theta(j-k)^2],\qquad \theta=gHh^2 .
\tag{1}
\]

The receiver may measure the entire output coherently. It must either give an exact label or report an inconclusive trial. Let \(\eta_j\) be the exact probability on a preparation of path \(j\). Because a conclusive label has zero probability on every other path, the vectors associated with conclusive records contribute \(\operatorname{diag}(\eta_j)\) to the Gram matrix \(C\). The remainder must be a positive semidefinite Gram matrix. Conversely any such splitting has an isometric realization on the accessible output. Thus the largest success probability guaranteed on every preparation is

\[
\eta_{\mathrm{fair}}(H,h,N)=\lambda_{\min}(C).
\tag{2}
\]

For attainability choose all \(\eta_j=\lambda_{\min}(C)\). The source is in a single labeled path when the receiver writes a conclusive record. The label probabilities on a superposition are \(p_j\eta_j\), with \(p_j\) the Born weights of the input. Equal efficiency makes the conclusive labels Born-distributed at the chosen deadline. Optimizing each deadline separately need not specify a single receiver or a physical jump clock that achieves all deadlines. The earlier two-count example does specify a clock and has unequal finite-time efficiencies. [Eldar, optimal unambiguous discrimination](https://arxiv.org/abs/quant-ph/0206093) · [Earlier deadline analysis](causal-outcome-deadlines.md).

## Bound the event probability at a fixed hold

Let \(c_j=(-1)^j\binom mj\). The Gram quadratic form has a random-phase representation. For \(Y\) Gaussian with variance \(2\theta\), the binomial theorem gives

\[
\sum_{jk}c_j C_{jk} c_k
=\mathbb E|1-e^{iY}|^{2m}
\le\mathbb E Y^{2m}
=\binom{2m}{m}m!\theta^m.
\tag{3}
\]

Thus

\[
\eta_{\mathrm{fair}}\le m!\left(\frac{gHL^2}{m^2}\right)^m,\qquad L=mh.
\tag{4}
\]

The bound at fixed span \(L\) and hold \(H\) goes to zero faster than any fixed inverse power of \(N\). It also bounds \(\eta_j\) by \(\binom{2m}{m}m!\theta^m/\binom mj^2\) individually, by testing \(C-\operatorname{diag}(\eta_j)\) on \(c\) and dropping all the other nonnegative terms. Even a reader tuned to report just one chosen position cannot keep a fixed nonzero probability as the grid is refined.

For a fixed finite \(N\), the leading small-\(\theta\) behavior is

\[
\eta_{\mathrm{fair}}\sim
\frac{m!(2\theta)^m}{\binom{2m}{m}} .
\tag{5}
\]

To see the coefficient, factor \(C=D V D\) with \(D_{jj}=e^{-\theta j^2}\) and \(V_{jk}=e^{2\theta jk}\), a Vandermonde matrix with nodes \(e^{2\theta j}\). Column \(j\) of \(V^{-1}\) contains the coefficients of the polynomial that equals one at node \(j\) and zero at the other nodes. Its numerator tends to \((z-1)^m\); its denominator divided by \((2\theta)^m\) tends to \((-1)^{m-j}j!(m-j)!\). Therefore \((2\theta)^m C^{-1}\) tends to \(cc^{\mathsf T}/m!\). Taking its largest eigenvalue gives (5). This is the Gaussian kernel's flat limit in this geometry. In the exactly affine three-position case it reproduces \(4\theta^2/3\). The finite initial rate of an exact projector law such as \(1-e^{-\kappa H}\) is incompatible with (5) for \(m\ge2\) at fixed \(h\). That last statement assumes exact labels for the full set of preparations and the same unread channel. [Gaussian Toeplitz matrices](https://www.sciencedirect.com/science/article/pii/0024379592902559) · [Barthelmé and Usevich, flat-limit eigenvalues](https://arxiv.org/abs/1910.14067).

At \(gHL^2=0.4\) the affine probabilities for \(N=3,5,9\) are \(1.236\times10^{-2}\), \(2.077\times10^{-6}\), and \(1.841\times10^{-15}\). The [earlier analytic obstruction](gravity-four-path-record.md#4-a-continuum-of-coherent-pointer-shifts-blocks-exact-bin-selection-altogether) covers genuinely continuous coherent shifts, even zero-error bins with a gap when the excluded states have an accumulation point. Equation (4) quantifies a different question. It gives the finite-grid route to this loss of exact resolution. A receiver that permits error or couples to additional degrees of freedom has different constraints.

## Find the time needed to maintain a fixed success probability

At a fixed \(\theta>0\), the Toeplitz matrix in (1) has symbol \(f_\theta(\phi)=\sum_{k\in\mathbb Z}e^{-\theta k^2}e^{ik\phi}\). A Rayleigh quotient is an average of this symbol against the nonnegative, normalized Fourier intensity of the vector. Its minimum is at \(\pi\). Each \(\phi\)-dependent factor of the Jacobi product has the form \(1+2r\cos\phi+r^2\) with \(0<r<1\), and each is minimized there. This gives a finite-grid lower bound \(\lambda_{\min}(C)\ge f_\theta(\pi)\). The equal-amplitude alternating-sign vector has a Rayleigh quotient tending to \(f_\theta(\pi)\) as \(N\to\infty\), by absolute summability of the Toeplitz coefficients. Poisson summation gives the positive expression

\[
f_\theta(\pi)=\sqrt{\frac{\pi}{\theta}}\sum_{\ell\in\mathbb Z}
\exp\!\left[-\frac{\pi^2(2\ell+1)^2}{4\theta}\right].
\tag{6}
\]

The distinct limit here keeps \(\theta=gHh^2\) fixed. It gives an exact many-position success curve when the hold grows as resolution improves. The neighbor pair alone implies \(\eta_{\mathrm{fair}}\le1-e^{-\theta}\), so nonzero guaranteed success requires \(H\) of order \(h^{-2}\) or greater. Equation (6) supplies the matching attainable time scale. For \(90\%\) success its threshold is \(\theta=2.99561\). Halving the spacing therefore requires four times the hold in this limit. For the illustrative mirror tangent \(g\simeq4.4644\times10^{12}\,\mathrm{m^{-2}s^{-1}}\), the affine sufficient times are about \(67.1\,\mathrm{s}\) at \(100\,\mathrm{nm}\) and \(6.71\times10^3\,\mathrm{s}\) at \(10\,\mathrm{nm}\). These times assume the coupling, stability and complete coherent access throughout the hold. [Jacobi product](https://dlmf.nist.gov/20.5.E9).

The inverse-square time scale also survives sufficiently small curvature of a smooth mass-profile curve. If its squared-distance rate satisfies \(g_-|q-q'|^2\le\Gamma(q,q')\le g_+|q-q'|^2\) in the chosen interval, with \(0<g_-\le g_+\), the two-path upper bound uses \(g_+\). The general Gram lower bound is \(1-2\sum_{k\ge1}e^{-g_-Hh^2 k^2}\) by the row sums of the off-diagonal overlaps. Any smooth curve with nonzero derivative locally has such bounds. A component along the tangent stays locally monotone with derivative bounded away from zero, and the norm of the full derivative is locally bounded. This argument does not extend the affine small-time law (5) to a curved profile. Additional directions in the mass-density difference can change that law.

## Test the extra event law with a protected reference

Entangle the \(N\) held positions with an isolated \(N\)-level register in \(\sum_j|j,j\rangle/\sqrt N\). Discard the added field record on this run, compensate deterministic phases, and recombine the pointer so the matched basis \(|j,j\rangle\) is available for the final projection. Its reduced coefficient matrix is \(C/N\). Project onto \(\sum_j c_j|j,j\rangle/\|c\|\), which is dark at zero hold. The resulting probability is \(p_{\mathrm{dark}}=c^\dagger Cc/(N\|c\|^2)\). Any candidate exact event present by that time, with probability \(\eta_j\) on preparation \(j\) and with the pointer remaining in the selected label, contributes the positive amount \(\sum_j|c_j|^2\eta_j/(N\|c\|^2)\). A uniform event fraction therefore satisfies \(\eta\le Np_{\mathrm{dark}}\), independently of whether the physical mark can be accessed. Tracing over the event record in this test is essential. Postselecting a receiver's successes would measure a different probability.

Using the full smoothed recoil profiles with the earlier illustrative masses and \(L=200\,\mathrm{nm}\), the [numerical check](gravity_pointer_refinement_check.py) gives the following without replacing the full rates by their tangent.

| Calibrated pointer positions at \(H=2.240\,\mathrm{s}\) | Ideal equal exact-label probability | Protected-reference dark probability |
| ---: | ---: | ---: |
| 3 | \(1.2500\times10^{-2}\) | \(5.7028\times10^{-3}\) |
| 5 | \(2.2552\times10^{-6}\) | \(1.7056\times10^{-6}\) |

The three- or five-position experiment would require prepared orthogonal pointer paths and independently held reference states. Use a zero-hold control for imperfect cancellation, identical opening and closing ramps for each hold scan, and a probe-off control for field-receiver backaction. Inject known differential phase noise to calibrate the dark probability and distinguish ordinary loss of interference. When a field is accessible, compare the unread run with coherent erasure or phase correction. Fully correcting classical phase noise can return the initial joint state. An exact path projection leaves a separable state in those trials, with fidelity at most \(1/N\) to the initial entangled state. A reversible readout erases only records still available to the apparatus.

The [recorded checks](results/gravity-pointer-refinement.txt) use synthetic fields and prescribed densities. They verify the large-grid time curve and evaluate the witness for the recoil geometry. Neither an actual gravitational record of this form nor the proposed protected-reference experiment has been demonstrated here. A quantum instrument that picks an exact position with persistent finite probability under unlimited refinement would have to change the unread channel on fine grids. An outcome defined at finite resolution with allowed error is a different measurable claim.
