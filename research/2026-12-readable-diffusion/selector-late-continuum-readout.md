# A late-start obstruction to local readout in a continuum bath

The [single-pointer two-site reader](selector-delayed-moving-reader.md#a-live-bath-exact-reader-with-one-local-pointer) uses a finite revival of the live bath. In the infinite continuous-time walk, a detector that starts after the excitation has spread cannot read the vacuum-versus-excitation mark exactly in finite time if it couples to finitely many sites. The obstruction allows arbitrary live hopping, local storage of excitation, and disturbance of the bath. It also applies to a freely spreading compact packet on the continuous spatial line with bounded local couplings. A fixed total control action gives a strictly positive error floor.

## The bath amplitude that any exact mark must cancel

Use the vacuum and one-excitation sectors of a bath with free one-particle Hamiltonian $H_0$. Let $u$ be the normalized occupied input when the detector arrives, and let $S$ be the finite collection of sites or bounded spatial region it can address. The detector starts in an independent, pure neutral apparatus state $\eta$. Purification can include unused detector degrees of freedom. Allow the apparatus to store the excitation locally. Work in the total vacuum and total one-excitation sectors, with that number preserved. If $\mathcal K_0$ and $\mathcal K_1$ are the neutral and one-excitation apparatus spaces, the total one-excitation space is
$$
(\mathcal H_1\otimes\mathcal K_0)\ \oplus\
  (\mathbb C|\mathrm{vac}\rangle\otimes\mathcal K_1).
$$
The neutral apparatus may contain arbitrary meters and records. After removing the apparatus-only evolution when no bath excitation is in its region, the vacuum branch has apparatus state $\eta$ throughout. In that frame the residual interaction $D(t)$ is supported on $(P_S\mathcal H_1\otimes\mathcal K_0)\oplus(\mathbb C|\mathrm{vac}\rangle\otimes\mathcal K_1)$. This includes local absorption and release and changes to nearby hopping terms if their endpoints are included in $S$. Assume $\int_0^T\|D(t)\|\,dt\le A<\infty$. The bath Hamiltonian acts during the entire observation interval.

For the occupied input, let $b$ be the final bath one-particle amplitude obtained by projecting the apparatus onto $\eta$ and undoing the free bath evolution. Duhamel's formula gives
$$
b=u+\int_0^T e^{iH_0t} f(t)\,dt,\qquad
\operatorname{supp} f(t)\subseteq S,\qquad \|f(t)\|_2\le\|D(t)\|.
$$
Here $f(t)$ is the bath one-particle component of $-iD(t)\Psi(t)$ along $\eta$ in the apparatus frame. Any temporary transfer to an apparatus excitation enters only through this local source.

A perfect final binary measurement on the apparatus must give orthogonal detector supports for the two inputs. In particular it requires $b=0$. More generally let $\alpha$ be the false-positive probability on vacuum and $\beta$ the missed-label probability on the occupied input. Inserting the two apparatus effects into the overlap of the occupied state with a unit bath vector tensored with $\eta$, and applying Cauchy–Schwarz to each term, gives
$$
\|b\|\le\sqrt{(1-\alpha)\beta}+\sqrt{\alpha(1-\beta)}
       \le\sqrt{2(\alpha+\beta)} .
$$
Thus the equal-prior error is at least $\|b\|^2/4$. This test uses only the final classical mark. It applies regardless of the bath state returned on either mark.

## Infinite lattice with a continuous spectral band

Take the nearest-neighbor hopping Hamiltonian on $\ell^2(\mathbb Z)$ with nonzero real hopping $g$. Before the detector arrives, let a nonzero finitely supported packet $w$ propagate for time $t_0>0$, so $u=e^{-iH_0t_0}w$. In lattice Fourier variables, $E(k)=2g\cos k$. The local source correction has the form
$$
\widehat{b-u}(k)=\sum_{x\in S}e^{-ikx}F_x(E(k)),\qquad
F_x(E)=\int_0^T e^{iEt}f_x(t)\,dt .
$$
The $F_x$ are entire and bounded on $E=iy$ with $y\ge0$. These properties also hold if the source is relaxed to complex finite measures supported on $[0,T]$.

If $b=0$, the source correction equals $-e^{-iEt_0}\widehat w(k)$. Compare $k$ and $-k$. Each finite trigonometric polynomial splits into a polynomial in $E$ plus $\sin k$ times a polynomial in $E$, since $\cos(nk)$ and $\sin(nk)/\sin k$ are Chebyshev polynomials in $\cos k$. The even part and the odd part divided by $\sin k$ give separate entire identities in $E$. At least one nonzero polynomial from $\widehat w$ occurs. In that identity the correction side is a finite sum of polynomials times bounded $F_x(iy)$. The target at $E=iy$ grows like $e^{t_0 y}$ times a nonzero polynomial. Equality on the real spectral band implies equality of the entire functions, which contradicts the growth. Thus $b\ne0$ for every finite-time control of the given kind. The continuous Fourier band is the same one that gives the [transported walk's nonzero spatial tails](selector-transported-label-locality.md), see also [Gottlieb's continuous-time walk on the line](https://arxiv.org/abs/quant-ph/0409042).

There is a related on-site restriction at the initial cut itself. If $w=|0\rangle$, $t_0=0$ and $S=\{0\}$, cancellation would require $F_0(E)=-1$ on the band and hence everywhere. The Fourier transform of the integrable source tends to zero at large real energy by the Riemann–Lebesgue lemma. Thus a finite integrable on-site pulse cannot read the mark exactly even at that cut. An ideal impulsive phase at the initial instant falls outside this integrable control assumption.

## Free spatial continuum

For $H_0=-\partial_x^2/(2m)$ on $L^2(\mathbb R)$, choose $S\subset[-R,R]$. The Fourier correction has the entire extension
$$
\widehat{b-u}(k)=\frac{1}{\sqrt{2\pi}}
  \int_0^T\int_S e^{ik^2t/(2m)-ikx} f(t,x)\,dx\,dt.
$$
The formula also holds for finite measures on $[0,T]\times S$. Along $k=e^{i\pi/4}y$ its magnitude is bounded by a constant times $e^{Ry/\sqrt2}$, since the time factor has magnitude at most one.

For an explicit compact packet take $w$ proportional to $\mathbf1_{[-a,a]}$ and then allow free evolution for time $t_0>0$. Its initial Fourier transform is a nonzero constant times $\sin(ak)/k$. Along the same ray, the absolute value of the evolved transform has a lower bound of order $e^{t_0 y^2/(2m)+ay/\sqrt2}/y$ for large $y$. This follows from $|\sin(x+iy)|^2=\sin^2x+\sinh^2y$. It cannot equal the correction. Repeated convolution of the initial box yields examples of any specified finite Sobolev regularity with the same growth obstruction. A Gaussian initial packet also gives a smooth example, since its Fourier amplitude on the ray has constant magnitude before the free evolution. The no-go is therefore present in a spatial continuum with live propagation as well as on a lattice with a continuous energy band.

## A positive error floor at fixed control action

For the late lattice problem, relax the source to complex measures on $[0,T]\times S$ with total variation at most $\sqrt{|S|}A$. This contains all Duhamel sources above and allows arbitrarily concentrated pulses in the relaxation. The image of this ball under
$$
\mu\longmapsto \sum_{x\in S}\int_0^T e^{iH_0t}|x\rangle\,d\mu_x(t)
$$
is compact in Hilbert norm. Use weak-* compactness of the measure ball and the norm-continuous kernel on a compact domain. Uniform approximation of that kernel by finite sums of fixed vectors with continuous scalar coefficients carries weak-* convergence to norm convergence. The entire-function obstruction excludes $-u$ from this image. Its distance $\delta(T,S,A,u)$ from the image is therefore strictly positive, and the equal-prior mark error is at least $\delta^2/4$, uniformly over the allowed controls and apparatus.

For the spatial continuum, project in momentum onto any bounded nonempty interval. The same argument uses the continuous kernel on bounded momentum, time and source domains, with the same total-variation bound $\sqrt{|S|}A$ using the length of $S$. Equality on the momentum interval would imply the entire identity already ruled out. The distance on the interval gives a positive lower bound on the full norm. At the initial lattice cut with only one addressed site, an analogous compactness argument uses an $L^2$ ball of sources when the instantaneous control norm is bounded, since that class retains the Riemann–Lebesgue obstruction.

One explicit short-window bound in the lattice uses a remote site $n>\max S$. The walk kernel obeys $|J_d(2gt)|\le(|g|T)^d e^{(|g|T)^2/(d+1)}/d!$ for $0\le t\le T$ and integer $d\ge0$, by the Bessel series. For an initial excitation at zero this gives
$$
\delta\ \ge\
\left[|J_n(2gt_0)|-\sqrt{|S|}A
  \max_{x\in S}\frac{(|g|T)^{n-x}}{(n-x)!}
       e^{(|g|T)^2/(n-x+1)}\right]_+ .
$$
For $T<t_0$ the bracket is positive for all sufficiently large $n$. For example $g=1$, $t_0=1$, $T=1/4$, $S=\{0\}$ and $A=1/2$ give an equal-prior error bound of about $0.0501$ already at $n=1$.

## Exact encoding at an addressable initial cut

If the detector is present at the initial cut and controls the incident hopping phases as well as the site energy, an exact construction is available on the infinite lattice. Let $P$ project onto the initial site's one-excitation state and annihilate the vacuum. Use one local pointer in $|+\rangle$ and write $z=\pm1$ for its $Z$ sectors. Choose a differentiable $\theta(t)$ with $\theta(0)=\pi/2$ and $\theta(T)=0$, and set
$$
G_z(t)=e^{-iz\theta(t)P},\qquad
H_z(t)=G_z(t)H_0G_z(t)^*+i\dot G_z(t)G_z(t)^* .
$$
Compared with the free walk, this changes only the phases on the two bonds incident on the site and adds its local potential $z\dot\theta(t)P$. The hopping magnitudes stay fixed. Direct differentiation gives the propagator $U_z(t)=G_z(t)e^{-iH_0t}G_z(0)^*$. At $T$ this is $e^{-iH_0T}e^{iz\pi P/2}$. The pointer is unchanged on the vacuum and acquires the orthogonal $|-\rangle$ state, up to phase, for an excitation initially at the site. The bath undergoes free transport in both marked branches. The construction uses a bounded, piecewise continuous Hamiltonian, with the gated bond phases applied starting at the initial cut.

This construction was checked by direct unitary integration on four finite rings, with maximum marked-operator residual below $1.3\times10^{-12}$. The operator identity proves the result on the infinite lattice. The late-start result identifies the additional access requirement for this selector model. The detector can encode a localized cut using local bond control. Once the wave has spread in the continuous band, a finite detector region and a finite observation interval cannot recover the same mark with certainty. The theorem covers the stated excitation-preserving controls and late arrival, with no earlier copy of the mark available to the apparatus.

The [quantitative late-readout bounds](selector-late-readout-bounds.md) give explicit floors for every finite window, and a matching detector-radius law for the lattice when the observation time is sublinear in the age of the packet.
