# Can silent runs repair an instantaneous detector choice?

15 December 2026 · [Retained-marker test](retained-gravity-marker-causality.md) · [Protected gravity-record reversal](gravity-record-erasure-test.md)

Even an arbitrary change on silent runs cannot hide the instantaneous source projection in the retained-marker experiment. A local measurement has an outcome that is forbidden by the calibrated ordinary preparation. A claimed sharp source event puts positive probability into that outcome. Probabilities from the other runs can only add to it. The same argument limits approximate events and gives an event-rate bound when the preparation is noisy.

## A support test that uses no remote record

Use the [dual-rail preparation](retained-gravity-marker-causality.md) with equal source path weights. Here \(A\) is the source, \(B\) the outgoing two-rail photon, and \(C\) the probe kept with the source. The source lab also retains a bit \(T\) that says whether the excitation was released. Its probability of being one is \(q\). In that sector the joint state can be written
\[
\frac{1}{\sqrt2}\left(\lvert +_x\rangle_A\lvert u\rangle_C\lvert1\rangle_B
+\lvert -_x\rangle_A\lvert v\rangle_C\lvert2\rangle_B\right).
\]
The phase states \(\lvert\pm_x\rangle\) are the symmetric and antisymmetric combinations of the two paths, and \(s=|\langle u|v\rangle|\). Tracing out \(B\) leaves an equal mixture on the orthogonal vectors \(\lvert+_x,u\rangle\) and \(\lvert-_x,v\rangle\). Let \(S\) project onto their span. In the source lab measure
\[
M=\lvert1\rangle\langle1\rvert_T\otimes(I_{AC}-S).
\tag{1}
\]
For example, measure the source in the \(X\) basis and check the probe against \(u\) or \(v\) according to that result. Count a failure only when \(T=1\). This is an all-trial probability in the source lab. The measurement never needs Bob's count results. Its ideal probability is zero both when the remote flag is bypassed and under any ordinary unread operation on \(B\). With an isolated reference \(R\), use the logical phase basis of the two correlated path states of \(AR\) for the same witness. The projector includes any subsequent departure from that paired subspace, and the following overlap bound still applies to each physical source path projector.

Write \(P_j\) for a path projector on \(A\) tensored with the probe identity. Directly,
\[
P_jSP_j=P_j^{(A)}\otimes\frac{\lvert u\rangle\langle u\rvert+\lvert v\rangle\langle v\rvert}{2},
\qquad c=\|P_jSP_j\|=\frac{1+s}{2}.
\tag{2}
\]
The largest eigenvalue follows by diagonalizing the sum on the span of \(u,v\). The same compression in the protected-reference version has the corresponding fixed reference path in its supported block. Thus every state that truly occupies path \(j\) and still has \(T=1\) gives \(M=1\) with probability at least \(1-c\), even if the event is allowed to change the probe arbitrarily. These are probabilities of a positive effect. Every other event and every silent run adds a nonnegative amount. If \(f\) is the all-trial fraction of sharp events within \(T=1\), then
\[
\Pr(M=1)\ \ge\ f(1-s)/2 .
\tag{3}
\]
Hence for \(s<1\) the candidate instant projection from a freely chosen spacelike remote trigger is incompatible with the calibrated ideal bypass at any positive \(f\). The argument allows an arbitrary silent-run state and does not assume it stays in the silent sector. It constrains events that leave the local release bit active. Calibration must establish that correspondence for the proposed event or the tested fraction \(f\) must include only events with the bit active. A source law that acts equally in both settings would have to account for the local witness in the bypass calibration itself.

## Near-definite outcomes and imperfect preparation

For a claimed event with \(T=1\), require that a subsequent ideal source-path check agree with its label with probability at least \(1-\varepsilon\) on the conditional event state. Set \(t=1-\varepsilon\). The sharp bound on the corresponding probability of failing the local support test is
\[
\kappa(s,\varepsilon)=
\begin{cases}
1-\left(\sqrt{ct}+\sqrt{(1-c)(1-t)}\right)^2,&t>c,\\
0,&t\le c .
\end{cases}
\tag{4}
\]
To see this for a pure state, compare its normalized projections into the ranges of \(S\) and \(P_j\). Their mutual overlap is at most \(\sqrt c\), so the sum of the angles the original state makes with those two projected vectors is at least \(\arccos\sqrt c\). A state with path overlap \(\sqrt t\) can have squared support overlap at most the squared expression subtracted in (4). Purifying a mixed state tensors both projectors with an identity and leaves the principal overlap unchanged. Equality is attained by moving along the plane of the two vectors attaining the largest principal overlap. This is the usual geometry behind Landau–Pollak bounds; the application here is to the calibrated local state of a proposed detector trigger. [Miyadera and Imai, projection probability constraints](https://arxiv.org/abs/0707.4450).

If the all-trial fraction of these events is \(f\), replace \((1-s)/2\) in (3) by \(\kappa\). When the source lab bounds the measured rate by \(r_{\rm up}\), including independently measured preparation and readout imperfections in that upper bound, the hypothesized fraction obeys \(f\le r_{\rm up}/\kappa\). For a no-signalling repair to exist with an imperfect bypass, the repaired state must also produce exactly the bypass rate. An independent upper bound on the bypass rate therefore gives the same necessary limit. Imperfections in implementing \(M\) need a separate calibration to translate observed rates into probabilities for (1).

The threshold \(c\) is experimentally meaningful. An ordinary measurement of the two-rail superposition at \(B\) prepares conditional states proportional to \(\lvert+_x,u\rangle\pm\lvert-_x,v\rangle\), after choosing the interferometer phase to make \(\langle u|v\rangle\) real. The path label it guesses is correct with probability \(c\), and both conditioned states stay inside \(S\). The labels are available by ordinary communication. This construction attains the no-signalling accuracy threshold in the ideal tagged experiment. It describes conditioning by a record with finite information.

There is also an exact algebraic criterion when a model specifies the complete output on the event runs. For a fixed calibrated local state \(\rho\), let \(E\) be the sum of the candidate subnormalized event states. An arbitrary positive silent state can repair the local marginal exactly iff \(E\le\rho\), in which case it is \(\rho-E\). For event mixture \(E=f\tau\) with \(\operatorname{Tr}\tau=1\), the maximum is zero if \(\tau\) leaves the support of \(\rho\). Otherwise it is \(1/\|\rho^{-1/2}\tau\rho^{-1/2}\|\), with the inverse on the support. For a fixed purification of \(\rho\) any such positive decomposition can be realized as conditional states by measuring the purifying system. That does not supply an objective dynamics or guarantee the same remote flag instrument for other inputs. [Hughston, Jozsa and Wootters, ensemble classification](https://doi.org/10.1016/0375-9601(93)90880-9).

## Numerical benchmark and protected reversal

Use the retained-probe benchmark \(q=0.25\) and \(u=\lvert\alpha\rangle,v=\lvert-\alpha\rangle\) with \(|\alpha|=0.2\). Then \(s=e^{-2|\alpha|^2}=0.923116\) and ordinary remote conditioning reaches \(96.16\%\) agreement. If every released pulse instead has an immediate sharp event, the local support failure is at least **0.9610% of all trials**, allowing any new probe state on event runs. If the sharp event leaves the probe as in the specified path projection of the previous model, the exact event contribution is \(q(1-s^2)/2=0.0184820\). A proposed \(99\%\) definite event on every released pulse must still contribute at least **0.2353% of all trials**. None of these lower bounds can be canceled by changing the silent state. For a weak force impulse on a minimum-uncertainty probe, \(|\alpha|=\Delta p/(2\sigma_p)\), so the sharp bound scales quadratically in \(\Delta p/\sigma_p\). The numerical values are for a controlled marker and do not assume those displacements are achievable gravitationally.

In independent trials, delay any postulated path projection until a tag reaches the source within its light cone. In the simple causal candidate the tag on a released trial fires the sharp source projection on arrival, with equal trigger probability on either path. With input weights \(p,1-p\), the resolved weights are \(qp,q(1-p)\). Repeating before any event gives survival \((1-q)^m\) after \(m\) independent writes on the fixed paths, and eventually Born-distributed labels for \(q>0\). A local latch can store the path once this new projection occurs. That projection is still a physical postulate. Before tag arrival this candidate gives zero ideal early support failures. After tag arrival, the [specified inverse and ready check](retained-gravity-marker-causality.md) give \((1-q)^2=0.5625\) for its sharp rule with the orthogonal no-event projection, and \(1\) for complete coherent evolution. The late prediction applies to that causal instrument, while the early bound allows arbitrary silent-run states.

Interleave the remote enabling and delayed-flag settings after a common preparation. Calibrate \(u,v,T\), the phase check, and any leakage into \(I-S\) before interpreting the remote-setting comparison. For coherent probe states the two local support checks use the corresponding inverse displacement followed by a vacuum or ground-state test. Run a matched setting with identical probe tags as a control on the remote phase analyzer. At \(s=1\) it can give exact conditional labels and the bound in (3) vanishes. Include the probe and flag carrier in the late inverse. A force implementation needs matched optical and mechanical controls before attributing the tag to gravity. Spacelike quantum eraser experiments independently establish the adjustable readout precedent. The support test and gravity reversal here remain proposals. [Ma et al., experimental spacelike eraser](https://doi.org/10.1073/pnas.1213201110).

The [checker](remote_choice_positivity_bound_check.py) evaluates the projector geometry, independent spectral optima for approximate labels, and the positivity limits on noisy repairs.
