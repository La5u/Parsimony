import gzip
import subprocess
import tempfile
import unittest
from pathlib import Path

from parsimony import storage

ROOT = Path(__file__).resolve().parents[1]
# Compared byte-for-byte in CI, rewritten by other tooling, or linked from a frozen (checksummed) README.
PLAIN = {'examples/live-python/site-data.json', 'examples/live-python/scores.json', 'examples/deepswe-go-v2/scores.json'}


class StorageTests(unittest.TestCase):
    def test_plain_name_falls_back_to_gzip_and_hashes_decompressed_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'a.json'
            self.assertEqual(storage.write_text(path, '{"x": 1}\n'), path)  # no .gz copy: written plain
            path.unlink()
            (Path(tmp) / 'a.json.gz').write_bytes(storage.compress(b'{"x": 1}\n'))
            self.assertEqual(storage.read_text(path), '{"x": 1}\n')
            self.assertTrue(storage.exists(path))
            # Rewriting goes to the .gz copy, reproducibly (fixed mtime).
            self.assertEqual(storage.write_text(path, '{"x": 1}\n'), Path(tmp) / 'a.json.gz')
            self.assertFalse(path.exists())
            self.assertEqual((Path(tmp) / 'a.json.gz').read_bytes(), storage.compress(b'{"x": 1}\n'))

    def test_other_gzip_files_are_not_decompressed(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / 'bundle.tar.gz'
            archive.write_bytes(gzip.compress(b'tar bytes'))
            self.assertEqual(storage.read_bytes(archive), archive.read_bytes())

    def test_large_committed_data_is_gzipped_once(self):
        tracked = subprocess.run(['git', 'ls-files', 'examples'], cwd=ROOT, capture_output=True, text=True,
                                 check=True).stdout.split('\n')
        names = set(tracked)
        for name in filter(None, tracked):
            path = ROOT / name
            if name.endswith('.gz'):
                self.assertNotIn(name[:-3], names, f'{name} is committed both plain and gzipped')
            elif (name.endswith(('.json', '.jsonl')) and name not in PLAIN and path.exists()
                  and not name.startswith('examples/ranking-diagnostics/')):
                self.assertLess(path.stat().st_size, 1_000_000,
                                f'{name}: commit large data gzipped (parsimony.storage.compress), not plain')


if __name__ == '__main__':
    unittest.main()
