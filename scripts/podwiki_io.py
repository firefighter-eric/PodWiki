"""Shared strict JSON, hashing, and atomic file I/O helpers for PodWiki scripts."""

from __future__ import annotations

import gzip
import hashlib
import json
import os
import tempfile
from pathlib import Path
from typing import Any


def _strict_json_object_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def _reject_non_finite_json_constant(token: str) -> Any:
    raise ValueError(f"non-finite JSON constant: {token!r}")


def loads_json_strict(text: str) -> Any:
    """Parse JSON while rejecting duplicate keys and non-finite numeric constants."""

    return json.loads(
        text,
        object_pairs_hook=_strict_json_object_pairs,
        parse_constant=_reject_non_finite_json_constant,
    )


def read_json_strict_file(path: Path) -> Any:
    """Read a UTF-8 JSON (or gzip-compressed .json.gz) file with strict parsing."""

    raw_bytes = path.read_bytes()
    if path.suffix == ".gz":
        raw_bytes = gzip.decompress(raw_bytes)
    return loads_json_strict(raw_bytes.decode("utf-8"))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resolve_aligned_artifact(run_directory: Path) -> Path:
    """Resolve aligned.json.gz or aligned.json inside a Qwen ASR run directory."""

    compressed = run_directory / "aligned.json.gz"
    plain = run_directory / "aligned.json"
    if compressed.is_file() and plain.is_file():
        raise ValueError(
            f"ambiguous aligned artifacts (both .json and .json.gz exist): {run_directory}"
        )
    if compressed.is_file():
        return compressed
    return plain


def write_json_atomically(
    path: Path,
    document: Any,
    *,
    prefix: str | None = None,
    sort_keys: bool = False,
    chmod_mode: int | None = None,
) -> None:
    """Atomically write UTF-8 JSON (or deterministic .json.gz) with fsync and cleanup."""

    path.parent.mkdir(parents=True, exist_ok=True)
    rendered = (
        json.dumps(
            document,
            ensure_ascii=False,
            indent=2,
            sort_keys=sort_keys,
            allow_nan=False,
        )
        + "\n"
    )
    payload_bytes = (
        gzip.compress(rendered.encode("utf-8"), compresslevel=9, mtime=0)
        if path.suffix == ".gz"
        else rendered.encode("utf-8")
    )
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=path.parent,
            prefix=prefix if prefix is not None else f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as stream:
            temporary_path = Path(stream.name)
            stream.write(payload_bytes)
            stream.flush()
            os.fsync(stream.fileno())
        temporary_path.replace(path)
        if chmod_mode is not None:
            path.chmod(chmod_mode)
        temporary_path = None
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
