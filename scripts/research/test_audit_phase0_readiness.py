#!/usr/bin/env python3
"""Tests for the unsigned Phase 0 pre-signing structural audit."""
import csv
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name('audit_phase0_readiness.py')
VALIDATOR = Path(__file__).with_name('validate-training-gate.py')


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AUDIT = load_module('audit_phase0_readiness', SCRIPT)
GATE = load_module('validate_training_gate_for_preflight_tests', VALIDATOR)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_ppm(path, seed):
    pixels = bytearray()
    for y in range(8):
        for x in range(8):
            pixels += bytes([
                (seed * 31 + x * 23) % 256,
                (seed * 17 + y * 29) % 256,
                (seed * 13 + (x + y) * 19) % 256,
            ])
    path.write_bytes(b'P6\n8 8\n255\n' + bytes(pixels))


def build_unsigned_package(base, extra_uncovered_class=False):
    payload = base / 'payload'
    payload.mkdir()
    specs = [
        ('Disease A', 'train', 'group-0'),
        ('Disease A', 'validation', 'group-1'),
        ('Disease A', 'test', 'group-2'),
    ]
    if extra_uncovered_class:
        specs.append(('Disease B', 'train', 'group-3'))

    split_rows = []
    for index, (source_class, split, group_id) in enumerate(specs):
        name = f'image-{index}.ppm'
        image_path = payload / name
        write_ppm(image_path, index + 1)
        source_record = payload / f'source-record-{index}.json'
        source_record.write_text(json.dumps({'record_id': group_id, 'field_unit': f'block-{index}'}), encoding='utf-8')
        identity_evidence = payload / f'identity-evidence-{index}.json'
        identity_evidence.write_text(json.dumps({
            'group_id': group_id,
            'grouping_unit': 'vineyard_or_block',
            'identity_source': 'acquisition_manifest',
            'source_record_ref': source_record.name,
            'source_record_sha256': sha256(source_record),
            'verified_by': 'reviewer-1',
            'verified_at': '2026-12-20',
            'status': 'verified',
        }), encoding='utf-8')
        label_evidence = payload / f'label-evidence-{index}.json'
        label_evidence.write_text(json.dumps({
            'source_class': source_class,
            'evidence_status': 'expert_confirmed',
            'reviewer_id': 'reviewer-1',
            'reviewer_role': 'plant pathologist',
            'review_date': '2026-12-20',
            'review_method': 'documented expert review',
            'evidence_source_ref': source_record.name,
            'evidence_source_sha256': sha256(source_record),
        }), encoding='utf-8')
        split_rows.append({
            'image_path': name,
            'group_id': group_id,
            'split': split,
            'sha256': sha256(image_path),
            'phash': GATE.compute_phash(image_path),
            'near_duplicate_group_id': f'near-{index}',
            'source_class': source_class,
            'group_identity_source': 'acquisition_manifest',
            'group_identity_evidence_ref': identity_evidence.name,
            'group_identity_evidence_sha256': sha256(identity_evidence),
            'group_identity_verified_by': 'reviewer-1',
            'group_identity_status': 'verified',
            'label_evidence_status': 'expert_confirmed',
            'label_evidence_ref': label_evidence.name,
            'label_evidence_sha256': sha256(label_evidence),
            'label_reviewer_id': 'reviewer-1',
            'label_review_date': '2026-12-20',
        })

    split_path = base / 'split.csv'
    with split_path.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(split_rows[0].keys()))
        writer.writeheader()
        writer.writerows(split_rows)

    delivery_files = []
    for path in sorted(payload.iterdir()):
        if path.is_file():
            delivery_files.append({
                'path': path.name,
                'bytes': path.stat().st_size,
                'sha256': sha256(path),
                'record_count': 1,
            })
    delivery_path = base / 'delivery.json'
    delivery_path.write_text(json.dumps({
        'dataset_id': 'unit-test',
        'dataset_version': '1.0',
        'delivery_id': 'delivery-001',
        'hash_scope': 'extracted_file_bytes',
        'files': delivery_files,
    }), encoding='utf-8')

    dataset_profile = base / 'dataset-profile.json'
    dataset_profile.write_text(json.dumps({
        'spdx_version': 'SPDX-3.0',
        'dataset_id': 'unit-test',
        'dataset_version': '1.0',
        'source_url': 'https://example.org/dataset',
        'provider': 'Example',
        'license_expression': 'CC-BY-4.0',
        'license_status': 'verified',
        'research_training_use': 'allowed',
        'commercial_use': 'allowed',
        'redistribution': 'allowed',
        'model_weight_distribution': 'allowed',
        'attribution': 'Required',
        'collection_method': 'documented',
        'processing_method': 'documented',
        'human_review': {
            'reviewer_id': 'reviewer-1',
            'reviewer_role': 'data-license-reviewer',
            'review_date': '2026-12-20',
            'decision': 'approved_for_declared_scope',
        },
    }), encoding='utf-8')

    near_path = base / 'near.json'
    near_path.write_text(json.dumps({
        'status': 'PASS',
        'cross_split_pairs': 0,
        'unresolved_pairs': 0,
        'near_duplicate_pairs': 0,
        'reviewed_pairs': 0,
        'algorithm': 'drplant-dct-phash-v1',
        'implementation': 'test',
        'threshold_hamming': 6,
        'audited_manifest_sha256': sha256(split_path),
    }), encoding='utf-8')

    taxonomy_path = base / 'taxonomy.json'
    taxonomy_path.write_text(json.dumps({'classes': [
        {
            'source_class': name,
            'decision': 'MAP_EPPO',
            'eppo_code': f'ABCD0{index}',
            'eppo_rank': 'species',
            'eppo_reference_url': 'https://gd.eppo.int/',
            'eppo_validation_status': 'verified',
            'reviewer': 'reviewer-1',
            'review_date': '2026-12-20',
        }
        for index, name in enumerate(('Disease A', 'Disease B'), start=1)
    ]}), encoding='utf-8')

    profile_path = base / 'profile.json'
    profile_path.write_text(json.dumps({
        'schema_version': 1,
        'dataset_id': 'unit-test',
        'task_scope': ['classification'],
        'grouping_unit': 'vineyard_or_block',
        'delivery_manifest': 'delivery.json',
        'delivery_signature': 'delivery.json.sig',
        'dataset_profile': 'dataset-profile.json',
        'dataset_profile_signature': 'dataset-profile.json.sig',
        'split_manifest': 'split.csv',
        'split_manifest_signature': 'split.csv.sig',
        'near_duplicate_audit': 'near.json',
        'near_duplicate_audit_signature': 'near.json.sig',
        'taxonomy_map': 'taxonomy.json',
        'taxonomy_map_signature': 'taxonomy.json.sig',
        'gold_mask_audit': None,
    }), encoding='utf-8')
    return {
        'base': base,
        'payload': payload,
        'profile': profile_path,
        'split': split_path,
        'near': near_path,
    }


def build_gold_mask():
    return {
        'status': 'PASS',
        'mask_type': 'lesion_mask',
        'independent_reviewers': 2,
        'reviewed_images': 2,
        'double_reviewed_images': 2,
        'minimum_images': 1,
        'reviewer_records': [
            {'reviewer_id': 'r1', 'reviewer_role': 'pathologist', 'review_date': '2026-12-20'},
            {'reviewer_id': 'r2', 'reviewer_role': 'pathologist', 'review_date': '2026-12-20'},
        ],
        'agreement_metrics': {
            'mean_pairwise_iou': 0.8,
            'mean_pairwise_dice': 0.8,
            'boundary_f1': 0.8,
        },
        'acceptance_thresholds': {
            'mean_pairwise_iou': 0.5,
            'mean_pairwise_dice': 0.5,
            'boundary_f1': 0.5,
        },
        'conflict_resolution': {'method': 'adjudication', 'unresolved_cases': 0},
    }


class Phase0UnsignedPreflightTests(unittest.TestCase):
    def test_valid_unsigned_package_passes_structure_only_and_never_authorizes(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'PASS_STRUCTURE_ONLY')
            self.assertEqual(result['blockers'], [])
            self.assertFalse(result['research_training_allowed'])
            self.assertEqual(result['training_authorization'], 'NONE')
            self.assertFalse(result['signature_verification_performed'])
            self.assertEqual(result['gates']['split']['classes_verified'], 1)
            self.assertEqual(result['gates']['split']['group_identity_evidence_verified'], 3)
            roles = {item['artifact_role'] for item in result['signatures_required_from_owner']}
            self.assertEqual(roles, {
                'training_profile', 'delivery_manifest', 'dataset_profile',
                'split_manifest', 'near_duplicate_audit', 'taxonomy_map',
            })
            self.assertNotIn('RESEARCH-GO', json.dumps(result))
            # The real gate still fails closed without signatures/trust anchor.
            gate_proc = subprocess.run([
                sys.executable, str(VALIDATOR),
                '--profile', str(fixture['profile']),
                '--profile-signature', str(fixture['base'] / 'missing-profile.sig'),
                '--data-root', str(fixture['payload']),
                '--trusted-public-key', str(fixture['base'] / 'missing-public.pem'),
                '--expected-task', 'classification',
            ], capture_output=True, text=True)
            self.assertEqual(gate_proc.returncode, 2)
            gate_result = json.loads(gate_proc.stdout)
            self.assertFalse(gate_result['research_training_allowed'])
            self.assertEqual(gate_result['status'], 'NO-GO')

    def test_unlisted_payload_file_blocks_preflight(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            (fixture['payload'] / 'rogue.bin').write_bytes(b'unlisted')
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('unlisted_assets:rogue.bin' in blocker for blocker in result['blockers']))

    def test_class_missing_from_a_split_blocks_preflight_and_split_validation(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td), extra_uncovered_class=True)
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('class_missing_from_split:Disease B' in blocker for blocker in result['blockers']))
            with self.assertRaisesRegex(GATE.GateFailure, 'class_missing_from_split:Disease B'):
                GATE.verify_splits(
                    fixture['split'], fixture['near'], fixture['payload'],
                    'vineyard_or_block', 'classification',
                )

    def test_expected_task_mismatch_blocks_preflight(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'self_supervised')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('expected_task_not_in_signed_profile' in blocker for blocker in result['blockers']))

    def test_cli_report_writes_unsigned_status(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            fixture = build_unsigned_package(base)
            report = base / 'out' / 'readiness.json'
            proc = subprocess.run([
                sys.executable, str(SCRIPT),
                '--profile', str(fixture['profile']),
                '--data-root', str(fixture['payload']),
                '--expected-task', 'classification',
                '--report', str(report),
            ], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            written = json.loads(report.read_text(encoding='utf-8'))
            self.assertEqual(written['preflight_status'], 'PASS_STRUCTURE_ONLY')
            self.assertFalse(written['research_training_allowed'])

    def rewrite_profile(self, fixture, updater):
        profile = json.loads(fixture['profile'].read_text(encoding='utf-8'))
        updater(profile)
        fixture['profile'].write_text(json.dumps(profile), encoding='utf-8')

    def test_malformed_task_scope_values_always_return_blocked(self):
        cases = [
            ({'bad': 'shape'}, 'task_scope_empty_or_not_a_list'),
            (None, 'task_scope_empty_or_not_a_list'),
            ('classification', 'task_scope_empty_or_not_a_list'),
            ([], 'task_scope_empty_or_not_a_list'),
            ([{}], 'task_scope_contains_invalid_entries_at_index:0'),
            ([1, None, {}, 'classification'], 'task_scope_contains_invalid_entries_at_index:0,1,2'),
            (['classification', 7], 'task_scope_contains_invalid_entries_at_index:1'),
            ({'classification': True}, 'task_scope_empty_or_not_a_list'),
        ]
        for value, expected in cases:
            with self.subTest(task_scope=value), tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                self.rewrite_profile(fixture, lambda profile: profile.__setitem__('task_scope', value))
                result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                self.assertEqual(result['preflight_status'], 'BLOCKED')
                self.assertFalse(result['research_training_allowed'])
                self.assertTrue(any(expected in blocker for blocker in result['blockers']), result['blockers'])

    def test_malformed_task_scope_cli_is_structured_blocked(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            self.rewrite_profile(fixture, lambda profile: profile.__setitem__('task_scope', [{}]))
            proc = subprocess.run([
                sys.executable, str(SCRIPT),
                '--profile', str(fixture['profile']),
                '--data-root', str(fixture['payload']),
            ], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 2)
            self.assertNotIn('Traceback', proc.stderr)
            result = json.loads(proc.stdout)
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertFalse(result['research_training_allowed'])
            self.assertTrue(any('task_scope_contains_invalid_entries_at_index:0' in blocker for blocker in result['blockers']))

    def test_malformed_grouping_unit_schema_and_reference_fields_block(self):
        for value in ({}, [], 1, None, 'farm_level'):
            with self.subTest(grouping_unit=value), tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                self.rewrite_profile(fixture, lambda profile: profile.__setitem__('grouping_unit', value))
                result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                self.assertEqual(result['preflight_status'], 'BLOCKED')
                self.assertTrue(any('grouping_unit_must_be_biologically_or_operationally_justified' in blocker for blocker in result['blockers']), result['blockers'])
        for value in (True, '1', 1.0, None):
            with self.subTest(schema_version=value), tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                self.rewrite_profile(fixture, lambda profile: profile.__setitem__('schema_version', value))
                result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                self.assertEqual(result['preflight_status'], 'BLOCKED')
                self.assertTrue(any('unsupported_profile_schema_version' in blocker for blocker in result['blockers']), result['blockers'])
        for value in ({}, [], 7, ''):
            with self.subTest(delivery_manifest=value), tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                self.rewrite_profile(fixture, lambda profile: profile.__setitem__('delivery_manifest', value))
                result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                self.assertEqual(result['preflight_status'], 'BLOCKED')
                self.assertFalse(result['research_training_allowed'])

    def test_malformed_signature_fields_always_block(self):
        cases = [
            ('delivery_signature', None),
            ('delivery_signature', ''),
            ('delivery_signature', '   '),
            ('delivery_signature', []),
            ('delivery_signature', {}),
            ('delivery_signature', 5),
            ('split_manifest_signature', ['split.csv.sig']),
            ('taxonomy_map_signature', {'path': 'taxonomy.json.sig'}),
        ]
        for field, value in cases:
            with self.subTest(field=field, value=value), tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                self.rewrite_profile(fixture, lambda profile: profile.__setitem__(field, value))
                result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                self.assertEqual(result['preflight_status'], 'BLOCKED')
                self.assertFalse(result['research_training_allowed'])
                self.assertTrue(any(field in blocker and 'signature_field_missing_in_profile' in blocker for blocker in result['blockers']), result['blockers'])

    def test_malformed_evidence_json_objects_do_not_crash(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            (fixture['base'] / 'delivery.json').write_text('[]', encoding='utf-8')
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('delivery_manifest_must_be_json_object' in blocker for blocker in result['blockers']), result['blockers'])
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            (fixture['base'] / 'dataset-profile.json').write_text('null', encoding='utf-8')
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('dataset_profile_must_be_json_object' in blocker for blocker in result['blockers']), result['blockers'])
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            (fixture['base'] / 'near.json').write_text('[]', encoding='utf-8')
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('near_duplicate_audit_must_be_json_object' in blocker for blocker in result['blockers']), result['blockers'])

    def test_malformed_near_duplicate_fields_do_not_crash(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            near = json.loads(fixture['near'].read_text(encoding='utf-8'))
            near['near_duplicate_pairs'] = {}
            fixture['near'].write_text(json.dumps(near), encoding='utf-8')
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('near_duplicate_pairs_must_be_non_negative_integer' in blocker for blocker in result['blockers']), result['blockers'])
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            near = json.loads(fixture['near'].read_text(encoding='utf-8'))
            near['near_duplicate_pairs'] = 1
            near['reviewed_pairs'] = 1
            near['review_resolution_ref'] = {}
            near['review_resolution_signature'] = []
            fixture['near'].write_text(json.dumps(near), encoding='utf-8')
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'BLOCKED')
            self.assertTrue(any('review_resolution_ref_must_be_non_empty_string' in blocker for blocker in result['blockers']), result['blockers'])
            self.assertTrue(any('review_resolution_signature_must_be_non_empty_string' in blocker for blocker in result['blockers']), result['blockers'])

    def test_near_duplicate_pair_counts_require_strict_non_negative_integers(self):
        malformed = [1.7, 0.0, '2', '0', True, False, -1, {}, []]
        for value in malformed:
            with self.subTest(field='near_duplicate_pairs', value=value), tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                near = json.loads(fixture['near'].read_text(encoding='utf-8'))
                near['near_duplicate_pairs'] = value
                fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                self.assertEqual(result['preflight_status'], 'BLOCKED')
                self.assertFalse(result['research_training_allowed'])
                self.assertTrue(any('near_duplicate_pairs_must_be_non_negative_integer' in blocker for blocker in result['blockers']), result['blockers'])
                with self.assertRaisesRegex(GATE.GateFailure, 'near_duplicate_pairs_must_be_non_negative_integer'):
                    GATE.verify_splits(
                        fixture['split'], fixture['near'], fixture['payload'],
                        'vineyard_or_block', 'classification',
                    )
            with self.subTest(field='reviewed_pairs', value=value), tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                near = json.loads(fixture['near'].read_text(encoding='utf-8'))
                near['reviewed_pairs'] = value
                fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                self.assertEqual(result['preflight_status'], 'BLOCKED')
                self.assertFalse(result['research_training_allowed'])
                self.assertTrue(any('reviewed_pairs_must_be_non_negative_integer' in blocker for blocker in result['blockers']), result['blockers'])
                with self.assertRaisesRegex(GATE.GateFailure, 'reviewed_pairs_must_be_non_negative_integer'):
                    GATE.verify_splits(
                        fixture['split'], fixture['near'], fixture['payload'],
                        'vineyard_or_block', 'classification',
                    )


    def test_gold_mask_unresolved_cases_requires_strict_non_negative_integer(self):
        base_mask = build_gold_mask()
        with tempfile.TemporaryDirectory() as td:
            valid_path = Path(td) / 'gold.json'
            valid_path.write_text(json.dumps(base_mask), encoding='utf-8')
            result = GATE.verify_masks(valid_path, ['segmentation'])
            self.assertEqual(result['status'], 'PASS')
            for value in (0.0, '0', False, True, -1, 1, None, {}, []):
                with self.subTest(unresolved_cases=value):
                    mask = dict(base_mask)
                    mask['conflict_resolution'] = {'method': 'adjudication', 'unresolved_cases': value}
                    valid_path.write_text(json.dumps(mask), encoding='utf-8')
                    expected = (
                        'gold_mask_unresolved_cases_must_be_non_negative_integer'
                        if type(value) is not int or value < 0
                        else 'gold_mask_conflicts_unresolved_or_method_missing'
                    )
                    with self.assertRaisesRegex(GATE.GateFailure, expected):
                        GATE.verify_masks(valid_path, ['segmentation'])

    def test_near_duplicate_audit_count_and_threshold_fields_reject_non_integers(self):
        malformed = [True, False, 0.0, '0', None, {}, []]
        for field in ('cross_split_pairs', 'unresolved_pairs', 'threshold_hamming'):
            with tempfile.TemporaryDirectory() as td:
                fixture = build_unsigned_package(Path(td))
                original = json.loads(fixture['near'].read_text(encoding='utf-8'))
                for value in malformed:
                    with self.subTest(field=field, value=value):
                        near = dict(original)
                        near[field] = value
                        fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                        result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                        self.assertEqual(result['preflight_status'], 'BLOCKED')
                        self.assertFalse(result['research_training_allowed'])
                        self.assertTrue(any(f'{field}_must_be_integer' in blocker for blocker in result['blockers']), result['blockers'])
                        with self.assertRaisesRegex(GATE.GateFailure, f'{field}_must_be_integer'):
                            GATE.verify_splits(
                                fixture['split'], fixture['near'], fixture['payload'],
                                'vineyard_or_block', 'classification',
                            )

    def test_near_duplicate_audit_nonzero_pair_counts_remain_rejected(self):
        for field in ('cross_split_pairs', 'unresolved_pairs'):
            for value in (1, -1):
                with self.subTest(field=field, value=value), tempfile.TemporaryDirectory() as td:
                    fixture = build_unsigned_package(Path(td))
                    near = json.loads(fixture['near'].read_text(encoding='utf-8'))
                    near[field] = value
                    fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                    with self.assertRaisesRegex(GATE.GateFailure, 'near_duplicate_audit_not_pass_or_incomplete'):
                        GATE.verify_splits(
                            fixture['split'], fixture['near'], fixture['payload'],
                            'vineyard_or_block', 'classification',
                        )

    def test_gold_mask_count_fields_require_strict_integers(self):
        malformed = [True, False, 2.0, '2', None, {}, []]
        for field in ('independent_reviewers', 'reviewed_images', 'double_reviewed_images', 'minimum_images'):
            with tempfile.TemporaryDirectory() as td:
                mask_path = Path(td) / 'gold.json'
                for value in malformed:
                    with self.subTest(field=field, value=value):
                        mask = build_gold_mask()
                        mask[field] = value
                        mask_path.write_text(json.dumps(mask), encoding='utf-8')
                        with self.assertRaisesRegex(GATE.GateFailure, f'gold_mask_{field}_must_be_integer'):
                            GATE.verify_masks(mask_path, ['segmentation'])

    def test_gold_mask_metrics_and_thresholds_require_strict_numbers(self):
        with tempfile.TemporaryDirectory() as td:
            mask_path = Path(td) / 'gold.json'
            for value in (True, False, '0.8', None, {}, []):
                with self.subTest(field='agreement_metrics', value=value):
                    mask = build_gold_mask()
                    mask['agreement_metrics']['mean_pairwise_iou'] = value
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(GATE.GateFailure, 'gold_mask_metric_missing:mean_pairwise_iou'):
                        GATE.verify_masks(mask_path, ['segmentation'])
            for value in (True, False, '0.5', None, []):
                with self.subTest(field='acceptance_thresholds', value=value):
                    mask = build_gold_mask()
                    mask['acceptance_thresholds']['mean_pairwise_iou'] = value
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(GATE.GateFailure, 'gold_mask_threshold_must_be_number:mean_pairwise_iou'):
                        GATE.verify_masks(mask_path, ['segmentation'])
            for bounds in ({'min': True}, {'max': False}, {'min': '0.5'}, {'max': None}, {'min': []}):
                bound_name = next(iter(bounds))
                with self.subTest(bounds=bounds):
                    mask = build_gold_mask()
                    mask['acceptance_thresholds']['mean_pairwise_iou'] = bounds
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(
                        GATE.GateFailure,
                        f'gold_mask_threshold_must_be_number:mean_pairwise_iou:{bound_name}',
                    ):
                        GATE.verify_masks(mask_path, ['segmentation'])
            for field in ('agreement_metrics', 'acceptance_thresholds'):
                for value in ([], 'bad', True, False, None):
                    with self.subTest(field=field, value=value):
                        mask = build_gold_mask()
                        mask[field] = value
                        mask_path.write_text(json.dumps(mask), encoding='utf-8')
                        with self.assertRaisesRegex(
                            GATE.GateFailure,
                            'gold_mask_iou_dice_boundary_thresholds_or_resolution_missing',
                        ):
                            GATE.verify_masks(mask_path, ['segmentation'])

    def test_gold_mask_accepts_valid_numeric_min_max_thresholds(self):
        with tempfile.TemporaryDirectory() as td:
            mask_path = Path(td) / 'gold.json'
            mask = build_gold_mask()
            mask['acceptance_thresholds']['mean_pairwise_iou'] = {'min': 0.5, 'max': 1}
            mask_path.write_text(json.dumps(mask), encoding='utf-8')
            result = GATE.verify_masks(mask_path, ['segmentation'])
            self.assertEqual(result['status'], 'PASS')

    def test_gold_mask_rejects_non_finite_metrics_and_thresholds(self):
        non_finite = (float('nan'), float('inf'), float('-inf'))
        with tempfile.TemporaryDirectory() as td:
            mask_path = Path(td) / 'gold.json'
            for value in non_finite:
                with self.subTest(kind='metric', value=value):
                    mask = build_gold_mask()
                    mask['agreement_metrics']['mean_pairwise_iou'] = value
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(
                        GATE.GateFailure,
                        'gold_mask_metric_must_be_finite:mean_pairwise_iou',
                    ):
                        GATE.verify_masks(mask_path, ['segmentation'])
                with self.subTest(kind='scalar_threshold', value=value):
                    mask = build_gold_mask()
                    mask['acceptance_thresholds']['mean_pairwise_iou'] = value
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(
                        GATE.GateFailure,
                        'gold_mask_threshold_must_be_finite:mean_pairwise_iou',
                    ):
                        GATE.verify_masks(mask_path, ['segmentation'])
                for bound in ('min', 'max'):
                    with self.subTest(kind=f'{bound}_threshold', value=value):
                        mask = build_gold_mask()
                        mask['acceptance_thresholds']['mean_pairwise_iou'] = {bound: value}
                        mask_path.write_text(json.dumps(mask), encoding='utf-8')
                        with self.assertRaisesRegex(
                            GATE.GateFailure,
                            f'gold_mask_threshold_must_be_finite:mean_pairwise_iou:{bound}',
                        ):
                            GATE.verify_masks(mask_path, ['segmentation'])

    def test_gold_mask_accepts_ordinary_finite_float_metrics_and_thresholds(self):
        with tempfile.TemporaryDirectory() as td:
            mask_path = Path(td) / 'gold.json'
            mask = build_gold_mask()
            for key in ('mean_pairwise_iou', 'mean_pairwise_dice', 'boundary_f1'):
                mask['agreement_metrics'][key] = 0.75
                mask['acceptance_thresholds'][key] = 0.25
            mask['acceptance_thresholds']['mean_pairwise_iou'] = {'min': 0.5, 'max': 1.0}
            mask_path.write_text(json.dumps(mask), encoding='utf-8')
            result = GATE.verify_masks(mask_path, ['segmentation'])
            self.assertEqual(result['status'], 'PASS')

    def test_gold_mask_rejects_out_of_range_metrics_and_thresholds(self):
        with tempfile.TemporaryDirectory() as td:
            mask_path = Path(td) / 'gold.json'
            for value in (-0.1, 1.1):
                with self.subTest(kind='metric', value=value):
                    mask = build_gold_mask()
                    mask['agreement_metrics']['mean_pairwise_iou'] = value
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(
                        GATE.GateFailure,
                        'gold_mask_metric_out_of_range:mean_pairwise_iou',
                    ):
                        GATE.verify_masks(mask_path, ['segmentation'])
                with self.subTest(kind='scalar_threshold', value=value):
                    mask = build_gold_mask()
                    mask['acceptance_thresholds']['mean_pairwise_iou'] = value
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(
                        GATE.GateFailure,
                        'gold_mask_threshold_out_of_range:mean_pairwise_iou',
                    ):
                        GATE.verify_masks(mask_path, ['segmentation'])
                for bound in ('min', 'max'):
                    with self.subTest(kind=f'{bound}_threshold', value=value):
                        mask = build_gold_mask()
                        mask['acceptance_thresholds']['mean_pairwise_iou'] = {bound: value}
                        mask_path.write_text(json.dumps(mask), encoding='utf-8')
                        with self.assertRaisesRegex(
                            GATE.GateFailure,
                            f'gold_mask_threshold_out_of_range:mean_pairwise_iou:{bound}',
                        ):
                            GATE.verify_masks(mask_path, ['segmentation'])

    def test_gold_mask_rejects_malformed_threshold_objects(self):
        cases = [
            ({}, 'gold_mask_threshold_bounds_missing:mean_pairwise_iou'),
            ({'average': 0.5}, 'gold_mask_threshold_unknown_bounds:mean_pairwise_iou:average'),
            ({'min': 0.5, 'target': 0.8}, 'gold_mask_threshold_unknown_bounds:mean_pairwise_iou:target'),
            ({'min': 0.8, 'max': 0.2}, 'gold_mask_threshold_min_above_max:mean_pairwise_iou'),
        ]
        with tempfile.TemporaryDirectory() as td:
            mask_path = Path(td) / 'gold.json'
            for bounds, expected in cases:
                with self.subTest(bounds=bounds):
                    mask = build_gold_mask()
                    mask['acceptance_thresholds']['mean_pairwise_iou'] = bounds
                    mask_path.write_text(json.dumps(mask), encoding='utf-8')
                    with self.assertRaisesRegex(GATE.GateFailure, expected):
                        GATE.verify_masks(mask_path, ['segmentation'])

    def test_gold_mask_accepts_valid_bounded_threshold_forms(self):
        valid_cases = [
            (0, 0),
            (1, 1),
            (0.5, 0.5),
            (0, {'min': 0}),
            (1, {'max': 1}),
            (0.5, {'min': 0, 'max': 1}),
            (0.75, {'min': 0.75, 'max': 0.75}),
        ]
        for observed, threshold in valid_cases:
            with self.subTest(observed=observed, threshold=threshold), tempfile.TemporaryDirectory() as td:
                mask_path = Path(td) / 'gold.json'
                mask = build_gold_mask()
                for key in ('mean_pairwise_iou', 'mean_pairwise_dice', 'boundary_f1'):
                    mask['agreement_metrics'][key] = observed
                    mask['acceptance_thresholds'][key] = dict(threshold) if isinstance(threshold, dict) else threshold
                mask_path.write_text(json.dumps(mask), encoding='utf-8')
                result = GATE.verify_masks(mask_path, ['segmentation'])
                self.assertEqual(result['status'], 'PASS')

    def test_preflight_reports_non_finite_gold_mask_values_as_blocked(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            fixture = build_unsigned_package(base)
            profile = json.loads(fixture['profile'].read_text(encoding='utf-8'))
            profile['task_scope'] = ['segmentation']
            profile['gold_mask_audit'] = 'gold.json'
            profile['gold_mask_audit_signature'] = 'gold.json.sig'
            fixture['profile'].write_text(json.dumps(profile), encoding='utf-8')
            non_finite = (float('nan'), float('inf'), float('-inf'))
            for kind in ('metric', 'scalar_threshold', 'min_threshold', 'max_threshold'):
                for value in non_finite:
                    with self.subTest(kind=kind, value=value):
                        mask = build_gold_mask()
                        if kind == 'metric':
                            mask['agreement_metrics']['mean_pairwise_iou'] = value
                            expected = 'gold_mask_metric_must_be_finite:mean_pairwise_iou'
                        elif kind == 'scalar_threshold':
                            mask['acceptance_thresholds']['mean_pairwise_iou'] = value
                            expected = 'gold_mask_threshold_must_be_finite:mean_pairwise_iou'
                        else:
                            bound = kind.split('_')[0]
                            mask['acceptance_thresholds']['mean_pairwise_iou'] = {bound: value}
                            expected = f'gold_mask_threshold_must_be_finite:mean_pairwise_iou:{bound}'
                        (base / 'gold.json').write_text(json.dumps(mask), encoding='utf-8')
                        result = AUDIT.audit_unsigned_package(
                            fixture['profile'], fixture['payload'], 'segmentation',
                        )
                        self.assertEqual(result['preflight_status'], 'BLOCKED')
                        self.assertFalse(result['research_training_allowed'])
                        self.assertEqual(result['training_authorization'], 'NONE')
                        self.assertTrue(
                            any(f'gold_masks:{expected}' in blocker for blocker in result['blockers']),
                            result['blockers'],
                        )


    def test_near_duplicate_review_resolution_is_listed_for_owner_signing(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            fixture = build_unsigned_package(base)
            near = json.loads(fixture['near'].read_text(encoding='utf-8'))
            near['near_duplicate_pairs'] = 1
            near['reviewed_pairs'] = 1
            near['review_resolution_ref'] = 'resolution.json'
            near['review_resolution_signature'] = 'resolution.json.sig'
            fixture['near'].write_text(json.dumps(near), encoding='utf-8')
            (base / 'resolution.json').write_text(json.dumps({
                'reviewer_id': 'reviewer-1',
                'review_date': '2026-12-20',
                'method': 'documented human review',
            }), encoding='utf-8')
            signature_file = base / 'resolution.json.sig'
            self.assertFalse(signature_file.exists())
            result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
            self.assertEqual(result['preflight_status'], 'PASS_STRUCTURE_ONLY')
            self.assertEqual(result['blockers'], [])
            self.assertFalse(result['research_training_allowed'])
            self.assertEqual(result['training_authorization'], 'NONE')
            self.assertFalse(result['signature_verification_performed'])
            entries = [
                entry for entry in result['signatures_required_from_owner']
                if entry.get('artifact_role') == 'near_duplicate_review_resolution'
            ]
            self.assertEqual(len(entries), 1)
            entry = entries[0]
            self.assertEqual(entry['artifact'], 'resolution.json')
            self.assertEqual(entry['signature_path'], 'resolution.json.sig')
            self.assertEqual(entry['signature_source'], 'near_duplicate_audit')
            self.assertEqual(entry['signature_source_field'], 'review_resolution_ref')
            self.assertEqual(entry['signature_field'], 'review_resolution_signature')
            self.assertFalse(signature_file.exists())

    def test_positive_pairs_require_valid_review_resolution_signature_field(self):
        cases = [
            (None, 'review_resolution_signature_missing'),
            ('', 'review_resolution_signature_missing'),
            ('   ', 'review_resolution_signature_missing'),
            ([], 'review_resolution_signature_must_be_non_empty_string'),
            ({}, 'review_resolution_signature_must_be_non_empty_string'),
            (5, 'review_resolution_signature_must_be_non_empty_string'),
            ('../escape.sig', 'path_escapes_profile_directory'),
        ]
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            fixture = build_unsigned_package(base)
            (base / 'resolution.json').write_text('{}', encoding='utf-8')
            original = json.loads(fixture['near'].read_text(encoding='utf-8'))
            for value, expected in cases:
                with self.subTest(signature=value):
                    near = dict(original)
                    near['near_duplicate_pairs'] = 1
                    near['reviewed_pairs'] = 1
                    near['review_resolution_ref'] = 'resolution.json'
                    near['review_resolution_signature'] = value
                    fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                    result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                    self.assertEqual(result['preflight_status'], 'BLOCKED')
                    self.assertFalse(result['research_training_allowed'])
                    self.assertTrue(any(expected in blocker for blocker in result['blockers']), result['blockers'])
                    entry = next(
                        entry for entry in result['signatures_required_from_owner']
                        if entry.get('artifact_role') == 'near_duplicate_review_resolution'
                    )
                    self.assertEqual(entry['artifact'], 'resolution.json')
                    self.assertIsNone(entry['signature_path'])

    def test_positive_pairs_require_valid_review_resolution_ref_and_file(self):
        ref_cases = [
            (None, 'review_resolution_ref_missing'),
            ('', 'review_resolution_ref_missing'),
            ('   ', 'review_resolution_ref_missing'),
            ([], 'review_resolution_ref_must_be_non_empty_string'),
            ({}, 'review_resolution_ref_must_be_non_empty_string'),
            (7, 'review_resolution_ref_must_be_non_empty_string'),
            ('../escape.json', 'path_escapes_profile_directory'),
            ('missing-resolution.json', 'review_resolution_file_missing:missing-resolution.json'),
        ]
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            fixture = build_unsigned_package(base)
            original = json.loads(fixture['near'].read_text(encoding='utf-8'))
            for value, expected in ref_cases:
                with self.subTest(ref=value):
                    near = dict(original)
                    near['near_duplicate_pairs'] = 1
                    near['reviewed_pairs'] = 1
                    near['review_resolution_ref'] = value
                    near['review_resolution_signature'] = 'resolution.json.sig'
                    fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                    result = AUDIT.audit_unsigned_package(fixture['profile'], fixture['payload'], 'classification')
                    self.assertEqual(result['preflight_status'], 'BLOCKED')
                    self.assertFalse(result['research_training_allowed'])
                    self.assertTrue(any(expected in blocker for blocker in result['blockers']), result['blockers'])
                    entry = next(
                        entry for entry in result['signatures_required_from_owner']
                        if entry.get('artifact_role') == 'near_duplicate_review_resolution'
                    )
                    if isinstance(value, str) and value.strip() and not value.startswith('..'):
                        self.assertEqual(entry['artifact'], value)
                    else:
                        self.assertIsNone(entry['artifact'])
                    self.assertEqual(entry['signature_path'], 'resolution.json.sig')

    def test_threshold_hamming_accepts_63_bit_boundaries_and_rejects_out_of_range(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = build_unsigned_package(Path(td))
            original = json.loads(fixture['near'].read_text(encoding='utf-8'))
            for value in (0, 63):
                with self.subTest(threshold_hamming=value):
                    near = dict(original)
                    near['threshold_hamming'] = value
                    fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                    result = GATE.verify_splits(
                        fixture['split'], fixture['near'], fixture['payload'],
                        'vineyard_or_block', 'classification',
                    )
                    self.assertEqual(result['rows'], 3)
            for value in (-1, 64):
                with self.subTest(threshold_hamming=value):
                    near = dict(original)
                    near['threshold_hamming'] = value
                    fixture['near'].write_text(json.dumps(near), encoding='utf-8')
                    with self.assertRaisesRegex(GATE.GateFailure, 'threshold_hamming_must_be_between_0_and_63'):
                        GATE.verify_splits(
                            fixture['split'], fixture['near'], fixture['payload'],
                            'vineyard_or_block', 'classification',
                        )


if __name__ == '__main__':
    unittest.main()
