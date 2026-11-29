#!/usr/bin/env python3
"""Keep the mobile Gold Mask review UI aligned with its checked-in manifest."""
import csv, json, re, subprocess, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
PACKAGE=ROOT/"results/vitis-morphology-gold-masks-2026-11-27"
HTML=PACKAGE/"review.html"
MANIFEST=PACKAGE/"sample-manifest.json"
KEY_SAMPLE=PACKAGE/"dryad-key-verified-sample.csv"

class ReviewUiIntegrityTests(unittest.TestCase):
    def test_embedded_manifest_matches_checked_in_manifest(self):
        expected=json.loads(MANIFEST.read_text(encoding="utf-8"))
        source=HTML.read_text(encoding="utf-8")
        match=re.search(r"const MANIFEST=(\[[\s\S]*?\]);\nconst \$=",source)
        self.assertIsNotNone(match,"review.html must contain the embedded sample manifest")
        embedded=json.loads(match.group(1))
        self.assertEqual(embedded,expected)
        self.assertEqual(len(expected),24)
        self.assertEqual(len({r["id"] for r in expected}),24)
        self.assertEqual(len({r["filename"] for r in expected}),24)
        self.assertTrue(all(r.get("source_key_status")=="verified_exact_location" for r in expected))

    def test_source_key_sample_matches_all_manifest_identities(self):
        manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
        with KEY_SAMPLE.open(encoding="utf-8-sig", newline="") as handle:
            rows=list(csv.DictReader(handle))
        self.assertEqual(len(rows),24)
        keyed={f'{r["block"]} {int(r["row"])} {int(r["vine"])}':r for r in rows}
        self.assertEqual(len(keyed),24)
        for item in manifest:
            match=re.fullmatch(r'([KL])(\d{2})(\d{2})[A-Z]?\.jpg',item["filename"])
            self.assertIsNotNone(match,item["filename"])
            block,row,vine=match.group(1),int(match.group(2)),int(match.group(3))
            key=f'{block} {row} {vine}'
            self.assertIn(key,keyed,item["filename"])
            source=keyed[key]
            self.assertEqual(source["cultivar"],item["cultivar"],item["filename"])
            self.assertEqual(source["country"],item["country"],item["filename"])
            self.assertEqual(item["source_key_location"],key,item["filename"])

    def test_ui_javascript_parses(self):
        source=HTML.read_text(encoding="utf-8")
        scripts=re.findall(r"<script>([\s\S]*?)</script>",source)
        self.assertEqual(len(scripts),1)
        with tempfile.NamedTemporaryFile("w",suffix=".js",encoding="utf-8") as tmp:
            tmp.write(scripts[0]);tmp.flush()
            result=subprocess.run(["node","--check",tmp.name],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr or result.stdout)

    def test_blind_local_review_constraints(self):
        source=HTML.read_text(encoding="utf-8")
        self.assertNotIn('id="cultivar"',source)
        self.assertNotIn("$('cultivar')",source)
        self.assertNotIn("m.cultivar",source)
        self.assertIn("crypto.subtle.digest('SHA-256'",source)
        self.assertIn("URL.createObjectURL",source)
        self.assertNotIn("fetch(",source)
        self.assertNotIn("XMLHttpRequest",source)
        self.assertIn("blind_independent_review",source)

if __name__=="__main__": unittest.main(verbosity=2)
