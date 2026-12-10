# Can a detector click permanently with a finite energy bandwidth?

**Result.** A fixed nearest-neighbor Hamiltonian with spectrum in a finite energy band produces a one-way first click under the minimal Bell jump law. One elementary spectral density gives an exactly monotone waiting curve. Convolutions within the same finite band give stretched-exponential tails with any exponent between zero and one. A finite chain approximates the first-event distribution over a certified time interval. These are detector dynamics for the single-configuration law, whose physical status remains an additional premise.

## 1. A bounded Hamiltonian with no return of ready probability

The [first-click detector](one-click-detector-and-record.md) used an unbounded positive Hamiltonian. Here let \(\hbar\Omega\) be a fixed energy bandwidth, let \(x=\Omega t\), and use the dimensionless spectral probability measure
\[
 d\mu(u)=2(1-u)\,du,\qquad 0\le u\le1 .
\]
The physical Hamiltonian on \(L^2(\mu)\) is multiplication by \(\hbar\Omega u\). The constant function \(1\) is the unit ready state. Its amplitude and ready probability are
\[
 A(x)=\frac{2[(1-\cos x)-i(x-\sin x)]}{x^2},\qquad
 R(x)=|A(x)|^2=\frac{4[x^2-2x\sin x+2(1-\cos x)]}{x^4},
\]
with their continuous values at zero. For \(x>0\),
\[
 \boxed{R'(x)=-\frac{16}{x^5}\left[x\cos(x/2)-2\sin(x/2)\right]^2.}
\]
Differentiating the rational trigonometric expression gives this identity. The square can vanish at isolated times. Its sign ensures strict decrease across every nonzero time interval. Also \(x-\sin x>0\), so \(R>0\) at each finite time, and \(R\to0\). The waiting probability starts as \(1-x^2/18+O(x^4)\) and has tail \(4x^{-2}[1+O(x^{-1})]\). An exponential model would have a different onset and tail. The median waiting time is about \(3.477/\Omega\) and the mean is \(4\pi/(3\Omega)\) by Plancherel.

The orthonormal polynomials of \(\mu\) identify this spectral problem with a semi-infinite one-excitation chain. The ready state is site \(0\). Site \(n\) has dimensionless on-site energy \(b_n\), and the link to \(n+1\) is \(a_{n+1}\), with
\[
 b_n=\tfrac12\left(1-\frac{1}{(2n+1)(2n+3)}\right),\qquad
 a_{n+1}=\frac{\sqrt{(n+1)(n+2)}}{2(2n+3)}.
\]
These are the Jacobi-polynomial recurrence coefficients for weight \(1-z\) after \(z=2u-1\). Both terms stay uniformly bounded and the chain approaches constant on-site energy \(1/2\) and hopping \(1/4\). Polynomial density in \(L^2(\mu)\) identifies the entire spectrum as \([0,1]\), independent of how many sites the tail contains. [NIST DLMF, Jacobi recurrences](https://dlmf.nist.gov/18.9).

## 2. The boundary transition supplies the single label

Use one shared ready site and one chain for each detector label \(j\), with chain sites \(n\ge1\) kept distinct. The measured observable supplies orthogonal projectors \(P_j\) on the source. The Hamiltonian is \(\sum_j P_j\otimes H_j\), where \(H_j\) couples the ready site only to label \(j\)'s chain. Each active chain including ready is the Jacobi Hamiltonian above and inactive chains can be left uncoupled with zero energy in that block. Its whole spectrum is thus within the same band. With preparation \(\psi\otimes|r\rangle\), write \(w_j=\|P_j\psi\|^2\). All branches have the same ready amplitude. The probability on the chain of label \(j\) is \(w_j(1-R)\). The only boundary edge for that probability is \(r\leftrightarrow(j,1)\), so its signed outward quantum current per unit \(x\) is \(-w_jR'\).

Assume one actual detector-site configuration and apply the minimal current-based jump rule. A run occupying readiness leaves for \((j,1)\) at instantaneous rate \(\Omega w_j(-R'/R)\). Every reverse rate across that edge is zero along the specified preparation's uninterrupted evolution, even though the Hamiltonian itself allows coherent return propagation. Once on one chain the configuration can move within it, with neither a return to readiness nor a transition to another chain. The bound on total absolute current follows from bounded hopping and \(\sum_n|\psi_n||\psi_{n+1}|\le \|\psi\|^2\) on each branch. In particular the summed absolute off-diagonal matrix elements are time-integrable on finite intervals, and the diagonal contribution is bounded, giving global existence under the countable-site Bell process criterion. [Dürr et al., minimal rates](https://arxiv.org/abs/quant-ph/0303056). [Georgii and Tumulka, global existence](https://arxiv.org/abs/math/0312294).

The first-time survival is \(R(\Omega t)\), the label \(j\) occurs with probability \(w_j\), and the waiting time is independent of the label. This follows by integrating the common total exit rate and the corresponding nonnegative labelled current. The transition from ready to the first site is local on the chain and the stored label is which chain contains the actual configuration. The wavefunction still has all its branch amplitudes. A reversal or a new reading interaction changes the quantum currents, so this permanence refers to the held Hamiltonian. Deriving the assumed one-configuration law or proving this ontology in a real detector is a separate requirement.

## 3. Fix the same bandwidth and change the late timing law

Let \(U_k\) be independent random variables with distribution \(\mu\), and choose \(p>1\) and \(a_k=k^{-p}/\zeta(p)\), so \(\sum_k a_k=1\). The distribution of \(\sum_k a_kU_k\) is another spectral measure supported in \([0,1]\). Its ready probability is
\[
 R_p(x)=\prod_{k\ge1} R(a_kx).
\]
The product is positive at finite \(x\), since the log terms in its tail are bounded by a constant times \(a_k^2x^2\). It is strictly decreasing because every factor decreases, the product stays positive, and the first factor decreases strictly across every interval. The same nearest-neighbor construction applies by orthonormalizing the polynomials of the new measure. All its matrix elements remain bounded since the operator is multiplication in the same band. Equivalently the initial spectral moments can be constructed from the triangular cumulants: the \(n\)-th cumulant is multiplied by \(\zeta(pn)/\zeta(p)^n\).

Write \(N=(x/\zeta(p))^{1/p}\) and \(g(s)=-\log R(s^{-p})\). Then \(-\log R_p(x)=\sum_{k\ge1}g(k/N)\). The function \(g\) is decreasing, with an integrable logarithm near zero and an \(O(s^{-2p})\) tail. The sum lies between \(N\int_{1/N}^{\infty}g(s)ds\) and \(N\int_0^\infty g(s)ds\). Hence
\[
 -\log R_p(x)=K_p x^{1/p}+O(1+\log x),
 \qquad K_p=\zeta(p)^{-1/p}\int_0^\infty g(s)\,ds>0.
\]
Thus there is no bandwidth requirement that forces the time distribution to have a power-law tail. This class has all finite positive waiting-time moments, while retaining a bounded spectrum, a quadratic onset and a probability of waiting past every finite time. These are one-way examples with subexponential tails, consistent with the long-time restriction on semibounded quantum decay. [Fonda, Ghirardi and Rimini decay review](https://doi.org/10.1088/0034-4885/41/4/003).

## 4. What a finite chain can reproduce

For either measure, keep sites \(0,\dots,L\) and let \(R_L\) be the resulting ready probability. The truncated spectrum lies in the same band by compression. Put \(m=2(L+1)\) and let
\[
 B_j(y)=\sum_{k=j}^{\infty}\frac{y^k}{k!}.
\]
Center the dimensionless Hamiltonian by subtracting \(1/2\), which changes only the common phase. The full and finite centered operators both have norm at most \(1/2\). Their ready-state moments through degree \(m-1\) agree because a route that reaches the first omitted site and returns needs at least \(m\) nearest-neighbor steps. On \(0\le x\le X\) the amplitude and dimensionless derivative errors are at most \(d=2B_m(X/2)\) and \(d'=B_{m-1}(X/2)\). Thus \(|R_L-R|\le2d\) and \(|R_L'-R'|\le 2d'+d\) for a comparison to the ideal ready law (replace \(R\) by \(R_p\) for the convolution).

At finite \(L\), the first-time survival \(S_L\) can differ from the instantaneous ready occupation through recurrences. Before any zero of \(R_L\) the total outgoing hazard is \((-R_L')_+/R_L\), so
\[
 S_L(x)=R_L(x)\exp\left(-\int_0^x\frac{(R_L'(u))_+}{R_L(u)}\,du\right).
\]
Since the ideal ready law is decreasing, \(R_L\ge R(X)-2d\) and \((R_L')_+\le 2d'+d\). If \(R(X)>2d\), the error in the first-time survival at every time up to \(X\) is at most
\[
 \boxed{2d+\frac{X(2d'+d)}{R(X)-2d}.}
\]
For the triangular band, keeping the ready site plus 15 sites per label and taking \(X=10\) gives an error bound below \(3.4\times10^{-10}\) and a cumulative first-click probability of about \(95.4\%\). These are predictions for the exact Hamiltonian with the stated jump law. The estimate counts any return current during the tested interval and does not assume that a finite chain stays irreversible forever. A later recurrence in a finite closed chain is compatible with this finite-window result. The Hamiltonian and the test have not been implemented here.

Run `python finite_band_first_click_check.py` for the spectral, rate, finite-chain and convolution checks.
