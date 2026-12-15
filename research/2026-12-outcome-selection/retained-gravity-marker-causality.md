# Can a path-blind remote count make the source choose?

15 December 2026 · [Exact count trigger](exact-record-trigger-stability.md) · [Remote threshold obstruction](noise-routing-threshold-echo.md) · [Protected-reference gravity test](gravity-record-erasure-test.md)

A path-blind trigger can pass a source-only no-signalling test and still fail once the source laboratory keeps a second marker. The missing check is an operator on the retained systems, whose trace can vanish even when the operator is large. An explicit dual-rail counterexample preserves the entire source-only density matrix and the remote count rate. The proposed instantaneous projection nevertheless changes a joint interference measurement available inside the source laboratory.

## Test every system that stays with the source

Let \(A\) store the paths \(\lvert+\rangle,\lvert-\rangle\), let \(C\) be any locally retained marker, and let \(B\) be the system sent to the remote receiver. Prepare a common interaction in the past so the state just before the receiver setting has the form
\[
\sqrt p\,\lvert+\rangle_A\lvert e_+\rangle_{CB}
+\sqrt{1-p}\,\lvert-\rangle_A\lvert e_-\rangle_{CB}.
\]
A phase reference can absorb the relative phase, or an isolated qubit \(R\) can carry the corresponding Bell reference labels. Let \(F\) be a remote trigger projector on \(B\). The candidate rule projects \(A\) sharply at the instant \(F\) fires, with operators \(P_+\otimes I_C\otimes F\) and \(P_-\otimes I_C\otimes F\). Its no-trigger operator is \(I_{AC}\otimes(I_B-F)\). These define a complete quantum instrument algebraically. Whether it can be activated outside the source's light cone is a separate physical premise.

Compare enabling that rule with a bypass in which the remote receiver delays its physical flag until after the local witness. The bypass may include a matched sham operation. For computing its local marginal, it is equivalent to applying the same unread flag projection at \(B\) without projecting \(A\), since either operation acts only on \(B\). The proposed source projection removes exactly the flagged contribution to the \(AC\) cross block. Put
\[
X_F=\operatorname{Tr}_B\![(I_C\otimes F)\lvert e_+\rangle\langle e_-\rvert] .
\]
In the flag contribution a second factor of \(F\) on the right is equivalent by the partial trace over \(B\). The difference between the bypass and candidate \(AC\) states is the block matrix with zero diagonal blocks and off-diagonal blocks \(\sqrt{p(1-p)}X_F\) and its adjoint. There is no spacelike receiver-setting signal on \(AC\) for this comparison exactly when \(X_F=0\) for an interior path weight. The trace distance of the two settings' local states is
\[
\mathcal D_{AC}=\sqrt{p(1-p)}\,\|X_F\|_1 .
\tag{1}
\]
Indeed the positive and negative eigenvalues of that block matrix are the signed singular values of its off-diagonal block. An unrestricted local measurement can attain this distance. The source alone checks only \(\operatorname{Tr}_C X_F=0\). An isolated reference can extend the local measurement by replacing the two paths in this block argument with the two correlated source and reference paths. General channel causality requires comparing all accessible local outputs. [Beckman et al., causal quantum operations](https://doi.org/10.1103/PhysRevA.64.052309) · [Borsten, Jubb and Kells, constraints on ideal measurements](https://doi.org/10.1103/PhysRevD.104.025012).

If the microscopic flagged outcomes \(k\) are orthogonal, \(X_F\) is a sum of operators \(\lvert e_{+,k}\rangle_C\langle e_{-,k}\rvert\). A genuinely conclusive microscopic outcome contributes zero, since one of these vectors is zero. Ambiguous outcomes can cancel in the trace. If each \(k\) can be copied coherently into its own orthogonal tag retained by the source, the contributions live in separate blocks and cannot cancel. Under that copying intervention and with the same remote trigger, absence of an immediate signal requires that each microscopic flagged result exclude at least one path. This last implication uses the ability to retain the tags in the trigger basis. It is not a restriction on every possible source state or measurement at the remote station.

## A rate-matched counterexample with a weak local force marker

Pick orthogonal states \(\lvert 0\rangle_B,\lvert 1\rangle_B,\lvert 2\rangle_B\). Use vacuum for \(0\) and a single photon in one of two rails for \(1,2\). Before separating the stations, prepare marker states
\[
\lvert e_\pm\rangle=
\sqrt{1-q}\,\lvert 0\rangle_B\lvert 0,w\rangle_C
+\sqrt{q/2}\left(\lvert 1\rangle_B\lvert 1,u\rangle_C
\mathbin{\pm}\lvert 2\rangle_B\lvert 1,v\rangle_C\right).
\tag{2}
\]
The first slot of each \(C\) vector is a local ready bit \(T\) that is kept coherent and records whether the excitation was released into the rails. In an optical implementation the no-release branch can store that excitation locally, so the comparison need not create a superposition of different total photon numbers. A controlled phase on rail \(2\) writes the source sign. The two rails can displace a locally held probe in opposite directions while they overlap the probe and before they are sent out. The optical implementation can use a controlled displacement. A weak gravitational implementation would require two spatial matter configurations that apply distinguishable momentum kicks to that probe. This rail probe itself has identical reduced states on the two source paths and therefore carries no path label by itself.

The remote setting enables the presence flag \(F=\lvert1\rangle\langle1\rvert+\lvert2\rangle\langle2\rvert\) or postpones it until after the baseline witness. Both source paths and both settings have eventual presence probability \(q\). Reading each rail independently for calibration also reveals no source sign. In the candidate, actual sharp events have probabilities \(qp\) and \(q(1-p)\) at the flag deadline. With independently prepared pulses and fixed nondemolition paths, the first-event survival is \((1-q)^m\) after \(m\) pulses and the eventual path weights are Born weights when \(q>0\). The single-outcome selection is supplied by the postulated source projection. The presence flag itself gives no label. A version that waits for the flag to reach the source can write a local branch memory after the event and communicate that record by ordinary means.

Here
\[
X_F=(q/2)\lvert1\rangle\langle1\rvert_T\otimes(\lvert u\rangle\langle u\rvert-\lvert v\rangle\langle v\rvert),
\qquad \operatorname{Tr}X_F=0.
\]
So the entire source-only density matrix is identical in the two settings. The source laboratory can instead measure \(X_A\otimes\lvert1\rangle\langle1\rvert_T\otimes \operatorname{sgn}(\lvert u\rangle\langle u\rvert-\lvert v\rangle\langle v\rvert)\). For equal source weights the mean in unread trials is \(q D_C\) under bypass and zero under the instantaneous rule, where \(D_C=\sqrt{1-|\langle v|u\rangle|^2}\). This uses no conditioning on a later message. The trace distance in (1) is \(qD_C/2\). The orthogonal ready bit also blocks any proposed cancellation by a modified no-trigger update that preserves that bit and leaves the calibrated presence and ready-bit correspondence intact. If calibration bounds the probability of an unwanted \(T=1\) no-trigger history in the respective models by \(\epsilon_0,\epsilon_1\), its possible contribution to the difference of witness means is at most \(\epsilon_0+\epsilon_1\), since the witness is bounded by one on that local sector.

For a minimum-uncertainty probe and two opposing momentum impulses \(\pm\Delta p\), take \(u=\lvert\alpha\rangle, v=\lvert-\alpha\rangle\) with \(|\alpha|=\Delta p/(2\sigma_p)\) in units of the probe's initial rms momentum \(\sigma_p\). Then \(D_C=\sqrt{1-e^{-4|\alpha|^2}}\). The trace distance is linear in \(\Delta p/\sigma_p\) at weak impulse, with slope \(q/2\). With \(q=0.25\) and \(|\alpha|=0.2\), the local witness difference is \(0.0961302\) and the trace distance is \(0.0480651\). These are controlled-probe parameters and are not a predicted laboratory gravitational strength. Conditional momentum shifts from ordinary Newtonian forces are used in related gravity-probe proposals. [Gravity impulse comparison in this repo](gravity-mirror-probe-parity.md) · [Saldanha, Marletto and Vedral, force-probe proposal](https://arxiv.org/abs/2602.12266).

## Compare the early witness with a late protected reversal

Choose the remote setting after the common preparation and spacelike to the local witness, and use separate trials for the late echo. The remote flag can be computed into a coherent bit before its putative application. For the late test, return the rails and all coherent records to a common laboratory, undo the common preparation, and require the apparatus ready projection with the [protected reference](gravity-record-erasure-test.md). Use the signed interference weighted by ready return across all trials.

| Candidate | Early local change when the flag mode is switched on | Late return-weighted coherence with flag mode on |
|---|---:|---:|
| Coherent flag computation and inverse | \(0\) | \(1\) |
| Immediate remote-triggered source projection | \(qD_C\) in magnitude | \((1-q)^2\) |
| Source projection after causal receipt of a coherently conveyed flag | \(0\) before receipt | \((1-q)^2\) after receipt |

For either sharp projection, only the no-trigger sector contributes cross-path coherence in the late test. Its return amplitude is \(1-q\) on each path. For the causal comparison the flag carrier and its reversible operations are included in the ordinary inverse, and the echo is scheduled after the candidate source interaction. An already uncontrolled classical receipt would have to be included as ordinary record leakage. In the example the two projection rows predict a late value \(0.5625\). The early comparison identifies the causality failure even if the late projection signals agree. Existing delayed-choice erasure experiments use spacelike choices; this is a different joint local witness and no data for it are used here. [Ma et al., spacelike eraser](https://doi.org/10.1073/pnas.1213201110).

Use matched timing and sham flag operations, calibrate the local probe overlap on rail-prepared runs, test ordinary phase leakage with bypass and return runs, and verify the ready-bit correspondence independently. Demonstrating a gravity contribution would also require bounds on electromagnetic or mechanical couplings that could write the retained tag. The [numerical checker](retained_gravity_marker_causality_check.py) tests the local marginal, optimal witness, calibrated leakage bound, sharp Born weights, and late inverse in finite Hilbert spaces. The dynamical interpretation and physical tests remain proposed.
