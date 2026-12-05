from __future__ import annotations

import gzip
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from podwiki_io import (  # noqa: E402
    loads_json_strict,
    read_json_strict_file,
    resolve_aligned_artifact,
    write_json_atomically,
)


class SharedIoTests(unittest.TestCase):
    def test_write_json_atomically_cleans_up_temp_file_on_serialization_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "out.json"
            with self.assertRaises(ValueError):
                write_json_atomically(target, {"bad": float("nan")})
            self.assertFalse(target.exists())
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_write_json_atomically_produces_deterministic_gzip(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / "first.json.gz"
            second = Path(directory) / "second.json.gz"
            payload = {"segments": [{"start": 0.0, "end": 1.25, "text": "测试"}]}
            write_json_atomically(first, payload)
            write_json_atomically(second, payload)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(read_json_strict_file(first), payload)

    def test_resolve_aligned_artifact_prefers_gzip_and_rejects_ambiguity(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            run_dir = Path(directory)
            self.assertEqual(resolve_aligned_artifact(run_dir), run_dir / "aligned.json")
            gz_path = run_dir / "aligned.json.gz"
            write_json_atomically(gz_path, {"ok": True})
            self.assertEqual(resolve_aligned_artifact(run_dir), gz_path)
            (run_dir / "aligned.json").write_text("{}\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "ambiguous aligned artifacts"):
                resolve_aligned_artifact(run_dir)

    def test_loads_json_strict_rejects_duplicates_and_non_finite(self) -> None:
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            loads_json_strict('{"a": 1, "a": 2}')
        with self.assertRaisesRegex(ValueError, "non-finite JSON constant"):
            loads_json_strict('{"a": NaN}')

    def test_read_json_strict_file_reads_plain_and_gzipped_json(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            plain = Path(directory) / "plain.json"
            write_json_atomically(plain, {"ok": True, "count": 3})
            self.assertEqual(read_json_strict_file(plain), {"ok": True, "count": 3})

            gz_path = Path(directory) / "archived.json.gz"
            gz_path.write_bytes(gzip.compress(plain.read_bytes()))
            self.assertEqual(read_json_strict_file(gz_path), {"ok": True, "count": 3})


if __name__ == "__main__":
    unittest.main()
