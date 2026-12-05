"""Audio probing and chunk decoding helpers for CUDA Qwen3-ASR workers."""

from __future__ import annotations

import json
import math
import subprocess
from contextvars import ContextVar
from pathlib import Path
from typing import Any

from transcribe_qwen3_asr import SAMPLE_RATE

LEGACY_AUDIO_DECODE_PROFILE = "legacy-rematrix-v1"
NORMALIZED_AUDIO_DECODE_PROFILE = "normalized-rematrix-v1"
AUDIO_DECODE_PROFILE: ContextVar[str] = ContextVar(
    "qwen_audio_decode_profile", default=LEGACY_AUDIO_DECODE_PROFILE
)


def probe_audio_duration(input_path: Path, *, ffprobe: str) -> float:
    completed = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "json",
            input_path.as_posix(),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            "ffprobe could not read the input audio: "
            f"{completed.stderr.strip() or 'unknown error'}"
        )
    try:
        document = json.loads(completed.stdout)
        duration = float(document["format"]["duration"])
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        raise ValueError("ffprobe returned no finite audio duration") from error
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("ffprobe returned no finite audio duration")
    return duration


def decode_audio_chunk(
    input_path: Path,
    *,
    start_seconds: float,
    end_seconds: float,
    ffmpeg: str,
    numpy_module: Any,
) -> Any:
    duration = end_seconds - start_seconds
    mixing_options = (
        ["-af", "aresample=rematrix_maxval=1.0"]
        if AUDIO_DECODE_PROFILE.get() == NORMALIZED_AUDIO_DECODE_PROFILE
        else []
    )
    completed = subprocess.run(
        [
            ffmpeg,
            "-nostdin",
            "-hide_banner",
            "-loglevel",
            "error",
            "-ss",
            f"{start_seconds:.6f}",
            "-i",
            input_path.as_posix(),
            "-t",
            f"{duration:.6f}",
            "-map",
            "0:a:0",
            "-vn",
            *mixing_options,
            "-ac",
            "1",
            "-ar",
            str(SAMPLE_RATE),
            "-c:a",
            "pcm_f32le",
            "-f",
            "f32le",
            "pipe:1",
        ],
        capture_output=True,
        check=False,
    )
    if completed.returncode != 0:
        detail = completed.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"ffmpeg could not decode an audio chunk: {detail}")
    if len(completed.stdout) % 4 != 0:
        raise ValueError("ffmpeg returned malformed float32 audio")
    audio = numpy_module.frombuffer(completed.stdout, dtype=numpy_module.float32).copy()
    if getattr(audio, "ndim", None) != 1 or len(audio) == 0:
        raise ValueError("ffmpeg returned an empty audio chunk")
    return audio
