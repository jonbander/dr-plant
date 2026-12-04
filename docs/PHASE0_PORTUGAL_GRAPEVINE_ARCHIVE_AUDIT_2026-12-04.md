# Portugal Grapevine Archive Audit — 2026-12-04

## Status

**Archive integrity verified; duplicate review proposals documented; training remains NO-GO.** This report is not a signed Phase 0 evidence bundle and does not authorize training or expert-confirmed labels.

## Archive inventory

- Zenodo record: https://zenodo.org/records/17343474
- Archive: `Resized 1024 × 1024.zip`
- Expected and observed images: 5,267
- Non-image archive members: 0
- Unreadable images: 0
- Publisher MD5: `5bbf77c467d471480c36c79f8b8cdf9d` (verified)
- SHA-256: `8f2c562399ccf7c4f7486a15acfca543c5475f2c14e3044767fea0992032a40d`
- Uncompressed size: 769,824,436 bytes
- Labels/counts:
  - Downy Mildew: 1,006
  - Erineum Mite: 1,013
  - Esca Complex: 1,000
  - Healthy: 1,122
  - Powdery Mildew: 1,126

## Near-duplicate review leads

Audit produced 11 pHash candidate pairs (Hamming distance ≤ 4): 10 pixel-identical pairs and one near-duplicate pair (distance 4). Nine pixel-identical pairs are within the same label. One pixel-identical pair has a cross-label conflict (Erineum Mite vs Healthy). The remaining near-duplicate pair is within Downy Mildew.

Recommended conservative handling (proposal, not signed adjudication):
1. For the nine same-label pixel-identical pairs, retain one canonical image per pair and exclude its exact duplicate from the training split.
2. Exclude both members of the cross-label pixel-identical pair from any supervised train/evaluation split until the conflicting label is resolved by documented expert review.
3. Keep the distance-4 Downy Mildew pair in a common split group; if provenance cannot establish biological independence, retain only one image in training.
4. Preserve original source files and hashes; do not delete source archive members.

The audit contact sheet and CSV are available as the GitHub Actions artifact:
https://github.com/jonbander/dr-plant/actions/runs/47269009065/artifacts/15810702062

## Remaining Phase 0 blockers

- No project-approved Ed25519 public trust key in the configured gate path.
- No signed dataset profile/delivery manifest/split manifest/evidence package.
- No validated biological group/site/session identity evidence for split isolation.
- Duplicate review proposals above are not signed resolutions.
- Publisher class names alone do not qualify as expert-confirmed labels.
- Cross-dataset duplicate checks against the project's other datasets and Drive assets remain outstanding.

**Conclusion:** Integrity audit is a meaningful completed step, but this dataset is not yet authorized for training. Do not enable production inference or claim field validation based on this audit.
