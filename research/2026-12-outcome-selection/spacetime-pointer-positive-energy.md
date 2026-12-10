# Can an extra pointer field make an exact causal record?

**Result.** A pointer field with independent spacetime cells can support exact vacuum-dark records in a prepared detector model. A finite coherent write has a nonzero chance of leaving no record, while a controlled write of exactly one pointer quantum gives one eventual count at Born probabilities. Enforcing the ordinary forward energy-momentum spectrum by projection removes the independence of the cells. For two labels, their overlap predicts an exact wrong-port probability and a limit on how often any later joint readout can be conclusive.

## The extra field and the write step

Bedingham's relativistic reduction model introduces an auxiliary field with one-particle space \(L^2(\mathbb R^{1,3},d^4x)\), so \([a(h),a^\dagger(g)]=\langle h,g\rangle\). Disjoint spacetime supports give independent modes. Its interaction can write into the causal future of the matter coupling and read from the causal past of the receiver. The following model uses that field algebra with a counting instrument. It is a variation of the published continuous reduction law. [Bedingham](https://arxiv.org/abs/1003.2774) [Muciño et al., causal smearing](https://arxiv.org/html/2608.26474v1#S6.SS1)

Let the detector have stable pointer projections \(P_j\) after an ordinary coherent amplification step. Choose orthogonal normalized modes \(h_j\), supported in disjoint spacetime cells between the write and read operations. Finite cell shapes can be fixed relative to the detector's local rest frame, using its physical worldline and time window. Take all read operations to follow the relevant cells in the causal order. Then a spacelike-separated reader has no overlap with the future cell of the other writer. Use separate cells for spacelike-separated detectors so the full local write, read and no-count operations commute.

A controlled displacement writes \(|\alpha h_j\rangle\) from the auxiliary vacuum. Each mode looks dark when a different branch is prepared. With absorption rate \(\kappa\) from each mode, the probability of silence through detector proper time \(t\), conditioned on branch \(j\), is
\[
\exp[-|\alpha|^2(1-e^{-\kappa t})].
\]
It tends to \(e^{-|\alpha|^2}\). Even a detector that waits indefinitely cannot obtain a field count from the component that was written as vacuum. A finite coherent write and a strict requirement for an eventual exact record therefore do not fit together in this simple counting scheme.

An exact write can instead use a prepared one-excitation reservoir \(r\), with a scoped interaction proportional to \(\sum_j P_j(r a^\dagger(h_j)+r^\dagger a(h_j))\). On the relevant subspace the pulse is a two-state rotation in each matter branch. An area \(\pi/2\) takes the reservoir to its ground state and writes \(|1_{h_j}\rangle\) in branch \(j\). The write preserves the total excitation number of this finite gate. With the writer and auxiliary field both in their ground states the gate does nothing. The ready excitation is an explicit detector resource. This construction does not supply an ordinary local field projection onto readiness.

Now the counting operation \(\sqrt{\kappa}\,a(h_i)\) at channel \(i\) annihilates the record state for every branch except \(i\). A count at \(t\) has density \(\kappa e^{-\kappa t}\operatorname{tr}(P_i\rho)\) and leaves a definite matter label. The no-count state within the written one-quantum sector changes only by a common survival amplitude. After a count there is no quantum left for a repeat. The click happens at finite proper time with probability one when the receiver stays open, and both the label and the time are physical records in the proposed jump instrument. For two spacelike detectors with independent cells, the joint count density is the product of the two proper-time exponential densities times \(\operatorname{tr}(\rho P_i^A P_j^B)\). Orthogonality and locality allow either order of updating the records. This is a prepared-detector mechanism on the extra field. The exact count is a postulate of this form of the instrument.

## What changes if the field has ordinary positive energy

The spacetime white pointer has all four-momenta in its one-particle translation representation. A frequency Hamiltonian on the finite write gate does not impose a forward spectrum on these spacetime translations. To test the cost of restoring the ordinary spectrum, project the one-particle Fourier space onto the forward cone \(V_+=\{p:\ p^0>0,\ p^2>0\}\). Write this projector as \(Q_+\). With \(\hbar=c=1\) and the Fourier kernel convention \(d^4p/(2\pi)^4\), its position kernel at a spacelike separation of invariant length \(R\) is
\[
Q_+(R)=\int_{V_+}\frac{d^4p}{(2\pi)^4}\,e^{-ip\cdot x}
      =\frac{1}{2\pi}\int_0^\infty d\mu^2\,W_\mu(R)
      =\frac{1}{2\pi^3R^4}.
\]
The mass-shell decomposition uses \(W_\mu(R)=\mu K_1(\mu R)/(4\pi^2R)\) and \(\int_0^\infty z^2 K_1(z)\,dz=2\). The positive momentum projection is covariant. Its nonzero spacelike kernel is the cost, in this construction, of using the annihilation part of a positive-spectrum field. [Myrvold, spectrum condition in relativistic collapse](https://arxiv.org/abs/1709.03219)

Take two translates of a real nonnegative compact pulse \(h\) with every pair of points in the different supports spacelike separated. The raw modes are orthogonal. The unit projected modes \(u_i=Q_+h_i/\sqrt{\nu}\), with \(\nu=\|Q_+h\|^2\), have positive overlap \(r=\langle u_1,u_2\rangle\). At large spatial separation \(R\),
\[
r \sim \frac{(\int h)^2}{2\pi^3\nu R^4}.
\]
For an explicitly normalized example, let the raw support be a four-dimensional ball of radius \(a\) in apparatus coordinates, with \(h(x)\) proportional to \((1-|x|_{\rm E}^2/a^2)^3\) inside the ball. The Fourier modulus is Euclidean radial in those coordinates. The forward cone occupies angular fraction \(1/4-1/(2\pi)\) of its momentum norm. The leading projected overlap at \(R=20a\) is \(1.53\times10^{-6}\). Sign-changing pulses can change the leading moment. They have to be analyzed with their actual kernel and intended receiver. The earlier [absorption test](positive-frequency-trigger-causality.md) gives the broader obstruction to a nontrivial passive count channel with strict blindness to every spacelike source.

## The cost in the first count

In the projected model, let the intended receiver ports count with operators \(\sqrt{\kappa}\,a(u_1)\) and \(\sqrt{\kappa}\,a(u_2)\). On the one-quantum sector the no-count operator at time \(t\) is \(e^{-At/2}\), where \(A=\kappa(|u_1\rangle\langle u_1|+|u_2\rangle\langle u_2|)\). Its symmetric and antisymmetric eigenvalues are \(\kappa(1+r)\) and \(\kappa(1-r)\). When branch 1 is written, the amplitude in the wrong port along this no-count evolution is
\[
b_{\rm wrong}(t)=\tfrac{1+r}{2}e^{-\kappa(1+r)t/2}
                 -\tfrac{1-r}{2}e^{-\kappa(1-r)t/2}.
\]
The wrong count occurs with density \(\kappa|b_{\rm wrong}(t)|^2\). Its integral to infinity is \(r^2/2\). The raw one-quantum protocol had exact labels; the projected protocol gives the apparent earliest count a nonzero chance of pointing to the other label. A superposition retains both matter amplitudes after a typical count because both projected field states can contribute. The error in the example above is about \(1.17\times10^{-12}\). With only the second port active, a source that writes \(u_1\) instead of leaving vacuum gives that port the count probability \(r^2(1-e^{-\kappa T})\) by a finite deadline \(T\).

The delay is also informative about the receiver's limitations. The wrong amplitude crosses zero at \(\log[(1+r)/(1-r)]/(\kappa r)\), a single time of probability zero for a continuous clock. The difference of the right and wrong squared amplitudes is \((1-r^2)e^{-\kappa t}\), so at equal priors time-resolved classification still favors the nominal port at every time. The one-quantum receiver cannot get an exact record by keeping its first timestamp.

A joint measurement on the full pair of projected states can recover some exact records. Normalize the reciprocal vectors \(u_1-r u_2\) and \(u_2-r u_1\), make a projector onto each, and multiply each by \(1/(1+r)\). Their sum leaves a positive inconclusive effect. The resulting equal-prior exact success is \(1-r\). For any unambiguous measurement the overlap of the input states must pass through the inconclusive output. Cauchy–Schwarz then makes the average inconclusive probability at least \(r\), proving optimality. The receiver uses both modes, as could be arranged in their common causal future. If every trial must produce a label, the Helstrom minimum error is \((1-\sqrt{1-r^2})/2\). [Chefles, quantum state discrimination](https://arxiv.org/abs/quant-ph/0010114)

A controlled comparison can prepare one quantum in either of two field modes with a tunable, independently measured overlap, count in the two nominal ports, and compare the full waiting-time distributions with a joint conclusive readout. A protected-reference analysis can measure the state left by a count. The [two-counter microwave control](microwave-waste-record-eraser.md) provides a way to prepare coherent latch alternatives for such a test. The comparison tests the count instrument's dependence on overlap. Evidence for a physical spacetime pointer field and its translation spectrum would require a separate test.

The [reproduction](spacetime_pointer_positive_energy_check.py) verifies 48 conditional writes, 72 forward-cone spectral kernels, 100 first-count settings and 64 joint-readout settings. The physical extra field remains unobserved in this work.
