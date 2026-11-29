#!/usr/bin/env python3
"""Keep the mobile Gold Mask review UI aligned with its checked-in manifest."""
import json, re, subprocess, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
PACKAGE=ROOT/"results/vitis-morphology-gold-masks-2026-11-27"
HTML=PACKAGE/"review.html"
MANIFEST=PACKAGE/"sample-manifest.json"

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
