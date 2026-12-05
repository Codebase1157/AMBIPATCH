# Calibration protocol

AmbiPatch calibrates one scale `λ̂` per seed on the 359 IMA++ calibration
images and holds it fixed for the 359 test images. The CRC solver sweeps λ on
a 400-point grid between 0 and `λ_max = 1/(2ε) = 50` (with ε = 0.01) and
picks the smallest value satisfying the conformal bound.

Per-contrast-tercile calibration (Section 3.4) fits three thresholds
λ̂_low / λ̂_mid / λ̂_high on 120 / 120 / 119 calibration images and reports
risks on 120 / 119 / 120 test images; the thresholds fitted in the paper are
0.52 / 0.48 / 0.44 with test miss 0.091 / 0.095 / 0.102.

## Three seeds, pooled λ̂

| Seed | λ̂   | Pooled test miss | Pooled test area |
| ---- | ---- | ---------------- | ---------------- |
| 1234 | 0.49 | 0.091            | 0.38             |
| 5678 | 0.47 | 0.094            | 0.40             |
| 9012 | 0.50 | 0.094            | 0.39             |

Mean across the three seeds: miss **0.093**, area **0.39** — the numbers
reported in Tables 4 and 6 of the paper.

## Estimand check

The paper's reported 95% CI (0.082–0.105) is conditional on the calibration
set (λ̂ fixed, test images resampled). To estimate the expectation in
Proposition 1, run `scripts/bootstrap_ci.py --n-resplits 1000`: this re-splits
the 718 multi-rater calibration + test images into 359/359 at random,
recalibrates per draw, and pools miss across draws. Result (see
`results/resplit_expectation.csv`): **mean 0.094, SD 0.008; 23% of draws
exceed α = 0.10**.

## STAPLE rerun

`scripts/calibrate.py --consensus staple` reruns the pipeline with STAPLE as
y*. Pooled miss drops marginally to **0.091**, the ARTA-style BIoU gap
stays at **1.7** points, and the band-area ratio is **0.40** — see
`results/staple_rerun.csv`.
