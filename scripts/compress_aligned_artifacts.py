#!/usr/bin/env python3
"""Losslessly compress tracked Qwen aligned.json artifacts to deterministic aligned.json.gz."""

from __future__ import annotations

import argparse
import gzip
import json
import os
import tempfile
from pathlib import Path
from typing import Any

from podwiki_io import (
    read_json_strict_file,
    sha256_bytes,
    sha256_file,
    write_json_atomically,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _write_bytes_atomically(path: Path, data: bytes) -> None:
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as stream:
            temporary_path = Path(stream.name)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        temporary_path.replace(path)
        temporary_path = None
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def compress_episode_aligned(
    aligned_path: Path, *, repository_root: Path = PROJECT_ROOT
) -> dict[str, Any]:
    run_dir = aligned_path.parent
    episode_dir = run_dir.parent.parent
    gz_path = run_dir / "aligned.json.gz"
    if gz_path.exists():
        raise FileExistsError(f"compressed artifact already exists: {gz_path}")

    raw_bytes = aligned_path.read_bytes()
    old_sha256 = sha256_bytes(raw_bytes)
    compressed_bytes = gzip.compress(raw_bytes, compresslevel=9, mtime=0)
    if gzip.decompress(compressed_bytes) != raw_bytes:
        raise RuntimeError(f"gzip round-trip verification failed: {aligned_path}")

    _write_bytes_atomically(gz_path, compressed_bytes)
    new_sha256 = sha256_file(gz_path)
    new_repo_path = gz_path.relative_to(repository_root).as_posix()

    refined_path = run_dir / "refined.json"
    if refined_path.is_file():
        refined = read_json_strict_file(refined_path)
        if not isinstance(refined, dict):
            raise ValueError(f"refined artifact must be a JSON object: {refined_path}")
        source = refined.get("source")
        if not isinstance(source, dict):
            raise ValueError(f"refined.source must be a JSON object: {refined_path}")
        source["input_asr_path"] = new_repo_path
        source["input_asr_sha256"] = new_sha256
        corrections_meta = refined.get("corrections")
        if (
            isinstance(corrections_meta, dict)
            and corrections_meta.get("input_asr_sha256") == old_sha256
        ):
            corrections_meta["input_asr_sha256"] = new_sha256
        write_json_atomically(refined_path, refined)

    corrections_path = episode_dir / "asr" / "corrections.json"
    if corrections_path.is_file():
        corrections = read_json_strict_file(corrections_path)
        if isinstance(corrections, dict) and corrections.get("input_asr_sha256") == old_sha256:
            corrections["input_asr_sha256"] = new_sha256
            write_json_atomically(corrections_path, corrections)
            if refined_path.is_file():
                refined = read_json_strict_file(refined_path)
                corrections_meta = refined.get("corrections")
                if isinstance(corrections_meta, dict) and "map_sha256" in corrections_meta:
                    corrections_meta["map_sha256"] = sha256_file(corrections_path)
                    write_json_atomically(refined_path, refined)

    readme_path = episode_dir / "README.md"
    if readme_path.is_file():
        readme_text = readme_path.read_text(encoding="utf-8")
        updated_readme = readme_text.replace(
            "asr/qwen3-asr/aligned.json",
            "asr/qwen3-asr/aligned.json.gz",
        )
        if old_sha256 in updated_readme:
            updated_readme = updated_readme.replace(old_sha256, new_sha256)
        if updated_readme != readme_text:
            _write_bytes_atomically(readme_path, updated_readme.encode("utf-8"))

    aligned_path.unlink()
    return {
        "episode": episode_dir.relative_to(repository_root).as_posix(),
        "raw_bytes": len(raw_bytes),
        "compressed_bytes": len(compressed_bytes),
        "new_sha256": new_sha256,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository-root", type=Path, default=PROJECT_ROOT)
    args = parser.parse_args()
    root = args.repository_root.resolve()
    targets = sorted((root / "shows").glob("*/episodes/*/asr/qwen3-asr/aligned.json"))
    results = [compress_episode_aligned(path, repository_root=root) for path in targets]
    total_raw = sum(item["raw_bytes"] for item in results)
    total_gz = sum(item["compressed_bytes"] for item in results)
    print(
        json.dumps(
            {
                "compressed_episodes": len(results),
                "raw_mb": round(total_raw / 1024 / 1024, 2),
                "compressed_mb": round(total_gz / 1024 / 1024, 2),
                "saved_mb": round((total_raw - total_gz) / 1024 / 1024, 2),
                "ratio_pct": round((total_gz / total_raw * 100), 1) if total_raw else 0.0,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
