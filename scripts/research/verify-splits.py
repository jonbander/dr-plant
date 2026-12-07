#!/usr/bin/env python3
"""Fail-closed split verifier for Dr.Plant research datasets.

Checks exact image hashes, declared biological grouping, optional site/source
independence, and split disjointness. Passing verifies only supplied metadata;
it cannot prove that IDs are truthful or that labels are correct.
"""
import argparse, csv, json, re, sys
from collections import defaultdict
from pathlib import Path

BIOLOGICAL = ("plant_id", "vine_id", "tree_id", "farm_id", "orchard_id", "site_id", "session_id")

def read_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV has no header")
        return reader.fieldnames, list(reader)

def verify(path, group_col, split_col="split", hash_col="sha256",
           source_col=None, independent_cols=(), require_biological=True):
    fields, rows = read_rows(Path(path))
    errors, warnings = [], []
    for col in (group_col, split_col, hash_col):
        if col not in fields: errors.append(f"missing required column: {col}")
    if source_col and source_col not in fields: errors.append(f"missing source column: {source_col}")
    for col in independent_cols:
        if col not in fields: errors.append(f"missing independence column: {col}")
    if errors: return {"status":"FAIL","rows":len(rows),"errors":errors,"warnings":warnings}
    if not rows: return {"status":"FAIL","rows":0,"errors":["manifest is empty"],"warnings":[]}

    split_values=set()
    group_splits=defaultdict(set); hash_splits=defaultdict(set); source_splits=defaultdict(set)
    independent_splits={c:defaultdict(set) for c in independent_cols}
    missing_bio=defaultdict(int)
    seen_hash_rows=defaultdict(list)
    for n,row in enumerate(rows, start=2):
        split=(row.get(split_col) or "").strip()
        group=(row.get(group_col) or "").strip()
        digest=(row.get(hash_col) or "").strip().lower()
        if not split: errors.append(f"row {n}: empty {split_col}")
        else: split_values.add(split)
        if not group: errors.append(f"row {n}: empty {group_col}")
        else: group_splits[group].add(split)
        if not re.fullmatch(r"[0-9a-f]{64}",digest):
            errors.append(f"row {n}: invalid/empty SHA-256")
        else:
            hash_splits[digest].add(split); seen_hash_rows[digest].append(n)
        if source_col:
            source=(row.get(source_col) or "").strip()
            if not source: errors.append(f"row {n}: empty {source_col}")
            else: source_splits[source].add(split)
        for col in independent_cols:
            value=(row.get(col) or "").strip()
            if not value:
                missing_bio[col]+=1
            else:
                independent_splits[col][value].add(split)

    group_leaks={k:sorted(v) for k,v in group_splits.items() if len(v)>1}
    hash_leaks={k:sorted(v) for k,v in hash_splits.items() if len(v)>1}
    source_leaks={k:sorted(v) for k,v in source_splits.items() if len(v)>1}
    independent_leaks={c:{k:sorted(v) for k,v in values.items() if len(v)>1}
                       for c,values in independent_splits.items()}
    if group_leaks: errors.append(f"{len(group_leaks)} {group_col} values occur in multiple splits")
    if hash_leaks: errors.append(f"{len(hash_leaks)} exact SHA-256 values occur in multiple splits")
    if source_leaks: errors.append(f"{len(source_leaks)} {source_col} values occur in multiple splits")
    for col,leaks in independent_leaks.items():
        if leaks: errors.append(f"{len(leaks)} {col} values occur in multiple splits")
    if require_biological:
        absent=[c for c in independent_cols if missing_bio[c]]
        if not independent_cols:
            errors.append("no biological independence columns supplied; use --independent-cols")
        elif absent:
            errors.append("missing biological IDs: "+", ".join(f"{c}={missing_bio[c]}" for c in absent))
    if len(split_values)<2: errors.append("fewer than two split partitions present")
    return {
      "schema_version":"drplant-split-audit/1.0",
      "status":"PASS" if not errors else "FAIL",
      "manifest":str(path),"rows":len(rows),"splits":{s:sum(1 for r in rows if (r.get(split_col) or "").strip()==s) for s in sorted(split_values)},
      "group_column":group_col,"exact_hash_column":hash_col,"source_column":source_col,
      "independence_columns":list(independent_cols),
      "missing_biological_ids":dict(missing_bio),
      "group_leaks":group_leaks,"sha256_leaks":hash_leaks,"source_leaks":source_leaks,
      "independence_leaks":independent_leaks,"errors":errors,"warnings":warnings,
      "interpretation":"PASS means only that supplied IDs/hashes are disjoint. It does not verify the truth of IDs, dataset provenance, labels, licensing, expert review, or field representativeness."
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("--group-col",required=True)
    p.add_argument("--split-col",default="split")
    p.add_argument("--hash-col",default="sha256")
    p.add_argument("--source-col")
    p.add_argument("--independent-cols",default="",help="Comma-separated biological IDs, e.g. vine_id,farm_id,site_id,session_id")
    p.add_argument("--allow-missing-biological-ids",action="store_true",help="Diagnostic only; report does not qualify as field-independent.")
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    cols=tuple(x.strip() for x in a.independent_cols.split(",") if x.strip())
    report=verify(a.manifest,a.group_col,a.split_col,a.hash_col,a.source_col,cols,not a.allow_missing_biological_ids)
    rendered=json.dumps(report,ensure_ascii=False,indent=2)
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(rendered+"\n",encoding="utf-8")
    print(rendered)
    raise SystemExit(0 if report["status"]=="PASS" else 2)
if __name__=="__main__": main()
