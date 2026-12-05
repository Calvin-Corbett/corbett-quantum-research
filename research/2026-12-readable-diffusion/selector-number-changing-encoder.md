# Encoding an earlier number while the bath changes it

The [moving-bath Fourier readout](selector-fourier-moving-bath.md) allowed interactions during conversion, after the phase had been written. This note treats the encoding pulse. For the original Fourier encoder with a nonnegative pulse, exact reporting of the initial number forces the unperturbed bath evolution to preserve each number sector during the pulse. An encoder that couples to the transported number instead works through number-changing evolution. A nonlinear two-mode example gives an exact guided implementation.

## When a positive pulse of the fixed number is exact

Let $N=\sum_{n\ge0}nP_n$ have finite-dimensional eigenspaces, as for finitely many oscillator modes, or take a finite number cutoff for the bounded case. Let $U_0(t)$ be the bath propagator with no meter coupling. The original phase encoder has Hamiltonian
$$
H_\theta(t)=H_b(t)+\theta\eta(t)N,\qquad
0\le\theta<2\pi,\qquad
\eta\ge0,\qquad \int_0^T\eta(t)\,dt=1.
$$
The uniform angle meter followed by the [Fourier conversion](selector-fourier-number-pointer.md) has bath outcome operators
$$
M_m=\frac1{2\pi}\int_0^{2\pi} e^{im\theta}U_\theta(T)\,d\theta,\qquad m\in\mathbb Z.
$$
Assume continuity in $\theta$ at the encoder output. For unbounded $N$, assume the Duhamel derivative at zero holds on each number sector, in the form
$$
\left.i\,\partial_\theta
  \langle\psi,U_0(T)^*U_\theta(T)\psi\rangle\right|_{\theta=0}
=\int_0^T\eta(t)\langle U_0(t)\psi,N U_0(t)\psi\rangle\,dt .\tag{1}
$$
It holds automatically in finite dimension. One sufficient unbounded setting has a common invariant core containing the number eigenvectors, integrable $\eta(t)\|NU_0(t)\psi\|$ on that core and strong continuity of the perturbed propagators at $\theta=0$. Variation of constants on the core then gives (1) by dominated convergence.

Suppose the meter reports $n$ with certainty on every input $\psi\in P_n\mathcal H$. Then $M_m\psi=0$ for $m\ne n$. Fourier uniqueness, followed by continuity in $\theta$, forces
$$
U_\theta(T)\psi=e^{-in\theta}M_n\psi .
$$
At $\theta=0$ this identifies $M_n\psi=U_0(T)\psi$. Thus exactness of the label alone forces the entire factorization $U_\theta(T)=U_0(T)e^{-i\theta N}$, including the output state on each sector. Applying (1) yields
$$
\int_0^T\eta(t)\langle U_0(t)\psi,N U_0(t)\psi\rangle\,dt=n\|\psi\|^2
\qquad(\psi\in P_n\mathcal H). \tag{2}
$$

On the vacuum sector the integrand is nonnegative and its average is zero. Thus $U_0(t)$ maps that sector into itself for almost every pulse time, with respect to $\eta(t)dt$. A basis of the sector gives one common set of such times. Its restriction is an isometry of a finite-dimensional space into itself, hence onto. Inductively, if all lower sectors are preserved, the image of $P_n\mathcal H$ is orthogonal to those lower sectors, so the integrand of (2) is at least $n\|\psi\|^2$. Equality in the average then forces the image into $P_n\mathcal H$ itself. Running the induction over all the finite bases gives one full-measure set of pulse times at which every sector is preserved.

Conversely, if $U_0(t)$ preserves all number sectors for almost every pulse time, then $U_0(t)^*NU_0(t)=N$ there. The coupling in the bath interaction picture is $\theta\eta(t)N$, giving exactly the factorization above. Thus, in the stated class, exact readout by the fixed positive encoder is equivalent to conservation of the transported sectors **on the active pulse**. Mixing in a gap with $\eta=0$ is compatible with the test if the sectors have been restored before encoding resumes.

The nonnegative pulse condition matters. For example, a two-level bath with $N=|1\rangle\langle1|$ can apply an area-one pulse with the bath unitary equal to the identity, then switch the levels and apply areas $+a$ and $-a$ in the switched orientation. Place both switches in gaps and restore the original basis at the end. The two extra encoded phases cancel exactly because they use the same operator $I-N$. The resulting meter is exact even though the bath exchanges the sectors during those extra pulses.

## An error bound for a bounded encoder

On a cutoff with $0\le N\le L$, $L\ge1$, write $B(t)=U_0(t)^*NU_0(t)$ and $\bar B=\int\eta(t)B(t)\,dt$. For a normalized number input $\psi\in P_n\mathcal H$, put $\delta=\|(\bar B-n)\psi\|$. The error probability $\varepsilon$ of the integer report satisfies
$$
\varepsilon\ \ge\ \frac{\delta^5}{768\pi L^6}.
$$
To see this, let $F(\theta)=e^{in\theta}U_0(T)^*U_\theta(T)\psi$. The success branch is its constant Fourier coefficient, so $\varepsilon$ is the mean-square deviation from its angle average. Its derivative at zero has norm $\delta$. In the interaction picture with $nI$ subtracted, twice differentiating the propagator integral gives $\|F''\|\le L^2$, since $\|B(t)-nI\|\le L$ and $\eta$ has area one. The real projection along $F'(0)$ has derivative at least $\delta/2$ on $[0,h]$, $h=\delta/(2L^2)$, when $\delta>0$. Its integrated variance on this subinterval is at least $\delta^2h^3/48$ by the formula expressing variance as the mean squared pairwise difference. Dividing by $2\pi$ gives the bound. In particular, for a vacuum input, positive average occupation during the uncorrected pulse gives a strictly positive error certificate.

In the other direction put $\kappa=\int\eta(t)\|B(t)-N\|\,dt$. Duhamel gives $\|U_0(T)^*U_\theta(T)-e^{-i\theta N}\|\le\theta\kappa$. Taking the angle $L^2$ norm and applying the unitary Fourier converter bounds the joint record-and-system trace distance from the ideal instrument by $\min(1,2\pi\kappa/\sqrt3)$, uniformly for inputs with an untouched reference. The bounds test coherent history during the pulse, even if the bath unitary restores the original number at its end.

## Coupling to the transported number

For a known number-changing bath evolution, choose the instantaneous coupling observable
$$
N_{\rm tr}(t)=U_0(t)NU_0(t)^*
$$
and use $H_b(t)+\theta\eta(t)N_{\rm tr}(t)$. The exact propagator is
$$
U_\theta(t)=U_0(t)e^{-i\theta A_t N},\qquad A_t=\int_0^t\eta(u)\,du.
$$
This follows by differentiating on the common core or directly multiplying the two unitary factors. The coupling is to the invariant obtained by carrying the initial number forward, so the integer meter still measures the original number. For a generic prescribed bath, $N_{\rm tr}(t)$ can be nonlocal in configuration. The unitary identity alone supplies no regular guidance law for it.

There is an explicit class with local differential generators and exact guidance, even with nonlinear coupling between modes. Let $\Xi_t$ be a smooth spatial diffeomorphism starting at the identity, with bounded derivatives and inverse derivatives on the finite pulse and frozen at $\Xi_*$ before conversion. Let $T_t$ denote its unitary action on wavefunctions, including the square root of the inverse Jacobian. Set
$$
U_0(t)=T_t e^{-itH_f},\qquad [H_f,N]=0 .
$$
The corresponding bath Hamiltonian is $i\dot T_tT_t^*+T_tH_fT_t^*$ and $N_{\rm tr}(t)=T_tNT_t^*$. In the initial coordinate chart the phase pulse has the oscillator guidance from the [Fourier pointer](selector-fourier-number-pointer.md). Its physical position trajectory is $x_t=\Xi_t(y_t)$. Differentiating gives the pushed velocity $\partial_t\Xi_t(y_t)+D\Xi_t(y_t)\dot y_t$. Equivalently, the phase-gradient current of the conjugated oscillator supplies the pushed oscillator term, while the generator $i\dot T_tT_t^*$ supplies the coordinate drift. The probability density transforms with the Jacobian, so the global equivariant flow is inherited. The construction works for the same smooth finite-mode field inputs and arbitrary finite system–reference coefficients.

During conversion, keep the bath Hamiltonian $T_*H_fT_*^*$ on and apply the Fourier swap to the meter. In the frozen chart this is the [moving-bath conversion](selector-fourier-moving-bath.md) with free oscillator dynamics. Its guided trajectories push forward by $\Xi_*$; the pointer jump rates are unchanged because the common position Jacobian cancels in current divided by source density. Thus the protocol is exact through both stages, with a local mixed drift and jump description and no pause of the bath.

For a concrete nonlinear example use two dimensionless oscillator coordinates and the volume-preserving shear
$$
\Xi_t(y_1,y_2)=(y_1+s(t)\sin y_2,\ y_2).
$$
The drift Hamiltonian includes $\dot s(t)\sin x_2\,p_{x_1}$. The conjugated oscillator energy has cross-terms and depends nonlinearly on both modes. From the initial vacuum the unperturbed bath state is the sheared vacuum, with
$$
\langle N\rangle_t=\frac{s(t)^2}{8}\left(3-e^{-1}\right).
$$
Indeed $x_1=y_1+s\sin y_2$ and $p_{x_2}$ pulls back to $p_{y_2}-s\cos y_2\,p_{y_1}$. The squared moments on the vacuum give the displayed formula, since each vacuum coordinate has variance $1/2$. Choose $s(t)$ nonzero during part of the positive pulse. The fixed bare-number coupling then fails the vacuum test (2). The transported coupling reports zero exactly, even though the bath occupies other bare number states during encoding.

## Consequence for the selector

For the Fourier encoder, exactness under an ongoing interaction depends on which observable the pointer couples to. A fixed positive coupling requires preservation of the encoded sectors during the pulse. A transported coupling can read the original number while the physical number changes. The shear shows this with an explicit nonlinear Hamiltonian and a regular configuration flow. It uses an engineered bath and meter. The existence of a local transported coupling and of a regular guidance law for a prescribed general interacting field remain separate conditions.

The transported observable is a dynamical invariant in the sense of [Lewis and Riesenfeld](https://doi.org/10.1063/1.1664991). See [Mostafazadeh](https://arxiv.org/abs/quant-ph/9807002) for time-dependent coordinate transformations in quantum dynamics. The result here concerns necessity for the original positive Fourier pulse and an explicit corrected guided encoding. No priority claim is made.
