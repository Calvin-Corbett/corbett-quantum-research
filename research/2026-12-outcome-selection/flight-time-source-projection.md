# Can a delayed force trigger choose an earlier source path?

15 December 2026 · [Causal force link](retarded-force-record-ambiguity.md) · [Retained-marker causality test](retained-gravity-marker-causality.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md)

A path rotation while a trigger is in flight can separate three candidate mechanisms that have the same eventual receipt times. The source can choose when the marker is sent, choose on arrival in a basis stored earlier, or choose on arrival in its current mass basis. A protected-reference measurement with a timed rotation determines the joint distribution of the two times in these models. The same unread source measurements admit a phase-kick explanation. A force label and an independent reversal test are needed to interpret the timing as a physical outcome.

## Model the time of the choice and the time its basis is sampled

Let \(Z\) distinguish two source configurations with different mass profiles. A local control implements \(U(t)=\exp[i\phi(t)Y/2]\). A marker can take a causal round trip to the source before activating a detector. Its eventual receipt is calibrated in separate runs. A candidate clock supplies a first-event time \(T\) and a time \(S\le T\) at which it samples the source measurement basis. The joint time law is taken to be independent of the input and of the control angle. These assumptions can be used for a prepared optical pointer, or tested as assumptions about a hypothesized force trigger. Local semiclassical proposals use outcomes in the past light cone to source a field. They do not specify the two-time law used here. [Fedida and Kent](https://arxiv.org/abs/2611.24227).

Write \(P_j=(I+jZ)/2\), \(j=\pm1\). The proposed event at \(T=t\), with basis time \(S=s\), uses the sharp projectors
\[
P_j(t,s)=U(t)U(s)^\dagger P_j U(s)U(t)^\dagger .
\tag{1}
\]
For \(s=t\) this is a projection on the present mass configuration. For \(s<t\) the earlier basis is transported through the intervening control. A physical implementation would need to retain the earlier frame or its time and the subsequent drive history. A returned pulse that carries only a trigger bit supplies no such frame on its own.

Each actual event chooses one projector with its Born probability in the state at \(T\). On trials where the clock has not fired, no projection acts. If the initial state is \(\rho\), the probability of its first label \(j\) by deadline \(d\) is
\[
\int_{t\le d}\operatorname{Tr}\bigl[U(s)^\dagger P_j U(s)\,\rho\bigr],\mu(ds,dt),
\]
where \(\mu\) is the first-event measure. The survival probability is \(1-\Pr(T\le d)\). Without intervening rotations the eventual labels are Born labels in the original mass basis when the clock eventually fires. An apparatus can store the event label and copy it when the marker returns, or route a calibrated force response from the eventual record. This is a specified stochastic instrument. The claim that a microscopic force trigger realizes its sharp projection is an additional dynamical hypothesis.

## Read the event time and basis time with two correlations

Prepare a Bell pair of source and protected reference. At deadline \(d\), disable the candidate coupling or store the source in an isolated memory, undo the source rotation \(U(d)\), and measure all trials. Conditional on \((s,t)\) with \(t\le d\), conjugating the event by the source control and its inverse gives unread dephasing along
\[
n(s)=(\sin\phi(s),0,\cos\phi(s)).
\]
Let \(B_{ij}\) be the Bloch transfer matrix at the output in this frame. On the reference and source, respectively, the measured Bell correlation is \(B_{ij}=\langle \sigma_j^{\mathsf T}\otimes\sigma_i\rangle\). The projection channel keeps only the component along \(n(s)\). The no-event channel is identity after undoing the control. Thus
\[
B=(1-Q(d))I+\int_{t\le d} n(s)n(s)^{\mathsf T}\,\mu(ds,dt),\qquad Q(d)=\Pr(T\le d).
\tag{2}
\]
Consequently \(Q(d)=1-B_{yy}\). Now pick a time interval \(I\). Hold \(\phi=\pi/4\) inside it and \(\phi=0\) outside it. The ideal two-correlation readout is
\[
2B_{xz}=\Pr(S\in I,\ T\le d).
\tag{3}
\]
Subtract consecutive deadlines to obtain the mass in any tested time rectangle. For nonoverlapping bins with the sample bin wholly later than the event bin, a positive mass would violate the causal model. Finite pulse ramps give the calibrated weight \(\sin[2\phi(s)]\). If the ramps lie outside the flat test interval and stay between the two specified angles, the positive bias is bounded by the probability that \(S\) is on those ramps and \(T\le d\). Sweep the ramps and deadlines or compare the full shaped weights directly. The formulas presume the time law stays fixed across the different drives.

A frequency scan gives another version. Use \(\phi(s)=\omega s\). The complex combination \(B_{zz}-B_{xx}+2iB_{xz}\) is the Fourier transform \(\int_{t\le d}e^{2i\omega s}\mu(ds,dt)\). All frequencies and deadlines determine the joint law in this model. Finite data give weighted intervals or frequency samples. This adapts process tomography and control-dependent spectroscopy to a particular first-event clock. [Chuang and Nielsen, process tomography](https://arxiv.org/abs/quant-ph/9610001) · [Paz-Silva, Norris and Viola, controlled noise spectroscopy](https://arxiv.org/abs/1609.01792).

## Three models with the same eventual receipt time

For a dimensionless benchmark, let the emission time \(E\) be uniform on \([0,1]\). Let the round trip take \(0.30\) time units. All candidates copy their ordinary label at \(E+0.30\). Compare an early event with \(S=T=E\), an arrival event with the earlier basis \((S,T)=(E,E+0.30)\), and an arrival event with the current basis \(S=T=E+0.30\). All three agree on receipt times and on unrotated forward label calibration. Use deadline \(d=0.70\) and the flat rotation interval \(I=[0.10,0.40]\).

| Candidate | Actual event fraction \(1-B_{yy}\) | Basis-time witness \(2B_{xz}\) |
|---|---:|---:|
| Event at emission | 0.70 | 0.30 |
| Event at arrival using the earlier basis | 0.40 | 0.30 |
| Event at arrival using the current basis | 0.40 | 0.10 |
| Ideal coherent write and full reversal | 0 | 0 |

Once all pulses have returned, an early event and a delayed event using the transported earlier basis give the same unread channel under these source controls. A terminal echo alone then has no information about which of those times hosted the projection. The intermediate deadline resolves the ambiguity. In the coherent comparison, reverse all conditional writes that took place up to the chosen deadline, including the carrier state. At an early deadline the carrier can still be in flight, so the inverse may need to be completed after it returns. The source encoding must then be protected from further candidate projections while the carrier is retrieved. This cut and the coherent return of the carrier are part of the proposed apparatus. Calibrate the forward record distributions on separate runs that read those pointer writes.

## Distinguish a source choice from a phase disturbance

For every pair \((s,t)\) the same unread dephasing equals applying either the identity or the unitary \(P_+(t,s)-P_-(t,s)\), each with probability one half. A random phase kick at the proposed event time therefore reproduces every echo in (2) without a definite path being selected. Its coin alone carries no branch sign. Testing a physical selector requires an independent check that its force record reports the candidate label on basis-prepared inputs, with controls for ordinary phase kicks and late readout of the source. That label check alone can also be reproduced by a coherent pointer read later. The protected reversal compares the coherent and unread objective mechanisms only when the relevant field and records are recovered or their leakage independently bounded.

Interleave the pulse schedules with matched sham carriers and calibrate the source drive phase, trigger-arrival distribution, and ordinary leakage on each schedule. Reverse the control without activating the force write to check background processes that can contribute to the off-diagonal correlation. Compare separately calibrated held-path, no-carrier, and delayed-carrier trials. Such checks are needed before interpreting a reconstructed time as gravitational. The benchmark is a calculation, and the proposed reversal and force timing experiment have not been run. The [checker](flight_time_source_projection_check.py) compares the formulas with full Bell-pair density matrices and verifies the matched phase-kick counterexample.
