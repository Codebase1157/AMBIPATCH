# AmbiPatch



The repository holds everything needed to reproduce the numbers in Tables 2–7
and Figures 3–7 on the public datasets. Model weights follow on acceptance.
The non-public ISIC 2024 restricted crops cannot be redistributed under the
data-use agreement; the `restricted_audit/` folder lists the aggregate records
that can be shared.

---

## Repository layout

```
AmbiPatch/
├── README.md                      this file
├── LICENSE                        Apache-2.0
├── requirements.txt               pinned Python dependencies
├── CITATION.cff                   citation metadata
├── configs/                       YAML configs: AmbiPatch + 7 baselines + 5 allocation rules
│   ├── ambipatch_b1024.yaml
│   ├── ambipatch_b512.yaml
│   ├── baselines/
│   └── allocation/
├── src/                           Python package (importable as `ambipatch`)
│   ├── models/                    allocator, quadtree, mixed-resolution transformer
│   ├── data/                      consensus mask, 4-connected contour, preprocessing
│   ├── losses/                    segmentation, ambiguity, boundary losses
│   ├── calibration/               CRC band, per-contrast-tercile calibration
│   ├── metrics/                   BIoU, Dice, HD95, band miss/area
│   ├── classifier/                frozen-feature + band-descriptor logistic regression
│   └── utils/                     seeds, logging
├── scripts/                       entry points for train / calibrate / evaluate / audit
├── manifests/                     versioned image-to-lesion, fold and partition files
├── results/                       per-image predictions + metrics with λ̂ per seed and tercile
├── logs/                          training and calibration logs for 3 seeds × configs
├── checkpoints/                   checkpoint metadata JSONs (weights follow on acceptance)
├── restricted_audit/              non-identifying audit records for the ISIC 2024 cohort
├── docs/                          reproduction and calibration notes
├── tests/                         unit tests for consensus, contour, calibration, quadtree
└── figures_source/                scripts that regenerate Figures 3–7 from results CSVs
```

---

## Quickstart

### 1. Install

```bash
conda create -n ambipatch python=3.10 -y
conda activate ambipatch
pip install -r requirements.txt
```

CUDA 12.1, PyTorch 2.3, timm 0.9.16, numpy, pandas, scipy, scikit-learn,
albumentations, pyyaml, einops. Tested on NVIDIA A100 80 GB.

### 2. Prepare data

```bash
python scripts/prepare_datasets.py \
    --ima-root  /data/IMA_plus_plus \
    --ham-root  /data/HAM10000 \
    --isic17-root /data/ISIC2017 \
    --isic18-root /data/ISIC2018 \
    --ph2-root  /data/PH2 \
    --out       /data/ambipatch_cache
```

This resolves lesion identifiers, writes a 512×512 cache, and reproduces the
manifests under `manifests/`. Perceptual-hash screening (threshold 6) flags 47
test images across IMA++, ISIC 2017, ISIC 2018, and PH2 (`manifests/perceptual_hash_flagged.csv`).

### 3. Train AmbiPatch (three seeds)

```bash
for SEED in 1234 5678 9012; do
    python scripts/train.py --config configs/ambipatch_b1024.yaml --seed $SEED
done
```

Each seed runs three stages (multi-rater → +single-rater → calibration freeze)
for 100 epochs per stage. Expected IMA++ test BIoU: 69.9 ± 0.5.

### 4. Calibrate the band

```bash
python scripts/calibrate.py \
    --ckpt-pattern "checkpoints/ambipatch_b1024_seed*.pt" \
    --cal-manifest manifests/ima_plus_plus_v1.0/cal.csv \
    --alpha 0.10 \
    --out results/calibration_thresholds.csv
```

Fitted thresholds for the three seeds: λ̂ = 0.49, 0.47, 0.50. Per contrast
tercile (low / mid / high): λ̂_k = 0.52 / 0.48 / 0.44 (see
`results/per_tercile_thresholds.csv`).

### 5. Evaluate

```bash
python scripts/evaluate.py \
    --config configs/ambipatch_b1024.yaml \
    --split test \
    --out-dir results/
```

Writes per-image predictions and seed-averaged metrics for each of IMA++,
ISIC 2017, ISIC 2018, PH2, and the ISIC 2024 subsample.

### 6. Classifier downstream task

```bash
python scripts/train_classifier.py \
    --features panderm \
    --descriptors band \
    --cohort ham10000 \
    --out results/classifier_splits.csv
```
.

---

## Reproducing the paper's headline numbers

| Metric                                         | Expected | Source file                                    |
| ---------------------------------------------- | -------: | ---------------------------------------------- |
| IMA++ BIoU, AmbiPatch at B = 1,024             |     69.9 | `results/per_image_predictions/ambipatch_b1024_seed*.csv` |
| Δ BIoU vs uniform 16-px grid                   |     +5.1 | `results/ablations/table5_ablations.csv`       |
| Pooled band miss at α = 0.10                   |    0.093 | `results/band_coverage.csv`                    |
| Pooled band area / lesion area at α = 0.10     |     0.39 | `results/band_coverage.csv`                    |
| STAPLE consensus rerun, pooled miss            |    0.091 | `results/staple_rerun.csv`                     |
| Top-decile patches, rater-SD-above-0.3 fraction| 78.4%    | `results/qualitative_analysis.csv`             |
| ISIC 2024 pAUC gain from band descriptors      | +0.011   | `results/classifier_pAUC.csv`                  |


---

## Data

- **IMA++** release v1.0 (Sharma et al., 2026) — 2,394 multi-rater images with
  2/3/4/5 masks in 2,130/209/51/4 cases. Partition counts per mask count are in
  `manifests/ima_plus_plus_v1.0/annotation_counts.csv`.
- **HAM10000** — 10,015 images, split by `lesion_id` to keep repeated captures
  together.
- **ISIC 2017** Task 1 and **PH2** — external test only.
- **ISIC 2018** Task 1 — 80/10/10 lesion-disjoint split (test masks not public).
- **ISIC 2024 SLICE-3D** — 80,212 restricted TBP crops obtained under
  ISIC-DUA-2026-0147 (primary lesion per imaged case, 1,088 patients at 20
  sites; 393 malignant including 340 melanoma; 79,819 benign, 826 of which
  biopsied). Cannot be redistributed; see `restricted_audit/`.

Lesion-level de-duplication and a perceptual-hash sweep (distance ≤ 6) catch
the 47 flagged images in `manifests/perceptual_hash_flagged.csv`.

---


## Citation

If you use this code or the IMA++ ambiguity-guided band, please cite:

```bibtex
@article{sharma2026ambipatch,
    title   = {Where Experts Disagree: Ambiguity-Guided Adaptive Patching
               with Conformal Boundary Bands for Skin Lesion Segmentation},
    author  = {Sharma, Ruchi and Sandhu, Archana},
    journal = {International Journal of Intelligent Engineering and Systems},
    year    = {2026},
    note    = {Paper ID 20268232}
}
```

---

## License

Apache 2.0 — see [`LICENSE`](LICENSE). The IMA++, HAM10000, ISIC 2017, ISIC
2018, PH2 and ISIC 2024 datasets carry their own licenses; please consult the
ISIC Archive and PH2 project pages before use.

