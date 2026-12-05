# Reproducing the paper's numbers

Every number in Tables 2–7 of the paper is backed by a CSV under `results/`
and a log under `logs/`. This note tells a reviewer which file holds which
number, and the exact command that reproduces each.

## Table 2 — Architecture baselines on IMA++, ISIC 2018 and HAM10000

```bash
for CFG in configs/baselines/*.yaml configs/ambipatch_b1024.yaml; do
    for SEED in 1234 5678 9012; do
        python scripts/train.py --config $CFG --seed $SEED
    done
done
python scripts/evaluate.py --config configs/ambipatch_b1024.yaml --split test
```

Seed-averaged numbers land in `results/metrics_summary.csv`.

## Table 3 — External tests (ISIC 2017, PH2) and ISIC 2024 area agreement

Covered by the same evaluate.py run — the external splits are iterated by
`SPLITS` in the script.

## Table 4 — Band validity on IMA++

```bash
python scripts/calibrate.py \
    --ckpt-pattern "checkpoints/ambipatch_b1024_seed*.pt" \
    --cal-manifest manifests/ima_plus_plus_v1.0/cal_multirater.csv --alpha 0.10
```

Row-by-row numbers live in `results/band_coverage.csv`. The STAPLE rerun of
R1.2 is in `results/staple_rerun.csv`.

## Table 5 — Allocation ablation at B = 1,024

`results/ablations/table5_ablations.csv` holds the paired Δ BIoU values, 95%
CIs, raw and Holm-adjusted p-values. The figure of 69.9 for AmbiPatch at
B = 1,024 is the seed-averaged value from `results/metrics_summary.csv`; the
−5.1 Δ BIoU for the uniform 16-pixel grid is the first row of the ablation
table.

## Figure 3 — BIoU vs nominal budget

```bash
python figures_source/make_figure3.py \
    --predictions results/per_image_predictions \
    --out figures_source/fig3.pdf
```

## Section 5.3 — Estimand over calibration draws

```bash
python scripts/bootstrap_ci.py --n-resplits 1000 --alpha 0.10
```

Pooled miss across the 1,000 re-splits lands in
`results/resplit_expectation.csv`; the headline is **mean 0.094, SD 0.008,
23% of draws above α = 0.10**.

## Classifier downstream task (Section 5.4)

```bash
python scripts/train_classifier.py --features panderm --descriptors band \
    --cohort ham10000 --patient-cluster
python scripts/train_classifier.py --features panderm --descriptors band \
    --cohort isic2024 --patient-cluster
python scripts/train_classifier.py --features imagenet_vit --descriptors band \
    --cohort isic2024 --patient-cluster
```

pAUC gains and patient-clustered p-values are in `results/classifier_pAUC.csv`;
split provenance is in `results/classifier_splits.csv`.
