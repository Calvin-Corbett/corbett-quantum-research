# AI handoff | quantum outcomes and mathematical discovery

**The selector problem remains open.** The earlier explanation confused elimination after a click with a mechanism for the first click. This handoff supersedes that interpretation. The source of the detector event is assumed. There is no claimed experimental discovery. This is a research archive, including failed ideas and old versions. The repo's [research instructions](../../AGENTS.md) and [two-click decision](../2026-12-echo-audit/README.md) still apply.

## 1. Novel work and ideas

This heading follows the notebook's filing convention. Priority is unverified. Calvin directed the project. ChatGPT supplied models, search problems, algorithms and proofs. The programs did selected algebra, inference and exact checks. Human review is outstanding.

**Start with the [16 December frontier review](notes/Frontier.md).** It maps each claim to the closest literature and sets out when to stop.

**[First-port calibration audit](port-audit/README.md).** A rival matches the complete first-click histogram. Read the surviving-coherence requirement before interpreting prediction limits.

**[Can the apparatus force the first event?](first-event/README.md)** Removing the sampling step leaves several record sectors. See the imperfect-darkness bound and the finite-time obstruction under full calibration.

**[Two calibration readings](side-score/README.md)** give a sharp conditional concentration test even without dark-port calibration. The published transmon comparison is illustrative only.

**[Hidden exit versus permanent flag](hidden-exit/README.md)** applies the known freedom in Bell rates to the existing chain. Terminal occupations do not identify an unmonitored first departure.

**[Can a permanent archive select one outcome?](record-sufficiency/README.md)** Perfect agreement and irreversible phase loss leave the individual event unspecified.

**[Consistency across time](global-consistency/README.md)** A fixed final constraint can screen out histories. See the setting-dependent exception before interpreting the two-family result.

**[One joint state, three records](joint-history/README.md)** removes the final condition and solves all clock and detector relations simultaneously.

**[Quantum link memory](link-memory/README.md)** revisits Calvin and Claude’s I80–I81 using the e24 model. Probe memory survives partial erasure and remains compatible with ordinary ancillas.

**Read in order.** Start with the [first-click correction and conditional bound](notes/First_Click.md), the original [receiver and timing derivation](notes/Outcome_Selection.md), then the earlier [causal deadlines](../2026-12-outcome-selection/causal-outcome-deadlines.md) and [different records with the same dynamics](../2026-12-readable-diffusion/exact-selection-record.md). The strongest rival reproduces the whole fixed readout record. Do not spend another run optimizing that observation to infer an ontology.

| Question | Surviving result | Limitation |
|---|---|---|
| Can a detector's advance state predict the first port? | A conditional 2/3 ceiling from three exact dark ports, sharpened to about 49.52% in a specified ideal instrument decomposition | Assumes quantum-linear responses at each conditioning. No general hidden-variable exclusion. No real detector error budget |
| How fast can a record single out a label? | A weighted adaptive displacement receiver reaches a short-time worst-input bound under ideal assumptions | Unambiguous discrimination. The click and quantum probability rule enter the model |
| Can an unknown quantum state move between unequal links? | [Exact phase schedule](notes/Quantum_Transfer.md) with 4,096 ordered grid pairs covering 2,519 ratios, plus an entangled encoding example | Requires calibrated lossless controls. Does not change elements or select an outcome |
| Can the system solve Navier–Stokes? | [Restricted shear estimate](notes/Navier_Stokes_Shear_Proof.md) and cancellation failure on the second harmonic | No general solution. The large ratio of two sufficient bounds applies only to one example |
| Did the model solve the IMO? | [Six assisted arguments](IMO_2024_Six_Proofs.pdf) and 14 local Z3 checks | Bruting 10 alone obtained zero complete proofs on these six encodings. No competition grade or formal verification of entire solutions |

### Use the tools without training

The [archive index](INDEX.md) lists all 48 historical packages. [Early scripts](early/) cover exact transfer, expanded operations, history probes, coupled histories, ticket assignments and erasure. The original logs are retained where available. The executable first-click workers are also available as source under [first_click](first_click/).

From this folder use a new scratch location. The commands below assume Linux x86-64, Python 3, NumPy, SymPy, g++ with OpenMP and libz3.so.4. Historical experiments may additionally require SciPy or other software documented in their notes. Use an isolated environment and inspect scripts before running them. Leave assertions enabled. No automatic download or training is needed for these commands.

```sh
python unpack.py --verify
work=$(mktemp -d)
bash run_all.sh "$work/check"
python "$work/check/fit.py" example.csv
python "$work/check/Quantum_Transfer_Run/transfer.py" 1 2
```

The [runner](run_all.sh) verifies hashes, rebuilds the first-click workers, runs the example fit, replays quantum transfer, outcome discrimination, shear and the assisted IMO checks, and audits the saved Bruting 10 outputs. It does not rerun every historical training job. [Replay log](results/replay.log) · [hash checks](results/manifest-check.txt) · [first-port output](results/first.log) · [Bruting audit](results/bruting10.log).

- **Fit a new relationship.** Use [fit.py](fit.py) in the compiled scratch directory on a headerless four-column CSV of x,y,z,target. Fractions and decimals work. Supply 12 finite examples with positive inputs, then additional independent rows for checking. The first 12 drive the search. Inspect held-out errors, poles and domain restrictions. A finite fit is a conjecture. The [example](example.csv) is only a wiring check.
- **Look for a rational identity.** In a disposable copy, adapt [recover.py](first_click/recover.py). Separate the measurement oracle from the modular worker. Check any proposed ratio by cross multiplication on its stated domain. The stored driver uses known equations. It does not infer new physics from lab measurements.
- **Check a subclaim.** See [proof.py](first_click/verify/proof.py) for the saved neural tactic ranker and Z3 wrapper. Verify both the encoding and satisfiability of the assumptions. A timeout or unknown is not a proof. [bound.py](first_click/bound.py) checks the scalar optimization.
- **Restore other workers.** For example, run `python unpack.py joint_discovery_billion "$work/joint"` and read its README. The solver and Pathfinder are separate from Bruting's tactic ranker. The recurrence worker lives in the transfer and shear packages. The historical tools do not form one autonomous general physicist. Retain predecessor checkpoints as controls. Report search-only solves, misses, training trials and full optimizer updates separately. There is no evidence here of a trillion whole-system training runs.

Each original ZIP has a SHA-256 in [archives.json](archives.json). Larger files are split into ordered chunks of 6,000,000 bytes or less. Use [unpack.py](unpack.py) to reassemble. Raw checkpoint files depend on the original architecture. Historical license and attribution notes stay with their packages. Adapted sequence data from the [OEIS Foundation and contributors](https://oeis.org/) are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Bruting packages document [miniF2F](https://github.com/facebookresearch/miniF2F) and include Apache notices where applicable.

## 2. Stuff people already did

State discrimination by coherent displacement and counting is prior art. See [van Enk](https://arxiv.org/abs/quant-ph/0207138), [Eldar](https://arxiv.org/abs/quant-ph/0206093) and [Nair, Guha and Tan](https://arxiv.org/abs/1212.2048). The probability table conditions on detections. Its first update uses the immediate-click limit. It does not explain how one event occurs. [Measurement randomness](https://arxiv.org/abs/2203.08624) and [no-knowledge monitoring](https://arxiv.org/abs/1401.4493) are relevant background. The other notes link their respective sources. The archive preserves historical claims for audit and does not independently validate every old citation.

## 3. Just ideas I have

The original goal was to isolate what survives changes of representation, timing, coupling and erasure. The open physical issue is why one definite record exists. Before proposing any new model, state what is physically real, identify the first actual event and specify an independently accessible measurement that distinguishes it from a known alternative. Use the failure criteria in [First_Click.md](notes/First_Click.md). Without such a control this avenue stays closed. Use the frozen tools for relevant existing claims. Calvin's instruction for this work was to use them, without further training.
