# Can a finite-band detector write its own click time?

**Result.** The triangular energy band sends probability forward across every link in the detector chain. This lets an autonomous Hamiltonian write both a Born-weighted outcome and an integer time tag at one event. The tag stays fixed throughout the uninterrupted ideal dynamics. A deeper tag does not give a sharper clock in relative terms. The shortest time window containing \(90\%\) of the clicks with a large given tag has a width about \(1.294\) times the time scale associated with that tag.

## 1. Every link carries probability forward

Use the [finite-band detector](finite-band-first-click.md) with ready-state spectral measure \(2(1-u)\,du\) on \(0\le u\le1\), angular bandwidth \(\Omega\), and dimensionless time \(x=\Omega t\). The earlier result concerned only the boundary of the ready site. For the whole chain, write \(z=x/2\), and let \(j_n\) denote the spherical Bessel function. The exact state at layer \(n\), starting from the ready root, is
\[
 \psi_n(x)=\sqrt{n+1}\,e^{-ix/2}(-i)^n
                [j_n(z)+i\,j_{n+1}(z)] .
\]
Indeed \((1-v)P_n^{(1,0)}(v)=P_n(v)-P_{n+1}(v)\) for the Jacobi and Legendre polynomials at \(v=2u-1\). The norm under \((1-v)\,dv/2\) gives the factor \(\sqrt{n+1}\). Transforming the two Legendre terms gives the stated amplitude. [NIST DLMF, spherical Bessel integral](https://dlmf.nist.gov/10.54).

The hopping on the link \(n\to n+1\) is \(a_{n+1}=\sqrt{(n+1)(n+2)}/[2(2n+3)]\) in bandwidth units. In the convention of increasing layer the signed current per unit \(x\) is
\[
 I_n(x)=-2a_{n+1}\operatorname{Im}(\overline{\psi_n}\psi_{n+1})
       =\frac{2(n+1)(n+2)}{x}\,j_{n+1}(x/2)^2 .
\]
To get the last expression, use \(j_n+j_{n+2}=(2n+3)j_{n+1}/z\). This current is nonnegative on **every** link. Its zeros do not introduce a backward current. For any fixed \(n\) the occupation in the first \(n+1\) layers tends to zero. Consequently if \(X_n=\Omega T_n\) is the first time the actual configuration crosses from layer \(n\) to \(n+1\) under the minimal Bell law, its density is \(I_n\) and its cumulative probability at \(x\) is \(1-\sum_{k=0}^n|\psi_k(x)|^2\). The law assumes an actual configuration. The quantum current fixes the event rate on this one-way graph. [NIST DLMF, spherical Bessel recurrence](https://dlmf.nist.gov/10.51). [Dürr et al., minimal current-based jumps](https://arxiv.org/abs/quant-ph/0303056).

## 2. Write the time tag and outcome at the same transition

Use the graph construction of the [autonomous timestamp](autonomous-click-timestamp.md) with the new bounded Jacobi coefficients in place of the Laguerre coefficients. At layer \(n\), an unreported configuration has a pending child with squared edge weight \(1-r_n\) and a marked child with weight \(r_n\). The marked child carries the count \(n\) and the source label \(j\) determined by the measured projector \(P_j\). Implement this by using a separate Hamiltonian block for each source sector. An already marked node has one child, preserving both labels. Different parents have disjoint children. The upward block is \(a_{n+1}V_n\) where \(V_n\) is the corresponding layer isometry, and the diagonal is \(b_n I\). Multiply the dimensionless operator by \(\hbar\Omega\). The root orbit is radial because the isometries send the normalized root layer vector to the next, and their adjoints send it back.

The full spectrum also stays within the band. At each layer separate the vectors newly orthogonal to the preceding isometry's image. Transport a basis of those vectors forward with the isometries. These groups give orthogonal scalar chains beginning at the layer where the vector first appeared. Each is a tail compression of the same Jacobi Hamiltonian. Their direct sum and the source-sector sum thus have spectrum within \([0,\hbar\Omega]\).

Before any tag is written, the total probability flow out of an occupied site at layer \(n\) has hazard \(\Omega I_n(x)/|\psi_n(x)|^2\). Its split over children is the stipulated squared edge weight, including \(w_j=\|P_j\psi\|^2\) on marked children from the shared pending state. Which child is taken is therefore independent of the crossing time given the occupied layer. After a mark, all later sites preserve it. The global outgoing current is summable on finite intervals by the scalar bound and the isometries. Take \(r_M=1\) at a finite latest tag \(M\), so every run marks at some layer. Writing \(N\) for the stored count and \(J\) for the source label,
\[
 \Pr(N=n)=r_n\prod_{k<n}(1-r_k),\qquad
 \Pr(J=j\mid N=n,T_n)=w_j,\qquad
 \Pr(\Omega T\in dx\mid N=n)=I_n(x)\,dx.
\]
Thus the tag and outcome are both stable in the actual configuration, and changing the clock schedule preserves the Born probabilities. The writing schedule changes the waiting distribution. In this design the original ready-boundary law is recovered only by writing the mark at the first boundary with probability one. If another layer is used with positive probability, its crossing comes strictly later on those runs. Only the count is stored, so it is a statistical timestamp with the calibrated distribution above.

One can sample the public mark by a local operation that distinguishes the recorded tags. The result of an observation at a fixed deadline is the population of the corresponding marked sites. The claim of persistent marking describes the uninterrupted held Hamiltonian. Coupling a reader or reversing the chain can change the currents after that coupling.

## 3. A deep count keeps substantial timing uncertainty

Put \(m=n+1\) and \(\nu=m+1/2\). Let \(Y_n=X_n/(2\nu)\), so that the scale in physical units is \((2n+3)/\Omega\). Using \(j_m(z)=\sqrt{\pi/(2z)}J_\nu(z)\), the scaled density on \(y>0\) is \(2m(m+1)j_m(\nu y)^2/y\). On any compact interval strictly above 1 the large-order Bessel formula yields
\[
 \frac{2\cos^2\bigl(\nu[\sqrt{y^2-1}-\arccos(1/y)]-\pi/4\bigr)}
      {y^2\sqrt{y^2-1}}+O(\nu^{-1}).
\]
The phase has nonzero derivative there, so its oscillation averages away against a smooth test function. The resulting density \(1/[y^2\sqrt{y^2-1}]\) on \(y>1\) integrates to one. This establishes weak convergence, with no missing mass below or at the front or at infinity. The limiting cumulative law is
\[
 \boxed{\lim_{n\to\infty}\Pr(Y_n\le y)=
 \begin{cases}
 0,&y\le1,\\
 \sqrt{1-y^{-2}},&y>1 .
 \end{cases}}
\]
The limiting median is \(2/\sqrt3\). One can also obtain the exact mean \(\operatorname{E} X_n=2\pi m(m+1)/(2m+1)\) by Plancherel applied to the \(m\)-th Legendre polynomial. The variance is infinite for the ideal chain, because the large-\(x\) oscillatory density has a nonzero \(x^{-3}\) envelope. [NIST DLMF, Debye expansions](https://dlmf.nist.gov/10.19.ii).

A time estimator using only a fixed stored count \(n\) cannot obtain any fixed positive coverage in an interval whose width shrinks relative to \((2n+3)/\Omega\). The limit has no atoms and convergence of the cumulative probabilities is uniform. Since its density decreases from the left edge, the optimal limiting interval of a given width starts at \(y=1\). Its width for coverage \(q\in(0,1)\) is \(1/\sqrt{1-q^2}-1\). Hence the shortest \(90\%\) interval has asymptotic width \(1.294(2n+3)/\Omega\). The timing uncertainty is a property of this clock architecture. A separate time reference would be an additional resource.

## 4. A finite chain can preserve the tag through a calibrated hold

Keep layers \(0,\dots,L\), let \(X\) be the dimensionless deadline, and embed the finite radial state into the ideal chain by zero extension. For the centered Hamiltonians all ready-vector powers up to \(L\) agree, because reaching a missing layer requires \(L+1\) steps. The norm of either centered operator is at most \(1/2\). Therefore their evolved states on \(0\le x\le X\) differ in norm by at most
\[
 \epsilon=2\sum_{k=L+1}^\infty\frac{(X/2)^k}{k!}.
\]
Cauchy–Schwarz across the links gives \(\sum_n|I_{n,L}-I_n|\le4(\sup_n a_{n+1})\epsilon\le\epsilon\). The same bound controls the sum of reverse fluxes because all ideal currents are nonnegative. The expected number of backward jumps of an equivariant finite-chain trajectory equals the integral of that reverse flux. Thus the chance of any reverse jump up to the deadline is at most \(X\epsilon\). This also bounds any erasure of a stored tag in that window. The one-time distribution of tags differs by at most \(\epsilon\) in total variation by the pure-state trace-distance bound. Combining the two gives \((1+X)\epsilon\) for the distribution of a first recorded tag by each time in the window, counting a pending trial as a separate outcome. The isometric splits preserve the sum of fluxes and the state norm estimate in the full graph. Use \(L>M\) so every programmed tag lies within the retained layers.

For example, with \(L=25\) and \(X=10\), the probability of any reverse jump is bounded by \(9.1\times10^{-8}\). The finite-chain guarantee covers the specified time window. The infinite-chain guarantee holds throughout the uninterrupted model evolution. No hardware run is reported here.

Run `python finite_band_timestamp_check.py` to check the link currents, graph readout, timing distribution and finite-window bounds.
