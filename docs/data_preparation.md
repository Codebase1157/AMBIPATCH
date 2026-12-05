# Data preparation

## Required raw data

| Dataset        | Release        | Where to obtain                                 |
| -------------- | -------------- | ----------------------------------------------- |
| IMA++          | v1.0 (2026)    | request from the authors of reference [10]      |
| HAM10000       | current public | ISIC Archive                                    |
| ISIC 2017      | Task 1         | ISIC Archive                                    |
| ISIC 2018      | Task 1         | ISIC Archive                                    |
| PH2            | current public | ADDI project page                               |
| ISIC 2024 TBP  | 2024.1.0       | ISIC Archive under ISIC-DUA-2026-0147 (restricted) |

The five public datasets can be fetched directly; the 2024 TBP crops require
an executed DUA. We cannot redistribute them; see `restricted_audit/`.

## Manifests

Lesion- and patient-disjoint splits are frozen into
`manifests/ima_plus_plus_v1.0/`, `manifests/ham10000/`, `manifests/isic2018/`,
`manifests/isic2017_test.csv` and `manifests/ph2_test.csv`. The IMA++ release
version (v1.0) and the per-partition mask-count breakdown are in
`manifests/ima_plus_plus_v1.0/annotation_counts.csv`.

A perceptual-hash sweep over all test images flags 47 potentially leaky
images at distance ≤ 6; see `manifests/perceptual_hash_flagged.csv` and the
strict-subset analysis in Section 5.3 (244 IMA++ images after exclusion).

## One-shot prep

```bash
python scripts/prepare_datasets.py \
    --ima-root  /data/IMA_plus_plus \
    --ham-root  /data/HAM10000 \
    --isic17-root /data/ISIC2017 \
    --isic18-root /data/ISIC2018 \
    --ph2-root  /data/PH2 \
    --out       /data/ambipatch_cache
```

Writes a 512×512 cache, the majority-vote consensus and its 4-connected
contour, and a `cache_integrity.json` with SHA-256 digests. Takes ~2 h on
a 16-core machine with an SSD.
