#!/usr/bin/env python3
"""Unit tests for independent Gold Mask review comparison."""
import importlib.util, json, tempfile, unittest
from pathlib import Path

SCRIPT=Path(__file__).with_name("compare_gold_mask_reviews.py")
SPEC=importlib.util.spec_from_file_location("compare_gold_mask_reviews",SCRIPT)
MOD=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(MOD)

class GoldMaskReviewTests(unittest.TestCase):
    def test_identical_polygons_have_perfect_overlap(self):
        poly=[[.1,.1],[.8,.1],[.8,.8],[.1,.8]]
        a=MOD.rasterize([poly],100,100); b=MOD.rasterize([poly],100,100)
        m=MOD.metrics(a,b,100,100)
        self.assertEqual(m["iou"],1.0)
        self.assertEqual(m["dice"],1.0)
        self.assertEqual(m["boundary_f1"],1.0)

    def test_two_reviewers_produce_report_but_never_auto_pass(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            manifest=[{"id":"GM-001","filename":"leaf.jpg","relative_path":"leaf.jpg","group_id":"vine-1","cultivar":"X","sha256":"a"*64,"width":100,"height":100}]
            (root/"manifest.json").write_text(json.dumps(manifest))
            polygon=[[.1,.1],[.8,.1],[.8,.8],[.1,.8]]
            def review(rid):
                return {"schema_version":"drplant-gold-mask-review/1.0",
                    "dataset":{"doi":"10.5061/dryad.g79cnp5mn"},
                    "reviewer":{"id":rid,"role":"botanist"},"created_at":"2026-11-29T00:00:00Z",
                    "records":[{"sample_id":"GM-001","filename":"leaf.jpg","source_sha256":"a"*64,
                        "review_decision":"two_leaves","polygons":{"leaf1":polygon,"leaf2":polygon},
                        "polygon_finished":{"leaf1":True,"leaf2":True}}]}
            (root/"a.json").write_text(json.dumps(review("A")))
            (root/"b.json").write_text(json.dumps(review("B")))
            result=MOD.compare(root/"manifest.json",root/"a.json",root/"b.json",minimum_images=1)
            self.assertEqual(result["status"],"REVIEW_REQUIRED")
            self.assertEqual(result["reviewed_images"],1)
            self.assertEqual(result["agreement_metrics"]["mean_pairwise_iou"],1.0)
            self.assertEqual(result["conflict_resolution"]["unresolved_cases"],0)

    def test_same_reviewer_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/"manifest.json").write_text("[]")
            data={"schema_version":"drplant-gold-mask-review/1.0","dataset":{"doi":"10.5061/dryad.g79cnp5mn"},
                  "reviewer":{"id":"same","role":"reviewer"},"records":[]}
            (root/"a.json").write_text(json.dumps(data));(root/"b.json").write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,"different reviewer IDs"):
                MOD.compare(root/"manifest.json",root/"a.json",root/"b.json")

if __name__=="__main__": unittest.main(verbosity=2)
