# Can two spacelike force clicks name one immediate winner?

16 December 2026 · [First-click force routing](first-click-force-routing.md) · [Independent spacelike click test](spacelike-click-race-test.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md)

Two separated detectors can both announce that their probe now supports a coherent path read. A unique receiver can be selected after the flags arrive, with no loss of the total recovery yield. Requiring every public flag to name an immediate and exclusive winner lowers the achievable yield. This loss cannot be avoided by an independently prepared entangled program under the local encoding and calibration conditions below. An objective path projection at a flag has a separate signature in recovery on two-click trials.

## A local capacity for a flag that preserves the path state

Use the [product force records](distributed-force-record-recovery.md). At sites \(A,B\), the definitely prepared input path \(j\) puts the corresponding probe in a pure state \(\lvert e_{ij}\rangle\), with overlap \(s_i\) between the two paths. Write \(c_i=1-s_i\). Prepare the logical source entangled with an isolated reference. After the fixed complementary source read, the reference and probe network share a known phase. The source bit can be delivered for the eventual correction. The two probe sites produce binary yes flags before information from either new flag can arrive at the other. Their program, if any, is prepared in the common past, independent of the source and force probes.

Each success must place the two definite paths in orthogonal logical output subspaces at that site. The coarse flag does not read the logical label. For a possible local program vector \(\xi\), consider the dilated success and failure vectors for \(\lvert e_{i0}\rangle\lvert\xi\rangle\) and \(\lvert e_{i1}\rangle\lvert\xi\rangle\). Their initial overlap has modulus \(s_i\). Their success vectors are orthogonal. If the coarse success effect is the same on both paths as an operator on the program, write it as \(E_i\). Then both failure vectors have squared norm \(1-\langle\xi|E_i|\xi\rangle\). Preservation of inner products and Cauchy–Schwarz give
\[
0\le E_i\le c_i I .
\tag{1}
\]
This bound is on the support of the local program. Equal rates measured on two definite paths after averaging over an unknown program are a weaker calibration. The operator premise requires the flag law to be path-independent for every program vector on that support. The usual two-state orthogonalization filter attains \(E_i=c_i I\) with a common failure state. A path-sorting detector whose successful state is already classical is a different candidate. [Chefles and Barnett, two-state separation](https://arxiv.org/abs/quant-ph/9808018).

For a controlled imperfection, suppose the normalized successful vectors instead have overlap modulus at most \(\kappa_i<1\) on every local program vector. If success has probability \(a\) on that vector, the two overlap contributions give \(s_i\le\kappa_i a+(1-a)\). The same flag bounds then hold with \(c_i=\min(1,(1-s_i)/(1-\kappa_i))\). For \(\kappa_i\le s_i\) this is attained by a filter with aligned successful overlap \(\kappa_i\) and identical failure states. When \(\kappa_i>s_i\) the input already meets the relaxed overlap criterion. This relaxation affects the flag bound. The perfect recovery example below uses orthogonal successful outputs.

## A sharp coincidence and yield limit

Write \(p_A,p_B\) for the two local yes probabilities and \(D\) for the probability of both. All probabilities include the trials with neither flag. For \(c_i>0\), the rescaled effect \(E_i/c_i\) is a valid yes effect on the local program. The two rescaled measurements commute between sites and define an ordinary joint distribution for a pair of bits, even if the programs were initially entangled. The original flag distribution is obtained by sampling that joint pair, then independently retaining each of its yes values with probability \(c_i\). It follows by expanding \(I-E_i=(I-E_i/c_i)+(1-c_i)E_i/c_i\) on each site. For a held-path trial or a Bell-reference trial with the reference unread, no source phase enters these flag probabilities.

The rescaled yes probabilities are \(p_A/c_A,p_B/c_B\), and their joint yes probability is \(D/(c_Ac_B)\). Positivity of the four rescaled outcomes is equivalent to
\[
\max(0,c_B p_A+c_A p_B-c_Ac_B)\le D\le\min(c_B p_A,c_A p_B),
\quad 0\le p_i\le c_i .
\tag{2}
\]
These limits are attainable with ordinary preparations. In the common past choose a random subset of armed sites. An armed site attempts the maximal filter, and a disarmed site always reports no. This realizes any allowed joint distribution of the rescaled bits. The argument constrains the public flag law. It does not equate the full quantum instruments of the classical and entangled programs. If \(c_i=0\), (1) says that site never clicks. Shared entanglement in local operations is a standard setting. The reduction to classical arming here uses the particular path-independent effects and separable force preparation. [Beckman et al., local operations with shared entanglement](https://arxiv.org/abs/quant-ph/0102043).

If each local yes must mean 'I am the unique winner now', the apparatus requires \(D=0\) and hence \(p_A/c_A+p_B/c_B\le1\). Its best any-yes probability is \(c_*=\max(c_A,c_B)\). More generally, if \(D\le\delta\), the maximum any-yes yield is
\[
c_*+(1-c_*)\min(\delta,c_Ac_B)/c_*\qquad(c_*>0).
\tag{3}
\]
To see this, both sites are armed on a fraction \(D/(c_Ac_B)\), whose any-yes probability is \(c_A+c_B-c_Ac_B\). On the other trials the better single site gives the highest yield. Arming that site always and the other site on the required fraction attains (3). For more than two sites the same reduction to a classical armed subset holds. With no coincidences, at most one site with nonzero \(c_i\) can be armed on any run, so \(\sum_i p_i/c_i\le1\). None of these limits applies to a force signal that already arrives as one jointly shared excitation rather than two product probe states. Spacelike antibunching has been observed for a single photon. That experiment used a different input resource. [Guerreiro et al., spacelike antibunching](https://arxiv.org/abs/1204.1712).

For \(c_A=0.40,c_B=0.20\), full simultaneous arming gives **0.08** double flags and an any-yes yield of **0.52**. An exclusive local announcement before communication is capped at **0.40**. Allowing at most **0.02** double flags raises the cap only to **0.43**. If winner selection can wait until the records meet, the full **0.52** yield is available because every nonempty set of flags can be used to recover one qubit at a chosen flagged site. The local effects that define these probabilities are unchanged by the later choice.

## Use two-click trials to test actual path selection

With both sites maximally armed, each yes flag applies the [coherent filter](first-click-force-routing.md) that maps \(e_{ij}\) into \(\sqrt{c_i}\lvert j\rangle_i\), without recording \(j\). On a double-yes trial, the corrected reference and two outputs share the state proportional to \(\lvert000\rangle+\lvert111\rangle\). After both flags can be compared, choose one flagged output for the final read. Measure the other in its complementary basis and send the sign to the chosen site. After the sign correction the chosen output and the isolated reference recover a Bell pair. Either receiver can be chosen, and the accepted source channel is the identity up to the stated correction. A later basis measurement there follows the initial Born probabilities. The other receiver's complementary read is used up in this procedure.

An explicit alternative inserts a sharp projection of the old path on the success output when a force flag becomes actual. On a single-flag trial it selects \(j\) at that site. On a two-flag trial the two path projectors commute and the two local labels agree, so there is no physical need to order the spacelike flags. Conditional on the flag pattern the common label follows the input Born weights. The projected logical label can be stored at its site and later drive a retarded force. The physical projection on flag completion is an extra postulate. Inserting it at either site turns the recovered Bell overlap on two-flag trials from **1** into at most **1/2**, with the same raw flag statistics and the same definite-path calibration. This alternative permits two reports of the same selected path. The exclusive-winner bound concerns the different claim that there can only be one locally declared winner before coordination.

Use held-path trials to measure the overlaps and calibrate local flag capacity and false counts. Record both raw timestamps before arbitration. Compare the two-flag Bell recovery with a setting in which a known complementary correction bit is withheld. That ordinary loss must be measured separately before a deficit can be assigned to an actual path projection. A shared excitation, branch-sensitive auxiliary coupling, or unobserved signal between the sites would change the premises of (2). The proposed force experiment has not been run.

The [checker](parallel_force_clicks_check.py) verifies the flag distribution reduction with random entangled programs, the attainable coincidence bounds, and the two-flag Bell test.
