#!/usr/bin/env python3
"""Audit the public Hugging Face Parquet mirror of GVLiD Mendeley V5.
Requires pyarrow and Pillow. This is a source audit only; it does not train models.
"""
import argparse, collections, csv, glob, hashlib, io, json, os
from PIL import Image
import pyarrow.parquet as pq

LABELS = {0: "black_rot", 1: "esca", 2: "healthy", 3: "leaf_blight"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Glob for Parquet shards")
    ap.add_argument("--out", required=True, help="Output directory")
    args = ap.parse_args()
    files = sorted(glob.glob(args.input))
    if not files:
        raise SystemExit("No Parquet files matched --input")
    os.makedirs(args.out, exist_ok=True)
    rows, hashes = [], collections.defaultdict(list)
    class_rows, class_hashes = collections.Counter(), collections.defaultdict(set)
    mismatch, bad = [], []
    vineyard_classes = collections.defaultdict(collections.Counter)
    vineyard_coords = collections.defaultdict(set)
    capture_times, lighting, weather = collections.Counter(), collections.Counter(), collections.Counter()
    missing = collections.Counter(); dims = collections.Counter()
    for path in files:
        pf = pq.ParquetFile(path)
        for batch in pf.iter_batches(batch_size=64):
            for r in batch.to_pylist():
                im = r.get("image") or {}; raw = im.get("bytes"); name = im.get("path") or ""
                label = LABELS.get(r.get("label"), f"unknown_{r.get('label')}")
                meta_label = r.get("disease_type_metadata")
                if str(meta_label).strip().lower().replace(" ", "_") != label:
                    mismatch.append({"path": name, "folder_label": label, "metadata_label": meta_label})
                if not raw:
                    bad.append({"path": name, "reason": "missing image bytes"}); continue
                sha = hashlib.sha256(raw).hexdigest()
                try:
                    image = Image.open(io.BytesIO(raw)); image.verify()
                    image = Image.open(io.BytesIO(raw)); dims[str(image.size)] += 1
                except Exception as exc:
                    bad.append({"path": name, "reason": str(exc)})
                vineyard = r.get("vineyard")
                hashes[sha].append({"path": name, "label": label, "vineyard": vineyard})
                class_rows[label] += 1; class_hashes[label].add(sha)
                vineyard_classes[vineyard][label] += 1
                if r.get("latitude") is not None and r.get("longitude") is not None:
                    vineyard_coords[vineyard].add((r["latitude"], r["longitude"]))
                capture_times[str(r.get("capture_time"))] += 1
                lighting[str(r.get("lighting"))] += 1; weather[str(r.get("weather"))] += 1
                for key in ("vineyard", "latitude", "longitude", "capture_time", "lighting", "weather"):
                    if r.get(key) is None or r.get(key) == "": missing[key] += 1
                rows.append({"path": name, "sha256": sha, "label": label, "metadata_label": meta_label,
                             "vineyard": vineyard, "capture_time": r.get("capture_time"),
                             "lighting": r.get("lighting"), "weather": r.get("weather"), "bytes": len(raw)})
    duplicate_groups = {h: v for h, v in hashes.items() if len(v) > 1}
    cross_label = {h: v for h, v in duplicate_groups.items() if len({x["label"] for x in v}) > 1}
    cross_vineyard = {h: v for h, v in duplicate_groups.items() if len({x["vineyard"] for x in v}) > 1}
    class_summary = {k: {"rows": class_rows[k], "unique_sha256": len(class_hashes[k]),
                         "duplicate_rows": sum(1 for row in rows if row["label"] == k and len(hashes[row["sha256"]]) > 1)}
                     for k in sorted(class_rows)}
    report = {
        "dataset": "GVLiD Mendeley V5 mirrored as Hugging Face Project-AgML/gvlid_grapevine_leaf_disease",
        "source": "https://data.mendeley.com/datasets/wkymf8bhcg/5",
        "mirror": "https://huggingface.co/datasets/Project-AgML/gvlid_grapevine_leaf_disease",
        "license_claim": "CC BY 4.0 (Mendeley/HF dataset cards; attribution required)",
        "parquet_shards": len(files), "images": len(rows), "unique_sha256": len(hashes),
        "class_summary": class_summary, "exact_duplicate_groups": len(duplicate_groups),
        "exact_duplicate_extra_copies": sum(len(v)-1 for v in duplicate_groups.values()),
        "exact_duplicate_groups_cross_vineyard_ids": len(cross_vineyard),
        "exact_duplicate_groups_cross_labels": len(cross_label),
        "cross_label_duplicate_examples": list(cross_label.values()),
        "metadata_label_mismatch_rows": len(mismatch), "metadata_label_mismatch_examples": mismatch[:25],
        "vineyard_ids_in_mirror": len(vineyard_classes),
        "vineyard_class_counts": {k: dict(v) for k, v in sorted(vineyard_classes.items())},
        "coordinate_variants_per_vineyard": {k: len(v) for k, v in sorted(vineyard_coords.items())},
        "capture_time_unique": len(capture_times),
        "capture_dates": sorted({x.split("T")[0] for x in capture_times if x not in ("None", "")}),
        "lighting_counts": dict(lighting), "weather_counts": dict(weather),
        "dimensions": dict(dims), "missing_fields": dict(missing), "bad_images": bad,
        "limitations": [
            "The paper reports 34 vineyards and a July-November 2023 collection period; the HF mirror exposes 28 vineyard IDs and only 2023-06-15 timestamps.",
            "Metadata disease_type_metadata disagrees with the class label for many rows; folder/class label was retained as the mirror label, not silently reconciled.",
            "Exact duplicate image bytes recur under different vineyard IDs, so vineyard IDs cannot be trusted for a group-disjoint split without source-level reconciliation.",
            "Two exact-image groups cross class labels and require quarantine/manual expert review.",
            "No pHash/near-duplicate audit or overlap against every other Dr.Plant grape source is included in this audit.",
            "This source audit does not independently verify the paper's expert annotation claims or establish Syrian/Mediterranean field validity."
        ],
        "decision": "NO_GO_FOR_NEW_TRAINING_OR_VINEYARD_DISJOINT_EVALUATION_PENDING_SOURCE_RECONCILIATION_AND_MANUAL_REVIEW"
    }
    with open(os.path.join(args.out, "gvlid-v5-audit.json"), "w") as f: json.dump(report, f, indent=2)
    with open(os.path.join(args.out, "gvlid-v5-manifest.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(args.out, "gvlid-v5-exact-duplicate-groups.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["sha256", "path", "folder_label", "vineyard_id", "cross_label_group", "cross_vineyard_group"])
        for h, group in sorted(duplicate_groups.items()):
            for item in group:
                w.writerow([h, item["path"], item["label"], item["vineyard"], h in cross_label, h in cross_vineyard])
    print(json.dumps({k:v for k,v in report.items() if k not in ("vineyard_class_counts", "metadata_label_mismatch_examples", "cross_label_duplicate_examples")}, indent=2))

if __name__ == "__main__": main()