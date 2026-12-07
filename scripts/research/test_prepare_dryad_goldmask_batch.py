#!/usr/bin/env python3
import io, tarfile, tempfile, unittest, importlib.util
from pathlib import Path
from PIL import Image
SPEC=importlib.util.spec_from_file_location("prepare_batch",Path(__file__).with_name("prepare_dryad_goldmask_batch.py"))
MOD=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(MOD)
class BatchPreparationTests(unittest.TestCase):
    def make_archive(self, groups, per_group):
        b=io.BytesIO()
        with tarfile.open(fileobj=b,mode="w:gz") as tar:
            for i,gid in enumerate(groups):
                for j in range(per_group):
                    suffix=chr(65+j)
                    image=Image.new("RGB",(32,24),(i%255,j*40,100));raw=io.BytesIO();image.save(raw,format="JPEG");data=raw.getvalue()
                    info=tarfile.TarInfo(f"Vitis vinifera I/{gid}{suffix}.jpg");info.size=len(data);tar.addfile(info,io.BytesIO(data))
        b.seek(0);return b
    def test_150_images_use_unique_groups_when_available(self):
        groups=[f"L{i//10+1:02d}{i%10+1:02d}" for i in range(150)]
        key={g:{"cultivar":f"C{i%10}","country":"FRANCE","key_status":"verified_exact_location"} for i,g in enumerate(groups)}
        archive=self.make_archive(groups,1)
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/"images";rows=MOD.prepare(archive,key,out,150)
            self.assertEqual(len(rows),150);self.assertEqual(len({r["group_id"] for r in rows}),150)
            self.assertTrue(all(r["width"]==32 and r["height"]==24 for r in rows))
    def test_150_images_can_be_filled_from_fewer_groups_without_fake_ids(self):
        groups=[f"K{i//10+1:02d}{i%10+1:02d}" for i in range(50)]
        key={g:{"cultivar":f"C{i%5}","country":"FRANCE","key_status":"verified_exact_location"} for i,g in enumerate(groups)}
        archive=self.make_archive(groups,3)
        with tempfile.TemporaryDirectory() as td:
            rows=MOD.prepare(archive,key,Path(td)/"images",150)
            self.assertEqual(len(rows),150);self.assertEqual(len({r["group_id"] for r in rows}),50)
    def test_refuses_nonempty_output_dir(self):
        groups=[f"L{i//10+1:02d}{i%10+1:02d}" for i in range(150)]
        key={g:{"cultivar":"C","country":"FRANCE","key_status":"verified_exact_location"} for g in groups}
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/"images";out.mkdir();(out/"keep.txt").write_text("keep")
            with self.assertRaisesRegex(ValueError,"must be empty"):
                MOD.prepare(self.make_archive(groups,1),key,out,150)
if __name__=="__main__":unittest.main(verbosity=2)
