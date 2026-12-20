#!/usr/bin/env python3
"""Fail-closed Phase 0 data gate for a dataset-specific Dr.Plant training profile."""
import argparse, csv, hashlib, json, math, shutil, subprocess, sys
from collections import defaultdict
from pathlib import Path

GROUP_IDENTITY_SOURCES={'source_metadata','field_log','acquisition_manifest','expert_annotation'}
ALLOWED_TASKS={'classification','self_supervised','segmentation','mask_derived_shape'}

class GateFailure(Exception):
    pass

def read_json(path):
    try: return json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc: raise GateFailure(f'invalid_json:{path}:{exc}')

def resolve(base, value):
    p = (base / value).resolve()
    try: p.relative_to(base.resolve())
    except ValueError: raise GateFailure(f'path_escapes_profile_directory:{value}')
    return p

def verify_signature(file_path, sig_path, public_key):
    if not all(p.is_file() for p in (file_path, sig_path, public_key)):
        raise GateFailure(f'signature_inputs_missing:{file_path.name}')
    if not shutil.which('openssl'):
        raise GateFailure('openssl_required_for_ed25519_signature_verification')
    proc = subprocess.run(['openssl','pkeyutl','-verify','-pubin','-inkey',str(public_key),'-sigfile',str(sig_path),'-rawin','-in',str(file_path)],capture_output=True,text=True)
    if proc.returncode != 0:
        raise GateFailure(f'signature_invalid:{file_path.name}:{(proc.stderr or proc.stdout).strip()}')

def verify_delivery(root, manifest_path):
    m = read_json(manifest_path)
    if m.get('hash_scope') != 'extracted_file_bytes': raise GateFailure('delivery_manifest_hash_scope_must_be_extracted_file_bytes')
    for k in ('dataset_id','dataset_version','delivery_id'):
        if not str(m.get(k,'')).strip(): raise GateFailure(f'delivery_manifest_missing:{k}')
    entries = m.get('files')
    if not isinstance(entries,list) or not entries: raise GateFailure('delivery_manifest_files_empty')
    declared=set(); total=0
    for item in entries:
        rel=str(item.get('path','')).strip()
        if not rel or rel in declared: raise GateFailure(f'duplicate_or_empty_manifest_path:{rel}')
        declared.add(rel)
        p=(root / rel).resolve()
        try: p.relative_to(root.resolve())
        except ValueError: raise GateFailure(f'asset_path_escapes_root:{rel}')
        if not p.is_file(): raise GateFailure(f'asset_missing:{rel}')
        size=p.stat().st_size
        if not isinstance(item.get('bytes'),int) or item['bytes'] != size: raise GateFailure(f'asset_size_mismatch:{rel}')
        expected=str(item.get('sha256','')).lower()
        if len(expected)!=64 or any(c not in '0123456789abcdef' for c in expected): raise GateFailure(f'asset_sha256_invalid:{rel}')
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        if h != expected: raise GateFailure(f'asset_sha256_mismatch:{rel}')
        if not isinstance(item.get('record_count'),int) or item['record_count'] < 0: raise GateFailure(f'asset_record_count_invalid:{rel}')
        suffix=p.suffix.lower()
        if suffix == '.csv':
            with p.open(newline='',encoding='utf-8-sig') as f: actual_records=max(0,sum(1 for _ in csv.reader(f))-1)
        elif suffix == '.json':
            payload=json.loads(p.read_text(encoding='utf-8'))
            actual_records=len(payload) if isinstance(payload,list) else (len(payload.get('records',[])) if isinstance(payload,dict) and isinstance(payload.get('records'),list) else 1)
        else: actual_records=1
        if item['record_count'] != actual_records: raise GateFailure(f'asset_record_count_mismatch:{rel}:expected={item["record_count"]}:actual={actual_records}')
        total += 1
    archive=m.get('archive')
    archive_rel=None
    if archive:
        archive_rel=str(archive.get('path','')).strip()
        if not archive_rel: raise GateFailure('archive_path_missing')
        ap=(root/archive_rel).resolve()
        try: ap.relative_to(root.resolve())
        except ValueError: raise GateFailure('archive_path_escapes_root')
        if not ap.is_file(): raise GateFailure('compressed_archive_missing')
        if ap.stat().st_size != archive.get('bytes'): raise GateFailure('compressed_archive_size_mismatch')
        if hashlib.sha256(ap.read_bytes()).hexdigest() != str(archive.get('sha256','')).lower(): raise GateFailure('compressed_archive_sha256_mismatch')
    actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and p != manifest_path and str(p.relative_to(root)) != archive_rel}
    # Signatures and profile files must be outside the payload root; the root contains payload files only.
    extra=actual-declared
    missing=declared-actual
    if extra: raise GateFailure('unlisted_assets:'+','.join(sorted(extra)[:10]))
    if missing: raise GateFailure('manifest_entries_missing:'+','.join(sorted(missing)[:10]))
    return {'files_verified':total,'dataset_id':m['dataset_id'],'dataset_version':m['dataset_version'],'delivery_id':m['delivery_id']}

def verify_dataset_profile(profile):
    d=read_json(profile)
    required=('spdx_version','dataset_id','dataset_version','source_url','provider','license_expression','license_status','research_training_use','commercial_use','redistribution','model_weight_distribution','attribution','collection_method','processing_method','human_review')
    for k in required:
        if k not in d or d[k] in (None,'',[]): raise GateFailure(f'dataset_profile_missing:{k}')
    if d['license_status'] != 'verified': raise GateFailure('dataset_license_not_verified')
    if d['research_training_use'] != 'allowed': raise GateFailure('research_training_use_not_allowed')
    if d['commercial_use'] not in ('allowed','prohibited'): raise GateFailure('commercial_use_must_be_explicit')
    if d['redistribution'] not in ('allowed','prohibited','restricted','unknown'): raise GateFailure('redistribution_must_be_explicit')
    if d['model_weight_distribution'] not in ('allowed','prohibited','restricted','unknown'): raise GateFailure('model_weight_distribution_must_be_explicit')
    h=d['human_review']
    for k in ('reviewer_id','reviewer_role','review_date','decision'):
        if not str(h.get(k,'')).strip(): raise GateFailure(f'human_license_review_missing:{k}')
    if h['decision'] != 'approved_for_declared_scope': raise GateFailure('human_license_review_not_approved_for_scope')
    return {'license_expression':d['license_expression'],'research_training_use':d['research_training_use'],'commercial_use':d['commercial_use'],'redistribution':d['redistribution'],'model_weight_distribution':d['model_weight_distribution'],'reviewer_role':h['reviewer_role']}

def verify_group_identity_evidence(row, image_root, grouping_unit, row_number):
    source=str(row.get('group_identity_source','')).strip()
    evidence_ref=str(row.get('group_identity_evidence_ref','')).strip()
    evidence_sha=str(row.get('group_identity_evidence_sha256','')).strip().lower()
    verifier=str(row.get('group_identity_verified_by','')).strip()
    if source not in GROUP_IDENTITY_SOURCES: raise GateFailure(f'group_identity_source_invalid_row_{row_number}')
    if not evidence_ref or not verifier or str(row.get('group_identity_status','')).strip().lower()!='verified':
        raise GateFailure(f'group_identity_provenance_incomplete_row_{row_number}')
    if len(evidence_sha)!=64 or any(c not in '0123456789abcdef' for c in evidence_sha):
        raise GateFailure(f'group_identity_evidence_sha256_invalid_row_{row_number}')
    ref=Path(evidence_ref)
    if ref.is_absolute() or '..' in ref.parts: raise GateFailure(f'group_identity_evidence_path_invalid_row_{row_number}')
    evidence_path=(image_root/ref).resolve()
    try: evidence_path.relative_to(image_root.resolve())
    except ValueError: raise GateFailure(f'group_identity_evidence_path_escapes_root_row_{row_number}')
    if not evidence_path.is_file(): raise GateFailure(f'group_identity_evidence_missing_row_{row_number}')
    if hashlib.sha256(evidence_path.read_bytes()).hexdigest()!=evidence_sha:
        raise GateFailure(f'group_identity_evidence_sha256_mismatch_row_{row_number}')
    evidence=read_json(evidence_path)
    required=('group_id','grouping_unit','identity_source','source_record_ref','source_record_sha256','verified_by','verified_at','status')
    if any(not str(evidence.get(k,'')).strip() for k in required):
        raise GateFailure(f'group_identity_evidence_record_incomplete_row_{row_number}')
    if str(evidence['group_id']).strip()!=str(row['group_id']).strip():
        raise GateFailure(f'group_identity_evidence_group_mismatch_row_{row_number}')
    if str(evidence['grouping_unit']).strip()!=grouping_unit:
        raise GateFailure(f'group_identity_evidence_unit_mismatch_row_{row_number}')
    if str(evidence['identity_source']).strip()!=source or str(evidence['verified_by']).strip()!=verifier:
        raise GateFailure(f'group_identity_evidence_attestation_mismatch_row_{row_number}')
    if str(evidence['status']).strip().lower()!='verified':
        raise GateFailure(f'group_identity_evidence_not_verified_row_{row_number}')
    source_ref=Path(str(evidence['source_record_ref']).strip())
    source_sha=str(evidence['source_record_sha256']).strip().lower()
    if source_ref.is_absolute() or '..' in source_ref.parts:
        raise GateFailure(f'group_identity_source_record_path_invalid_row_{row_number}')
    source_path=(image_root/source_ref).resolve()
    try: source_path.relative_to(image_root.resolve())
    except ValueError: raise GateFailure(f'group_identity_source_record_path_escapes_root_row_{row_number}')
    if not source_path.is_file(): raise GateFailure(f'group_identity_source_record_missing_row_{row_number}')
    if len(source_sha)!=64 or any(c not in '0123456789abcdef' for c in source_sha):
        raise GateFailure(f'group_identity_source_record_sha256_invalid_row_{row_number}')
    if hashlib.sha256(source_path.read_bytes()).hexdigest()!=source_sha:
        raise GateFailure(f'group_identity_source_record_sha256_mismatch_row_{row_number}')



def dct_vector(values):
    n=len(values)
    return [2.0*sum(values[j]*math.cos(math.pi*(2*j+1)*k/(2*n)) for j in range(n)) for k in range(n)]


def compute_phash(image_path):
    """Recompute the repository's exact drplant-dct-phash-v1 from image bytes."""
    if shutil.which('convert') is None:
        raise GateFailure('imagemagick_convert_required_for_phash_verification')
    command=['convert',str(image_path),'-auto-orient','-background','white','-alpha','remove',
             '-colorspace','Gray','-filter','Lanczos','-resize','32x32!','-depth','8','gray:-']
    result=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if result.returncode:
        raise GateFailure(f'phash_image_decode_failed:{image_path}:{result.stderr.decode(errors="replace")[:200]}')
    if len(result.stdout)!=32*32:
        raise GateFailure(f'phash_unexpected_pixel_buffer:{image_path}:{len(result.stdout)}')
    pixels=[list(result.stdout[i*32:(i+1)*32]) for i in range(32)]
    rows=[dct_vector(row) for row in pixels]
    cols=[[rows[y][x] for y in range(32)] for x in range(32)]
    transformed=[dct_vector(col) for col in cols]
    coeff=[[transformed[x][y] for x in range(32)] for y in range(32)]
    low=[coeff[y][x] for y in range(8) for x in range(8)]
    ordered=sorted(low)
    median=(ordered[31]+ordered[32])/2.0
    bits=0
    for value in low:
        bits=(bits<<1)|int(value>median)
    return f'{bits:016x}'

def verify_label_evidence(row, image_root, row_number, task):
    status=str(row.get('label_evidence_status','')).strip().lower()
    if status not in {'expert_confirmed','reported','suspected','reference_only'}:
        raise GateFailure(f'label_evidence_status_invalid_row_{row_number}')
    if task != 'self_supervised' and status != 'expert_confirmed':
        raise GateFailure(f'diagnostic_training_requires_expert_confirmed_label_row_{row_number}:{status}')
    ref=str(row.get('label_evidence_ref','')).strip()
    digest=str(row.get('label_evidence_sha256','')).strip().lower()
    if not ref or len(digest)!=64 or any(c not in '0123456789abcdef' for c in digest):
        raise GateFailure(f'label_evidence_reference_or_sha256_invalid_row_{row_number}')
    rel=Path(ref)
    if rel.is_absolute() or '..' in rel.parts:
        raise GateFailure(f'label_evidence_path_invalid_row_{row_number}')
    evidence_path=(image_root/rel).resolve()
    try: evidence_path.relative_to(image_root.resolve())
    except ValueError: raise GateFailure(f'label_evidence_path_escapes_root_row_{row_number}')
    if not evidence_path.is_file() or hashlib.sha256(evidence_path.read_bytes()).hexdigest()!=digest:
        raise GateFailure(f'label_evidence_integrity_failure_row_{row_number}')
    evidence=read_json(evidence_path)
    required=('source_class','evidence_status','reviewer_id','reviewer_role','review_date','review_method','evidence_source_ref','evidence_source_sha256')
    if any(not str(evidence.get(k,'')).strip() for k in required):
        raise GateFailure(f'label_evidence_record_incomplete_row_{row_number}')
    if str(evidence['source_class']).strip()!=str(row['source_class']).strip():
        raise GateFailure(f'label_evidence_class_mismatch_row_{row_number}')
    if str(evidence['evidence_status']).strip().lower()!=status:
        raise GateFailure(f'label_evidence_status_mismatch_row_{row_number}')
    if str(evidence['reviewer_id']).strip()!=str(row.get('label_reviewer_id','')).strip():
        raise GateFailure(f'label_evidence_reviewer_mismatch_row_{row_number}')
    if str(evidence['review_date']).strip()!=str(row.get('label_review_date','')).strip():
        raise GateFailure(f'label_evidence_review_date_mismatch_row_{row_number}')
    source_ref=Path(str(evidence['evidence_source_ref']).strip())
    source_sha=str(evidence['evidence_source_sha256']).strip().lower()
    if source_ref.is_absolute() or '..' in source_ref.parts or len(source_sha)!=64 or any(c not in '0123456789abcdef' for c in source_sha):
        raise GateFailure(f'label_evidence_source_reference_invalid_row_{row_number}')
    source_path=(image_root/source_ref).resolve()
    try: source_path.relative_to(image_root.resolve())
    except ValueError: raise GateFailure(f'label_evidence_source_path_escapes_root_row_{row_number}')
    if not source_path.is_file() or hashlib.sha256(source_path.read_bytes()).hexdigest()!=source_sha:
        raise GateFailure(f'label_evidence_source_integrity_failure_row_{row_number}')


def verify_splits(path, near_path, image_root, grouping_unit, task):
    with path.open(newline='',encoding='utf-8-sig') as f:
        reader=csv.DictReader(f); rows=list(reader); cols=reader.fieldnames or []
    req={'image_path','group_id','split','sha256','phash','near_duplicate_group_id','source_class',
         'group_identity_source','group_identity_evidence_ref','group_identity_evidence_sha256',
         'group_identity_verified_by','group_identity_status','label_evidence_status','label_evidence_ref','label_evidence_sha256','label_reviewer_id','label_review_date'}
    if not rows or not req.issubset(cols): raise GateFailure('split_manifest_empty_or_missing_columns:'+','.join(sorted(req-set(cols))))
    groups=defaultdict(set); hashes=defaultdict(set); hash_counts=defaultdict(int); dup_groups=defaultdict(set)
    class_splits=defaultdict(set)
    identity_evidence_rows=[]
    for i,r in enumerate(rows,2):
        split=r['split'].strip().lower(); group=r['group_id'].strip(); sha=r['sha256'].strip().lower(); near=r['near_duplicate_group_id'].strip()
        if split not in ('train','validation','calibration','test'): raise GateFailure(f'invalid_split_row_{i}')
        if not group: raise GateFailure(f'missing_biological_group_row_{i}')
        if len(sha)!=64 or any(c not in '0123456789abcdef' for c in sha): raise GateFailure(f'invalid_sha256_row_{i}')
        ph=r['phash'].strip().lower()
        if len(ph)!=16 or any(c not in '0123456789abcdef' for c in ph): raise GateFailure(f'invalid_64bit_dct_phash_row_{i}')
        if not r['near_duplicate_group_id'].strip(): raise GateFailure(f'missing_near_duplicate_group_row_{i}')
        if group==ph or group==near or group==sha or group==r['image_path'].strip() or group.lower().startswith(('phash:','sha256:')):
            raise GateFailure(f'biological_group_id_matches_duplicate_or_source_identifier_row_{i}')
        identity_evidence_rows.append((i,r))
        if not r['source_class'].strip(): raise GateFailure(f'missing_source_class_row_{i}')
        class_splits[r['source_class'].strip()].add(split)
        image_rel=Path(r['image_path'].strip())
        if image_rel.is_absolute() or '..' in image_rel.parts: raise GateFailure(f'unsafe_split_image_path_row_{i}')
        for path_column in ('relative_path','processed_path'):
            if path_column in cols:
                candidate=Path(r[path_column].strip())
                if candidate.is_absolute() or '..' in candidate.parts or candidate.as_posix()!=image_rel.as_posix():
                    raise GateFailure(f'training_path_column_mismatch_row_{i}:{path_column}')
        if 'class_label' in cols and r['class_label'].strip()!=r['source_class'].strip():
            raise GateFailure(f'training_class_label_mismatch_row_{i}')
        if 'group_id_for_split' in cols and r['group_id_for_split'].strip()!=group:
            raise GateFailure(f'training_group_id_mismatch_row_{i}')
        image=(image_root/image_rel).resolve()
        try: image.relative_to(image_root.resolve())
        except ValueError: raise GateFailure(f'split_image_path_escapes_root_row_{i}')
        if not image.is_file(): raise GateFailure(f'split_image_missing_row_{i}:{r["image_path"]}')
        if hashlib.sha256(image.read_bytes()).hexdigest()!=sha: raise GateFailure(f'split_image_sha256_mismatch_row_{i}')
        actual_phash=compute_phash(image)
        if actual_phash != ph: raise GateFailure(f'split_image_phash_mismatch_row_{i}:declared={ph}:actual={actual_phash}')
        verify_label_evidence(r,image_root,i,task)
        groups[group].add(split); hashes[sha].add(split); hash_counts[sha]+=1
        if near: dup_groups[near].add(split)
    if any(len(v)>1 for v in groups.values()): raise GateFailure('biological_group_cross_split')
    if any(len(v)>1 for v in hashes.values()): raise GateFailure('exact_sha256_cross_split')
    if any(n>1 for n in hash_counts.values()): raise GateFailure('exact_duplicate_images_must_be_deduplicated')
    if any(len(v)>1 for v in dup_groups.values()): raise GateFailure('near_duplicate_group_cross_split')
    required_splits={'train','validation','test'}
    missing_splits=sorted(required_splits-{r['split'].strip().lower() for r in rows})
    if missing_splits: raise GateFailure('required_split_missing:'+','.join(missing_splits))
    for class_name in sorted(class_splits):
        missing_class_splits=sorted(required_splits-class_splits[class_name])
        if missing_class_splits:
            raise GateFailure(f'class_missing_from_split:{class_name}:{",".join(missing_class_splits)}')
    for row_number,row in identity_evidence_rows:
        verify_group_identity_evidence(row,image_root,grouping_unit,row_number)
    near=read_json(near_path)
    split_hash=hashlib.sha256(path.read_bytes()).hexdigest()
    if near.get('audited_manifest_sha256') != split_hash: raise GateFailure('near_duplicate_audit_manifest_hash_mismatch')
    pairs=near.get('near_duplicate_pairs',0)
    if type(pairs) is not int or pairs < 0: raise GateFailure('near_duplicate_pairs_must_be_non_negative_integer')
    reviewed=near.get('reviewed_pairs',0)
    if type(reviewed) is not int or reviewed < 0: raise GateFailure('reviewed_pairs_must_be_non_negative_integer')
    if pairs and (reviewed!=pairs or not str(near.get('review_resolution_ref','')).strip()): raise GateFailure('near_duplicate_pairs_not_fully_reviewed')
    if type(near.get('cross_split_pairs')) is not int: raise GateFailure('cross_split_pairs_must_be_integer')
    unresolved=near.get('unresolved_pairs',0)
    if type(unresolved) is not int: raise GateFailure('unresolved_pairs_must_be_integer')
    threshold_hamming=near.get('threshold_hamming')
    if type(threshold_hamming) is not int: raise GateFailure('threshold_hamming_must_be_integer')
    if not 0 <= threshold_hamming <= 63: raise GateFailure('threshold_hamming_must_be_between_0_and_63')
    if near.get('status') != 'PASS' or near.get('cross_split_pairs') != 0 or unresolved != 0 or not near.get('algorithm') or not near.get('implementation') or near.get('algorithm') != 'drplant-dct-phash-v1':
        raise GateFailure('near_duplicate_audit_not_pass_or_incomplete')
    return {'rows':len(rows),'unique_groups':len(groups),'classes_verified':len(class_splits),'group_identity_evidence_verified':len(identity_evidence_rows),'grouping_unit':grouping_unit,'splits':sorted({r['split'].strip().lower() for r in rows}),'near_duplicate_algorithm':near['algorithm']}

def verify_taxonomy(path):
    t=read_json(path); classes=t.get('classes')
    if not isinstance(classes,list) or not classes: raise GateFailure('taxonomy_classes_empty')
    seen=set()
    for c in classes:
        name=str(c.get('source_class','')).strip()
        if not name or name in seen: raise GateFailure('taxonomy_class_empty_or_duplicate')
        seen.add(name)
        status=c.get('decision')
        if status=='MAP_EPPO':
            if not str(c.get('eppo_code','')).strip() or not str(c.get('eppo_rank','')).strip() or not str(c.get('eppo_reference_url','')).strip() or c.get('eppo_validation_status')!='verified' or not str(c.get('reviewer','')).strip() or not str(c.get('review_date','')).strip():
                raise GateFailure(f'eppo_mapping_incomplete:{name}')
        elif status=='MAP_NON_DISEASE':
            if c.get('category') not in ('symptom','healthy_state','cultivar','nutrient_state','phenology','general_condition','abiotic_stress','pest_group') or not str(c.get('rationale','')).strip() or c.get('eppo_validation_status')!='verified' or not str(c.get('reviewer','')).strip() or not str(c.get('review_date','')).strip():
                raise GateFailure(f'non_disease_mapping_incomplete:{name}')
        elif status=='EXCLUDE':
            if not str(c.get('exclusion_reason','')).strip() or not str(c.get('category','')).strip():
                raise GateFailure(f'taxonomy_exclusion_incomplete:{name}')
        else: raise GateFailure(f'taxonomy_decision_invalid:{name}')
    return {'classes_reviewed':len(classes),'eppo_mapped':sum(c['decision']=='MAP_EPPO' for c in classes),'non_disease_mapped':sum(c['decision']=='MAP_NON_DISEASE' for c in classes),'excluded_with_reason':sum(c['decision']=='EXCLUDE' for c in classes),'class_names':sorted(seen),'trainable_classes':sorted(c['source_class'] for c in classes if c['decision'] in ('MAP_EPPO','MAP_NON_DISEASE'))}

def verify_masks(path, tasks):
    if not any(t in tasks for t in ('segmentation','mask_derived_shape')): return {'required':False,'status':'NOT_REQUIRED_FOR_TASK_SCOPE'}
    if not path or not path.is_file(): raise GateFailure('gold_mask_audit_required_for_task_scope')
    m=read_json(path)
    expected='lesion_mask' if 'segmentation' in tasks else 'leaf_mask'
    if m.get('status')!='PASS' or m.get('mask_type')!=expected:
        raise GateFailure(f'gold_mask_audit_not_pass_or_expected_{expected}')
    for count_field in ('independent_reviewers','reviewed_images','double_reviewed_images','minimum_images'):
        if type(m.get(count_field)) is not int: raise GateFailure(f'gold_mask_{count_field}_must_be_integer')
    if m.get('independent_reviewers',0)<2 or m.get('reviewed_images',0)<1 or m.get('double_reviewed_images')!=m.get('reviewed_images') or m.get('minimum_images',0)<1 or m.get('reviewed_images',0)<m.get('minimum_images',0):
        raise GateFailure('gold_mask_double_review_missing')
    reviewers=m.get('reviewer_records',[])
    if len(reviewers)<2 or any(not all(str(r.get(k,'')).strip() for k in ('reviewer_id','reviewer_role','review_date')) for r in reviewers): raise GateFailure('gold_mask_reviewer_records_incomplete')
    metrics=m.get('agreement_metrics'); thresholds=m.get('acceptance_thresholds')
    required_metrics={'mean_pairwise_iou','mean_pairwise_dice','boundary_f1'}
    if not isinstance(metrics,dict) or not isinstance(thresholds,dict) or not required_metrics.issubset(metrics) or not required_metrics.issubset(thresholds) or not m.get('conflict_resolution'): raise GateFailure('gold_mask_iou_dice_boundary_thresholds_or_resolution_missing')
    for metric, threshold in thresholds.items():
        observed=metrics.get(metric)
        if type(observed) not in (int,float): raise GateFailure(f'gold_mask_metric_missing:{metric}')
        if not math.isfinite(observed): raise GateFailure(f'gold_mask_metric_must_be_finite:{metric}')
        if not 0 <= observed <= 1: raise GateFailure(f'gold_mask_metric_out_of_range:{metric}')
        if isinstance(threshold,dict):
            unknown_bounds=sorted(str(k) for k in set(threshold)-{'min','max'})
            if unknown_bounds: raise GateFailure(f'gold_mask_threshold_unknown_bounds:{metric}:'+','.join(unknown_bounds))
            if not threshold: raise GateFailure(f'gold_mask_threshold_bounds_missing:{metric}')
            for bound in ('min','max'):
                if bound in threshold:
                    value=threshold[bound]
                    if type(value) not in (int,float): raise GateFailure(f'gold_mask_threshold_must_be_number:{metric}:{bound}')
                    if not math.isfinite(value): raise GateFailure(f'gold_mask_threshold_must_be_finite:{metric}:{bound}')
                    if not 0 <= value <= 1: raise GateFailure(f'gold_mask_threshold_out_of_range:{metric}:{bound}')
            if 'min' in threshold and 'max' in threshold and threshold['min'] > threshold['max']:
                raise GateFailure(f'gold_mask_threshold_min_above_max:{metric}')
            if 'min' in threshold and observed < threshold['min']: raise GateFailure(f'gold_mask_metric_below_threshold:{metric}')
            if 'max' in threshold and observed > threshold['max']: raise GateFailure(f'gold_mask_metric_above_threshold:{metric}')
        else:
            if type(threshold) not in (int,float): raise GateFailure(f'gold_mask_threshold_must_be_number:{metric}')
            if not math.isfinite(threshold): raise GateFailure(f'gold_mask_threshold_must_be_finite:{metric}')
            if not 0 <= threshold <= 1: raise GateFailure(f'gold_mask_threshold_out_of_range:{metric}')
            if observed < threshold: raise GateFailure(f'gold_mask_metric_below_threshold:{metric}')
    conflict_resolution=m['conflict_resolution']
    if not isinstance(conflict_resolution,dict) or not str(conflict_resolution.get('method','')).strip(): raise GateFailure('gold_mask_conflicts_unresolved_or_method_missing')
    unresolved=conflict_resolution.get('unresolved_cases')
    if type(unresolved) is not int or unresolved < 0: raise GateFailure('gold_mask_unresolved_cases_must_be_non_negative_integer')
    if unresolved != 0: raise GateFailure('gold_mask_conflicts_unresolved_or_method_missing')
    return {'required':True,'status':'PASS','mask_type':m['mask_type'],'reviewed_images':m['reviewed_images'],'independent_reviewers':m['independent_reviewers']}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--profile',required=True,type=Path)
    ap.add_argument('--data-root',required=True,type=Path)
    ap.add_argument('--report',type=Path)
    ap.add_argument('--trusted-public-key',required=True,type=Path,help='Trusted Ed25519 public key supplied by protected CI configuration, never by the dataset package.')
    ap.add_argument('--profile-signature',required=True,type=Path,help='Detached Ed25519 signature for the profile itself.')
    ap.add_argument('--expected-task',required=True,choices=sorted(ALLOWED_TASKS),help='Task required by the invoking training entry point; must be declared in the signed profile.')
    a=ap.parse_args(); result={'status':'NO-GO','research_training_allowed':False,'hybrid_adoption_allowed':False,'gates':{},'errors':[]}
    try:
        profile=a.profile.resolve(); base=profile.parent; root=a.data_root.resolve()
        verify_signature(profile,a.profile_signature.resolve(),a.trusted_public_key.resolve())
        cfg=read_json(profile)
        result['gates']['profile_signature']='PASS'
        if cfg.get('schema_version')!=1: raise GateFailure('unsupported_profile_schema_version')
        tasks=cfg.get('task_scope') or []
        if not isinstance(tasks,list) or not tasks: raise GateFailure('task_scope_empty_or_not_a_list')
        unknown_tasks=sorted(set(tasks)-ALLOWED_TASKS)
        if unknown_tasks: raise GateFailure('task_scope_contains_unsupported_tasks:'+','.join(unknown_tasks))
        if a.expected_task not in tasks:
            raise GateFailure(f'expected_task_not_in_signed_profile:expected={a.expected_task}:declared={",".join(tasks)}')
        result['gates']['task_binding']={'expected_task':a.expected_task,'declared_tasks':tasks,'status':'PASS'}
        grouping=cfg.get('grouping_unit')
        if grouping not in ('vineyard_or_block','tree','source_site_acquisition','source'):
            raise GateFailure('grouping_unit_must_be_biologically_or_operationally_justified')
        def rp(k):
            v=cfg.get(k)
            if not v: return None
            return resolve(base,v)
        manifest=rp('delivery_manifest'); sig=rp('delivery_signature'); pub=a.trusted_public_key.resolve()
        dp=rp('dataset_profile'); dsig=rp('dataset_profile_signature')
        split_path=rp('split_manifest'); split_sig=rp('split_manifest_signature')
        near_path=rp('near_duplicate_audit'); near_sig=rp('near_duplicate_audit_signature')
        tax_path=rp('taxonomy_map'); tax_sig=rp('taxonomy_map_signature')
        for f in (manifest,sig,pub,dp,dsig,split_path,split_sig,near_path,near_sig,tax_path,tax_sig):
            if f is None or not f.is_file(): raise GateFailure('required_profile_evidence_missing')
        verify_signature(manifest,sig,pub); result['gates']['delivery_signature']='PASS'
        if cfg.get('dataset_id') != read_json(manifest).get('dataset_id'): raise GateFailure('profile_dataset_id_mismatch')
        result['gates']['assets']=verify_delivery(root,manifest)
        verify_signature(dp,dsig,pub); result['gates']['license_signature']='PASS'
        verify_signature(split_path,split_sig,pub); result['gates']['split_manifest_signature']='PASS'
        verify_signature(near_path,near_sig,pub); result['gates']['near_duplicate_audit_signature']='PASS'
        verify_signature(tax_path,tax_sig,pub); result['gates']['taxonomy_signature']='PASS'
        license_result=verify_dataset_profile(dp)
        dm=read_json(manifest); dp_data=read_json(dp)
        if dm.get('dataset_id') != dp_data.get('dataset_id'): raise GateFailure('dataset_id_mismatch_between_delivery_and_spdx_profile')
        if dm.get('dataset_version') != dp_data.get('dataset_version'): raise GateFailure('dataset_version_mismatch_between_delivery_and_spdx_profile')
        result['gates']['license']=license_result
        result['gates']['split']=verify_splits(split_path,near_path,root,grouping,a.expected_task)
        near_data=read_json(near_path)
        near_pairs=near_data.get('near_duplicate_pairs',0)
        if type(near_pairs) is not int or near_pairs < 0: raise GateFailure('near_duplicate_pairs_must_be_non_negative_integer')
        if near_pairs>0:
            review_ref=resolve(near_path.parent,near_data.get('review_resolution_ref',''))
            review_sig=resolve(near_path.parent,near_data.get('review_resolution_signature',''))
            verify_signature(review_ref,review_sig,pub)
            result['gates']['near_duplicate_human_resolution_signature']='PASS'
        result['gates']['split']['grouping_unit']=grouping
        tax=verify_taxonomy(tax_path)
        with split_path.open(newline='',encoding='utf-8-sig') as f: split_labels={r['source_class'].strip() for r in csv.DictReader(f)}
        unmapped=split_labels-set(tax['class_names'])
        if unmapped: raise GateFailure('training_classes_missing_from_taxonomy:'+','.join(sorted(unmapped)))
        excluded=split_labels-set(tax['trainable_classes'])
        if excluded: raise GateFailure('training_contains_excluded_or_unmapped_classes:'+','.join(sorted(excluded)))
        result['gates']['taxonomy']={k:v for k,v in tax.items() if k not in ('class_names','trainable_classes')}
        mask_path=rp('gold_mask_audit')
        if any(t in tasks for t in ('segmentation','mask_derived_shape')):
            mask_sig=rp('gold_mask_audit_signature')
            if not mask_sig: raise GateFailure('gold_mask_audit_signature_missing')
            verify_signature(mask_path,mask_sig,pub); result['gates']['gold_mask_signature']='PASS'
        result['gates']['gold_masks']=verify_masks(mask_path,tasks)
        result['status']='RESEARCH-GO'; result['research_training_allowed']=True
        result['hybrid_adoption_allowed']=False
        result['phase1_note']='A separate, independent ablation report is required before hybrid adoption; Phase 0 GO does not imply hybrid superiority.'
    except Exception as exc:
        result['errors'].append(str(exc))
    out=json.dumps(result,ensure_ascii=False,indent=2)
    print(out)
    if a.report:
        a.report.parent.mkdir(parents=True,exist_ok=True); a.report.write_text(out+'\n',encoding='utf-8')
    return 0 if result['research_training_allowed'] else 2
if __name__=='__main__': sys.exit(main())
