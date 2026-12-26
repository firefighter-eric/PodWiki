from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from import_bilibili_subtitles import (  # noqa: E402
    build_outputs,
    load_cached_inputs,
    main,
    reject_output_conflicts,
    sha256_bytes,
    subtitle_segments,
)
from render_asr_transcript import load_correction_map  # noqa: E402
from validate import validate_bilibili_subtitle_chain  # noqa: E402


CANONICAL_URL = "https://www.bilibili.com/video/BV1yFbo66E4q/"


def metadata_document() -> dict[str, object]:
    return {
        "source": {
            "platform": "bilibili",
            "canonical_url": CANONICAL_URL,
            "bvid": "BV1yFbo66E4q",
            "aid": 117124093713367,
            "cid": 41078688449,
            "page": 1,
            "uploader": "硅谷101播客",
            "uploader_id": "3546860354538082",
            "duration_seconds": 120.0,
            "platform_metadata": {
                "state": 0,
                "duration_seconds": 120,
                "rights": {
                    "pay": 0,
                    "ugc_pay": 0,
                    "ugc_pay_preview": 0,
                    "arc_pay": 0,
                    "is_chargeable_season": False,
                    "is_upower_exclusive": False,
                    "is_upower_play": False,
                },
            },
        }
    }


def subtitle_payload(*, last_end: float = 119.2, reversed_order: bool = False) -> bytes:
    body = [
        {"from": 0.04, "to": 2.6, "sid": 1, "content": "第一段"},
        {"from": 3.0, "to": last_end, "sid": 2, "content": "第二段"},
    ]
    if reversed_order:
        body.reverse()
    return json.dumps(
        {"version": "v1.7.0.4", "type": "AIsubtitle", "lang": "zh", "body": body},
        ensure_ascii=False,
    ).encode("utf-8")


class BilibiliSubtitleImportTests(unittest.TestCase):
    def test_zero_based_ids_are_specific_to_contiguous_english_v2_cues(self) -> None:
        for version, ids in [
            ("v1.7.0.4", [0, 1]),
            ("english_v2", [0, 0]),
            ("english_v2", [0, 2]),
            ("english_v2", [1, 0]),
            ("english_v2", [-1, 0]),
            ("english_v2", [False, 1]),
            ("english_v2", [0, True]),
            ("english_v2", [0, 1.0]),
        ]:
            with self.subTest(version=version, ids=ids):
                payload = json.loads(subtitle_payload())
                payload["version"] = version
                for cue, sid in zip(payload["body"], ids, strict=True):
                    cue["sid"] = sid
                with self.assertRaisesRegex(ValueError, "sid"):
                    subtitle_segments(payload)

    def test_translated_run_preserves_original_ids_and_both_root_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            cache = root / ".cache"
            cache.mkdir()
            metadata = cache / "source.metadata.json"
            metadata.write_text(json.dumps(metadata_document()), encoding="utf-8")
            subtitle = cache / "translation.json"
            episode = root / "shows/example/episodes/example"
            (episode / "asr").mkdir(parents=True)
            run = episode / "asr/bilibili-subtitles"
            original = episode / "transcript.en.md"
            translation = episode / "transcript.zh-CN.md"
            corrections = episode / "asr/corrections.json"
            original.write_bytes(b"English")
            translation.write_bytes(b"Aligned translation")
            argv = [
                "import_bilibili_subtitles.py",
                "--url",
                CANONICAL_URL,
                "--episode-dir",
                str(episode),
                "--metadata-json",
                str(metadata),
                "--subtitle-json",
                str(subtitle),
                "--access-context",
                "authenticated",
                "--title",
                "Test",
            ]
            payload = json.loads(subtitle_payload())
            with (
                patch("import_bilibili_subtitles.ROOT", root),
                patch.object(sys, "argv", argv),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                subtitle.write_bytes(subtitle_payload())
                argv.append("--translation-reference")
                with self.assertRaisesRegex(ValueError, "english_v2"):
                    main()
                argv.pop()
                payload["version"] = "english_v2"
                for index, cue in enumerate(payload["body"]):
                    cue["sid"] = index
                subtitle.write_bytes(json.dumps(payload).encode())
                with self.assertRaisesRegex(ValueError, "--translation-reference"):
                    main()
                self.assertFalse(run.exists())
                corrections.write_bytes(b"English correction map")
                argv.append("--translation-reference")
                self.assertEqual(main(), 0)
            self.assertEqual(original.read_bytes(), b"English")
            self.assertEqual(translation.read_bytes(), b"Aligned translation")
            self.assertEqual(corrections.read_bytes(), b"English correction map")
            raw = json.loads((run / "raw.json").read_bytes())
            self.assertEqual(raw["payload"], payload)
            self.assertEqual(raw["source"]["payload_sha256"], sha256_bytes(subtitle.read_bytes()))
            refined = json.loads((run / "refined.json").read_bytes())
            self.assertEqual([cue["sid"] for cue in refined["segments"]], [0, 1])
            readme = f"""---
title: Test
duration_ms: 120000
sources:
  - platform: bilibili
    kind: video
    url: {CANONICAL_URL}
    identifiers:
      bvid: BV1yFbo66E4q
      aid: 117124093713367
      cid: 41078688449
      page: 1
transcript:
  path: transcript.en.md
asr_runs:
  - engine: bilibili-subtitles
    selection_status: candidate
    options:
      role: translation-reference
    artifacts:
      raw: asr/bilibili-subtitles/raw.json
      refined: asr/bilibili-subtitles/refined.json
      transcript: asr/bilibili-subtitles/transcript.zh-CN.md
---
"""

            def check(text: str) -> list[str]:
                errors: list[str] = []
                self.assertTrue(
                    validate_bilibili_subtitle_chain(
                        episode, repository_root=root, readme_text=text, errors=errors
                    )
                )
                return errors

            self.assertEqual(check(readme), [])
            self.assertTrue(check(readme.replace("candidate", "selected")))
            self.assertTrue(check(readme.replace("transcript.en.md", "transcript.zh-CN.md")))
            refined["segments"][0]["sid"] = 1
            (run / "refined.json").write_text(json.dumps(refined), encoding="utf-8")
            self.assertTrue(any("source cues" in e for e in check(readme)))

    def test_resumes_only_from_source_bound_cache_inputs(self) -> None:
        cache_root = ROOT / ".cache"
        cache_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache_root) as directory:
            input_dir = Path(directory)
            metadata_path = input_dir / "source.metadata.json"
            subtitle_path = input_dir / "subtitle.zh-CN.json"
            metadata_path.write_text(json.dumps(metadata_document()), encoding="utf-8")
            subtitle_path.write_bytes(subtitle_payload())

            info, subtitle = load_cached_inputs(
                metadata_path=metadata_path,
                subtitle_path=subtitle_path,
                canonical_url=CANONICAL_URL,
            )

            self.assertEqual(info["bvid"], "BV1yFbo66E4q")
            self.assertEqual(subtitle, subtitle_path.read_bytes())

    def test_rejects_cached_inputs_outside_repository_cache(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "input.json"
            input_path.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "repository .cache"):
                load_cached_inputs(
                    metadata_path=input_path,
                    subtitle_path=input_path,
                    canonical_url=CANONICAL_URL,
                )

    def test_builds_machine_subtitle_lineage_and_transcript(self) -> None:
        info = metadata_document()["source"]
        assert isinstance(info, dict)
        raw, refined, transcript = build_outputs(
            canonical_url=CANONICAL_URL,
            info=info,
            subtitle_payload_bytes=subtitle_payload(),
            title="An episode",
            generated_at="2026-08-20T00:00:00Z",
            language="zh-CN",
            access_context="authenticated",
            raw_repository_path=(
                "shows/example/episodes/example/asr/bilibili-subtitles/raw.json"
            ),
            transcript_repository_path=(
                "shows/example/episodes/example/asr/bilibili-subtitles/transcript.zh-CN.md"
            ),
        )

        raw_document = json.loads(raw)
        refined_document = json.loads(refined)
        self.assertEqual(raw_document["source"]["track_type"], "bilibili-ai-subtitle")
        self.assertEqual(raw_document["source"]["access_context"], "authenticated")
        self.assertEqual(len(refined_document["segments"]), 2)
        self.assertIn("[00:00:00] 第一段  \n", transcript.decode("utf-8"))

    def test_rejects_incomplete_edge_coverage(self) -> None:
        info = metadata_document()["source"]
        assert isinstance(info, dict)
        with self.assertRaisesRegex(ValueError, "ends more than 30 seconds"):
            build_outputs(
                canonical_url=CANONICAL_URL,
                info=info,
                subtitle_payload_bytes=subtitle_payload(last_end=80.0),
                title="An episode",
                generated_at="2026-08-20T00:00:00Z",
                language="zh-CN",
                access_context="authenticated",
                raw_repository_path="raw.json",
                transcript_repository_path="transcript.zh-CN.md",
            )

    def test_builds_corrected_subtitle_without_changing_raw(self) -> None:
        info = metadata_document()["source"]
        assert isinstance(info, dict)
        payload = subtitle_payload()
        kwargs = {
            "canonical_url": CANONICAL_URL,
            "info": info,
            "subtitle_payload_bytes": payload,
            "title": "An episode",
            "generated_at": "2026-08-20T00:00:00Z",
            "language": "zh-CN",
            "access_context": "authenticated",
            "raw_repository_path": "raw.json",
            "transcript_repository_path": "transcript.zh-CN.md",
        }
        raw, _, _ = build_outputs(**kwargs)
        (ROOT / ".cache").mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=ROOT / ".cache") as directory:
            path = Path(directory) / "corrections.json"
            path.write_text(json.dumps({
                "schema_version": 1,
                "episode_id": "example:001",
                "version": "test",
                "input_asr_sha256": sha256_bytes(payload),
                "rules": [{
                    "id": "fix-first",
                    "match": "第一段",
                    "replacement": "第一节",
                    "reason": "Fixture correction",
                    "expected_hits": 1,
                }],
            }))
            correction_map = load_correction_map(path, episode_id="example:001")
            corrected_raw, refined, transcript = build_outputs(**kwargs, correction_map=correction_map)
            with self.assertRaisesRegex(ValueError, "original Bilibili subtitle payload"):
                build_outputs(
                    **(kwargs | {"subtitle_payload_bytes": subtitle_payload(last_end=119.0)}),
                    correction_map=correction_map,
                )
        self.assertEqual(corrected_raw, raw)
        self.assertEqual(json.loads(refined)["segments"][0]["text"], "第一节")
        self.assertEqual(json.loads(refined)["corrections"]["total_hits"], 1)
        self.assertIn("[00:00:00] 第一节", transcript.decode())

    def test_rejects_non_monotonic_segments(self) -> None:
        with self.assertRaisesRegex(ValueError, "not monotonic"):
            subtitle_segments(json.loads(subtitle_payload(reversed_order=True)))

    def test_preflights_all_output_conflicts_before_writing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "raw.json"
            output.write_bytes(b"old")
            with self.assertRaisesRegex(FileExistsError, "without --overwrite"):
                reject_output_conflicts({output: b"new"}, overwrite=False)
            self.assertEqual(output.read_bytes(), b"old")


if __name__ == "__main__":
    unittest.main()
