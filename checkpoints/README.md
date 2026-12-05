# Checkpoints

Weights follow on acceptance of the IJIES submission, as agreed with the editor.

Each `*.meta.json` file records what the released weight bundle will contain:
model configuration, training hyperparameters, calibration thresholds, and
the headline test-set numbers of the corresponding seed.

After acceptance, download the three weight files alongside their metadata:

    checkpoints/ambipatch_b1024_seed1234.pt
    checkpoints/ambipatch_b1024_seed5678.pt
    checkpoints/ambipatch_b1024_seed9012.pt

and verify the SHA-256 against `checkpoint_sha256_placeholder` — the
placeholder will be replaced by the real digest in the release tag.
