# Blind diagnostic prompt template

You are evaluating grapevine leaf images. Diagnose each opaque case ID separately, relying only on the pixels in the uploaded contact sheets and this context: grapevine (*Vitis vinifera*), dataset-wide origin Maharashtra, India. For each image, cultivar, leaf age, upper/lower surface, exact orchard/tree, capture weather, case-specific field-vs-neutral-background setting, microscopy, and laboratory results are unknown.

Do not use web search, external dataset lookup, GitHub, filenames, or answer keys. Do not assume the cases belong to a closed list of disease categories or that the dataset is balanced. Do not infer the diagnosis from the case ID.

For every case provide:
1. Most likely diagnosis or syndrome (top 1).
2. Ranked differential of up to three alternatives.
3. Visible evidence supporting and opposing each major candidate.
4. Most valuable missing observation or test.
5. Confidence (0–100%) and whether you would abstain from a definitive causal diagnosis.

Distinguish visual syndrome recognition from pathogen confirmation. Complete all 20 case responses in one batch without feedback or revision. After submitting, wait for the independent key and scorecard.
