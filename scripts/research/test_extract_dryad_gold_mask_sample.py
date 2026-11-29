#!/usr/bin/env python3
"""Offline tests for selective streaming extraction from the Dryad tar.gz archive."""
import hashlib, io, tarfile, tempfile, unittest
from pathlib import Path
from extract_dryad_gold_mask_sample import extract_selected

class StreamExtractionTests(unittest.TestCase):
    def make_archive(self, files):
        buffer=io.BytesIO()
        with tarfile.open(fileobj=buffer,mode="w:gz") as archive:
            for name,data in files.items():
                info=tarfile.TarInfo(name);info.size=len(data)
                archive.addfile(info,io.BytesIO(data))
        buffer.seek(0)
        return buffer

    def test_extracts_only_matching_file_and_checks_hash(self):
        payload=b"test image bytes"
        row={"id":"GM-001","filename":"K0118B.jpg","relative_path":"Vitis vinifera I/K0118B.jpg","sha256":hashlib.sha256(payload).hexdigest()}
        archive=self.make_archive({"README.txt":b"ignore","folder/Vitis vinifera I/K0118B.jpg":payload})
        with tempfile.TemporaryDirectory() as td:
            result=extract_selected(archive,[row],td)
            self.assertEqual(len(result),1)
            self.assertEqual(result[0].read_bytes(),payload)
            self.assertEqual(sorted(p.name for p in Path(td).iterdir()),["K0118B.jpg"])

    def test_hash_mismatch_fails_and_leaves_no_partial_file(self):
        row={"id":"GM-001","filename":"K0118B.jpg","relative_path":"Vitis vinifera I/K0118B.jpg","sha256":"0"*64}
        archive=self.make_archive({"Vitis vinifera I/K0118B.jpg":b"wrong bytes"})
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"):
                extract_selected(archive,[row],td)
            self.assertEqual(list(Path(td).iterdir()),[])

    def test_missing_target_fails_closed(self):
        row={"id":"GM-001","filename":"K0118B.jpg","relative_path":"Vitis vinifera I/K0118B.jpg","sha256":"0"*64}
        archive=self.make_archive({"README.txt":b"only readme"})
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(RuntimeError,"Archive ended before"):
                extract_selected(archive,[row],td)

if __name__=="__main__": unittest.main(verbosity=2)
