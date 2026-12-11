# How often would a local detector have to wait for the distant setting?

**Result.** A local model can decide whether it is ready by looking at its own Bell setting. Even with that freedom, and even if any unfinished outcomes may later be completed with both settings, the model must leave more than 1.61% of the archived superconducting Bell trials unfinished at the spacelike deadline under the uniform-setting assumption, at one-sided 99% confidence. This is a constraint on a class of proposed local outcome processes. The archive contains final classifications, with no independent timestamps for microscopic outcome selection.

## 1. Permit the detector's wait to depend on its setting

For each trial the two stations receive settings \(x,y\in\{0,1\}\) and eventually give binary outcomes \(a,b\in\{\pm1\}\). Define a deadline at each station before a signal from the distant setting could arrive. Before the settings, the model may have arbitrary shared stochastic information \(\lambda\), including past trials, classical gravity noise, and all local random instructions. Conditional on \(\lambda\) and past trials, each of the four setting pairs has probability at least \(m\). Uniform independent settings give \(m=1/4\).

By its deadline a local station either fixes an irrevocable result or leaves it blank. This is a counterfactual local table \(A_0,A_1,B_0,B_1\in\{+1,-1,\bot\}\). A blank may depend on that station's local setting and on the shared past. Random rules of this kind can be represented by sampling their local response instructions before the settings. Let \(L=1\) when the observed setting pair touches at least one blank. Grant the candidate model any completion rule on those blank entries, even one that uses both settings. An already fixed entry has to match the final result on that trial. This relaxation gives a lower bound for any later model respecting additional causal restrictions. Unlike the [pre-setting nonlocal-fraction estimate](bell-preselection-record-test.md), it does not require knowing whether a trial will actually be late before its settings arrive.

Use the CHSH game with win indicator \(W\) for \(ab=s_{xy}\), with signs \(s_{xy}=(+,-,+,+)\). If a local table has no blanks, it loses on at least one setting pair because its four outcome products multiply to \(+1\) and the four winning signs multiply to \(-1\). Its expected win probability is at most \(1-m\). A table with a blank has at least one whole row or column of potentially unfinished setting pairs, so \(\Pr(L=1\mid\lambda)\ge2m\). Its win probability is at most 1. Both cases imply
\[
 \mathbb E[W-\tfrac12 L\mid\lambda,\text{past}]\le1-m .
\tag{1}
\]
For uniform settings the population consequence is \(\Pr(L=1)\ge(S-2)/4\), where \(S=8\mathbb EW-4\). Setting-dependent readiness can concentrate late events in a row or column. It cannot arrange for an otherwise local detector to delay only the one jointly chosen setting pair on which it would lose.

The bound is sharp for the isotropic CHSH correlations. A local strategy winning three setting pairs can be symmetrized to \(S=2\). For perfect winning correlations, choose one station's late setting at random as one row. Complete the other row locally and fill the blank row using the remote setting after the deadline. A shared random sign balances both output marginals. The perfect strategy has \(S=4\) and lateness one half. Taking mixtures of these constructions reaches the bound between 2 and 4. This cost is an outcome-timing fraction. It differs from the number of bits required to simulate a Bell correlation. [Bell simulation with classical communication](https://arxiv.org/abs/quant-ph/0304076) [Quantifying departures from Bell locality](https://pmc.ncbi.nlm.nih.gov/articles/PMC8092485/)

## 2. Constrain a run even if the detectors remember previous trials

For \(u\ge0\), a complete table contributes at most \((1-m)e^u+m\) to the conditional moment-generating function of \(W-\tfrac12 L\). For a table with at least one blank, use \(W\le1\) and \(\Pr(L=1)\ge2m\) to bound it by \((1-2m)e^u+2me^{u/2}\). The first bound is the larger, by \(m(e^{u/2}-1)^2\). The same conditional bound applies when \(\lambda\) varies with all earlier trials. By iteration and Chernoff's inequality,
\[
 \Pr\!\left(\bar W-\tfrac12\bar L\ge z\right)
 \le e^{-n D_{\rm bin}(z\|1-m)},\qquad 1-m<z<1,
\tag{2}
\]
where \(D_{\rm bin}(z\|p)=z\log(z/p)+(1-z)\log[(1-z)/(1-p)]\) and \(n\) is the number of trials. This gives a one-sided finite-run bound on the **realized** hidden late fraction. It does not require independent trials. For fixed error probability \(\alpha\), invert \(nD_{\rm bin}(z_\alpha\|1-m)=\log(1/\alpha)\) and obtain \(\bar L\ge[2(\bar W-z_\alpha)]_+\) except with probability at most \(\alpha\) under the model.

If early outputs may be provisional, let \(R_i=1\) denote an observed trial in which some already written early output is later revised. Compare with a hypothetical set of final outputs that honors all early entries while retaining the same completion on the blank entries. A revision can improve the game score by at most one. Equation (2) then applies to \(\bar W-\bar R-\tfrac12\bar L\). This is a timing and revision tradeoff. To test it experimentally, fix the two local deadlines from independent timing calibrations. Save each binary result or blank along with the local time, then save any later result and compare the early and final records. Keep every trial. A late microscopic process that has no effect on an already recorded output cannot explain a change in the Bell score of those records.

## 3. Apply the whole constraint to the published superconducting run

Re-read the public Storz et al. archive using its SHA-256 checksum. The stored 1,048,576 trials give 796,228 wins and conditional-setting \(S=2.074724469\). The experiment takes the arrival of the last measurement signal at the digitizer input as fixing the result. The reported setting-to-digitizer interval is 107.40 ns, below the conservative interstation light-travel time of 109.489 ns. The archive does not expose a separately timed microscopic selection, an earlier blank status, or any revision history. [Storz et al.](https://doi.org/10.1038/s41586-023-05885-0) [ETH archive](https://doi.org/10.3929/ethz-b-000624026)

| Conditional floor for a setting pair \(m\) | One-sided 99% lower bound on late fraction, if results cannot be revised |
| --- | ---: |
| \(0.250000\) | \(1.6119\%\) |
| \((0.5-0.001)^2\) | \(1.4125\%\) |
| \((0.5-0.005)^2\) | \(0.6186\%\) |
| \((0.5-0.010)^2\) | \(0\%\) |

Each row is a separate sensitivity calculation. The squares presume conditional independence of the setting bits, with each bias bounded by the indicated amount. The archive frequencies alone do not establish a floor conditional on all information allowed to a proposed selector. At uniform settings, allowing revisions instead gives \(\bar R+\bar L/2\ge0.0080596\) at the same coverage. These constraints apply to the local model’s explanation of the observed run. A direct measurement of late physical events or revisions would require additional records.

For a separate population calculation, treat the empirical conditional probabilities as exact inputs. Enumerate all \(3^4=81\) possible partial local tables. Fit a nonnegative weight for each, and for each table and setting pair allow final joint outcomes only if they agree with every nonblank entry. The weights of the allowed final outcomes at each setting pair must sum to their table weight. Minimize the uniform average weight of pairs with any blank, with constraints reproducing every measured outcome probability. The optimum for the archived frequencies is \(1.8681117\%\), equalling the point bound \((S-2)/4\). This verifies numerically that for the empirical table the measured full probabilities add no stronger point requirement in this relaxed class. It is not a confidence interval or a construction acting at the actual digitizer times.

A shared classical field with ordinary local response rules and no late completion or revisions at the measured deadline fails (1). Giving it setting-dependent waiting does not save a model that also treats all the publicly recorded outputs as already final before remote information can arrive. A nonfactorizing instrument can reproduce the quantum correlations without exposing a controllable signal. The correlation and timing constraint still leaves the actual outcome-selection dynamics to be specified.

Run [the reproduction](bell_setting_dependent_deadline_check.py) with Python, NumPy, and SciPy. It downloads the public archive by default, verifies its checksum, tests 89 synthetic distributions and moment bounds, and reproduces the finite-run and linear-program results. Supply an existing copy using the optional archive argument.
