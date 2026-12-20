#!/usr/bin/env python3
"""Unsigned pre-signing structural audit for a Phase 0 training evidence package.

This helper runs the fail-closed gate's structural checks while intentionally
skipping Ed25519 signature verification so maintainers can fix data/evidence
blockers before signing. It never verifies signatures, never authorizes training,
and is not called by any training entry point. The signed Phase 0 gate remains
mandatory before any training command can start.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
from pathlib import Path

TRUST_ANCHOR = Path(__file__).resolve().parents[2] / 'config' / 'training-gate' / 'trusted-ed25519-public.pem'
VALIDATOR = Path(__file__).resolve().parent / 'validate-training-gate.py'
MASK_TASKS = {'segmentation', 'mask_derived_shape'}
SIGNATURE_PAIRS = (
    ('delivery_manifest', 'delivery_signature'),
    ('dataset_profile', 'dataset_profile_signature'),
    ('split_manifest', 'split_manifest_signature'),
    ('near_duplicate_audit', 'near_duplicate_audit_signature'),
    ('taxonomy_map', 'taxonomy_map_signature'),
)


def load_validator():
    spec = importlib.util.spec_from_file_location('drplant_validate_training_gate', VALIDATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _audit_unsigned_package(profile_path, data_root, expected_task=None):
    gate = load_validator()
    profile = Path(profile_path).resolve()
    root = Path(data_root).resolve()
    result = {
        'preflight_status': 'BLOCKED',
        'audit_scope': 'unsigned_structural_preflight',
        'signature_verification_performed': False,
        'training_authorization': 'NONE',
        'research_training_allowed': False,
        'profile': str(profile),
        'data_root': str(root),
        'gates': {},
        'blockers': [],
        'signatures_required_from_owner': [],
        'owner_controlled_followups': [],
    }

    def block(stage, error):
        message = str(error)
        entry = f'{stage}:{message}'
        if entry not in result['blockers']:
            result['blockers'].append(entry)

    if not profile.is_file():
        block('profile', f'profile_missing:{profile}')
        return result
    try:
        raw = json.loads(profile.read_text(encoding='utf-8'))
    except Exception as exc:
        block('profile', f'invalid_json:{exc}')
        return result
    if not isinstance(raw, dict):
        block('profile', 'profile_must_be_json_object')
        return result

    base = profile.parent
    raw_tasks = raw.get('task_scope')
    tasks = []
    if not isinstance(raw_tasks, list) or not raw_tasks:
        block('task_binding', 'task_scope_empty_or_not_a_list')
    else:
        invalid_indexes = [str(index) for index, value in enumerate(raw_tasks) if not isinstance(value, str) or not value.strip()]
        if invalid_indexes:
            block('task_binding', 'task_scope_contains_invalid_entries_at_index:' + ','.join(invalid_indexes))
        tasks = [value.strip() for value in raw_tasks if isinstance(value, str) and value.strip()]
    unknown_tasks = sorted(set(tasks) - gate.ALLOWED_TASKS)
    if unknown_tasks:
        block('task_binding', 'task_scope_contains_unsupported_tasks:' + ','.join(unknown_tasks))
    unique_tasks = sorted(set(tasks))
    if expected_task is None:
        if len(unique_tasks) == 1:
            expected_task = unique_tasks[0]
        elif unique_tasks:
            block('task_binding', 'expected_task_required_when_task_scope_has_multiple_tasks')
            expected_task = unique_tasks[0]
    elif not isinstance(expected_task, str) or expected_task not in gate.ALLOWED_TASKS:
        block('task_binding', 'expected_task_invalid')
        expected_task = None
    elif expected_task not in tasks:
        block('task_binding', f'expected_task_not_in_signed_profile:expected={expected_task}:declared={",".join(tasks)}')
        expected_task = None

    schema_version = raw.get('schema_version')
    if type(schema_version) is not int or schema_version != 1:
        block('profile', 'unsupported_profile_schema_version')
    grouping = raw.get('grouping_unit')
    if not isinstance(grouping, str) or grouping not in ('vineyard_or_block', 'tree', 'source_site_acquisition', 'source'):
        block('profile', 'grouping_unit_must_be_biologically_or_operationally_justified')

    required_signatures = [{
        'artifact': str(profile),
        'artifact_role': 'training_profile',
        'signature_parameter': '--profile-signature',
        'signature_path': None,
    }]
    for artifact_key, signature_key in SIGNATURE_PAIRS:
        artifact_value = raw.get(artifact_key)
        if artifact_value is None or (isinstance(artifact_value, str) and not artifact_value.strip()):
            continue
        if not isinstance(artifact_value, str):
            block(artifact_key, 'profile_reference_must_be_non_empty_string')
        signature_value = raw.get(signature_key)
        required_signatures.append({
            'artifact': str(artifact_value),
            'artifact_role': artifact_key,
            'signature_profile_field': signature_key,
            'signature_path': signature_value if isinstance(signature_value, str) and signature_value.strip() else None,
        })
        if not isinstance(signature_value, str) or not signature_value.strip():
            block(signature_key, 'signature_field_missing_in_profile')
    mask_required = any(task in MASK_TASKS for task in tasks)
    if mask_required:
        artifact_value = raw.get('gold_mask_audit')
        if artifact_value is not None and not (isinstance(artifact_value, str) and not artifact_value.strip()):
            if not isinstance(artifact_value, str):
                block('gold_mask_audit', 'profile_reference_must_be_non_empty_string')
            signature_value = raw.get('gold_mask_audit_signature')
            required_signatures.append({
                'artifact': str(artifact_value),
                'artifact_role': 'gold_mask_audit',
                'signature_profile_field': 'gold_mask_audit_signature',
                'signature_path': signature_value if isinstance(signature_value, str) and signature_value.strip() else None,
            })
        signature_value = raw.get('gold_mask_audit_signature')
        if not isinstance(signature_value, str) or not signature_value.strip():
            block('gold_mask_audit_signature', 'gold_mask_audit_signature_missing')
    result['signatures_required_from_owner'] = required_signatures

    if not TRUST_ANCHOR.is_file():
        result['owner_controlled_followups'].append({
            'blocker': 'trust_anchor_not_provisioned',
            'expected_path': 'config/training-gate/trusted-ed25519-public.pem',
            'resolution': 'Maintainer provisions the approved Ed25519 public key via reviewed PR; private key stays offline and never enters Git/Drive/notebooks.',
        })
    result['owner_controlled_followups'].append({
        'blocker': 'signatures_not_verified_by_preflight',
        'resolution': 'After this structural audit passes, sign the profile and each referenced artifact offline with the approved private key, then run scripts/research/validate-training-gate.py with the repository trust anchor.',
    })

    def resolve_ref(key):
        value = raw.get(key)
        if value is None or (isinstance(value, str) and not value.strip()):
            block(key, 'required_profile_field_missing')
            return None
        if not isinstance(value, str):
            block(key, 'profile_reference_must_be_non_empty_string')
            return None
        try:
            return gate.resolve(base, value)
        except Exception as exc:
            block(key, exc)
            return None

    artifact_keys = ['delivery_manifest', 'dataset_profile', 'split_manifest', 'near_duplicate_audit', 'taxonomy_map']
    paths = {}
    for key in artifact_keys:
        path = resolve_ref(key)
        paths[key] = path
        if path is not None and not path.is_file():
            block(key, f'required_file_missing:{path.name}')

    delivery = paths.get('delivery_manifest')
    delivery_data = None
    if delivery and delivery.is_file():
        try:
            delivery_data = gate.read_json(delivery)
        except Exception as exc:
            block('delivery_manifest', exc)
        else:
            if not isinstance(delivery_data, dict):
                block('delivery_manifest', 'delivery_manifest_must_be_json_object')
                delivery_data = None
            else:
                try:
                    result['gates']['assets'] = gate.verify_delivery(root, delivery)
                except Exception as exc:
                    block('assets', exc)
                if raw.get('dataset_id') != delivery_data.get('dataset_id'):
                    block('profile', 'profile_dataset_id_mismatch')

    dataset_profile = paths.get('dataset_profile')
    dataset_profile_data = None
    if dataset_profile and dataset_profile.is_file():
        try:
            dataset_profile_data = gate.read_json(dataset_profile)
        except Exception as exc:
            block('dataset_profile', exc)
        else:
            if not isinstance(dataset_profile_data, dict):
                block('dataset_profile', 'dataset_profile_must_be_json_object')
                dataset_profile_data = None
            else:
                try:
                    result['gates']['license'] = gate.verify_dataset_profile(dataset_profile)
                except Exception as exc:
                    block('license', exc)

    if delivery_data is not None and dataset_profile_data is not None:
        if delivery_data.get('dataset_id') != dataset_profile_data.get('dataset_id'):
            block('delivery_manifest', 'dataset_id_mismatch_between_delivery_and_spdx_profile')
        if delivery_data.get('dataset_version') != dataset_profile_data.get('dataset_version'):
            block('delivery_manifest', 'dataset_version_mismatch_between_delivery_and_spdx_profile')

    split = paths.get('split_manifest')
    near = paths.get('near_duplicate_audit')
    if split and near and split.is_file() and near.is_file() and expected_task:
        try:
            result['gates']['split'] = gate.verify_splits(split, near, root, grouping, expected_task)
        except Exception as exc:
            block('split', exc)

    if near and near.is_file():
        try:
            near_data = gate.read_json(near)
        except Exception as exc:
            block('near_duplicate_audit', exc)
        else:
            if not isinstance(near_data, dict):
                block('near_duplicate_audit', 'near_duplicate_audit_must_be_json_object')
            else:
                pairs_raw = near_data.get('near_duplicate_pairs', 0)
                if type(pairs_raw) is not int or pairs_raw < 0:
                    block('near_duplicate_audit', 'near_duplicate_pairs_must_be_non_negative_integer')
                    pairs = 0
                else:
                    pairs = pairs_raw
                if 'reviewed_pairs' in near_data:
                    reviewed_raw = near_data.get('reviewed_pairs')
                    if type(reviewed_raw) is not int or reviewed_raw < 0:
                        block('near_duplicate_audit', 'reviewed_pairs_must_be_non_negative_integer')
                if pairs > 0:
                    ref_raw = near_data.get('review_resolution_ref')
                    signature_raw = near_data.get('review_resolution_signature')
                    review_artifact = None
                    review_signature_path = None
                    if ref_raw is None or (isinstance(ref_raw, str) and not ref_raw.strip()):
                        block('near_duplicate_review_resolution', 'review_resolution_ref_missing')
                    elif not isinstance(ref_raw, str):
                        block('near_duplicate_review_resolution', 'review_resolution_ref_must_be_non_empty_string')
                    else:
                        try:
                            review_path = gate.resolve(near.parent, ref_raw)
                        except Exception as exc:
                            block('near_duplicate_review_resolution', exc)
                        else:
                            review_artifact = ref_raw
                            if not review_path.is_file():
                                block('near_duplicate_review_resolution', f'review_resolution_file_missing:{review_path.name}')
                    if signature_raw is None or (isinstance(signature_raw, str) and not signature_raw.strip()):
                        block('near_duplicate_review_signature', 'review_resolution_signature_missing')
                    elif not isinstance(signature_raw, str):
                        block('near_duplicate_review_signature', 'review_resolution_signature_must_be_non_empty_string')
                    else:
                        try:
                            gate.resolve(near.parent, signature_raw)
                        except Exception as exc:
                            block('near_duplicate_review_signature', exc)
                        else:
                            review_signature_path = signature_raw
                    result['signatures_required_from_owner'].append({
                        'artifact': review_artifact,
                        'artifact_role': 'near_duplicate_review_resolution',
                        'signature_source': 'near_duplicate_audit',
                        'signature_source_field': 'review_resolution_ref',
                        'signature_field': 'review_resolution_signature',
                        'signature_path': review_signature_path,
                    })

    taxonomy = paths.get('taxonomy_map')
    taxonomy_result = None
    if taxonomy and taxonomy.is_file():
        try:
            taxonomy_result = gate.verify_taxonomy(taxonomy)
            result['gates']['taxonomy'] = {k: v for k, v in taxonomy_result.items() if k not in ('class_names', 'trainable_classes')}
        except Exception as exc:
            block('taxonomy', exc)

    if split and split.is_file() and taxonomy_result:
        try:
            with split.open(newline='', encoding='utf-8-sig') as stream:
                split_labels = {row['source_class'].strip() for row in csv.DictReader(stream)}
            unmapped = split_labels - set(taxonomy_result['class_names'])
            if unmapped:
                block('taxonomy', 'training_classes_missing_from_taxonomy:' + ','.join(sorted(unmapped)))
            excluded = split_labels - set(taxonomy_result['trainable_classes'])
            if excluded:
                block('taxonomy', 'training_contains_excluded_or_unmapped_classes:' + ','.join(sorted(excluded)))
        except Exception as exc:
            block('split', f'cannot_read_split_labels:{exc}')

    if mask_required:
        mask_audit = resolve_ref('gold_mask_audit')
        if mask_audit is not None and mask_audit.is_file():
            try:
                result['gates']['gold_masks'] = gate.verify_masks(mask_audit, tasks)
            except Exception as exc:
                block('gold_masks', exc)
    else:
        result['gates']['gold_masks'] = {'required': False, 'status': 'NOT_REQUIRED_FOR_TASK_SCOPE'}

    result['preflight_status'] = 'PASS_STRUCTURE_ONLY' if not result['blockers'] else 'BLOCKED'
    return result


def audit_unsigned_package(profile_path, data_root, expected_task=None):
    """Run the unsigned preflight and never raise on malformed profile content."""
    try:
        return _audit_unsigned_package(profile_path, data_root, expected_task)
    except Exception as exc:
        try:
            profile_display = str(Path(profile_path).resolve())
        except Exception:
            profile_display = str(profile_path)
        try:
            root_display = str(Path(data_root).resolve())
        except Exception:
            root_display = str(data_root)
        return {
            'preflight_status': 'BLOCKED',
            'audit_scope': 'unsigned_structural_preflight',
            'signature_verification_performed': False,
            'training_authorization': 'NONE',
            'research_training_allowed': False,
            'profile': profile_display,
            'data_root': root_display,
            'gates': {},
            'blockers': [f'audit_error:{type(exc).__name__}:{exc}'],
            'signatures_required_from_owner': [],
            'owner_controlled_followups': [{
                'blocker': 'preflight_aborted_after_malformed_input',
                'resolution': 'Fix the reported structural blocker and rerun the preflight; no training is authorized.',
            }],
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', required=True, type=Path)
    parser.add_argument('--data-root', required=True, type=Path)
    parser.add_argument('--expected-task', choices=sorted(load_validator().ALLOWED_TASKS))
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    result = audit_unsigned_package(args.profile, args.data_root, args.expected_task)
    output = json.dumps(result, ensure_ascii=False, indent=2)
    print(output)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output + '\n', encoding='utf-8')
    return 0 if result['preflight_status'] == 'PASS_STRUCTURE_ONLY' else 2


if __name__ == '__main__':
    raise SystemExit(main())
