# Measurement problem: a concrete convergence test

Read `measurement_step.md` first. It identifies what the Selector Problem
assumes about outcomes and works through an exact continuous-measurement
criterion for a conditional state to approach one pointer alternative.

This is an application of known physics and filtering methods. It is not a
solution to the measurement problem or a claim of literature novelty.

Reproduce the checks and figure:

```sh
python -m pip install numpy scipy matplotlib
python verify_measurement_step.py
```

Files:

- `measurement_step.md`: assumptions, proof, examples, source attribution.
- `verify_measurement_step.py`: actual instrument and posterior checks with controls.
- `verification_results.json`: results of the completed run.
- `measurement_histories.png`: illustrative theoretical histories, not data.

The diffusion proof covers deterministic, locally finite coefficients and uninterrupted
fixed-basis nondemolition dynamics. Exact collapse is asymptotic in that family.
A separately specified projective-jump model selects at a finite random time,
while retaining the same average channel as a nonselecting phase-jump model.
An actual measurement/noise record, the Born interface, and a pointer coupling
are supplied as assumptions; they are not derived by the result.
