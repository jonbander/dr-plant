#!/usr/bin/env python3
import csv, tempfile, unittest, importlib.util
from pathlib import Path
SPEC=importlib.util.spec_from_file_location("verify_splits", Path(__file__).with_name("verify-splits.py"))
MODULE=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(MODULE)
verify=MODULE.verify

class VerifySplitTests(unittest.TestCase):
    def manifest(self, rows):
        td=tempfile.TemporaryDirectory(); self.addCleanup(td.cleanup)
        p=Path(td.name)/"manifest.csv"
        with p.open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=["split","vine_id","farm_id","site_id","session_id","sha256","source_id"])
            w.writeheader();w.writerows(rows)
        return p
    def row(self,split,vine,sha,session="S1"):
        return {"split":split,"vine_id":vine,"farm_id":"F1","site_id":"SITE1","session_id":session,
                "sha256":sha*64,"source_id":"SRC1"}
    def test_pass_group_disjoint(self):
        a=self.row("train","V1","a"); b=self.row("test","V2","b")
        b.update({"farm_id":"F2","site_id":"SITE2","session_id":"S2"})
        p=self.manifest([a,b])
        r=verify(p,"vine_id",source_col=None,independent_cols=("vine_id","farm_id","site_id","session_id"))
        self.assertEqual(r["status"],"PASS")
    def test_detects_vine_leak(self):
        p=self.manifest([self.row("train","V1","a"),self.row("test","V1","b")])
        r=verify(p,"vine_id",independent_cols=("vine_id",))
        self.assertEqual(r["status"],"FAIL")
        self.assertTrue(r["group_leaks"])
    def test_detects_exact_hash_leak(self):
        p=self.manifest([self.row("train","V1","a"),self.row("test","V2","a")])
        r=verify(p,"vine_id",independent_cols=("vine_id",))
        self.assertTrue(r["sha256_leaks"])
    def test_missing_biological_id_fails_closed(self):
        row=self.row("train","V1","a");row["farm_id"]=""
        p=self.manifest([row,self.row("test","V2","b")])
        r=verify(p,"vine_id",independent_cols=("vine_id","farm_id"))
        self.assertEqual(r["status"],"FAIL")
    def test_missing_independence_columns_fails(self):
        p=self.manifest([self.row("train","V1","a"),self.row("test","V2","b")])
        r=verify(p,"vine_id",independent_cols=())
        self.assertEqual(r["status"],"FAIL")
if __name__=="__main__": unittest.main(verbosity=2)
