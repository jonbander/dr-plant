import sys,tempfile,unittest,zipfile,hashlib,threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import audit_zenodo_image_zip as audit

class ArchiveAuditTests(unittest.TestCase):
    def test_phash_identical_image_and_hamming(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"leaf.png"
            Image.new("RGB",(80,80),(30,140,50)).save(path)
            with Image.open(path) as im: h1=audit.phash(im)
            with Image.open(path) as im: h2=audit.phash(im)
            self.assertEqual(h1,h2)
            self.assertEqual(audit.hamming(h1,h2),0)

    def test_inventory_and_exact_pair_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); archive=root/"sample.zip"; out=root/"out"
            with zipfile.ZipFile(archive,"w") as zf:
                for name,color in [("dataset/healthy/a.png",(30,140,50)),("dataset/scab/b.png",(30,140,50))]:
                    image=root/Path(name).name
                    Image.new("RGB",(24,24),color).save(image)
                    zf.write(image,name)
                zf.writestr("dataset/README.txt","metadata")
            report=audit.inventory(archive,out,2)
            self.assertEqual(report["image_count"],2)
            self.assertTrue(report["expected_count_matches"])
            self.assertEqual(report["non_image_member_count"],1)
            self.assertEqual(report["pixel_identical_pairs"],1)
            self.assertEqual(report["cross_label_near_duplicate_pairs"],1)
            self.assertTrue((out/"near-duplicate-review-contact-sheet.jpg").exists())


    def test_chunked_download_uses_http_ranges_and_verifies_checksums(self):
        payload=b"0123456789abcdefghijklmnopqrstuvwxyz"
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                value=self.headers.get("Range","")
                start_end=value.removeprefix("bytes=").split("-")
                start,end=int(start_end[0]),int(start_end[1])
                chunk=payload[start:end+1]
                self.send_response(206)
                self.send_header("Content-Range",f"bytes {start}-{end}/{len(payload)}")
                self.send_header("Content-Length",str(len(chunk)))
                self.end_headers()
                self.wfile.write(chunk)
            def log_message(self,*args): pass
        server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True); thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                target=Path(tmp)/"range.bin"
                result=audit.download(f"http://127.0.0.1:{server.server_port}/file",target,len(payload),hashlib.md5(payload).hexdigest(),chunk_size=7)
                self.assertEqual(target.read_bytes(),payload)
                self.assertEqual(result["sha256"],hashlib.sha256(payload).hexdigest())
                self.assertEqual(result["download_method"],"http-range-chunks")
        finally:
            server.shutdown(); thread.join(timeout=2); server.server_close()

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); archive=root/"bad.zip"
            with zipfile.ZipFile(archive,"w") as zf: zf.writestr("../escape.jpg",b"not an image")
            with self.assertRaisesRegex(ValueError,"Unsafe ZIP path"):
                audit.inventory(archive,root/"out")

if __name__=="__main__": unittest.main()
