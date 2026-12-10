# Optimal private-clock decoding below the pointer width

When the target bins are much narrower than the detector scale, the best quantum receiver on the private pointer and its release slot has a probability of exact decoding that goes to zero. For a Gaussian pointer with uniform time prior on a ring, the leading optimal probability is $\delta/(\sqrt{2\pi}\sigma)$, where $\delta$ is the target bin width and $\sigma$ the pointer width. A bin-center Fourier measurement improves the second-order term. This also quantifies the private-record cost of jointly answering the [shifted coarse grids](selector-shifted-grid-resolution-limit.md) that recover a finer grid.

This extends the [previous binary timing bound](selector-quantum-timing-resolution-bound.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The earlier bound shows that the error stays positive below the native clock width. Here the success probability itself vanishes. The physical bound permits coherent access to the private release slot. The Gaussian coefficient is for the separate pointer-only benchmark.

## 1. A success bound from the variation of the receiver state

Let a latent time $r$ have bounded density $p(r)$ on an interval $J$. Let $\omega_r$ be the density operator available to a decoder, absolutely continuous in trace norm on $J$. For a POVM with effects $M_b$ define $f_b(r)=\operatorname{tr}M_b\omega_r$. Its success is bounded by
$$
 \begin{aligned}
 P_{\rm succ}
 &=\sum_b\int_{J\cap B_b}p(r)f_b(r)\,dr\\
 &\le \delta\|p\|_\infty\left(1+\int_J\|\omega'_r\|_1\,dr\right),
 \end{aligned}                                               \tag{1}
$$
where $B_b$ are cells of width $\delta$. For each cell, use $\sup_J f_b$ times its length. With any fixed $r_0\in J$, $\sup_J f_b\le f_b(r_0)+\int_J|f_b'|$. The first terms sum to one. The derivative sum satisfies $\sum_b|\operatorname{tr}M_b\omega'_r|\le\|\omega'_r\|_1$ by trace-norm contractivity of the measurement. The proof applies to every receiver POVM, including one obtained by adaptive quantum operations and classical postprocessing.

For the physical pointer-plus-slot encoding, use the [same coherent receiver state](selector-quantum-timing-resolution-bound.md#1-the-accessible-time-encoding), $\Xi(r)=\sum_j w_j(r)|j\rangle\otimes e^{-irP}|\phi\rangle$. Its trace-norm speed is at most $2V$, where $V^2=\sup_r\|w'(r)\|^2+\operatorname{Var}_\phi(P)$. The bounded chiral scalar-source prior and the matched aperture and Gaussian widths $\sigma\asymp h$ therefore give $P_{\rm succ}\le C_T\delta/h$. In the flat interior the direct position read has success bounded below by $c_T\delta/h$ for $\delta\le h$. For example, integrate over the middle half of each interior bin and require a Gaussian displacement smaller than $\delta/4$. Thus the order of the optimal success in this sub-resolution regime is $\delta/h$, even with coherent access to the release slot. The optical position remains reserved for the condition whose bin is to be guessed.

### Transfer to physical first crossings

Use the high-carrier scalar apparatus and the joint terminal test of optical position and the private decoding outcome from the [physical crossing comparison](selector-quantum-timing-resolution-bound.md#3-the-obstruction-for-actual-first-crossings). Condition on one detected particle, an event whose probability stays bounded below. The physical-to-chiral vector error $O_T(h^2)$ is uniform over receiver tests. The trajectory comparison gives a first-crossing-to-terminal-bin mismatch of order $h^2/g+g/\delta'+h$ at a tolerance $g$ and auxiliary bin width $\delta'$. This is the boundary-strip argument of the [fixed-plane comparison](selector-fixed-plane-crossing-bins.md#2-deterministic-time-bins). Taking $g$ proportional to $h\sqrt{\delta'}$ is valid for $h^2\le\delta'\le1$, since then the strip is at most a constant times the bin width. It bounds the mismatch by $C_T(h+h/\sqrt{\delta'})$.

A successful fine-bin guess also gives a successful aligned coarser guess by grouping neighboring cells. For $\delta\le h$, choose a multiple $\delta'$ of $\delta$ between $\max(\delta,h^{4/3})$ and $\delta+h^{4/3}$. Use (1) at that coarser scale and add the same-trajectory boundary discrepancy. This gives
$$
 P_{\rm succ}^{\rm first}(\delta)\le
 C_T\left(\delta/h+h^{1/3}\right),\qquad 0<\delta\le h .
                                                               \tag{2}
$$
The estimate is for the specified scalar source, high-carrier trajectory law and private receiver. It shows that a fine first-crossing bin is recovered with probability tending to zero whenever $\delta/h\to0$. The coarsening step avoids extrapolating a trajectory timing estimate to an arbitrarily thin boundary strip.

## 2. A bin-center Fourier measurement

Take the translation group on a ring of length $L$, with $m=L/\delta$ an integer. The prior time is uniform and the equally spaced bins are centered at $j\delta$. Write the unit pointer vector at zero as $\sum_k a_k|k\rangle$, with $k\in\mathbb Z$ and momentum $\kappa_k=2\pi k/L$. Symmetrizing a decoder over translations by $\delta$ preserves its mean success. Its POVM can then be specified by a seed $M_0$ for the bin centered at zero, with all other elements its translates. If $P_\ell$ projects onto the Fourier indices of residue $\ell$ modulo $m$, completeness gives
$$
 P_\ell M_0P_\ell=P_\ell/m .
$$
Positivity and the triangle inequality for $M_0^{1/2}$ consequently give the general upper bound
$$
 P_\star\le \frac1m\left(\sum_{\ell=0}^{m-1}
                  \sqrt{\sum_{k\equiv\ell\ ({\rm mod}\ m)} |a_k|^2}
                       \right)^2
             \le\frac1m\left(\sum_k|a_k|\right)^2 .          \tag{3}
$$

Suppose the pointer is supported on a set $J_m$ of at most $m$ consecutive Fourier modes. Averaging the translated ket over the uniform sub-bin time gives a density matrix whose $k,l$ entry is
$$
 a_k\overline{a_l}\,\operatorname{sinc}\big(\pi(k-l)/m\big),
 \qquad \operatorname{sinc}(u)=\sin(u)/u .
$$
All sinc factors on this support are nonnegative. Each seed matrix element has modulus at most $1/m$ by positivity and its fixed diagonal. The phase-aligned rank-one seed on the occupied modes attains every one of these bounds simultaneously. Its translates sum to identity on the occupied modes, which have distinct residues modulo $m$. Complete the other modes with a uniform guess. Hence the exact optimum in this band is
$$
 P_\star=\frac1m\sum_{k,l\in J_m}
            |a_k|\,|a_l|\,\operatorname{sinc}\big(\pi(k-l)/m\big).
                                                               \tag{4}
$$
This is the Fourier measurement at the bin centers, compressed to the occupied modes. The finite covariant construction is related to square-root measurements for geometrically uniform pure states. The mixed states here come from averaging over a whole bin, and positivity of the Fourier kernel gives the same optimizer in the stated band. [Eldar and Forney](https://arxiv.org/abs/quant-ph/0005132), [D'Ariano et al.](https://arxiv.org/abs/0706.4412).

## 3. The fine-bin Gaussian coefficient

Take the periodized Gaussian amplitude, with $a_k$ proportional to $e^{-\sigma^2\kappa_k^2}$ and normalized in squared norm. Put $z=\delta/\sigma$ and consider $z\to0$ and $\sigma/L\to0$. Truncating to the central $m$ Fourier indices changes any decoding success by at most the pure-state trace distance to the normalized truncation. The discarded squared norm is $O(e^{-c/z^2})$, so the truncation error in relative success is still exponentially small in $1/z^2$. Equation (4) therefore computes the optimum to that accuracy.

Let $A=\sum_k a_k$ and consider a momentum variable with probabilities $a_k/A$. By Gaussian summation, $A^2/m=z/\sqrt{2\pi}$ up to relative $O(e^{-cL^2/\sigma^2})$. This momentum variable has variance $1/(2\sigma^2)$ up to the corresponding relative error and fourth moment $O(\sigma^{-4})$. With two independent such variables $\kappa,\kappa'$ the sinc factor in (4) is averaged at argument $(\kappa-\kappa')\delta/2$. Thus
$$
 P_\star=\frac{z}{\sqrt{2\pi}}
       \left[1-\frac{z^2}{24}+O(z^4)
                +O(e^{-cL^2/\sigma^2}+e^{-c/z^2})\right].   \tag{5}
$$
Measuring position and then binning corresponds instead to a seed with a further sinc factor in its Fourier entries. The leading factor is the same and the bracket is
$$
 1-\frac{z^2}{12}+O(z^4)+O(e^{-cL^2/\sigma^2}).
$$
Subtracting the two expressions before expanding their shared Gaussian normalization gives $P_\star-P_{\rm pos}\sim z^3/(24\sqrt{2\pi})$ as $z\to0$ and $\sigma/L\to0$. If a collection of shifted coarse bins encodes an effective width $\delta=\Delta/m_{\rm shifts}$, the leading pointer-only success is proportional to $\Delta/(m_{\rm shifts}\sigma)$ in this regime.

The [energy-constrained shape optimization](selector-energy-optimal-fine-clock.md) gives the best leading coefficient across pointer shapes and the cost of bounding their fourth momentum moment.

For independent, labelled arrivals with independent private states and bin priors, the optimal success of the ordered bin vector is the product of the single-arrival successes. A product POVM attains that value. The discrimination dual bounds it above: tensor the single-arrival positive dual dominating operators, which dominate every product hypothesis and have product trace. One can take the finite-band limit in trace norm for the Gaussian states. For $n$ arrivals with the same prior, an unordered count vector has success between $P_\star^n$ and $n!P_\star^n$: randomly assigning a guessed count vector back to the labelled arrivals succeeds at least a $1/n!$ fraction of its correct cases. This corollary uses independent arrivals. [Yuen, Kennedy and Lax](https://ntrs.nasa.gov/citations/19750041402).

## 4. Independent numerical checks

For complex finite-band amplitudes with respectively $5,8,12$ occupied modes and $7,9,12$ bins, I solved the covariant seed optimization as a semidefinite program. The Fourier formula gives successes $0.5828590002$, $0.5281844455$ and $0.7070588084$. The independent optimizations agreed within $4\times10^{-9}$.

For the Gaussian with $L=1$ and $\sigma=0.07$, at $m=32,64,128,256$ the central-band Fourier successes were $0.176631266$, $0.088865092$, $0.044501710$, $0.022259516$. Direct position successes were $0.175199241$, $0.088681712$, $0.044478648$, $0.022256629$. After dividing each success by the common leading term, subtracting one and dividing by $z^2$, the last values were $-0.0416618$ and $-0.0833074$, approaching $-1/24$ and $-1/12$. The Gaussian mode tails in this test were negligible at the displayed precision.
