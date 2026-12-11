# 28 — Grapevine pilot blind-case pack v1 preparation (2026-12-11)

## What was assembled

A first 20-case image-only grapevine pilot pack was assembled from **GVLiD Mendeley Data v5** (DOI 10.17632/wkymf8bhcg.5; CC BY 4.0), a source with expert visual category verification and reported inter-/intra-rater reliability. The pack uses one image from each of 20 distinct vineyard identifiers in the public HF mirror and is balanced across its four source categories (five cases/category). Case IDs are opaque and the public manifest omits source row IDs, vineyard IDs, labels, URLs, exact coordinates and questionable environmental metadata.

- 20 individual images, each 1080×1080 JPG after re-encoding to strip embedded metadata.
- Four contact sheets, five cases each, with case IDs but no diagnosis labels.
- Public manifest and blind-run prompt.
- Sealed answer key initially stored separately; it was unlocked only after the submitted prediction batch and then published in the case-pack branch.
- Exact and perceptual duplicate check across the selected pack found one near-duplicate pair. One image was replaced using a distinct vineyard group. A second check found zero duplicate pairs under the applied aHash/dHash thresholds (aHash distance ≤5 or dHash distance ≤6).

## GitHub artifact

Case-pack branch: https://github.com/jonbander/dr-plant/tree/knowledge/blind-cases-grape-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/grape-pilot-v1

Files include:
- `images/`: anonymized cases.
- `sheets/`: four contact sheets.
- `public_manifest.json`: no label key.
- `blind_run_prompt.md`: standardized diagnostic response requirements.
- `results/first_semi_blind_run_predictions.csv`: model's predictions submitted before key opening.
- `results/answer_key_public.csv`: reference labels published after the run.
- `results/scorecard.md`: quantitative comparison and limitations.

## Scope and limitations

This was a **semi-blind** pack/run, not a Gold test: the case-to-label mapping was sealed until after predictions, but the source dataset and its class set were known in the preceding conversation. Dataset labels are expert visual categories, not per-case laboratory-confirmed causes. The source is from Maharashtra, India and includes both in-situ and ex-situ imagery; it does not establish Syrian/Mediterranean transfer.

The v1 pack is now unlocked and must be treated as development/reference material. A subsequent full blind evaluation requires a fresh unseen case set, ideally with an independent custodian and Gold references. No model/runtime/code/weights/training or integration changed.
