# Repeated emissions and a passive outgoing quantum clock

A finite system can emit repeatedly into a chiral lead while a fixed downstream detector records the crossing bins. The source uses smooth propagating modes and linear creation and annihilation couplings. The photon number over a fixed horizon has no hard cutoff. A cyclic number register reads an exact bin occupation up to its wrap limit. Simple parity qubits also suffice in the dilute continuum limit, with a quantified probability of ever misreporting the original bins.

This extends the one-excitation [stationary crossing detector](selector-stationary-crossing-meter.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Repeated-interaction unitary limits and jump-trajectory limits are established by [Attal and Pautrat](https://arxiv.org/abs/math-ph/0311002) and [Pellegrini](https://arxiv.org/abs/0709.3713). The calculation below connects a finite-width propagating source and a stationary detector, controls their joint record and final quantum state, and gives a semibounded implementation estimate. Photon-number-controlled pointer phases are also established in cavity measurements. [Guerlin et al.](https://arxiv.org/abs/0707.3880).

## 1. A finite-width source for a train of smooth outgoing modes

Take a finite-dimensional source with a Hermitian Hamiltonian $H$ and bounded operators $L_a$, one for each of a fixed number of output channels. The source may include retained quantum memory and an untouched reference. The bosonic chiral lead starts in vacuum, translates to the right at speed one, and is described in a rotating frame. Use cells of duration $h$ on a fixed horizon $T$. For a smooth real unit $L^2$ profile $\varphi$ supported in $(1/4,3/4)$, the packet assigned to channel $a$ and cell $k$ has a fixed shape in the retarded coordinate $r=t-x$,
$$
f_{a,k}(r)=h^{-1/2}\varphi((r-kh)/h)\,\mathbf e_a .
$$
The packets for distinct cells or channels are orthogonal. In the first part of each cell apply the source-only unitary $e^{-ihH}$. Generate the emission over the last quarter of the cell. In the free field interaction picture its unitary is
$$
\exp(\sqrt h\,G_k),\qquad
G_k=\sum_a \bigl(L_a\otimes a^\dagger(f_{a,k})-
                  L_a^\dagger\otimes a(f_{a,k})\bigr).
\tag{1}
$$
Here $G_k$ is anti-Hermitian. It is implemented by a smooth pulse with physical Hamiltonian $i h^{-1/2}\rho((t-kh)/h)G_k$ in that picture. The real envelope $\rho$ is nonnegative, supported in $(3/4,1)$, and has integral one. In laboratory coordinates the packet smearing during the pulse is $f_{a,k}(t-x)$, supported inside $0<x<h$. The detector is outside this source region. All source pulses stop by $T$.

The bosonic creation in (1) allows several emissions into the same cell. Each cell couples to a fresh vacuum set of modes. Let $N_k$ be the photon number in those modes. For any normalized incoming vector with reference, the joint output of the pulse has vacuum and one-photon operators
$$
M_0=I-ihH-\tfrac h2 C+O(h^2),\qquad
M_a=\sqrt h L_a+O(h^{3/2}),\qquad
C=\sum_a L_a^\dagger L_a .
\tag{2}
$$
The squared norm in $N_k\ge2$ is $O(h^2)$. To bound the expansion uniformly, after $\ell$ factors of $G_k$ the initially vacuum modes have number at most $\ell$, and the next factor has norm at most $C_{\!L}\sqrt{\ell+1}$ on that subspace. The $\ell$-th exponential term on the vacuum therefore has norm bounded by $(C_{\!L}\sqrt h)^\ell/\sqrt{\ell!}$. A factor $e^{\theta N_k/2}$ multiplies this bound by at most $e^{\theta\ell/2}$, so the same expansion estimates hold in any fixed exponential number norm. The parity of $\ell$ distinguishes the vacuum from single-photon terms. The vacuum coefficient of $G_k^2$ is $-C$. The preceding source-only unitary gives the $-ihH$ term.

Using unitarity and the exponential bound on the nonvacuum components gives $\mathbb E e^{\theta N_k}\le1+C_\theta h$, uniformly on the incoming source and reference. The moments multiply as bounds across cells: the operator $e^{\theta N}$ on the earlier modes commutes with the next unitary, and the same estimate can be applied to the earlier-number-weighted input. Hence through $T$,
$$
\mathbb E e^{\theta N}\le e^{C_\theta T},\qquad
\Pr(\exists k:N_k\ge2)\le C_T h .
\tag{3}
$$
The estimate also holds at intermediate laboratory times using a partial source pulse in the current cell. There is no assumption of statistical independence of the emissions or of a constant system state.

## 2. Fixed-position counting gates and the original crossing bins

Place the detector at $D=2h$ with a smooth nonnegative spatial gate $\ell_w(x-D)=w^{-1}\ell((x-D)/w)$ supported in $(D,D+w)$, $\int\ell=1$, and $w\le h/16$. The detector's clock bins are $[D+kh,D+(k+1)h]$. In each bin its time envelope $\beta_k(t)$ is supported inside the bin and equals one away from endpoint margins of width $w$. Each channel and bin has its own register. Let $S_M|j\rangle=|j+1\bmod M\rangle$ and take a self-adjoint logarithm $A_M$ with $e^{-iA_M}=S_M$, $\|A_M\|\le\pi$. The register starts at zero. In channel $a$, its number-conserving interaction is the field density in the detector weighted by $\ell_w$ and coupled to $\sum_k\beta_k(t)A_{a,k}$. Equivalently, in an $N$-particle sector this interaction is
$$
V(t)=\sum_{i=1}^{N}\ell_w(x_i-D)\sum_k\beta_k(t) A_{a_i,k}
\tag{4}
$$
on the coordinate and register wavefunction.

A photon in packet $k$ enters the detector at $D+r$ in the middle of the bin. Its full transit is on the unit plateau, and it applies one shift. Several photons in that bin apply commuting shifts to the same register. Thus the joint meter result is the real bin count modulo $M$, exactly throughout the support of every emitted packet in the two-sided field. This calculation uses occupation on the original crossing event through $x=h$. The original physical crossing time is $u=r+h$. The bin's registered result becomes available at its closing time, at most $2h$ after $u$. Multiple crossings in the same bin are retained as a count rather than a within-bin ordering.

The density gate acts along each characteristic as a pointer rotation. It leaves the field configuration count in each bin unchanged. During a source pulse it acts as the identity on that pulse's spatial smearing support, so it commutes with the source interaction in the corresponding moving coordinates. A convenient way to see the full evolution is to solve the source first and multiply its field wavefunction pointwise by the register rotations for each characteristic. The detector never acts on the excited or vacuum amplitude, and the source and detector coupling regions at a given laboratory time are disjoint. Fresh-mode collisions and their conditional source states therefore obey (2)–(3) as before. Downstream coordinate observations determine the original exit count in each bin. Their sector probabilities and reduced source states agree with the register reports when the modulo count equals the true count.

A register can be copied as soon as its time window closes: it is decoupled from all future couplings, and any future tests on the emitter and continuing lead that leave the completed register untouched commute with that copy. Discarding the copy of the record preserves those later statistics. Inserting the detector also preserves the source and output-number tests of the two-sided model when the pointer results are ignored. The latter comparison uses the outgoing position/count tests and internal controls of the [crossing model](selector-outgoing-crossing-clock.md). It need not preserve interference between distinct outgoing number histories.

The probability of any modulo alias is bounded by $\Pr(N\ge M)\le e^{C_\theta T-\theta M}$. Hence $M=O_T(\log(1/h))$ suffices for $O_T(h)$ probability of any wrong bin on the horizon, with bounded $\|A_M\|$. With $M=2$, each register measures parity. Any mismatch then requires at least two photons in a cell, and (3) again gives whole-record mismatch probability $O_T(h)$. This parity statement uses the specified dilute source. An incoming two-photon pulse in one bin produces an even record and agrees with the vacuum on a parity-only detector. A number register can resolve that pair exactly.

## 3. Comparison with the continuum counting instrument

The limiting no-count propagator is $W_t=\exp[t(-iH-C/2)]$ and a jump of channel $a$ uses $L_a$. In one cell the time-resolved operator for exactly one jump at $s\in(0,h)$ is $W_{h-s}L_a W_s$. Its integrated map and the no-count map agree with (2) up to joint trace error $O(h^2)$, since the operators and intensity $\|C\|$ are bounded. The limiting probability of two or more jumps in a cell is $O(h^2)$. With the corresponding rare branch kept in the output space or flagged, trace-norm contractivity and a cell-by-cell comparison give $O_T(h)$ for the whole binned mark history and final source state. All estimates also apply with a carried reference. The probability of any modulo alias contributes its corresponding trace weight.

For continuous reported timestamps, assigning each single count an independent uniform time within its reported bin gives the same order of joint error. The exact one-jump operator density within a cell varies by $O(h)$, so replacing it by its bin average costs $O(h^2)$ per cell. The uniform timestamp can equivalently be obtained in the source model from the known probability-integral transform of the packet coordinate. It is a sub-bin calibration. The qubit or number register supplies the original bin. The actual time assigned and the true crossing time have difference at most $h$ when the bin is correct, after subtracting the known flight-time offset.

The uncalibrated raw time law can be different in total variation. For a scalar constant $L=\sqrt\lambda I$, the modes are coherent with mean number $\lambda h$ per cell. All raw crossings, after accounting for the flight-time offset, lie in the middle half of their bins. Under a homogeneous Poisson clock the probability of at least one crossing in the excluded halves is $1-e^{-\lambda T/2}$. Thus the original-bin result and the calibrated-time result should be stated with their respective clock conventions.

## 4. Semibounded field dynamics without a hard occupation cutoff

Restrict the detuning one-particle band to $k\ge -K/2$, write $Q$ for that projection, and take the physical carrier energy to be $K$. The band projection on the full Fock space is $P=\Gamma(Q)$. In the laboratory frame the free field dispersion is $k+K\ge K/2$. Use projected source wavepackets and the band restriction of the density gate (4). A carrier phase in the time-dependent source drive makes its rotating-frame Hamiltonian (1) with $f_{a,k}$ replaced by $Qf_{a,k}$. The profiles are spatially compact before projection. The resulting operators are couplings to the band-projected profiles.

At fixed $h,w,K$ the detector form costs at most $Cw^{-1}N$ in norm, and the source form is bounded in terms of $(N+1)^{1/2}$. Thus the laboratory Hamiltonian is semibounded when $K$ dominates $w^{-1}$. Existence of the propagator can be checked first on number truncations, as intermediate approximations. On the truncated equations the detector preserves $N$ and the linear source changes $N$ by one with matrix elements bounded by a constant times $\sqrt{N+1}$. At fixed parameters, the resulting moment inequality for any integer $q>1$ is
$$
\left|\frac{d}{dt}\langle(N+1)^q\rangle\right|
\le C_{h,q}\langle(N+1)^q\rangle
$$
on a finite horizon. The constant is independent of the truncation. Comparing two truncations by Duhamel, the differing source term is confined to the sector at the smaller cutoff and is bounded by its $(N+1)^{1/2}$ norm. The moment bound makes this tend to zero. Taking forward and backward limits on finite-particle vectors gives the unitary propagator. This construction does not impose a permanent occupation restriction.

A sharper uniform estimate comes from the *unprojected* solution $\Psi(t)$ with detector. Before applying the detector's pointwise rotations, the $N$-particle wavefunction is in the tensor span of the packets emitted so far. Differentiating one particle coordinate $m$ times costs at most $C_m h^{-m}$ in $L^2$ on that span. The bound is independent of the number of packets because their spatial supports are disjoint within each channel. A derivative on the pointwise register rotation costs $C_m w^{-m}$ for that coordinate. The rotation along one ray has at most two nontrivial adjacent time windows, and all other particles' rotations commute with it. Thus for each coordinate the derivative of order $m$ of the full sector vector is bounded by $C_m w^{-m}$ times the sector norm, for $w\le h$. A sector lies outside $P$ only if at least one coordinate is outside the one-particle band. Summing this union bound and using (3) yields, for fixed $p,m$,
$$
\sup_{t\le T+2h}\|(N+1)^p(I-P)\Psi(t)\|
\le C_{p,m,T}(K w)^{-m}.
\tag{5}
$$

The free Hamiltonian commutes with $P$. Compare the projected unbanded solution $P\Psi(t)$ with the band evolution by Duhamel. The defect is $P(H_{\rm source}+V)(I-P)\Psi$. The source norm is controlled by $C h^{-1/2}\|(N+1)^{1/2}(I-P)\Psi\|$ and the detector by $Cw^{-1}\|N(I-P)\Psi\|$. Adding the unbanded final tail gives the vector error
$$
\mathfrak B_{h,K}\le
 C_{m,T}(1+h^{-1/2}+w^{-1})(K w)^{-m}.
\tag{6}
$$
This estimate is applied with the number cutoff removed, using the norm and moment bounds above. Taking squared-vector states and then reading the closed registers gives joint trace error bounded by a constant times (6), with an arbitrary reference. Copying a closed register is still exactly passive in the band apparatus. Detector insertion compared with bare propagation is controlled by the same two-sided comparison for the permitted tests.

In particular, choose $w$ to be a fixed small multiple of $h$ and $K=h^{-1-\nu}$ for any $\nu>0$. With fixed $m$ high enough that $m\nu\ge2$, (6) is $O_T(h)$. Together with (2)–(3) these parameters give $O_T(h)$ count-record and conditional-state error and $O(h)$ reading delay. The source pulses have peak order $h^{-1/2}$ and the detector has peak order $h^{-1}$. The improvement in width over the stationary detector with arbitrary incident rays comes from the deliberate packing of the source modes away from the bin edges. It is a synchronized source-and-detector construction with bounded rates and specified controls, not an estimate for all unshaped incoming fields.

## 5. Independent checks

For a two-dimensional source I used $H=0.23Z+0.31X$ and the real count operator with matrix rows $(0.55,0.35)$ and $(0.17,0.55)$. Starting in $\sqrt{0.67}|0\rangle+i\sqrt{0.33}|1\rangle$, I exponentiated the one-cell bosonic coupling on 14 number levels. At $h=0.2,0.1,0.05,0.025,0.0125$, the two-or-more photon probabilities divided by $h^2$ were $0.0824,0.0916,0.0965,0.0991,0.1004$. The one-photon vector error divided by $h^{3/2}$ ranged from $0.3910$ to $0.4046$. Norms agreed with one to within $4\times10^{-16}$, and the highest retained occupation had probability below $1.3\times10^{-22}$.

For the scalar coherent model at $\lambda=1.3$ and $T=1$, the probability of any parity misreport was $0.048880,0.012943,0.003284,0.000824$ at $h=1/16,1/64,1/256,1/1024$. The raw-clock excluded-half test gave a probability gap of $0.477954$ for all four grids. This checks two distinct limits: the original-bin read improves as the grid is refined, and the deliberately shaped sub-bin occupation remains visible to a raw-clock test.
