#!/usr/bin/env python3
"""Transcribe audio with official Qwen3-ASR Transformers models on CUDA."""

from __future__ import annotations

import argparse
import gc
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from contextvars import ContextVar
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from collections.abc import Iterator

from asr_lineage import (
    LINEAGE_SCHEMA_VERSION,
    build_model_identity,
    require_requested_identity,
)
from qwen3_asr_transformers_adapter import (
    DEFAULT_ALIGNER,
    DEFAULT_MODEL,
    TORCH_PUBLIC_VERSION,
    TRANSFORMERS_PACKAGE_VERSION,
    FORCED_PREFIX_LANGUAGE_CONDITIONING,
    SYSTEM_LANGUAGE_CONDITIONING,
    load_transformers_native_runtime,
    pinned_native_revision,
    validated_language_conditioning,
)
from transcribe_qwen3_asr import (
    SAMPLE_RATE,
    finite_document_number,
    is_alignment_character,
    local_model_target,
    read_json_strict,
    repository_path,
    resume_mode,
    rounded_seconds,
    sentence_texts,
    sha256_file,
    utc_now,
    validate_aligned_document,
    validate_raw_document,
    write_json_atomically,
)


ENGINE = "qwen-asr-transformers"
BACKEND = "transformers-native"
LEGACY_MODEL = "Qwen/Qwen3-ASR-1.7B"
LEGACY_ALIGNER = "Qwen/Qwen3-ForcedAligner-0.6B"
LEGACY_BACKEND = "transformers"
LEGACY_QWEN_ASR_PACKAGE_VERSION = "0.0.6"
LEGACY_TORCH_PUBLIC_VERSION = "2.11.0"
MAX_INFERENCE_BATCH_SIZE = 1
MAX_ALIGNMENT_CHUNK_SECONDS = 180.0
ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS = 1.0
AUDIO_DECODE_BOUNDARY_TOLERANCE_SECONDS = 0.01
# Container duration metadata can extend slightly beyond the final decodable PCM
# sample. Keep this allowance final-window-only so interior ownership stays strict.
FINAL_AUDIO_DECODE_SHORTFALL_TOLERANCE_SECONDS = 0.125
DEFAULT_CHUNK_CONTEXT_SECONDS = 5.0
DEFAULT_FINAL_OUTRO_EXEMPTION_SECONDS = 0.0
MAX_FINAL_OUTRO_EXEMPTION_SECONDS = 30.0
LEGACY_AUDIO_DECODE_PROFILE = "legacy-rematrix-v1"
NORMALIZED_AUDIO_DECODE_PROFILE = "normalized-rematrix-v1"
AUDIO_DECODE_PROFILE: ContextVar[str] = ContextVar(
    "qwen_audio_decode_profile", default=LEGACY_AUDIO_DECODE_PROFILE
)
SEAM_MATCH_TOLERANCE_SECONDS = 1.0
SEAM_ANCHOR_SEARCH_RADIUS_SECONDS = 3.0
MIN_SEAM_ANCHOR_RUN_CHARACTERS = 3
MIN_STRICT_SEAM_ANCHOR_RUN_CHARACTERS = 2
STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS = 0.25
CONTAINED_DOMINANT_RUN_MAX_DELTA_SECONDS = 0.4
CONTAINED_DOMINANCE_MIN_DELTA_MARGIN_SECONDS = 0.25
LEGACY_BOUNDARY_RECONCILIATION_METHOD = "forced-alignment-time-crossover-v2"
BOUNDARY_RECONCILIATION_METHOD = "forced-alignment-time-crossover-v3"
OWNERSHIP_CUT_AMBIGUITY_RESOLUTION = "ownership-cut-consistent-v1"
IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION = "identical-window-preserved-cut-v1"
MIN_IDENTICAL_WINDOW_CHARACTERS = 16
REPEATED_TOKEN_INDEL_AMBIGUITY_RESOLUTION = (
    "adjacent-diagonal-repeated-token-indel-bubble-v1"
)
ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION = (
    "zero-duration-right-indel-weak-bridge-v1"
)
SINGLE_AXIS_WEAK_RUN_AMBIGUITY_RESOLUTION = (
    "single-axis-dominated-weak-runs-v1"
)
ZERO_DURATION_INDEL_MIN_MAIN_RUN_CHARACTERS = 17
ZERO_DURATION_INDEL_WEAK_RUN_CHARACTERS = 3
ZERO_DURATION_INDEL_MAX_ITEM_SECONDS = 0.001
EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY = "exhausted-side-context-anchor"
EXHAUSTED_SIDE_CONTEXT_ANCHOR_METHOD = (
    "prefer-non-exhausted-after-last-common-anchor-v1"
)
MIN_EXHAUSTED_ALIGNMENT_SHORTFALL_SECONDS = 15.0
MAX_EXHAUSTED_ALIGNMENT_SHORTFALL_SECONDS = 27.0
MAX_EXHAUSTED_SHARED_CONTEXT_SECONDS = 30.0
MAX_EXHAUSTED_DISCARDED_TAIL_ITEMS = 1
MAX_EXHAUSTED_DISCARDED_TAIL_CHARACTERS = 1
MAX_EXHAUSTED_DISCARDED_TAIL_SECONDS = 3.0
MAX_EXHAUSTED_HANDOFF_GAP_SECONDS = 0.75
EXHAUSTED_BRIDGE_GAP_GUARD = "bounded-alignment-bridge-gaps-v1"
MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS = 3.0
ALIGNMENT_COVERAGE_GUARD = "active-audio-coverage-v1"
ALIGNED_GAP_GUARD = "low-energy-gap-v1"
COVERAGE_FRAME_SECONDS = 0.5
COVERAGE_ACTIVE_DBFS = -35.0
COVERAGE_MIN_ACTIVE_SECONDS = 10.0
COVERAGE_MIN_ACTIVE_FRACTION = 0.5
GAP_SILENCE_WINDOW_SECONDS = 0.1
GAP_SILENCE_DBFS = -40.0
GAP_MAX_ACTIVE_SECONDS = 0.25
GAP_MAX_ACTIVE_FRACTION = 0.25
SUPPORTED_ALIGNMENT_LANGUAGES = frozenset(
    {
        "Chinese",
        "Cantonese",
        "English",
        "German",
        "Spanish",
        "French",
        "Italian",
        "Portuguese",
        "Russian",
        "Korean",
        "Japanese",
    }
)
NO_SPACE_CHUNK_JOIN_LANGUAGES = frozenset({"Chinese", "Cantonese", "Japanese"})
CUDA_DEVICE_RE = re.compile(r"^cuda:(\d+)$")


@dataclass(frozen=True)
class AudioChunkWindow:
    """One contiguous ownership range decoded with bounded acoustic context."""

    ownership_start: float
    ownership_end: float
    decode_start: float
    decode_end: float


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Run official Qwen3-ASR and Qwen3-ForcedAligner models locally "
            "with the Transformers CUDA backend."
        )
    )
    parser.add_argument("--input", required=True, type=Path, help="Local audio file")
    parser.add_argument("--output", required=True, type=Path, help="Raw ASR JSON")
    parser.add_argument(
        "--aligned-output",
        required=True,
        type=Path,
        help="Forced-aligned ASR JSON",
    )
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument(
        "--model-revision",
        help="Pinned full Hugging Face model commit; defaults to the project pin",
    )
    parser.add_argument(
        "--model-path",
        type=Path,
        help="Optional local model directory; metadata still records --model",
    )
    parser.add_argument("--aligner", default=DEFAULT_ALIGNER)
    parser.add_argument(
        "--aligner-revision",
        help="Pinned full Hugging Face aligner commit; defaults to the project pin",
    )
    parser.add_argument(
        "--aligner-path",
        type=Path,
        help="Optional local aligner directory; metadata still records --aligner",
    )
    parser.add_argument("--language", default="Chinese")
    parser.add_argument(
        "--asr-language-conditioning",
        choices=(SYSTEM_LANGUAGE_CONDITIONING, FORCED_PREFIX_LANGUAGE_CONDITIONING),
        default=SYSTEM_LANGUAGE_CONDITIONING,
        help="Use Qwen's official assistant language prefix instead of a system hint",
    )
    parser.add_argument(
        "--audio-decode-profile",
        choices=(LEGACY_AUDIO_DECODE_PROFILE, NORMALIZED_AUDIO_DECODE_PROFILE),
        default=LEGACY_AUDIO_DECODE_PROFILE,
        help="Opt in to format-independent, overflow-safe channel mixing; recorded in lineage",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.0,
        help="Compatibility field; the official Transformers backend requires 0",
    )
    parser.add_argument("--max-tokens", type=int, default=2048)
    parser.add_argument(
        "--chunk-duration",
        type=float,
        default=120.0,
        help="Own this many seconds per chunk before adding bounded context",
    )
    parser.add_argument(
        "--chunk-context",
        type=float,
        default=DEFAULT_CHUNK_CONTEXT_SECONDS,
        help=(
            "Decode this many extra seconds on each side, then reconcile the "
            "overlap with forced-alignment timestamps"
        ),
    )
    parser.add_argument(
        "--final-outro-exemption-seconds",
        type=float,
        default=DEFAULT_FINAL_OUTRO_EXEMPTION_SECONDS,
        help=(
            "Explicitly permit at most this many uncovered seconds after the "
            "last aligned item of the final ownership chunk; requires external "
            "human or publisher evidence and is capped at 30 seconds"
        ),
    )
    parser.add_argument("--max-sentence-characters", type=int, default=160)
    parser.add_argument("--device", default="cuda:0")
    parser.add_argument(
        "--dtype",
        choices=("float16", "bfloat16"),
        default="bfloat16",
    )
    parser.add_argument(
        "--attention-implementation",
        choices=("sdpa", "eager"),
        default="sdpa",
        help="Use built-in attention implementations; FlashAttention is not required",
    )
    parser.add_argument(
        "--verbose",
        action=argparse.BooleanOptionalAction,
        default=True,
    )
    replacement = parser.add_mutually_exclusive_group()
    replacement.add_argument("--retranscribe", action="store_true")
    replacement.add_argument("--realign", action="store_true")
    return parser.parse_args()


def raw_backend_options(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "backend": BACKEND,
        "transformers_version": TRANSFORMERS_PACKAGE_VERSION,
        "torch_version": TORCH_PUBLIC_VERSION,
        "device": args.device,
        "dtype": args.dtype,
        "attention_implementation": args.attention_implementation,
        "max_inference_batch_size": MAX_INFERENCE_BATCH_SIZE,
        "final_outro_exemption_seconds": args.final_outro_exemption_seconds,
        **audio_decode_options(args),
        **language_conditioning_options(args),
    }


def aligned_backend_options(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "backend": BACKEND,
        "transformers_version": TRANSFORMERS_PACKAGE_VERSION,
        "torch_version": TORCH_PUBLIC_VERSION,
        "device": args.device,
        "dtype": args.dtype,
        "attention_implementation": args.attention_implementation,
        "max_inference_batch_size": MAX_INFERENCE_BATCH_SIZE,
        "chunk_context_seconds": args.chunk_context,
        "boundary_reconciliation": BOUNDARY_RECONCILIATION_METHOD,
        "alignment_coverage_guard": ALIGNMENT_COVERAGE_GUARD,
        "aligned_gap_guard": ALIGNED_GAP_GUARD,
        "final_outro_exemption_seconds": args.final_outro_exemption_seconds,
        **audio_decode_options(args),
        **language_conditioning_options(args),
    }


def validated_audio_decode_profile(value: Any) -> str:
    if value not in (LEGACY_AUDIO_DECODE_PROFILE, NORMALIZED_AUDIO_DECODE_PROFILE):
        raise ValueError("unsupported audio decode profile")
    return str(value)


def language_conditioning_options(args: argparse.Namespace) -> dict[str, str]:
    mode = validated_language_conditioning(
        getattr(args, "asr_language_conditioning", SYSTEM_LANGUAGE_CONDITIONING)
    )
    return {} if mode == SYSTEM_LANGUAGE_CONDITIONING else {"asr_language_conditioning": mode}


def audio_decode_options(args: argparse.Namespace) -> dict[str, str]:
    profile = validated_audio_decode_profile(
        getattr(args, "audio_decode_profile", LEGACY_AUDIO_DECODE_PROFILE)
    )
    # Omission retains the byte-level historical options contract.
    return {} if profile == LEGACY_AUDIO_DECODE_PROFILE else {"audio_decode_profile": profile}


def legacy_raw_backend_options(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "backend": LEGACY_BACKEND,
        "qwen_asr_version": LEGACY_QWEN_ASR_PACKAGE_VERSION,
        "torch_version": LEGACY_TORCH_PUBLIC_VERSION,
        "device": args.device,
        "dtype": args.dtype,
        "attention_implementation": args.attention_implementation,
        "max_inference_batch_size": MAX_INFERENCE_BATCH_SIZE,
        "final_outro_exemption_seconds": args.final_outro_exemption_seconds,
    }


def legacy_aligned_backend_options(args: argparse.Namespace) -> dict[str, Any]:
    return {
        **legacy_raw_backend_options(args),
        "chunk_context_seconds": args.chunk_context,
        "boundary_reconciliation": BOUNDARY_RECONCILIATION_METHOD,
        "alignment_coverage_guard": ALIGNMENT_COVERAGE_GUARD,
        "aligned_gap_guard": ALIGNED_GAP_GUARD,
    }


def validated_final_outro_exemption_seconds(value: Any) -> float:
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value < 0.0
        or value > MAX_FINAL_OUTRO_EXEMPTION_SECONDS
    ):
        raise ValueError(
            "final outro exemption must be between 0 and 30 seconds"
        )
    return float(value)


def _validated_boundary_number(value: Any, *, field: str) -> float:
    return float(finite_document_number(value, field=field))


def _validate_repeated_token_indel_evidence(
    seam: dict[str, Any],
    *,
    index: int,
) -> None:
    repair = seam.get("match_run_repair")
    expected_keys = {
        "method",
        "indel_side",
        "repeated_text",
        "indel_item_count",
        "indel_character_count",
        "reused_edge_pair_count",
        "discarded_candidate_edge",
        "discarded_candidate_pair_count",
        "diagonal_offsets",
        "earlier_run",
        "later_run_before",
        "later_run_after",
        "alternative_delta_margin_seconds",
        "selected_anchor_source",
        "selected_anchor_pair",
        "resulting_cut",
        "post_repair_run_count",
        "post_repair_pair_count",
        "ownership_cut_consistent",
    }
    if not isinstance(repair, dict) or set(repair) != expected_keys:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid indel repair evidence"
        )

    def validated_integer(value: Any, *, field: str, minimum: int = 0) -> int:
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < minimum
        ):
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        return value

    def validated_range(value: Any, *, field: str) -> tuple[int, int]:
        if not isinstance(value, list) or len(value) != 2:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        start = validated_integer(value[0], field=field)
        end = validated_integer(value[1], field=field)
        if start > end:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        return start, end

    def validated_run(value: Any, *, field: str) -> dict[str, Any]:
        if not isinstance(value, dict) or set(value) != {
            "left",
            "right",
            "characters",
            "max_pair_delta_seconds",
        }:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        left = validated_range(value["left"], field=f"{field} left range")
        right = validated_range(value["right"], field=f"{field} right range")
        characters = validated_integer(
            value["characters"],
            field=f"{field} characters",
            minimum=MIN_SEAM_ANCHOR_RUN_CHARACTERS,
        )
        maximum_delta = _validated_boundary_number(
            value["max_pair_delta_seconds"],
            field=f"boundary seam {index} {field} maximum pair delta",
        )
        if maximum_delta < 0.0 or maximum_delta > SEAM_MATCH_TOLERANCE_SECONDS:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        left_item_count = left[1] - left[0] + 1
        right_item_count = right[1] - right[0] + 1
        if left_item_count != right_item_count or characters < left_item_count:
            raise ValueError(
                f"raw ASR boundary seam {index} has inconsistent {field} span"
            )
        return {
            "left": left,
            "right": right,
            "characters": characters,
            "maximum_delta": maximum_delta,
        }

    indel_items = validated_integer(
        repair["indel_item_count"], field="indel item count", minimum=1
    )
    indel_characters = validated_integer(
        repair["indel_character_count"],
        field="indel character count",
        minimum=1,
    )
    if (
        repair["method"] != REPEATED_TOKEN_INDEL_AMBIGUITY_RESOLUTION
        or repair["indel_side"] != "right"
        or indel_items != 1
        or indel_characters != 1
        or repair["discarded_candidate_edge"] != "later-prefix"
        or repair["selected_anchor_source"] != "earlier-tight-run"
        or repair["ownership_cut_consistent"] is not True
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid indel repair evidence"
        )
    repeated_text = repair["repeated_text"]
    if (
        not isinstance(repeated_text, str)
        or repeated_text != cleaned_alignment_text(repeated_text)
        or len(cleaned_alignment_text(repeated_text)) != 1
        or seam.get("anchor_text") != repeated_text
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid repeated indel token"
        )
    reused_pairs = validated_integer(
        repair["reused_edge_pair_count"],
        field="reused edge pair count",
        minimum=1,
    )
    discarded_pairs = validated_integer(
        repair["discarded_candidate_pair_count"],
        field="discarded candidate pair count",
        minimum=1,
    )
    if reused_pairs != discarded_pairs or reused_pairs > 2:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid indel repair width"
        )

    offsets = repair["diagonal_offsets"]
    if (
        not isinstance(offsets, list)
        or len(offsets) != 2
        or any(
            not isinstance(value, int) or isinstance(value, bool)
            for value in offsets
        )
        or offsets[1] != offsets[0] + 1
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid indel diagonal offsets"
        )
    earlier = validated_run(repair["earlier_run"], field="earlier run")
    later_before = validated_run(
        repair["later_run_before"], field="later run before repair"
    )
    later_after = validated_run(
        repair["later_run_after"], field="later run after repair"
    )
    if (
        earlier["right"][0] - earlier["left"][0] != offsets[0]
        or earlier["right"][1] - earlier["left"][1] != offsets[0]
        or later_before["right"][0] - later_before["left"][0]
        != offsets[1]
        or later_before["right"][1] - later_before["left"][1]
        != offsets[1]
        or later_after["right"][0] - later_after["left"][0]
        != offsets[1]
        or later_after["right"][1] - later_after["left"][1]
        != offsets[1]
        or later_after["left"][1] != later_before["left"][1]
        or later_after["right"][1] != later_before["right"][1]
        or earlier["maximum_delta"] > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
        or later_after["maximum_delta"]
        > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
        or later_before["characters"] - later_after["characters"]
        != discarded_pairs
        or later_after["characters"] < 2 * earlier["characters"]
        or later_before["left"][0]
        != earlier["left"][1] - discarded_pairs + 1
        or later_before["right"][0] != earlier["right"][1]
        or later_after["left"][0]
        != later_before["left"][0] + discarded_pairs
        or later_after["right"][0]
        != later_before["right"][0] + discarded_pairs
        or seam.get("anchor_run_characters") != earlier["characters"]
        or abs(
            float(seam.get("anchor_run_max_pair_delta_seconds", -1.0))
            - earlier["maximum_delta"]
        )
        > 0.001
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has inconsistent indel run evidence"
        )

    margins = repair["alternative_delta_margin_seconds"]
    if not isinstance(margins, dict) or set(margins) != {
        "minimum",
        "mean",
        "maximum",
    }:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid indel timing evidence"
        )
    minimum_margin = _validated_boundary_number(
        margins["minimum"],
        field=f"boundary seam {index} minimum indel margin",
    )
    mean_margin = _validated_boundary_number(
        margins["mean"],
        field=f"boundary seam {index} mean indel margin",
    )
    maximum_margin = _validated_boundary_number(
        margins["maximum"],
        field=f"boundary seam {index} maximum indel margin",
    )
    if not (
        0.0 <= minimum_margin <= mean_margin <= maximum_margin
        and mean_margin >= 0.25
        and maximum_margin <= later_before["maximum_delta"] + 0.001
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has insufficient indel timing evidence"
        )

    selected_pair_value = repair["selected_anchor_pair"]
    if (
        not isinstance(selected_pair_value, list)
        or len(selected_pair_value) != 2
        or any(
            not isinstance(value, int) or isinstance(value, bool) or value < 0
            for value in selected_pair_value
        )
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid selected anchor pair"
        )
    selected_pair = (selected_pair_value[0], selected_pair_value[1])
    if not (
        earlier["left"][0] <= selected_pair[0] <= earlier["left"][1]
        and earlier["right"][0] <= selected_pair[1] <= earlier["right"][1]
        and selected_pair[1] - selected_pair[0] == offsets[0]
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} selected anchor is outside its tight run"
        )
    resulting_cut = repair["resulting_cut"]
    if not isinstance(resulting_cut, dict) or set(resulting_cut) != {
        "left_stop",
        "right_start",
    }:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid indel ownership cut"
        )
    left_stop = validated_integer(
        resulting_cut["left_stop"], field="indel left stop"
    )
    right_start = validated_integer(
        resulting_cut["right_start"], field="indel right start"
    )
    expected_cut = (
        (selected_pair[0] + 1, selected_pair[1] + 1)
        if seam.get("anchor_owner") == "left"
        else selected_pair
    )
    if (left_stop, right_start) != expected_cut:
        raise ValueError(
            f"raw ASR boundary seam {index} indel cut does not match its anchor"
        )
    run_count = validated_integer(
        repair["post_repair_run_count"],
        field="post-repair run count",
        minimum=2,
    )
    pair_count = validated_integer(
        repair["post_repair_pair_count"],
        field="post-repair pair count",
        minimum=run_count,
    )
    if (
        seam.get("ambiguity_checked_run_count") != run_count
        or seam.get("ambiguity_checked_pair_count") != pair_count
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} indel counts do not match"
        )


def _validated_bounded_candidate_proof(
    seam: dict[str, Any],
    *,
    index: int,
    left_segment: dict[str, Any],
    right_segment: dict[str, Any],
) -> dict[str, Any]:
    """Bind one bounded candidate window to both decoded character streams."""

    repair = seam.get("match_run_repair")
    proof = repair.get("candidate_proof") if isinstance(repair, dict) else None
    if not isinstance(proof, dict) or set(proof) != {
        "window_seconds",
        "left_items",
        "right_items",
    }:
        raise ValueError(f"raw ASR boundary seam {index} has invalid candidate proof")
    seam_seconds = _validated_boundary_number(
        seam.get("seam_seconds"), field=f"boundary seam {index} time"
    )
    window = proof["window_seconds"]
    if not isinstance(window, list) or len(window) != 2:
        raise ValueError(f"raw ASR boundary seam {index} has invalid candidate window")
    window_start, window_end = (
        _validated_boundary_number(
            value, field=f"boundary seam {index} candidate window"
        )
        for value in window
    )
    expected_window = (
        max(
            float(left_segment["decode_start"]),
            float(right_segment["decode_start"]),
            seam_seconds - SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
        ),
        min(
            float(left_segment["decode_end"]),
            float(right_segment["decode_end"]),
            seam_seconds + SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
        ),
    )
    if (
        not window_start < window_end
        or abs(window_start - expected_window[0]) > 0.001
        or abs(window_end - expected_window[1]) > 0.001
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} candidate window is not reproducible"
        )

    def validated_side(
        value: Any, *, side: str, segment: dict[str, Any]
    ) -> tuple[list[dict[str, Any]], list[tuple[int, dict[str, Any]]]]:
        if not isinstance(value, list) or not 3 <= len(value) <= 128:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {side} candidate items"
            )
        decoded = cleaned_alignment_text(str(segment.get("decoded_text", "")))
        records: list[dict[str, Any]] = []
        for proof_index, item in enumerate(value):
            expected_keys = {
                "side",
                "global_index",
                "decoded_character_span",
                "cleaned_text",
                "start_seconds",
                "end_seconds",
            }
            if not isinstance(item, dict) or set(item) != expected_keys:
                raise ValueError(
                    f"raw ASR boundary seam {index} has invalid {side} proof item"
                )
            global_index = item["global_index"]
            span = item["decoded_character_span"]
            text = item["cleaned_text"]
            if (
                item["side"] != side
                or not isinstance(global_index, int)
                or isinstance(global_index, bool)
                or global_index < 0
                or not isinstance(span, list)
                or len(span) != 2
                or any(
                    not isinstance(offset, int) or isinstance(offset, bool)
                    for offset in span
                )
                or span[0] < 0
                or span[1] != span[0] + 1
                or span[1] > len(decoded)
                or not isinstance(text, str)
                or cleaned_alignment_text(text) != text
                or len(text) != 1
                or decoded[span[0] : span[1]] != text
            ):
                raise ValueError(
                    f"raw ASR boundary seam {index} {side} proof item is not decode-bound"
                )
            start = _validated_boundary_number(
                item["start_seconds"],
                field=f"boundary seam {index} {side} proof start",
            )
            end = _validated_boundary_number(
                item["end_seconds"],
                field=f"boundary seam {index} {side} proof end",
            )
            if (
                end < start
                or start + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS
                < float(segment["decode_start"])
                or end
                > float(segment["decode_end"])
                + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS
                or (
                    proof_index
                    and (
                        global_index != records[-1]["global_index"] + 1
                        or span[0] != records[-1]["decoded_character_span"][1]
                        or start + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS
                        < records[-1]["start_seconds"]
                    )
                )
            ):
                raise ValueError(
                    f"raw ASR boundary seam {index} has discontinuous {side} proof"
                )
            records.append({**item, "start_seconds": start, "end_seconds": end})
        candidate_positions = [
            proof_index
            for proof_index, item in enumerate(records)
            if window_start
            <= (item["start_seconds"] + item["end_seconds"]) / 2.0
            <= window_end
        ]
        if candidate_positions != list(range(1, len(records) - 1)):
            raise ValueError(
                f"raw ASR boundary seam {index} {side} candidate proof is not bounded"
            )
        return records, [
            (
                item["global_index"],
                {
                    "text": item["cleaned_text"],
                    "start": item["start_seconds"],
                    "end": item["end_seconds"],
                },
            )
            for item in records[1:-1]
        ]

    left_records, left_candidates = validated_side(
        proof["left_items"], side="left", segment=left_segment
    )
    right_records, right_candidates = validated_side(
        proof["right_items"], side="right", segment=right_segment
    )
    return {
        "seam_seconds": seam_seconds,
        "left_items": left_records,
        "right_items": right_records,
        "left_candidates": left_candidates,
        "right_candidates": right_candidates,
    }


def _validated_proof_selected_anchor(
    seam: dict[str, Any],
    *,
    index: int,
    repaired_runs: list[tuple[list[tuple[int, int]], int, float]],
    allowed_anchor_runs: list[list[tuple[int, int]]],
    left_candidates: list[tuple[int, dict[str, Any]]],
    right_candidates: list[tuple[int, dict[str, Any]]],
    matched_characters: int,
    reject_cut_ties: bool = False,
) -> dict[str, Any]:
    """Bind proof-derived anchor, cut and retained-run counts to the seam."""

    repair = seam["match_run_repair"]
    selected = _selected_match_run_anchor(
        repaired_runs,
        left_candidates,
        right_candidates,
        seam_seconds=float(seam["seam_seconds"]),
        reject_cut_ties=reject_cut_ties,
    )
    allowed_pairs = {
        (
            left_candidates[left_local][0],
            right_candidates[right_local][0],
        )
        for run in allowed_anchor_runs
        for left_local, right_local in run
    }
    if selected is None:
        raise ValueError(
            f"raw ASR boundary seam {index} candidate proof has no unique anchor cut"
        )
    left_stop, right_start = selected["cut"]
    consistent, checked_runs, checked_pairs = _ownership_cut_consistency(
        repaired_runs,
        left_candidates,
        right_candidates,
        left_stop=left_stop,
        right_start=right_start,
    )
    if (
        selected["pair"] not in allowed_pairs
        or repair.get("selected_anchor_pair") != list(selected["pair"])
        or repair.get("resulting_cut")
        != {"left_stop": left_stop, "right_start": right_start}
        or seam.get("anchor_text") != selected["text"]
        or seam.get("anchor_owner") != selected["owner"]
        or seam.get("anchor_run_characters") != selected["characters"]
        or abs(
            _validated_boundary_number(
                seam.get("anchor_midpoint_seconds"),
                field=f"boundary seam {index} anchor midpoint",
            )
            - selected["midpoint"]
        )
        > 0.001
        or abs(
            _validated_boundary_number(
                seam.get("anchor_run_max_pair_delta_seconds"),
                field=f"boundary seam {index} anchor delta",
            )
            - selected["maximum_delta"]
        )
        > 0.001
        or seam.get("matched_characters") != matched_characters
        or seam.get("ambiguity_checked_run_count") != checked_runs
        or seam.get("ambiguity_checked_pair_count") != checked_pairs
        or not consistent
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} anchor or cut is not proof-derived"
        )
    return {
        "left_stop": left_stop,
        "right_start": right_start,
        "checked_runs": checked_runs,
        "checked_pairs": checked_pairs,
    }


def _validate_zero_duration_right_indel_candidate_proof(
    seam: dict[str, Any],
    *,
    index: int,
    left_segment: dict[str, Any],
    right_segment: dict[str, Any],
) -> dict[str, Any]:
    """Recompute the narrow repair only from decoded-text-bound item proof."""

    repair = seam.get("match_run_repair")
    if not isinstance(repair, dict) or set(repair) != {
        "method",
        "indel_side",
        "candidate_proof",
        "selected_anchor_source",
        "selected_anchor_pair",
        "resulting_cut",
    }:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid zero-duration indel proof"
        )
    if (
        repair["method"] != ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION
        or repair["indel_side"] != "right"
        or repair["selected_anchor_source"] != "nearest-tight-main-run"
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid zero-duration indel proof"
        )

    validated_proof = _validated_bounded_candidate_proof(
        seam,
        index=index,
        left_segment=left_segment,
        right_segment=right_segment,
    )
    seam_seconds = validated_proof["seam_seconds"]
    left_records = validated_proof["left_items"]
    right_records = validated_proof["right_items"]
    left_candidates = validated_proof["left_candidates"]
    right_candidates = validated_proof["right_candidates"]

    matched_characters, reliable_runs, edge_runs = _reliable_match_run_stages(
        left_candidates,
        right_candidates,
        seam_seconds=seam_seconds,
    )
    if (
        edge_runs != reliable_runs
        or _repair_right_extra_repeated_token_indel_bubble(
            reliable_runs, left_candidates, right_candidates
        )
        is not None
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} proof follows another repair path"
        )
    recomputed = _repair_zero_duration_right_indel_weak_bridge(
        reliable_runs,
        left_candidates,
        right_candidates,
    )
    if recomputed is None:
        raise ValueError(
            f"raw ASR boundary seam {index} candidate proof does not prove the repair"
        )
    repaired_runs, main_runs, _ = recomputed

    validated_anchor = _validated_proof_selected_anchor(
        seam,
        index=index,
        repaired_runs=repaired_runs,
        allowed_anchor_runs=main_runs,
        left_candidates=left_candidates,
        right_candidates=right_candidates,
        matched_characters=matched_characters,
    )
    left_stop = validated_anchor["left_stop"]
    right_start = validated_anchor["right_start"]

    original_consistent, _, _ = _ownership_cut_consistency(
        reliable_runs,
        left_candidates,
        right_candidates,
        left_stop=left_stop,
        right_start=right_start,
    )
    before_characters = sum(
        _match_run_characters([pair], left_candidates)
        for run, _, _ in repaired_runs
        for pair in run
        if _match_run_pair_side(
            [pair],
            left_candidates,
            right_candidates,
            seam_seconds=seam_seconds,
        )
        == "before"
    )
    after_characters = sum(
        _match_run_characters([pair], left_candidates)
        for run, _, _ in repaired_runs
        for pair in run
        if _match_run_pair_side(
            [pair],
            left_candidates,
            right_candidates,
            seam_seconds=seam_seconds,
        )
        == "after"
    )
    if (
        original_consistent
        or before_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
        or after_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} cut is not proof-derived"
        )
    return {
        "left_items": left_records,
        "right_items": right_records,
        "left_stop": left_stop,
        "right_start": right_start,
    }


def _validate_single_axis_weak_run_candidate_proof(
    seam: dict[str, Any],
    *,
    index: int,
    left_segment: dict[str, Any],
    right_segment: dict[str, Any],
) -> dict[str, Any]:
    """Recompute the atomic weak-run repair from the common bounded proof."""

    repair = seam.get("match_run_repair")
    if not isinstance(repair, dict) or set(repair) != {
        "method",
        "candidate_proof",
        "selected_anchor_source",
        "selected_anchor_pair",
        "resulting_cut",
    } or (
        repair["method"] != SINGLE_AXIS_WEAK_RUN_AMBIGUITY_RESOLUTION
        or repair["selected_anchor_source"] != "nearest-tight-backbone-run"
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid single-axis repair proof"
        )
    proof = _validated_bounded_candidate_proof(
        seam,
        index=index,
        left_segment=left_segment,
        right_segment=right_segment,
    )
    matched, dominated, edge_runs = _reliable_match_run_stages(
        proof["left_candidates"],
        proof["right_candidates"],
        seam_seconds=proof["seam_seconds"],
    )
    if dominated == edge_runs:
        repeated = _repair_right_extra_repeated_token_indel_bubble(
            edge_runs,
            proof["left_candidates"],
            proof["right_candidates"],
        )
        if repeated is not None or _repair_zero_duration_right_indel_weak_bridge(
            edge_runs,
            proof["left_candidates"],
            proof["right_candidates"],
        ) is not None:
            raise ValueError(
                f"raw ASR boundary seam {index} proof belongs to an earlier repair"
            )
    recomputed = _repair_single_axis_dominated_weak_runs(
        edge_runs,
        proof["left_candidates"],
        proof["right_candidates"],
        seam_seconds=proof["seam_seconds"],
    )
    if recomputed is None:
        raise ValueError(
            f"raw ASR boundary seam {index} proof does not prove atomic weak-run removal"
        )
    repaired, tight_runs, _ = recomputed
    cut = _validated_proof_selected_anchor(
        seam,
        index=index,
        repaired_runs=repaired,
        allowed_anchor_runs=tight_runs,
        left_candidates=proof["left_candidates"],
        right_candidates=proof["right_candidates"],
        matched_characters=matched,
        reject_cut_ties=True,
    )
    return {
        "left_items": proof["left_items"],
        "right_items": proof["right_items"],
        "left_stop": cut["left_stop"],
        "right_start": cut["right_start"],
    }


def _validate_identical_window_candidate_proof(
    seam: dict[str, Any],
    *,
    index: int,
    left_segment: dict[str, Any],
    right_segment: dict[str, Any],
) -> dict[str, Any]:
    repair = seam.get("match_run_repair")
    if not isinstance(repair, dict) or set(repair) != {
        "method", "candidate_proof", "selected_anchor_pair", "resulting_cut"
    } or repair["method"] != IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION:
        raise ValueError(f"raw ASR boundary seam {index} has invalid identical-window proof")
    proof = _validated_bounded_candidate_proof(
        seam, index=index, left_segment=left_segment, right_segment=right_segment
    )
    matched, _, runs = _reliable_match_run_stages(
        proof["left_candidates"], proof["right_candidates"],
        seam_seconds=proof["seam_seconds"],
    )
    selected = _identical_window_preserved_cut(
        runs, proof["left_candidates"], proof["right_candidates"],
        seam_seconds=proof["seam_seconds"],
    )
    if selected is None:
        raise ValueError(f"raw ASR boundary seam {index} does not prove an identical window")
    left_stop, right_start = selected["cut"]
    expected = {
        "anchor_text": selected["text"],
        "anchor_owner": selected["owner"],
        "anchor_run_characters": selected["characters"],
        "anchor_midpoint_seconds": rounded_seconds(selected["midpoint"]),
        "anchor_run_max_pair_delta_seconds": rounded_seconds(selected["maximum_delta"]),
        "matched_characters": matched,
        "ambiguity_checked_run_count": len(runs),
        "ambiguity_checked_pair_count": sum(len(run) for run, _, _ in runs),
    }
    if (
        any(seam.get(key) != value for key, value in expected.items())
        or repair["selected_anchor_pair"] != list(selected["pair"])
        or repair["resulting_cut"] != {"left_stop": left_stop, "right_start": right_start}
    ):
        raise ValueError(f"raw ASR boundary seam {index} identical-window cut is not proof-derived")
    return {
        "left_items": proof["left_items"],
        "right_items": proof["right_items"],
        "left_stop": left_stop,
        "right_start": right_start,
    }


def _validate_exhausted_side_context_anchor(
    seam: dict[str, Any],
    *,
    index: int,
    left_segment: dict[str, Any],
    right_segment: dict[str, Any],
) -> None:
    expected_keys = {
        "left_chunk_id",
        "right_chunk_id",
        "seam_seconds",
        "strategy",
        "fallback_method",
        "matched_characters",
        "anchor_text",
        "anchor_midpoint_seconds",
        "anchor_owner",
        "anchor_run_characters",
        "anchor_run_max_pair_delta_seconds",
        "exhausted_side",
        "default_window_seconds",
        "shared_window_seconds",
        "expanded_window_seconds",
        "left_terminal_item_index",
        "terminal_alignment_end_seconds",
        "uncovered_to_seam_seconds",
        "right_default_before_characters",
        "right_default_after_characters",
        "right_crossing_item",
        "left_alignment_item_count",
        "right_alignment_item_count",
        "expanded_run_count",
        "expanded_pair_count",
        "anchor_run_text",
        "anchor_pair",
        "anchor_pair_delta_seconds",
        "anchor_distance_to_seam_seconds",
        "discarded_exhausted_tail",
        "last_retained_left_end_seconds",
        "first_retained_right_start_seconds",
        "handoff_gap_seconds",
        "left_stop",
        "right_start",
        "ownership_cut_consistent",
        "bridge_gap_guard",
    }
    if set(seam) != expected_keys:
        raise ValueError(
            f"raw ASR boundary seam {index} has partial exhausted-side evidence"
        )

    def validated_integer(value: Any, *, field: str, minimum: int = 0) -> int:
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < minimum
        ):
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        return value

    def validated_window(value: Any, *, field: str) -> tuple[float, float]:
        if not isinstance(value, list) or len(value) != 2:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        start = _validated_boundary_number(
            value[0], field=f"boundary seam {index} {field} start"
        )
        end = _validated_boundary_number(
            value[1], field=f"boundary seam {index} {field} end"
        )
        if start >= end:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid {field}"
            )
        return start, end

    seam_seconds = _validated_boundary_number(
        seam["seam_seconds"], field=f"boundary seam {index} timestamp"
    )
    default_window = validated_window(
        seam["default_window_seconds"], field="default window"
    )
    shared_window = validated_window(
        seam["shared_window_seconds"], field="shared window"
    )
    expanded_window = validated_window(
        seam["expanded_window_seconds"], field="expanded window"
    )
    expected_shared_window = (
        max(
            finite_document_number(
                left_segment.get("decode_start"),
                field=f"boundary seam {index} left decode start",
            ),
            finite_document_number(
                right_segment.get("decode_start"),
                field=f"boundary seam {index} right decode start",
            ),
        ),
        min(
            finite_document_number(
                left_segment.get("decode_end"),
                field=f"boundary seam {index} left decode end",
            ),
            finite_document_number(
                right_segment.get("decode_end"),
                field=f"boundary seam {index} right decode end",
            ),
        ),
    )
    terminal_end = _validated_boundary_number(
        seam["terminal_alignment_end_seconds"],
        field=f"boundary seam {index} terminal alignment end",
    )
    uncovered = _validated_boundary_number(
        seam["uncovered_to_seam_seconds"],
        field=f"boundary seam {index} uncovered duration",
    )
    anchor_midpoint = _validated_boundary_number(
        seam["anchor_midpoint_seconds"],
        field=f"boundary seam {index} exhausted anchor midpoint",
    )
    anchor_distance = _validated_boundary_number(
        seam["anchor_distance_to_seam_seconds"],
        field=f"boundary seam {index} exhausted anchor distance",
    )
    anchor_delta = _validated_boundary_number(
        seam["anchor_pair_delta_seconds"],
        field=f"boundary seam {index} exhausted anchor pair delta",
    )
    run_delta = _validated_boundary_number(
        seam["anchor_run_max_pair_delta_seconds"],
        field=f"boundary seam {index} exhausted anchor run delta",
    )
    left_ownership_start = finite_document_number(
        left_segment.get("start"),
        field=f"boundary seam {index} left ownership start",
    )
    effective_minimum_shortfall = max(
        MIN_EXHAUSTED_ALIGNMENT_SHORTFALL_SECONDS,
        0.15 * (seam_seconds - left_ownership_start),
    )
    expected_default_window = (
        max(
            shared_window[0],
            seam_seconds - SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
        ),
        min(
            shared_window[1],
            seam_seconds + SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
        ),
    )
    if (
        seam.get("fallback_method")
        != EXHAUSTED_SIDE_CONTEXT_ANCHOR_METHOD
        or seam.get("exhausted_side") != "left"
        or seam.get("anchor_owner") != "left"
        or seam.get("ownership_cut_consistent") is not True
        or expanded_window != shared_window
        or any(
            abs(actual - expected) > 0.001
            for actual, expected in zip(
                shared_window,
                expected_shared_window,
                strict=True,
            )
        )
        or shared_window[0] >= seam_seconds
        or shared_window[1] <= seam_seconds
        or seam_seconds - shared_window[0]
        > MAX_EXHAUSTED_SHARED_CONTEXT_SECONDS + 0.001
        or shared_window[1] - seam_seconds
        > MAX_EXHAUSTED_SHARED_CONTEXT_SECONDS + 0.001
        or any(
            abs(actual - expected) > 0.001
            for actual, expected in zip(
                default_window,
                expected_default_window,
                strict=True,
            )
        )
        or abs((seam_seconds - terminal_end) - uncovered) > 0.001
        or not effective_minimum_shortfall
        <= uncovered
        <= MAX_EXHAUSTED_ALIGNMENT_SHORTFALL_SECONDS
        or abs(anchor_midpoint - terminal_end)
        > SEAM_ANCHOR_SEARCH_RADIUS_SECONDS
        or terminal_end - SEAM_ANCHOR_SEARCH_RADIUS_SECONDS
        < shared_window[0] - 0.001
        or terminal_end + SEAM_ANCHOR_SEARCH_RADIUS_SECONDS
        > shared_window[1] + 0.001
        or not shared_window[0]
        <= anchor_midpoint
        <= terminal_end + anchor_delta / 2.0 + 0.001
        or not terminal_end < default_window[0] < seam_seconds
        or abs(abs(anchor_midpoint - seam_seconds) - anchor_distance) > 0.001
        or anchor_delta < 0.0
        or run_delta < anchor_delta
        or run_delta > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid exhausted-side bounds"
        )

    validated_integer(
        seam["right_default_before_characters"],
        field="right default before characters",
        minimum=MIN_SEAM_ANCHOR_RUN_CHARACTERS,
    )
    validated_integer(
        seam["right_default_after_characters"],
        field="right default after characters",
        minimum=MIN_SEAM_ANCHOR_RUN_CHARACTERS,
    )
    crossing_item = seam["right_crossing_item"]
    if not isinstance(crossing_item, dict) or set(crossing_item) != {
        "index",
        "start_seconds",
        "end_seconds",
    }:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid right crossing item"
        )
    crossing_index = validated_integer(
        crossing_item["index"], field="right crossing item index"
    )
    crossing_start = _validated_boundary_number(
        crossing_item["start_seconds"],
        field=f"boundary seam {index} crossing item start",
    )
    crossing_end = _validated_boundary_number(
        crossing_item["end_seconds"],
        field=f"boundary seam {index} crossing item end",
    )
    crossing_midpoint = (crossing_start + crossing_end) / 2.0
    if not (
        crossing_start < seam_seconds < crossing_end
        and default_window[0] <= crossing_midpoint <= default_window[1]
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid right crossing item"
        )
    run_count = validated_integer(
        seam["expanded_run_count"],
        field="expanded run count",
        minimum=1,
    )
    validated_integer(
        seam["expanded_pair_count"],
        field="expanded pair count",
        minimum=run_count,
    )
    anchor_pair = seam["anchor_pair"]
    if (
        not isinstance(anchor_pair, list)
        or len(anchor_pair) != 2
        or any(
            not isinstance(value, int) or isinstance(value, bool) or value < 0
            for value in anchor_pair
        )
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid exhausted anchor pair"
        )
    left_stop = validated_integer(seam["left_stop"], field="left stop")
    right_start = validated_integer(seam["right_start"], field="right start")
    if (left_stop, right_start) != (
        anchor_pair[0] + 1,
        anchor_pair[1] + 1,
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} exhausted cut does not match anchor"
        )

    terminal_index = validated_integer(
        seam["left_terminal_item_index"], field="left terminal item index"
    )
    left_item_count = validated_integer(
        seam["left_alignment_item_count"],
        field="left alignment item count",
        minimum=1,
    )
    right_item_count = validated_integer(
        seam["right_alignment_item_count"],
        field="right alignment item count",
        minimum=1,
    )
    if (
        terminal_index + 1 != left_item_count
        or left_stop > left_item_count
        or crossing_index < right_start
        or crossing_index >= right_item_count
        or right_start > right_item_count
        or left_item_count
        > len(cleaned_alignment_text(str(left_segment.get("decoded_text", ""))))
        or right_item_count
        > len(cleaned_alignment_text(str(right_segment.get("decoded_text", ""))))
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid exhausted item bounds"
        )
    tail = seam["discarded_exhausted_tail"]
    if not isinstance(tail, dict) or set(tail) != {
        "items",
        "characters",
        "duration_seconds",
        "text",
    }:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid discarded tail"
        )
    tail_items = validated_integer(tail["items"], field="discarded tail items")
    tail_characters = validated_integer(
        tail["characters"], field="discarded tail characters"
    )
    tail_duration = _validated_boundary_number(
        tail["duration_seconds"],
        field=f"boundary seam {index} discarded tail duration",
    )
    if (
        not isinstance(tail["text"], str)
        or len(cleaned_alignment_text(tail["text"])) != tail_characters
        or tail_items > MAX_EXHAUSTED_DISCARDED_TAIL_ITEMS
        or tail_characters > MAX_EXHAUSTED_DISCARDED_TAIL_CHARACTERS
        or tail_duration < 0.0
        or tail_duration > MAX_EXHAUSTED_DISCARDED_TAIL_SECONDS
        or terminal_index - left_stop + 1 != tail_items
        or not cleaned_alignment_text(str(left_segment.get("decoded_text", ""))).endswith(
            cleaned_alignment_text(tail["text"])
        )
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid discarded tail"
        )
    last_left_end = _validated_boundary_number(
        seam["last_retained_left_end_seconds"],
        field=f"boundary seam {index} last retained left end",
    )
    first_right_start = _validated_boundary_number(
        seam["first_retained_right_start_seconds"],
        field=f"boundary seam {index} first retained right start",
    )
    handoff_gap = _validated_boundary_number(
        seam["handoff_gap_seconds"],
        field=f"boundary seam {index} handoff gap",
    )
    if (
        abs((terminal_end - last_left_end) - tail_duration) > 0.001
        or abs(max(0.0, first_right_start - last_left_end) - handoff_gap)
        > 0.001
        or handoff_gap > MAX_EXHAUSTED_HANDOFF_GAP_SECONDS
        or not shared_window[0]
        <= anchor_midpoint
        <= last_left_end + anchor_delta / 2.0 + 0.001
        or not shared_window[0] <= first_right_start <= seam_seconds
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid exhausted handoff"
        )
    anchor_run_text = seam["anchor_run_text"]
    if (
        not isinstance(anchor_run_text, str)
        or len(cleaned_alignment_text(anchor_run_text))
        != seam["anchor_run_characters"]
        or seam["anchor_text"] not in anchor_run_text
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid exhausted anchor text"
        )

    bridge_guard = seam["bridge_gap_guard"]
    if not isinstance(bridge_guard, dict) or set(bridge_guard) != {
        "method",
        "status",
        "maximum_unprobed_gap_seconds",
        "maximum_observed_gap_seconds",
        "probes",
    }:
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid bridge gap evidence"
        )
    maximum_observed_gap = _validated_boundary_number(
        bridge_guard["maximum_observed_gap_seconds"],
        field=f"boundary seam {index} maximum bridge gap",
    )
    probes = bridge_guard["probes"]
    if (
        bridge_guard["method"] != EXHAUSTED_BRIDGE_GAP_GUARD
        or bridge_guard["status"] != "verified"
        or bridge_guard["maximum_unprobed_gap_seconds"]
        != MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS
        or maximum_observed_gap < 0.0
        or maximum_observed_gap > uncovered + 0.001
        or not isinstance(probes, list)
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} has invalid bridge gap evidence"
        )
    previous_probe_end = terminal_end
    probe_durations: list[float] = []
    for probe_index, probe in enumerate(probes):
        if not isinstance(probe, dict) or set(probe) != {
            "start_seconds",
            "end_seconds",
            "duration_seconds",
            "acoustic_status",
            "window_seconds",
            "maximum_dbfs",
            "maximum_active_seconds",
            "maximum_active_fraction",
            "active_seconds",
            "active_fraction",
        }:
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid bridge probe {probe_index}"
            )
        probe_start = _validated_boundary_number(
            probe["start_seconds"],
            field=f"boundary seam {index} bridge probe {probe_index} start",
        )
        probe_end = _validated_boundary_number(
            probe["end_seconds"],
            field=f"boundary seam {index} bridge probe {probe_index} end",
        )
        probe_duration = _validated_boundary_number(
            probe["duration_seconds"],
            field=f"boundary seam {index} bridge probe {probe_index} duration",
        )
        active_seconds = _validated_boundary_number(
            probe["active_seconds"],
            field=f"boundary seam {index} bridge probe {probe_index} active seconds",
        )
        active_fraction = _validated_boundary_number(
            probe["active_fraction"],
            field=f"boundary seam {index} bridge probe {probe_index} active fraction",
        )
        if (
            probe["acoustic_status"] != "verified-quiet"
            or probe["window_seconds"] != GAP_SILENCE_WINDOW_SECONDS
            or probe["maximum_dbfs"] != GAP_SILENCE_DBFS
            or probe["maximum_active_seconds"] != GAP_MAX_ACTIVE_SECONDS
            or probe["maximum_active_fraction"] != GAP_MAX_ACTIVE_FRACTION
            or probe_start < terminal_end - 0.001
            or probe_start < previous_probe_end - 0.001
            or probe_end > seam_seconds + 0.001
            or probe_end <= probe_start
            or abs((probe_end - probe_start) - probe_duration) > 0.001
            or probe_duration
            <= MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS
            or active_seconds < 0.0
            or active_seconds > GAP_MAX_ACTIVE_SECONDS
            or active_seconds > probe_duration + 0.001
            or not 0.0 <= active_fraction <= GAP_MAX_ACTIVE_FRACTION
        ):
            raise ValueError(
                f"raw ASR boundary seam {index} has invalid bridge probe {probe_index}"
            )
        previous_probe_end = probe_end
        probe_durations.append(probe_duration)
    if (
        (maximum_observed_gap > MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS)
        != bool(probes)
        or (
            probe_durations
            and abs(maximum_observed_gap - max(probe_durations)) > 0.001
        )
    ):
        raise ValueError(
            f"raw ASR boundary seam {index} bridge probe coverage is inconsistent"
        )


def join_transcript_chunks(texts: list[str], *, language: str) -> str:
    nonempty_texts = [text for text in texts if text]
    separator = "" if language in NO_SPACE_CHUNK_JOIN_LANGUAGES else " "
    return separator.join(nonempty_texts)


def validate_cuda_raw_integrity(
    document: dict[str, Any],
    *,
    args: argparse.Namespace,
    backend_options: dict[str, Any],
    allow_reconciliation_evidence_refresh: bool = False,
) -> None:
    expected_options = {
        "temperature": args.temperature,
        "max_tokens_per_chunk": args.max_tokens,
        "chunk_duration_seconds": args.chunk_duration,
        "chunk_context_seconds": args.chunk_context,
        "boundary_reconciliation": BOUNDARY_RECONCILIATION_METHOD,
        "alignment_coverage_guard": ALIGNMENT_COVERAGE_GUARD,
        "aligned_gap_guard": ALIGNED_GAP_GUARD,
        **backend_options,
    }
    options = document.get("options")
    if options != expected_options:
        raise ValueError("raw ASR decoding options do not match exactly")
    if not isinstance(options, dict):
        raise ValueError("raw ASR decoding options do not match exactly")
    recorded_final_outro = validated_final_outro_exemption_seconds(
        options.get("final_outro_exemption_seconds")
    )
    if recorded_final_outro != args.final_outro_exemption_seconds:
        raise ValueError("raw ASR final outro exemption does not match")
    audio = document.get("audio")
    if not isinstance(audio, dict) or audio.get("sample_rate_hz") != SAMPLE_RATE:
        raise ValueError("raw ASR sample rate does not match the CUDA backend")
    reconciliation = document.get("boundary_reconciliation")
    if (
        not isinstance(reconciliation, dict)
        or reconciliation.get("method") != BOUNDARY_RECONCILIATION_METHOD
        or reconciliation.get("status") not in {"pending", "complete"}
        or reconciliation.get("chunk_context_seconds") != args.chunk_context
    ):
        raise ValueError("raw ASR has invalid boundary reconciliation metadata")
    segments = document.get("segments")
    if not isinstance(segments, list):
        raise ValueError("raw ASR has invalid source chunks")
    recorded_duration = finite_document_number(
        audio.get("duration_seconds"), field="audio duration"
    )
    expected_windows = list(
        audio_chunk_ranges(
            recorded_duration,
            chunk_duration=args.chunk_duration,
            chunk_context=args.chunk_context,
        )
    )
    if len(segments) != len(expected_windows):
        raise ValueError("raw ASR source chunk count does not match its audio windows")
    previous_ownership_end = 0.0
    for index, (segment, expected_window) in enumerate(
        zip(segments, expected_windows, strict=False)
    ):
        if not isinstance(segment, dict):
            raise ValueError(f"raw ASR source chunk {index} is invalid")
        decoded_text = segment.get("decoded_text")
        if not isinstance(decoded_text, str):
            raise ValueError(f"raw ASR source chunk {index} has no decoded text")
        ownership_start = finite_document_number(
            segment.get("start"), field=f"chunk {index} ownership start"
        )
        ownership_end = finite_document_number(
            segment.get("end"), field=f"chunk {index} ownership end"
        )
        decode_start = finite_document_number(
            segment.get("decode_start"), field=f"chunk {index} decode start"
        )
        decode_end = finite_document_number(
            segment.get("decode_end"), field=f"chunk {index} decode end"
        )
        expected_ownership_start = rounded_seconds(
            expected_window.ownership_start
        )
        expected_ownership_end = rounded_seconds(expected_window.ownership_end)
        expected_decode_start = rounded_seconds(expected_window.decode_start)
        expected_decode_end = rounded_seconds(expected_window.decode_end)
        decode_end_shortfall = expected_decode_end - decode_end
        maximum_decode_shortfall = (
            FINAL_AUDIO_DECODE_SHORTFALL_TOLERANCE_SECONDS
            if index == len(expected_windows) - 1
            else AUDIO_DECODE_BOUNDARY_TOLERANCE_SECONDS
        )
        if (
            abs(ownership_start - expected_ownership_start) > 0.001
            or abs(ownership_end - expected_ownership_end) > 0.001
            or abs(decode_start - expected_decode_start) > 0.001
            or decode_end_shortfall < -AUDIO_DECODE_BOUNDARY_TOLERANCE_SECONDS
            or decode_end_shortfall > maximum_decode_shortfall
            or not 0.0 <= decode_start < decode_end
            or decode_end
            > recorded_duration + AUDIO_DECODE_BOUNDARY_TOLERANCE_SECONDS
            or decode_end - decode_start
            > MAX_ALIGNMENT_CHUNK_SECONDS
            + AUDIO_DECODE_BOUNDARY_TOLERANCE_SECONDS
        ):
            raise ValueError(f"raw ASR source chunk {index} has invalid ownership")
        previous_ownership_end = ownership_end
        if reconciliation["status"] == "pending":
            if segment.get("text") != decoded_text:
                raise ValueError("pending raw ASR must preserve each full decoded candidate")
            if "owned_item_start" in segment or "owned_item_stop" in segment:
                raise ValueError("pending raw ASR cannot claim reconciled ownership")
        else:
            owned_start = segment.get("owned_item_start")
            owned_stop = segment.get("owned_item_stop")
            if (
                not isinstance(owned_start, int)
                or not isinstance(owned_stop, int)
                or owned_start < 0
                or owned_stop < owned_start
            ):
                raise ValueError(f"raw ASR source chunk {index} has invalid ownership items")
    if abs(previous_ownership_end - recorded_duration) > 0.1:
        raise ValueError("raw ASR chunk ownership does not cover the full audio")
    seams = reconciliation.get("seams")
    if not isinstance(seams, list):
        raise ValueError("raw ASR boundary reconciliation has invalid seams")
    if reconciliation["status"] == "pending" and seams:
        raise ValueError("pending raw ASR cannot contain completed seam records")
    if reconciliation["status"] == "complete":
        if len(seams) != max(0, len(segments) - 1):
            raise ValueError("raw ASR boundary reconciliation seam count is invalid")
        for index, seam in enumerate(seams):
            if (
                not isinstance(seam, dict)
                or seam.get("left_chunk_id") != index
                or seam.get("right_chunk_id") != index + 1
                or seam.get("strategy")
                not in {
                    "exact-time-anchor",
                    "aligned-gap",
                    EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY,
                }
                or seam.get("seam_seconds") != segments[index].get("end")
            ):
                raise ValueError(f"raw ASR boundary reconciliation seam {index} is invalid")
            matched_characters = seam.get("matched_characters")
            if not isinstance(matched_characters, int) or matched_characters < 0:
                raise ValueError(f"raw ASR boundary seam {index} has invalid confidence")
            if seam["strategy"] in {
                "exact-time-anchor",
                EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY,
            }:
                anchor_run_characters = seam.get("anchor_run_characters")
                anchor_run_max_delta = seam.get(
                    "anchor_run_max_pair_delta_seconds"
                )
                strict_short_anchor = anchor_run_characters == (
                    MIN_STRICT_SEAM_ANCHOR_RUN_CHARACTERS
                )
                missing_refreshable_anchor_delta = (
                    allow_reconciliation_evidence_refresh
                    and seam["strategy"] == "exact-time-anchor"
                    and anchor_run_max_delta is None
                    and anchor_run_characters
                    != MIN_STRICT_SEAM_ANCHOR_RUN_CHARACTERS
                    and seam.get("ambiguity_resolution")
                    not in {
                        REPEATED_TOKEN_INDEL_AMBIGUITY_RESOLUTION,
                        ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION,
                        SINGLE_AXIS_WEAK_RUN_AMBIGUITY_RESOLUTION,
                        IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION,
                    }
                )
                invalid_anchor_delta = not missing_refreshable_anchor_delta and (
                    not isinstance(anchor_run_max_delta, (int, float))
                    or isinstance(anchor_run_max_delta, bool)
                    or not math.isfinite(float(anchor_run_max_delta))
                    or float(anchor_run_max_delta) < 0.0
                    or float(anchor_run_max_delta) > SEAM_MATCH_TOLERANCE_SECONDS
                )
                if (
                    not isinstance(seam.get("anchor_text"), str)
                    or not seam["anchor_text"]
                    or seam.get("anchor_owner") not in {"left", "right"}
                    or not isinstance(anchor_run_characters, int)
                    or anchor_run_characters
                    < MIN_STRICT_SEAM_ANCHOR_RUN_CHARACTERS
                    or matched_characters < anchor_run_characters
                    or invalid_anchor_delta
                    or (
                        strict_short_anchor
                        and (
                            seam.get("anchor_confidence")
                            != "unique-tight-two-character-run"
                            or anchor_run_max_delta is None
                            or float(anchor_run_max_delta)
                            > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
                        )
                    )
                    or (
                        not strict_short_anchor
                        and "anchor_confidence" in seam
                    )
                ):
                    raise ValueError(
                        f"raw ASR boundary seam {index} has an unreliable exact anchor"
                    )
                anchor_midpoint = finite_document_number(
                    seam.get("anchor_midpoint_seconds"),
                    field=f"boundary seam {index} anchor midpoint",
                )
                left_segment = segments[index]
                right_segment = segments[index + 1]
                if not isinstance(left_segment, dict) or not isinstance(
                    right_segment, dict
                ):
                    raise ValueError(
                        f"raw ASR boundary seam {index} has invalid chunks"
                    )
                if seam["strategy"] == "exact-time-anchor":
                    shared_start = max(
                        float(left_segment["decode_start"]),
                        float(right_segment["decode_start"]),
                    )
                    shared_end = min(
                        float(left_segment["decode_end"]),
                        float(right_segment["decode_end"]),
                    )
                    anchor_window_start = max(
                        shared_start,
                        float(seam["seam_seconds"])
                        - SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
                    )
                    anchor_window_end = min(
                        shared_end,
                        float(seam["seam_seconds"])
                        + SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
                    )
                    expected_owner = (
                        "left"
                        if anchor_midpoint <= float(seam["seam_seconds"])
                        else "right"
                    )
                    if (
                        not anchor_window_start
                        <= anchor_midpoint
                        <= anchor_window_end
                        or seam.get("anchor_owner") != expected_owner
                    ):
                        raise ValueError(
                            f"raw ASR boundary seam {index} anchor is outside its search window"
                        )
                ambiguity_resolution = seam.get("ambiguity_resolution")
                ambiguity_run_count = seam.get("ambiguity_checked_run_count")
                ambiguity_pair_count = seam.get("ambiguity_checked_pair_count")
                if ambiguity_resolution is None:
                    if (
                        "ambiguity_checked_run_count" in seam
                        or "ambiguity_checked_pair_count" in seam
                        or "match_run_repair" in seam
                    ):
                        raise ValueError(
                            f"raw ASR boundary seam {index} has partial ambiguity evidence"
                        )
                elif ambiguity_resolution == OWNERSHIP_CUT_AMBIGUITY_RESOLUTION:
                    if (
                        not isinstance(ambiguity_run_count, int)
                        or isinstance(ambiguity_run_count, bool)
                        or ambiguity_run_count < 2
                        or not isinstance(ambiguity_pair_count, int)
                        or isinstance(ambiguity_pair_count, bool)
                        or ambiguity_pair_count < ambiguity_run_count
                        or strict_short_anchor
                        or "match_run_repair" in seam
                    ):
                        raise ValueError(
                            f"raw ASR boundary seam {index} has invalid ambiguity evidence"
                        )
                elif (
                    ambiguity_resolution
                    == REPEATED_TOKEN_INDEL_AMBIGUITY_RESOLUTION
                ):
                    if strict_short_anchor:
                        raise ValueError(
                            f"raw ASR boundary seam {index} has invalid indel anchor"
                        )
                    _validate_repeated_token_indel_evidence(
                        seam,
                        index=index,
                    )
                    repair = seam["match_run_repair"]
                    repair_cut = repair["resulting_cut"]
                    left_decoded_characters = len(
                        cleaned_alignment_text(
                            str(left_segment.get("decoded_text", ""))
                        )
                    )
                    right_decoded_characters = len(
                        cleaned_alignment_text(
                            str(right_segment.get("decoded_text", ""))
                        )
                    )
                    if any(
                        run["left"][1] >= left_decoded_characters
                        or run["right"][1] >= right_decoded_characters
                        for run in (
                            repair["earlier_run"],
                            repair["later_run_before"],
                            repair["later_run_after"],
                        )
                    ):
                        raise ValueError(
                            f"raw ASR boundary seam {index} indel ranges exceed their chunks"
                        )
                    if (
                        repair_cut["left_stop"]
                        != left_segment.get("owned_item_stop")
                        or repair_cut["right_start"]
                        != right_segment.get("owned_item_start")
                    ):
                        raise ValueError(
                            f"raw ASR boundary seam {index} indel cut does not match its chunks"
                        )
                elif (
                    ambiguity_resolution
                    in {
                        ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION,
                        SINGLE_AXIS_WEAK_RUN_AMBIGUITY_RESOLUTION,
                        IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION,
                    }
                ):
                    if strict_short_anchor:
                        raise ValueError(
                            f"raw ASR boundary seam {index} has invalid proof repair anchor"
                        )
                    if (
                        ambiguity_resolution
                        == ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION
                    ):
                        validated_proof = (
                            _validate_zero_duration_right_indel_candidate_proof(
                                seam,
                                index=index,
                                left_segment=left_segment,
                                right_segment=right_segment,
                            )
                        )
                    elif ambiguity_resolution == IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION:
                        validated_proof = _validate_identical_window_candidate_proof(
                            seam, index=index,
                            left_segment=left_segment, right_segment=right_segment,
                        )
                    else:
                        validated_proof = (
                            _validate_single_axis_weak_run_candidate_proof(
                                seam,
                                index=index,
                                left_segment=left_segment,
                                right_segment=right_segment,
                            )
                        )
                    if (
                        validated_proof["left_stop"]
                        != left_segment.get("owned_item_stop")
                        or validated_proof["right_start"]
                        != right_segment.get("owned_item_start")
                    ):
                        raise ValueError(
                            f"raw ASR boundary seam {index} proof repair cut does not match its chunks"
                        )
                else:
                    raise ValueError(
                        f"raw ASR boundary seam {index} has invalid ambiguity evidence"
                    )
                if seam["strategy"] == EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY:
                    if strict_short_anchor or ambiguity_resolution is not None:
                        raise ValueError(
                            f"raw ASR boundary seam {index} has invalid exhausted anchor"
                        )
                    _validate_exhausted_side_context_anchor(
                        seam,
                        index=index,
                        left_segment=left_segment,
                        right_segment=right_segment,
                    )
                    if (
                        seam["left_stop"]
                        != left_segment.get("owned_item_stop")
                        or seam["right_start"]
                        != right_segment.get("owned_item_start")
                    ):
                        raise ValueError(
                            f"raw ASR boundary seam {index} exhausted cut does not match its chunks"
                        )
            else:
                gap_start = finite_document_number(
                    seam.get("gap_start_seconds"),
                    field=f"boundary seam {index} gap start",
                )
                gap_end = finite_document_number(
                    seam.get("gap_end_seconds"),
                    field=f"boundary seam {index} gap end",
                )
                if not gap_start < float(seam["seam_seconds"]) < gap_end:
                    raise ValueError(
                        f"raw ASR boundary seam {index} has invalid gap bounds"
                    )
                if seam.get("acoustic_guard") != {
                    "method": ALIGNED_GAP_GUARD,
                    "status": "verified",
                    "window_seconds": GAP_SILENCE_WINDOW_SECONDS,
                    "maximum_dbfs": GAP_SILENCE_DBFS,
                    "maximum_active_seconds": GAP_MAX_ACTIVE_SECONDS,
                    "maximum_active_fraction": GAP_MAX_ACTIVE_FRACTION,
                }:
                    raise ValueError(
                        f"raw ASR boundary seam {index} has no verified acoustic gap"
                    )
    expected_text = join_transcript_chunks(
        [
            str(segment.get("text", ""))
            for segment in segments
            if isinstance(segment, dict)
        ],
        language=args.language,
    )
    if document.get("text") != expected_text:
        raise ValueError("raw ASR text does not match its source chunks")


def validate_cuda_aligned_integrity(
    document: dict[str, Any],
    *,
    raw_output_path: Path,
    raw_document: dict[str, Any],
) -> None:
    aligned_options = document.get("options")
    raw_options = raw_document.get("options")
    if not isinstance(aligned_options, dict) or not isinstance(raw_options, dict):
        raise ValueError("aligned ASR has invalid final outro provenance")
    raw_profile = validated_audio_decode_profile(
        raw_options.get("audio_decode_profile", LEGACY_AUDIO_DECODE_PROFILE)
    )
    aligned_profile = validated_audio_decode_profile(
        aligned_options.get("audio_decode_profile", LEGACY_AUDIO_DECODE_PROFILE)
    )
    if raw_profile != aligned_profile:
        raise ValueError("aligned ASR audio decode profile does not match raw")
    raw_conditioning = validated_language_conditioning(
        raw_options.get("asr_language_conditioning", SYSTEM_LANGUAGE_CONDITIONING)
    )
    aligned_conditioning = validated_language_conditioning(
        aligned_options.get("asr_language_conditioning", SYSTEM_LANGUAGE_CONDITIONING)
    )
    if raw_conditioning != aligned_conditioning:
        raise ValueError("aligned ASR language conditioning does not match raw")
    aligned_final_outro = validated_final_outro_exemption_seconds(
        aligned_options.get("final_outro_exemption_seconds")
    )
    raw_final_outro = validated_final_outro_exemption_seconds(
        raw_options.get("final_outro_exemption_seconds")
    )
    if aligned_final_outro != raw_final_outro:
        raise ValueError("aligned ASR final outro provenance does not match raw")
    source = document.get("source")
    if not isinstance(source, dict) or source.get("raw_asr_path") != repository_path(
        raw_output_path
    ):
        raise ValueError("aligned ASR raw artifact path does not match")
    reconciliation = raw_document.get("boundary_reconciliation")
    if not isinstance(reconciliation, dict) or reconciliation.get("status") != "complete":
        raise ValueError("aligned ASR requires a completed boundary reconciliation")
    chunks = document.get("chunks")
    raw_chunks = raw_document.get("segments")
    if not isinstance(chunks, list) or not isinstance(raw_chunks, list):
        raise ValueError("aligned ASR has invalid CUDA chunk lineage")
    if len(chunks) != len(raw_chunks):
        raise ValueError("aligned ASR CUDA chunk count does not match raw")
    previous_start = -1.0
    for index, (chunk, raw_chunk) in enumerate(zip(chunks, raw_chunks, strict=False)):
        if not isinstance(chunk, dict) or not isinstance(raw_chunk, dict):
            raise ValueError(f"aligned ASR CUDA chunk {index} is invalid")
        for field in (
            "decode_start",
            "decode_end",
            "decoded_text",
            "owned_item_start",
            "owned_item_stop",
        ):
            if chunk.get(field) != raw_chunk.get(field):
                raise ValueError(
                    f"aligned ASR CUDA chunk {index} field {field} does not match raw"
                )
        alignment = chunk.get("alignment")
        if not isinstance(alignment, list):
            raise ValueError(f"aligned ASR CUDA chunk {index} has no alignment")
        owned_start = raw_chunk.get("owned_item_start")
        owned_stop = raw_chunk.get("owned_item_stop")
        if (
            not isinstance(owned_start, int)
            or not isinstance(owned_stop, int)
            or owned_start < 0
            or owned_stop < owned_start
            or len(alignment) != owned_stop - owned_start
        ):
            raise ValueError(f"aligned ASR CUDA chunk {index} has invalid ownership")
        if cleaned_alignment_text(str(chunk.get("text", ""))) != "".join(
            cleaned_alignment_text(str(item.get("text", "")))
            for item in alignment
            if isinstance(item, dict)
        ):
            raise ValueError(
                f"aligned ASR CUDA chunk {index} text does not match owned items"
            )
        decode_start = float(chunk["decode_start"])
        decode_end = float(chunk["decode_end"])
        for item in alignment:
            if not isinstance(item, dict):
                raise ValueError(f"aligned ASR CUDA chunk {index} item is invalid")
            item_start = finite_document_number(
                item.get("start"), field=f"CUDA chunk {index} alignment start"
            )
            item_end = finite_document_number(
                item.get("end"), field=f"CUDA chunk {index} alignment end"
            )
            if (
                item_start + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS < decode_start
                or item_end < item_start
                or item_start > decode_end + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS
                or item_end > decode_end + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS
                or item_start + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS < previous_start
            ):
                raise ValueError(
                    f"aligned ASR CUDA chunk {index} has invalid owned timestamps"
                )
            previous_start = max(previous_start, item_start)

    seams = reconciliation.get("seams")
    if not isinstance(seams, list):
        raise ValueError("aligned ASR has invalid boundary seam lineage")
    for index, seam in enumerate(seams):
        if not isinstance(seam, dict):
            continue
        left_chunk = chunks[index]
        right_chunk = chunks[index + 1]
        if not isinstance(left_chunk, dict) or not isinstance(right_chunk, dict):
            raise ValueError(
                f"aligned ASR exhausted boundary seam {index} has invalid chunks"
            )
        left_alignment = left_chunk.get("alignment")
        right_alignment = right_chunk.get("alignment")
        if not isinstance(left_alignment, list) or not isinstance(
            right_alignment, list
        ):
            raise ValueError(
                f"aligned ASR exhausted boundary seam {index} has no alignment"
            )
        if (
            seam.get("ambiguity_resolution")
            in {
                ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION,
                SINGLE_AXIS_WEAK_RUN_AMBIGUITY_RESOLUTION,
                IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION,
            }
        ):
            left_raw_chunk = raw_chunks[index]
            right_raw_chunk = raw_chunks[index + 1]
            if not isinstance(left_raw_chunk, dict) or not isinstance(
                right_raw_chunk, dict
            ):
                raise ValueError(
                    f"aligned ASR boundary seam {index} has invalid raw proof chunks"
                )
            if (
                seam.get("ambiguity_resolution")
                == ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION
            ):
                validated_proof = (
                    _validate_zero_duration_right_indel_candidate_proof(
                        seam,
                        index=index,
                        left_segment=left_raw_chunk,
                        right_segment=right_raw_chunk,
                    )
                )
            elif seam.get("ambiguity_resolution") == IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION:
                validated_proof = _validate_identical_window_candidate_proof(
                    seam, index=index,
                    left_segment=left_raw_chunk, right_segment=right_raw_chunk,
                )
            else:
                validated_proof = (
                    _validate_single_axis_weak_run_candidate_proof(
                        seam,
                        index=index,
                        left_segment=left_raw_chunk,
                        right_segment=right_raw_chunk,
                    )
                )
            for side, records, chunk, alignment in (
                ("left", validated_proof["left_items"], left_chunk, left_alignment),
                (
                    "right",
                    validated_proof["right_items"],
                    right_chunk,
                    right_alignment,
                ),
            ):
                owned_start = int(chunk["owned_item_start"])
                owned_stop = int(chunk["owned_item_stop"])
                for item in records:
                    global_index = item["global_index"]
                    if not owned_start <= global_index < owned_stop:
                        continue
                    actual = alignment[global_index - owned_start]
                    if (
                        not isinstance(actual, dict)
                        or cleaned_alignment_text(str(actual.get("text", "")))
                        != item["cleaned_text"]
                        or abs(float(actual.get("start", -1.0)) - item["start_seconds"])
                        > 0.001
                        or abs(float(actual.get("end", -1.0)) - item["end_seconds"])
                        > 0.001
                    ):
                        raise ValueError(
                            f"aligned ASR boundary seam {index} {side} proof does not match owned items"
                        )
        if seam.get("strategy") in {
            "exact-time-anchor",
            EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY,
        }:
            owner = seam.get("anchor_owner")
            if (owner == "left" and not left_alignment) or (
                owner == "right" and not right_alignment
            ):
                raise ValueError(
                    f"aligned ASR boundary seam {index} has no owned anchor"
                )
            owner_item = (
                left_alignment[-1]
                if owner == "left"
                else right_alignment[0]
            )
            owner_midpoint = alignment_item_midpoint(owner_item)
            recorded_midpoint = float(seam["anchor_midpoint_seconds"])
            maximum_delta = float(seam["anchor_run_max_pair_delta_seconds"])
            if (
                cleaned_alignment_text(str(owner_item.get("text", "")))
                != seam.get("anchor_text")
                or abs(owner_midpoint - recorded_midpoint)
                > maximum_delta / 2.0 + 0.001
            ):
                raise ValueError(
                    f"aligned ASR boundary seam {index} anchor does not match its ownership edge"
                )
        if seam.get("strategy") != EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY:
            continue
        if not left_alignment or not right_alignment:
            raise ValueError(
                f"aligned ASR exhausted boundary seam {index} has empty ownership"
            )
        seam_seconds = float(seam["seam_seconds"])
        default_start, default_end = map(
            float, seam["default_window_seconds"]
        )
        right_before_characters = sum(
            len(cleaned_alignment_text(str(item["text"])))
            for item in right_alignment
            if default_start
            <= alignment_item_midpoint(item)
            < seam_seconds
        )
        right_after_characters = sum(
            len(cleaned_alignment_text(str(item["text"])))
            for item in right_alignment
            if seam_seconds
            <= alignment_item_midpoint(item)
            <= default_end
        )
        right_owned_start = int(right_chunk["owned_item_start"])
        crossing_items = [
            {
                "index": right_owned_start + item_index,
                "start_seconds": rounded_seconds(float(item["start"])),
                "end_seconds": rounded_seconds(float(item["end"])),
            }
            for item_index, item in enumerate(right_alignment)
            if float(item["start"]) < seam_seconds < float(item["end"])
            and default_start
            <= alignment_item_midpoint(item)
            <= default_end
        ]
        if (
            right_before_characters
            != seam["right_default_before_characters"]
            or right_after_characters
            != seam["right_default_after_characters"]
            or not crossing_items
            or seam["right_crossing_item"] != crossing_items[0]
            or abs(
                float(left_alignment[-1]["end"])
                - float(seam["last_retained_left_end_seconds"])
            )
            > 0.001
            or abs(
                float(right_alignment[0]["start"])
                - float(seam["first_retained_right_start_seconds"])
            )
            > 0.001
        ):
            raise ValueError(
                f"aligned ASR exhausted boundary seam {index} evidence does not match owned items"
            )

        terminal_end = float(seam["terminal_alignment_end_seconds"])
        bridge_gaps = _alignment_gaps(
            right_alignment,
            start_seconds=terminal_end,
            end_seconds=seam_seconds,
        )
        maximum_bridge_gap = max(
            (gap_end - gap_start for gap_start, gap_end in bridge_gaps),
            default=0.0,
        )
        expected_probe_ranges = [
            (
                rounded_seconds(gap_start),
                rounded_seconds(gap_end),
                rounded_seconds(gap_end - gap_start),
            )
            for gap_start, gap_end in bridge_gaps
            if gap_end - gap_start
            > MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS
        ]
        bridge_guard = seam["bridge_gap_guard"]
        actual_probe_ranges = [
            (
                probe["start_seconds"],
                probe["end_seconds"],
                probe["duration_seconds"],
            )
            for probe in bridge_guard["probes"]
        ]
        if (
            abs(
                float(bridge_guard["maximum_observed_gap_seconds"])
                - maximum_bridge_gap
            )
            > 0.001
            or actual_probe_ranges != expected_probe_ranges
        ):
            raise ValueError(
                f"aligned ASR exhausted boundary seam {index} bridge gaps do not match owned items"
            )


def validate_file_identity(
    path: Path,
    *,
    expected_size_bytes: int,
    expected_sha256: str,
    label: str,
) -> None:
    if not path.is_file() or path.stat().st_size != expected_size_bytes:
        raise ValueError(f"{label} size changed while ASR was running")
    if sha256_file(path) != expected_sha256:
        raise ValueError(f"{label} SHA-256 changed while ASR was running")


def audio_chunk_ranges(
    duration_seconds: float,
    *,
    chunk_duration: float,
    chunk_context: float,
) -> Iterator[AudioChunkWindow]:
    chunk_count = max(1, math.ceil(duration_seconds / chunk_duration))
    ownership_ranges: list[tuple[float, float]] = []
    if chunk_count == 1:
        ownership_ranges.append((0.0, duration_seconds))
    else:
        prefix_count = chunk_count - 2
        for index in range(prefix_count):
            ownership_ranges.append(
                (index * chunk_duration, (index + 1) * chunk_duration)
            )
        tail_start = prefix_count * chunk_duration
        tail_midpoint = tail_start + (duration_seconds - tail_start) / 2.0
        ownership_ranges.extend(
            [
                (tail_start, tail_midpoint),
                (tail_midpoint, duration_seconds),
            ]
        )

    for ownership_start, ownership_end in ownership_ranges:
        if (
            ownership_end <= ownership_start
            or ownership_end - ownership_start > chunk_duration + 0.001
        ):
            raise ValueError("audio chunk duration did not advance within its limit")
        yield AudioChunkWindow(
            ownership_start=ownership_start,
            ownership_end=ownership_end,
            decode_start=max(0.0, ownership_start - chunk_context),
            decode_end=min(duration_seconds, ownership_end + chunk_context),
        )


def alignment_item_midpoint(item: dict[str, Any]) -> float:
    return (float(item["start"]) + float(item["end"])) / 2.0


def _monotonic_exact_match_chain(
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    tolerance_seconds: float,
) -> tuple[list[tuple[int, int]], int]:
    """Match exact alignment units monotonically inside one acoustic overlap."""

    left_texts = [cleaned_alignment_text(str(item["text"])) for _, item in left_items]
    right_texts = [cleaned_alignment_text(str(item["text"])) for _, item in right_items]
    rows = len(left_items)
    columns = len(right_items)
    scores = [[0] * (columns + 1) for _ in range(rows + 1)]
    for left_index in range(rows):
        for right_index in range(columns):
            left_text = left_texts[left_index]
            right_text = right_texts[right_index]
            matches = (
                bool(left_text)
                and left_text == right_text
                and abs(
                    alignment_item_midpoint(left_items[left_index][1])
                    - alignment_item_midpoint(right_items[right_index][1])
                )
                <= tolerance_seconds
            )
            diagonal = (
                scores[left_index][right_index] + len(left_text)
                if matches
                else -1
            )
            scores[left_index + 1][right_index + 1] = max(
                diagonal,
                scores[left_index][right_index + 1],
                scores[left_index + 1][right_index],
            )

    chain: list[tuple[int, int]] = []
    left_index = rows
    right_index = columns
    while left_index and right_index:
        left_text = left_texts[left_index - 1]
        right_text = right_texts[right_index - 1]
        matches = (
            bool(left_text)
            and left_text == right_text
            and abs(
                alignment_item_midpoint(left_items[left_index - 1][1])
                - alignment_item_midpoint(right_items[right_index - 1][1])
            )
            <= tolerance_seconds
        )
        if (
            matches
            and scores[left_index][right_index]
            == scores[left_index - 1][right_index - 1] + len(left_text)
        ):
            chain.append((left_index - 1, right_index - 1))
            left_index -= 1
            right_index -= 1
        elif scores[left_index - 1][right_index] >= scores[left_index][right_index - 1]:
            left_index -= 1
        else:
            right_index -= 1
    chain.reverse()
    return chain, scores[rows][columns]


def _maximal_exact_match_runs(
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    tolerance_seconds: float,
) -> list[list[tuple[int, int]]]:
    """Enumerate every maximal contiguous exact/time-gated match run.

    A single weighted-LCS traceback is insufficient here: repeated speech can have
    multiple equally valid tracebacks, and choosing one can silently drop or duplicate
    words at the ownership seam. Enumerating maximal diagonal runs exposes every
    reliable candidate mapping before a crossover is selected.
    """

    left_texts = [cleaned_alignment_text(str(item["text"])) for _, item in left_items]
    right_texts = [cleaned_alignment_text(str(item["text"])) for _, item in right_items]

    def matches(left_index: int, right_index: int) -> bool:
        left_text = left_texts[left_index]
        return (
            bool(left_text)
            and left_text == right_texts[right_index]
            and abs(
                alignment_item_midpoint(left_items[left_index][1])
                - alignment_item_midpoint(right_items[right_index][1])
            )
            <= tolerance_seconds
        )

    runs: list[list[tuple[int, int]]] = []
    for left_index in range(len(left_items)):
        for right_index in range(len(right_items)):
            if not matches(left_index, right_index):
                continue
            if (
                left_index > 0
                and right_index > 0
                and matches(left_index - 1, right_index - 1)
            ):
                continue
            run: list[tuple[int, int]] = []
            offset = 0
            while (
                left_index + offset < len(left_items)
                and right_index + offset < len(right_items)
                and matches(left_index + offset, right_index + offset)
            ):
                run.append((left_index + offset, right_index + offset))
                offset += 1
            runs.append(run)
    return runs


def _match_runs_are_disjoint_and_ordered(
    left_run: list[tuple[int, int]],
    right_run: list[tuple[int, int]],
) -> bool:
    left_first, right_first = left_run[0]
    left_last, right_last = left_run[-1]
    other_left_first, other_right_first = right_run[0]
    other_left_last, other_right_last = right_run[-1]
    left_before = left_last < other_left_first
    right_before = right_last < other_right_first
    left_after = other_left_last < left_first
    right_after = other_right_last < right_first
    return (left_before and right_before) or (left_after and right_after)


def _drop_strictly_dominated_match_runs(
    runs: list[tuple[list[tuple[int, int]], int, float]],
) -> list[tuple[list[tuple[int, int]], int, float]]:
    """Discard only contained, loose conflicts with much stronger evidence.

    A short common phrase can appear twice inside a much longer, tighter exact match.
    Treating the swapped phrase as an equal alternative makes valid speech fail
    closed.  Discard it only when the strong run fully contains its left and right
    index ranges, has at least twice as many characters, and is entirely inside the
    contained-run 400 ms gate while the alternative is outside it and at least
    250 ms looser.  Uncontained, nearly as tight, and otherwise incomparable
    conflicts remain ambiguous.
    """

    def dominates(
        stronger: tuple[list[tuple[int, int]], int, float],
        weaker: tuple[list[tuple[int, int]], int, float],
    ) -> bool:
        stronger_run, stronger_characters, stronger_delta = stronger
        weaker_run, weaker_characters, weaker_delta = weaker
        stronger_left_first, stronger_right_first = stronger_run[0]
        stronger_left_last, stronger_right_last = stronger_run[-1]
        weaker_left_first, weaker_right_first = weaker_run[0]
        weaker_left_last, weaker_right_last = weaker_run[-1]
        return (
            not _match_runs_are_disjoint_and_ordered(stronger_run, weaker_run)
            and weaker_delta > CONTAINED_DOMINANT_RUN_MAX_DELTA_SECONDS
            and (
                weaker_delta - stronger_delta
                >= CONTAINED_DOMINANCE_MIN_DELTA_MARGIN_SECONDS
            )
            and stronger_characters >= 2 * weaker_characters
            and stronger_delta <= CONTAINED_DOMINANT_RUN_MAX_DELTA_SECONDS
            and stronger_left_first <= weaker_left_first
            and stronger_left_last >= weaker_left_last
            and stronger_right_first <= weaker_right_first
            and stronger_right_last >= weaker_right_last
        )

    frontier_indices = {
        index
        for index, candidate in enumerate(runs)
        if not any(
            other_index != index and dominates(other, candidate)
            for other_index, other in enumerate(runs)
        )
    }
    return [
        candidate
        for index, candidate in enumerate(runs)
        if index in frontier_indices
        or not any(
            dominates(runs[frontier_index], candidate)
            for frontier_index in frontier_indices
        )
    ]


def _match_run_pair_side(
    run: list[tuple[int, int]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    seam_seconds: float,
) -> str | None:
    """Return the strict common side occupied by both copies of every item."""

    pair_sides: list[str | None] = []
    for left_index, right_index in run:
        left_midpoint = alignment_item_midpoint(left_items[left_index][1])
        right_midpoint = alignment_item_midpoint(right_items[right_index][1])
        if left_midpoint < seam_seconds and right_midpoint < seam_seconds:
            pair_sides.append("before")
        elif left_midpoint > seam_seconds and right_midpoint > seam_seconds:
            pair_sides.append("after")
        else:
            pair_sides.append(None)
    if pair_sides and all(side == "before" for side in pair_sides):
        return "before"
    if pair_sides and all(side == "after" for side in pair_sides):
        return "after"
    return None


def _match_run_characters(
    run: list[tuple[int, int]],
    left_items: list[tuple[int, dict[str, Any]]],
) -> int:
    return sum(
        len(cleaned_alignment_text(str(left_items[left_index][1]["text"])))
        for left_index, _ in run
    )


def _match_run_max_pair_delta(
    run: list[tuple[int, int]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
) -> float:
    return max(
        abs(
            alignment_item_midpoint(left_items[left_index][1])
            - alignment_item_midpoint(right_items[right_index][1])
        )
        for left_index, right_index in run
    )


def _repair_edge_reuse_match_runs(
    runs: list[tuple[list[tuple[int, int]], int, float]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    seam_seconds: float,
) -> list[tuple[list[tuple[int, int]], int, float]]:
    """Repair one uniquely provable 1-2 character edge reuse.

    Two decodes can disagree about whether a short phrase was repeated.  When a
    reliable run lies wholly on one side of the seam and a much longer run crosses
    the seam but reuses only the adjacent one or two item characters, keep the short
    run and trim the duplicated edge from the long run.  Interior overlap, pure
    crossing, larger trims, or multiple repairs remain ambiguous.
    """

    repairs: list[
        tuple[int, int, tuple[list[tuple[int, int]], int, float]]
    ] = []

    def repaired_candidate(
        weak_index: int,
        strong_index: int,
    ) -> tuple[list[tuple[int, int]], int, float] | None:
        weak_run, weak_characters, _ = runs[weak_index]
        strong_run, _, _ = runs[strong_index]
        weak_side = _match_run_pair_side(
            weak_run,
            left_items,
            right_items,
            seam_seconds=seam_seconds,
        )
        if weak_side is None:
            return None

        weak_first_left, weak_first_right = weak_run[0]
        weak_last_left, weak_last_right = weak_run[-1]
        strong_first_left, strong_first_right = strong_run[0]
        strong_last_left, strong_last_right = strong_run[-1]
        repaired_run: list[tuple[int, int]]
        removed_run: list[tuple[int, int]]

        if weak_side == "before":
            # The strong mapping must continue after the weak mapping in both
            # decodes; only a reused prefix at its weak-side edge is repairable.
            if (
                strong_first_left < weak_first_left
                or strong_first_right < weak_first_right
                or strong_last_left <= weak_last_left
                or strong_last_right <= weak_last_right
                or (
                    strong_first_left > weak_last_left
                    and strong_first_right > weak_last_right
                )
            ):
                return None
            trim = 0
            while trim < len(strong_run) and (
                strong_run[trim][0] <= weak_last_left
                or strong_run[trim][1] <= weak_last_right
            ):
                trim += 1
            if trim == 0 or trim == len(strong_run):
                return None
            removed_run = strong_run[:trim]
            repaired_run = strong_run[trim:]
        else:
            # Symmetric observed case: the strong mapping starts before the weak
            # mapping and may reuse only a suffix at its after-seam edge.
            if (
                strong_first_left >= weak_first_left
                or strong_first_right >= weak_first_right
                or strong_last_left > weak_last_left
                or strong_last_right > weak_last_right
                or (
                    strong_last_left < weak_first_left
                    and strong_last_right < weak_first_right
                )
            ):
                return None
            trim = len(strong_run)
            while trim > 0 and (
                strong_run[trim - 1][0] >= weak_first_left
                or strong_run[trim - 1][1] >= weak_first_right
            ):
                trim -= 1
            if trim == 0 or trim == len(strong_run):
                return None
            repaired_run = strong_run[:trim]
            removed_run = strong_run[trim:]

        removed_characters = _match_run_characters(removed_run, left_items)
        if not 1 <= removed_characters <= 2:
            return None
        if not _match_runs_are_disjoint_and_ordered(weak_run, repaired_run):
            return None

        repaired_characters = _match_run_characters(repaired_run, left_items)
        repaired_delta = _match_run_max_pair_delta(
            repaired_run,
            left_items,
            right_items,
        )
        if (
            repaired_characters < 2 * weak_characters
            or repaired_delta > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
        ):
            return None

        before_characters = 0
        after_characters = 0
        for pair in repaired_run:
            pair_characters = _match_run_characters([pair], left_items)
            pair_side = _match_run_pair_side(
                [pair],
                left_items,
                right_items,
                seam_seconds=seam_seconds,
            )
            if pair_side == "before":
                before_characters += pair_characters
            elif pair_side == "after":
                after_characters += pair_characters
        if (
            before_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
            or after_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
        ):
            return None
        return repaired_run, repaired_characters, repaired_delta

    for left_index, left_candidate in enumerate(runs):
        for right_index, right_candidate in enumerate(
            runs[left_index + 1 :],
            left_index + 1,
        ):
            if _match_runs_are_disjoint_and_ordered(
                left_candidate[0], right_candidate[0]
            ):
                continue
            for weak_index, strong_index in (
                (left_index, right_index),
                (right_index, left_index),
            ):
                repaired = repaired_candidate(weak_index, strong_index)
                if repaired is not None:
                    repairs.append((weak_index, strong_index, repaired))

    if len(repairs) != 1:
        return runs
    _, strong_index, repaired = repairs[0]
    return [
        repaired if index == strong_index else candidate
        for index, candidate in enumerate(runs)
    ]


def _reliable_match_run_stages(
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    seam_seconds: float,
) -> tuple[
    int,
    list[tuple[list[tuple[int, int]], int, float]],
    list[tuple[list[tuple[int, int]], int, float]],
]:
    """Rebuild the reliable post-dominance and post-edge run snapshots."""

    _, matched_characters = _monotonic_exact_match_chain(
        left_items,
        right_items,
        tolerance_seconds=SEAM_MATCH_TOLERANCE_SECONDS,
    )
    reliable: list[tuple[list[tuple[int, int]], int, float]] = []
    for run in _maximal_exact_match_runs(
        left_items,
        right_items,
        tolerance_seconds=SEAM_MATCH_TOLERANCE_SECONDS,
    ):
        characters = _match_run_characters(run, left_items)
        if characters >= MIN_SEAM_ANCHOR_RUN_CHARACTERS:
            reliable.append(
                (
                    run,
                    characters,
                    _match_run_max_pair_delta(run, left_items, right_items),
                )
            )
    dominated = _drop_strictly_dominated_match_runs(reliable)
    return (
        matched_characters,
        dominated,
        _repair_edge_reuse_match_runs(
            dominated,
            left_items,
            right_items,
            seam_seconds=seam_seconds,
        ),
    )


def _selected_match_run_anchor(
    runs: list[tuple[list[tuple[int, int]], int, float]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    seam_seconds: float,
    reject_cut_ties: bool = False,
) -> dict[str, Any] | None:
    """Select the existing nearest run anchor and derive its ownership cut."""

    anchors: list[tuple[float, float, int, int, str, int, float]] = []
    item_pairs: dict[tuple[int, int], tuple[dict[str, Any], dict[str, Any]]] = {}
    for run, characters, maximum_delta in runs:
        for left_local, right_local in run:
            left_global, left_item = left_items[left_local]
            right_global, right_item = right_items[right_local]
            left_midpoint = alignment_item_midpoint(left_item)
            right_midpoint = alignment_item_midpoint(right_item)
            midpoint = (left_midpoint + right_midpoint) / 2.0
            anchors.append(
                (
                    abs(midpoint - seam_seconds),
                    abs(left_midpoint - right_midpoint),
                    left_global,
                    right_global,
                    cleaned_alignment_text(str(left_item["text"])),
                    characters,
                    maximum_delta,
                )
            )
            item_pairs[(left_global, right_global)] = (left_item, right_item)
    if not anchors:
        return None

    selected = min(anchors)

    def cut_for(anchor: tuple[float, float, int, int, str, int, float]) -> tuple[int, int]:
        left_item, right_item = item_pairs[(anchor[2], anchor[3])]
        midpoint = (
            alignment_item_midpoint(left_item) + alignment_item_midpoint(right_item)
        ) / 2.0
        return (
            (anchor[2] + 1, anchor[3] + 1)
            if midpoint <= seam_seconds
            else (anchor[2], anchor[3])
        )

    equivalent = [
        anchor
        for anchor in anchors
        if abs(anchor[0] - selected[0]) <= 0.001
        and abs(anchor[1] - selected[1]) <= 0.001
    ]
    if reject_cut_ties and len({cut_for(anchor) for anchor in equivalent}) != 1:
        return None
    left_item, right_item = item_pairs[(selected[2], selected[3])]
    midpoint = (
        alignment_item_midpoint(left_item) + alignment_item_midpoint(right_item)
    ) / 2.0
    owner = "left" if midpoint <= seam_seconds else "right"
    return {
        "pair": (selected[2], selected[3]),
        "text": selected[4],
        "characters": selected[5],
        "maximum_delta": selected[6],
        "midpoint": midpoint,
        "owner": owner,
        "cut": cut_for(selected),
    }


def _repair_right_extra_repeated_token_indel_bubble(
    runs: list[tuple[list[tuple[int, int]], int, float]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
) -> tuple[
    list[tuple[list[tuple[int, int]], int, float]],
    list[tuple[int, int]],
    dict[str, Any],
] | None:
    """Repair one uniquely evidenced right-side repeated-token insertion.

    This is deliberately narrower than generic edit-distance reconciliation.  It
    accepts only the observed shape where a tight earlier diagonal ends in one or
    two copies of a single-character token and the next diagonal is shifted right
    by exactly one item.  The shifted prefix is discarded as mapping evidence, not
    as decoded text; the eventual ownership cut still decides which audio decode
    contributes every token.
    """

    conflicting_pairs: list[tuple[int, int]] = []
    conflict_neighbors: dict[int, set[int]] = {}
    for left_index, left_candidate in enumerate(runs):
        for right_index, right_candidate in enumerate(
            runs[left_index + 1 :],
            left_index + 1,
        ):
            if _match_runs_are_disjoint_and_ordered(
                left_candidate[0], right_candidate[0]
            ):
                continue
            conflicting_pairs.append((left_index, right_index))
            conflict_neighbors.setdefault(left_index, set()).add(right_index)
            conflict_neighbors.setdefault(right_index, set()).add(left_index)
    if not conflicting_pairs:
        return None

    remaining = set(conflict_neighbors)
    components: list[set[int]] = []
    while remaining:
        pending = [remaining.pop()]
        component: set[int] = set()
        while pending:
            current = pending.pop()
            if current in component:
                continue
            component.add(current)
            for neighbor in conflict_neighbors.get(current, set()):
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    pending.append(neighbor)
        components.append(component)
    if len(components) != 1 or len(components[0]) != 2:
        return None

    def global_pair(run_pair: tuple[int, int]) -> tuple[int, int]:
        left_local, right_local = run_pair
        return left_items[left_local][0], right_items[right_local][0]

    def constant_global_offset(run: list[tuple[int, int]]) -> int | None:
        offsets = {
            global_right - global_left
            for global_left, global_right in map(global_pair, run)
        }
        return offsets.pop() if len(offsets) == 1 else None

    def run_record(
        run: list[tuple[int, int]],
        characters: int,
        maximum_delta: float,
    ) -> dict[str, Any]:
        first_left, first_right = global_pair(run[0])
        last_left, last_right = global_pair(run[-1])
        return {
            "left": [first_left, last_left],
            "right": [first_right, last_right],
            "characters": characters,
            "max_pair_delta_seconds": rounded_seconds(maximum_delta),
        }

    repairs: list[
        tuple[
            list[tuple[list[tuple[int, int]], int, float]],
            list[tuple[int, int]],
            dict[str, Any],
        ]
    ] = []
    component = components[0]
    for earlier_index in component:
        for later_index in component:
            if earlier_index == later_index:
                continue
            earlier_run, earlier_characters, earlier_delta = runs[earlier_index]
            later_run, later_characters, later_delta = runs[later_index]
            earlier_offset = constant_global_offset(earlier_run)
            later_offset = constant_global_offset(later_run)
            if (
                earlier_offset is None
                or later_offset is None
                or later_offset != earlier_offset + 1
                or earlier_delta > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
            ):
                continue

            trim = 0
            repaired_run: list[tuple[int, int]] = later_run
            while trim < min(2, len(later_run) - 1):
                trim += 1
                repaired_run = later_run[trim:]
                if _match_runs_are_disjoint_and_ordered(
                    earlier_run, repaired_run
                ):
                    break
            if (
                not 1 <= trim <= 2
                or not repaired_run
                or not _match_runs_are_disjoint_and_ordered(
                    earlier_run, repaired_run
                )
            ):
                continue

            discarded_run = later_run[:trim]
            if len(earlier_run) < trim:
                continue
            direct_run = earlier_run[-trim:]
            direct_global_pairs = list(map(global_pair, direct_run))
            discarded_global_pairs = list(map(global_pair, discarded_run))
            if [pair[0] for pair in direct_global_pairs] != [
                pair[0] for pair in discarded_global_pairs
            ]:
                continue
            if any(
                discarded_right != direct_right + 1
                for (_, direct_right), (_, discarded_right) in zip(
                    direct_global_pairs,
                    discarded_global_pairs,
                    strict=True,
                )
            ):
                continue

            bubble_characters: list[str] = []
            for direct_pair, discarded_pair in zip(
                direct_run,
                discarded_run,
                strict=True,
            ):
                direct_left, direct_right = direct_pair
                _, discarded_right = discarded_pair
                bubble_characters.extend(
                    (
                        cleaned_alignment_text(
                            str(left_items[direct_left][1]["text"])
                        ),
                        cleaned_alignment_text(
                            str(right_items[direct_right][1]["text"])
                        ),
                        cleaned_alignment_text(
                            str(right_items[discarded_right][1]["text"])
                        ),
                    )
                )
            if (
                any(len(character) != 1 for character in bubble_characters)
                or len(set(bubble_characters)) != 1
            ):
                continue
            right_bubble_indices = sorted(
                {
                    pair[1]
                    for pair in (*direct_global_pairs, *discarded_global_pairs)
                }
            )
            if (
                len(right_bubble_indices) != trim + 1
                or right_bubble_indices
                != list(
                    range(
                        right_bubble_indices[0],
                        right_bubble_indices[0] + trim + 1,
                    )
                )
            ):
                continue

            direct_deltas = [
                abs(
                    alignment_item_midpoint(left_items[left_local][1])
                    - alignment_item_midpoint(right_items[right_local][1])
                )
                for left_local, right_local in direct_run
            ]
            alternative_deltas = [
                abs(
                    alignment_item_midpoint(left_items[left_local][1])
                    - alignment_item_midpoint(right_items[right_local][1])
                )
                for left_local, right_local in discarded_run
            ]
            margins = [
                alternative - direct
                for alternative, direct in zip(
                    alternative_deltas,
                    direct_deltas,
                    strict=True,
                )
            ]
            mean_margin = sum(margins) / len(margins)
            if min(margins) < 0.0 or mean_margin < 0.25:
                continue

            repaired_characters = _match_run_characters(
                repaired_run, left_items
            )
            repaired_delta = _match_run_max_pair_delta(
                repaired_run,
                left_items,
                right_items,
            )
            if (
                repaired_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
                or repaired_characters < 2 * earlier_characters
                or repaired_delta > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
            ):
                continue

            repaired_candidate = (
                repaired_run,
                repaired_characters,
                repaired_delta,
            )
            repaired_runs = [
                repaired_candidate if index == later_index else candidate
                for index, candidate in enumerate(runs)
            ]
            try:
                _validate_unique_monotonic_match_runs(
                    [run for run, _, _ in repaired_runs]
                )
            except ValueError:
                continue
            repairs.append(
                (
                    repaired_runs,
                    earlier_run,
                    {
                        "method": REPEATED_TOKEN_INDEL_AMBIGUITY_RESOLUTION,
                        "indel_side": "right",
                        "repeated_text": bubble_characters[0],
                        "indel_item_count": 1,
                        "indel_character_count": 1,
                        "reused_edge_pair_count": trim,
                        "discarded_candidate_edge": "later-prefix",
                        "discarded_candidate_pair_count": trim,
                        "diagonal_offsets": [earlier_offset, later_offset],
                        "earlier_run": run_record(
                            earlier_run,
                            earlier_characters,
                            earlier_delta,
                        ),
                        "later_run_before": run_record(
                            later_run,
                            later_characters,
                            later_delta,
                        ),
                        "later_run_after": run_record(
                            repaired_run,
                            repaired_characters,
                            repaired_delta,
                        ),
                        "alternative_delta_margin_seconds": {
                            "minimum": rounded_seconds(min(margins)),
                            "mean": rounded_seconds(mean_margin),
                            "maximum": rounded_seconds(max(margins)),
                        },
                        "selected_anchor_source": "earlier-tight-run",
                        "post_repair_run_count": len(repaired_runs),
                        "post_repair_pair_count": sum(
                            len(run) for run, _, _ in repaired_runs
                        ),
                    },
                )
            )
    if len(repairs) != 1:
        return None
    return repairs[0]


def _repair_zero_duration_right_indel_weak_bridge(
    runs: list[tuple[list[tuple[int, int]], int, float]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
) -> tuple[
    list[tuple[list[tuple[int, int]], int, float]],
    list[list[tuple[int, int]]],
    dict[str, Any],
] | None:
    """Drop one fully dominated repeat across a zero-duration right indel.

    This recognizes only the observed three-run shape.  Two long, tight,
    ordered diagonals are adjacent on the left and separated by exactly one
    zero-duration character on the right.  A three-character loose diagonal
    reuses an earlier phrase across that junction, but every index at both ends
    of each weak pair already has a materially tighter mapping on a main run.
    Anything wider, symmetric, partially covered, or not uniquely decomposable
    remains ambiguous.
    """

    if len(runs) != 3:
        return None

    def global_pairs(run: list[tuple[int, int]]) -> list[tuple[int, int]]:
        return [
            (left_items[left_local][0], right_items[right_local][0])
            for left_local, right_local in run
        ]

    def is_contiguous_diagonal(run: list[tuple[int, int]]) -> bool:
        pairs = global_pairs(run)
        return bool(pairs) and pairs == [
            (pairs[0][0] + offset, pairs[0][1] + offset)
            for offset in range(len(pairs))
        ]

    def item_characters(
        run: list[tuple[int, int]],
    ) -> tuple[list[str], list[str]]:
        return (
            [
                cleaned_alignment_text(str(left_items[left_local][1]["text"]))
                for left_local, _ in run
            ],
            [
                cleaned_alignment_text(str(right_items[right_local][1]["text"]))
                for _, right_local in run
            ],
        )

    weak_candidates: list[int] = []
    main_candidates: list[int] = []
    for run_index, (run, characters, maximum_delta) in enumerate(runs):
        if not is_contiguous_diagonal(run):
            return None
        left_characters, right_characters = item_characters(run)
        if (
            left_characters != right_characters
            or any(len(character) != 1 for character in left_characters)
            or characters != len(run)
            or abs(
                maximum_delta
                - _match_run_max_pair_delta(run, left_items, right_items)
            )
            > 0.001
        ):
            return None
        if (
            characters == ZERO_DURATION_INDEL_WEAK_RUN_CHARACTERS
            and maximum_delta > CONTAINED_DOMINANT_RUN_MAX_DELTA_SECONDS
        ):
            weak_candidates.append(run_index)
        elif (
            characters >= ZERO_DURATION_INDEL_MIN_MAIN_RUN_CHARACTERS
            and maximum_delta <= STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
        ):
            main_candidates.append(run_index)
        else:
            return None
    if len(weak_candidates) != 1 or len(main_candidates) != 2:
        return None

    weak_index = weak_candidates[0]
    weak_run = runs[weak_index][0]
    ordered_main_indices = sorted(
        main_candidates,
        key=lambda run_index: global_pairs(runs[run_index][0])[0],
    )
    earlier_index, later_index = ordered_main_indices
    earlier_run = runs[earlier_index][0]
    later_run = runs[later_index][0]
    earlier_pairs = global_pairs(earlier_run)
    later_pairs = global_pairs(later_run)
    weak_pairs = global_pairs(weak_run)

    if (
        not _match_runs_are_disjoint_and_ordered(earlier_run, later_run)
        or _match_runs_are_disjoint_and_ordered(weak_run, earlier_run)
        or _match_runs_are_disjoint_and_ordered(weak_run, later_run)
        or later_pairs[0][0] != earlier_pairs[-1][0] + 1
        or later_pairs[0][1] != earlier_pairs[-1][1] + 2
        or weak_pairs[0][0] != earlier_pairs[-1][0]
        or weak_pairs[-1][0] != later_pairs[0][0] + 1
        or not all(
            earlier_pairs[0][1] <= right_index <= earlier_pairs[-1][1]
            for _, right_index in weak_pairs
        )
    ):
        return None

    right_by_index = {global_index: item for global_index, item in right_items}
    inserted_index = earlier_pairs[-1][1] + 1
    inserted_item = right_by_index.get(inserted_index)
    if inserted_item is None:
        return None
    inserted_text = cleaned_alignment_text(str(inserted_item["text"]))
    inserted_start = float(inserted_item["start"])
    inserted_end = float(inserted_item["end"])
    if (
        len(inserted_text) != 1
        or inserted_text
        in {
            cleaned_alignment_text(
                str(right_items[earlier_run[-1][1]][1]["text"])
            ),
            cleaned_alignment_text(
                str(right_items[later_run[0][1]][1]["text"])
            ),
        }
        or inserted_end < inserted_start
        or inserted_end - inserted_start > ZERO_DURATION_INDEL_MAX_ITEM_SECONDS
    ):
        return None

    junction_values = [
        float(left_items[earlier_run[-1][0]][1]["end"]),
        float(left_items[later_run[0][0]][1]["start"]),
        float(right_items[earlier_run[-1][1]][1]["end"]),
        inserted_start,
        inserted_end,
        float(right_items[later_run[0][1]][1]["start"]),
    ]
    if max(junction_values) - min(junction_values) > (
        ZERO_DURATION_INDEL_MAX_ITEM_SECONDS
    ):
        return None
    main_left_pairs: dict[int, tuple[int, float]] = {}
    main_right_pairs: dict[int, tuple[int, float]] = {}
    for main_run in (earlier_run, later_run):
        for left_local, right_local in main_run:
            left_global = left_items[left_local][0]
            right_global = right_items[right_local][0]
            if left_global in main_left_pairs or right_global in main_right_pairs:
                return None
            pair_delta = abs(
                alignment_item_midpoint(left_items[left_local][1])
                - alignment_item_midpoint(right_items[right_local][1])
            )
            main_left_pairs[left_global] = (right_global, pair_delta)
            main_right_pairs[right_global] = (left_global, pair_delta)

    for (left_local, right_local), (left_global, right_global) in zip(
        weak_run,
        weak_pairs,
        strict=True,
    ):
        left_alternative = main_left_pairs.get(left_global)
        right_alternative = main_right_pairs.get(right_global)
        if left_alternative is None or right_alternative is None:
            return None
        if (
            left_alternative[0] == right_global
            or right_alternative[0] == left_global
        ):
            return None
        weak_delta = abs(
            alignment_item_midpoint(left_items[left_local][1])
            - alignment_item_midpoint(right_items[right_local][1])
        )
        minimum_margin = weak_delta - max(
            left_alternative[1], right_alternative[1]
        )
        if (
            weak_delta <= CONTAINED_DOMINANT_RUN_MAX_DELTA_SECONDS
            or left_alternative[1] > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
            or right_alternative[1] > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
            or minimum_margin < CONTAINED_DOMINANCE_MIN_DELTA_MARGIN_SECONDS
        ):
            return None

    repaired_runs = [runs[earlier_index], runs[later_index]]
    try:
        _validate_unique_monotonic_match_runs(
            [run for run, _, _ in repaired_runs]
        )
    except ValueError:
        return None

    return (
        repaired_runs,
        [earlier_run, later_run],
        {
            "method": ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION,
            "indel_side": "right",
        },
    )


def _repair_single_axis_dominated_weak_runs(
    runs: list[tuple[list[tuple[int, int]], int, float]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    seam_seconds: float,
) -> tuple[
    list[tuple[list[tuple[int, int]], int, float]],
    list[list[tuple[int, int]]],
    dict[str, Any],
] | None:
    """Atomically drop weak runs dominated on one complete item axis."""

    def global_pair(pair: tuple[int, int]) -> tuple[int, int]:
        return left_items[pair[0]][0], right_items[pair[1]][0]

    def pair_delta(pair: tuple[int, int]) -> float:
        return abs(
            alignment_item_midpoint(left_items[pair[0]][1])
            - alignment_item_midpoint(right_items[pair[1]][1])
        )

    tight_indices = [
        run_index
        for run_index, (_, _, maximum_delta) in enumerate(runs)
        if maximum_delta <= STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
    ]
    if len(tight_indices) < 2:
        return None
    ordered_tight = sorted(
        tight_indices,
        key=lambda run_index: global_pair(runs[run_index][0][0]),
    )
    if any(
        not _match_runs_are_disjoint_and_ordered(
            runs[earlier][0], runs[later][0]
        )
        for earlier, later in zip(
            ordered_tight[:-1], ordered_tight[1:], strict=True
        )
    ):
        return None
    loose_indices = [
        run_index for run_index in range(len(runs)) if run_index not in tight_indices
    ]
    if len(runs) == 3 and len(ordered_tight) == 2 and len(loose_indices) == 1:
        earlier_pairs = [global_pair(pair) for pair in runs[ordered_tight[0]][0]]
        later_pairs = [global_pair(pair) for pair in runs[ordered_tight[1]][0]]
        loose_pairs = [global_pair(pair) for pair in runs[loose_indices[0]][0]]
        if (
            runs[ordered_tight[0]][1] >= ZERO_DURATION_INDEL_MIN_MAIN_RUN_CHARACTERS
            and runs[ordered_tight[1]][1]
            >= ZERO_DURATION_INDEL_MIN_MAIN_RUN_CHARACTERS
            and runs[loose_indices[0]][1] == ZERO_DURATION_INDEL_WEAK_RUN_CHARACTERS
            and later_pairs[0][0] == earlier_pairs[-1][0] + 1
            and later_pairs[0][1] == earlier_pairs[-1][1] + 2
            and loose_pairs[0][0] == earlier_pairs[-1][0]
            and loose_pairs[-1][0] == later_pairs[0][0] + 1
            and all(
                earlier_pairs[0][1] <= pair[1] <= earlier_pairs[-1][1]
                for pair in loose_pairs
            )
        ):
            return None

    axis_maps: dict[tuple[int, int], dict[int, tuple[tuple[int, int], float]]] = {}
    axis_unions = [set[int](), set[int]()]
    axis_ranges: list[list[tuple[int, int]]] = [[], []]
    for run_index in ordered_tight:
        run = runs[run_index][0]
        global_pairs = [global_pair(pair) for pair in run]
        for axis in (0, 1):
            mapping = {
                pair[axis]: (run_pair, pair_delta(run_pair))
                for run_pair, pair in zip(run, global_pairs, strict=True)
            }
            axis_maps[(run_index, axis)] = mapping
            axis_unions[axis].update(mapping)
            axis_ranges[axis].append(
                (global_pairs[0][axis], global_pairs[-1][axis])
            )

    def bounded_other_axis_gap(weak_pairs: list[tuple[int, int]], axis: int) -> bool:
        other_axis = 1 - axis
        uncovered = sorted(
            {
                pair[other_axis]
                for pair in weak_pairs
                if pair[other_axis] not in axis_unions[other_axis]
            }
        )
        if not uncovered:
            return True
        if len(uncovered) > 2 or uncovered != list(
            range(uncovered[0], uncovered[-1] + 1)
        ):
            return False
        return any(
            earlier[1] < uncovered[0] <= uncovered[-1] < later[0]
            for earlier, later in zip(
                axis_ranges[other_axis][:-1],
                axis_ranges[other_axis][1:],
                strict=True,
            )
        )

    eligible: set[int] = set()
    for weak_index, (weak_run, weak_characters, _) in enumerate(runs):
        if weak_index in tight_indices or weak_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS:
            continue
        weak_pairs = [global_pair(pair) for pair in weak_run]
        weak_deltas = [pair_delta(pair) for pair in weak_run]
        if any(
            delta <= CONTAINED_DOMINANT_RUN_MAX_DELTA_SECONDS
            for delta in weak_deltas
        ):
            continue
        for tight_index in ordered_tight:
            if runs[tight_index][1] < 2 * weak_characters:
                continue
            for axis in (0, 1):
                mapping = axis_maps[(tight_index, axis)]
                if (
                    all(pair[axis] in mapping for pair in weak_pairs)
                    and all(
                        weak_delta - mapping[pair[axis]][1]
                        >= CONTAINED_DOMINANCE_MIN_DELTA_MARGIN_SECONDS
                        for pair, weak_delta in zip(
                            weak_pairs, weak_deltas, strict=True
                        )
                    )
                    and bounded_other_axis_gap(weak_pairs, axis)
                ):
                    eligible.add(weak_index)
                    break
            if weak_index in eligible:
                break
    if not eligible:
        return None

    original_anchor = _selected_match_run_anchor(
        runs,
        left_items,
        right_items,
        seam_seconds=seam_seconds,
    )
    if original_anchor is None:
        return None
    try:
        _validate_unique_monotonic_match_runs([run for run, _, _ in runs])
        return None
    except ValueError:
        original_consistent, _, _ = _ownership_cut_consistency(
            runs,
            left_items,
            right_items,
            left_stop=original_anchor["cut"][0],
            right_start=original_anchor["cut"][1],
        )
        if original_consistent:
            return None

    repaired = [
        candidate
        for run_index, candidate in enumerate(runs)
        if run_index not in eligible
    ]
    try:
        _validate_unique_monotonic_match_runs([run for run, _, _ in repaired])
    except ValueError:
        return None
    selected = _selected_match_run_anchor(
        repaired,
        left_items,
        right_items,
        seam_seconds=seam_seconds,
        reject_cut_ties=True,
    )
    tight_pairs = {
        global_pair(pair)
        for run_index in tight_indices
        for pair in runs[run_index][0]
    }
    if selected is None or selected["pair"] not in tight_pairs:
        return None
    consistent, _, _ = _ownership_cut_consistency(
        repaired,
        left_items,
        right_items,
        left_stop=selected["cut"][0],
        right_start=selected["cut"][1],
    )
    if not consistent:
        return None
    return (
        repaired,
        [runs[run_index][0] for run_index in ordered_tight],
        {
            "method": SINGLE_AXIS_WEAK_RUN_AMBIGUITY_RESOLUTION,
            "selected_anchor_source": "nearest-tight-backbone-run",
        },
    )


def _bounded_match_candidate_proof(
    all_items: list[dict[str, Any]],
    candidate_items: list[tuple[int, dict[str, Any]]],
    *,
    side: str,
) -> list[dict[str, Any]]:
    """Persist the complete, bounded candidate window with decode offsets."""

    offsets = [0]
    for item in all_items:
        text = cleaned_alignment_text(str(item["text"]))
        if not text:
            raise ValueError("forced alignment returned an empty normalized item")
        offsets.append(offsets[-1] + len(text))
    if not candidate_items:
        raise ValueError("zero-duration indel proof has no candidate items")
    first_index = candidate_items[0][0]
    last_index = candidate_items[-1][0]
    if first_index == 0 or last_index + 1 >= len(all_items):
        raise ValueError("zero-duration indel proof has no bounded context")
    proof_items = [
        (global_index, all_items[global_index])
        for global_index in range(first_index - 1, last_index + 2)
    ]
    records: list[dict[str, Any]] = []
    for global_index, item in proof_items:
        text = cleaned_alignment_text(str(item["text"]))
        if len(text) != 1 or not 0 <= global_index < len(all_items):
            raise ValueError(
                "zero-duration indel proof requires contiguous single-character items"
            )
        records.append(
            {
                "side": side,
                "global_index": global_index,
                "decoded_character_span": [
                    offsets[global_index],
                    offsets[global_index + 1],
                ],
                "cleaned_text": text,
                "start_seconds": rounded_seconds(float(item["start"])),
                "end_seconds": rounded_seconds(float(item["end"])),
            }
        )
    if not records or [record["global_index"] for record in records] != list(
        range(records[0]["global_index"], records[-1]["global_index"] + 1)
    ):
        raise ValueError(
            "zero-duration indel proof requires one contiguous candidate window"
        )
    return records


def _validate_unique_monotonic_match_runs(
    runs: list[list[tuple[int, int]]],
) -> None:
    """Reject candidate runs that permit more than one monotonic item mapping."""

    for index, left_run in enumerate(runs):
        for right_run in runs[index + 1 :]:
            if not _match_runs_are_disjoint_and_ordered(left_run, right_run):
                raise ValueError(
                    "overlapping ASR chunks have ambiguous exact alignment candidates"
                )


def _identical_window_preserved_cut(
    runs: list[tuple[list[tuple[int, int]], int, float]],
    left_items: list[tuple[int, dict[str, Any]]],
    right_items: list[tuple[int, dict[str, Any]]],
    *,
    seam_seconds: float,
) -> dict[str, Any] | None:
    """Prove the original nearest cut preserves one entire identical window.

    Fast repeated speech can give tight off-diagonal matches even when both
    decodes agree character for character. Require one tight diagonal covering
    *every* item on both sides of the bounded window. The unchanged nearest
    anchor must lie on that diagonal, with the same local cut on both copies.
    This proves the concatenation equals the common sequence, including every
    repeated occurrence. Unequal counts, partial diagonals and a nearest anchor
    on a swapped occurrence remain ambiguous; no alternative cut is searched.
    """
    count = len(left_items)
    if count < MIN_IDENTICAL_WINDOW_CHARACTERS or count != len(right_items):
        return None
    left_text = [cleaned_alignment_text(str(item["text"])) for _, item in left_items]
    right_text = [cleaned_alignment_text(str(item["text"])) for _, item in right_items]
    if left_text != right_text or any(len(text) != 1 for text in left_text):
        return None
    if any(
        items[index][0] != items[0][0] + index
        for items in (left_items, right_items)
        for index in range(count)
    ):
        return None
    diagonal = [(index, index) for index in range(count)]
    complete_runs = [
        candidate for candidate in runs
        if candidate[0] == diagonal
        and candidate[1] == count
        and candidate[2] <= STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
    ]
    if len(complete_runs) != 1 or len(runs) < 2:
        return None
    selected = _selected_match_run_anchor(
        runs, left_items, right_items,
        seam_seconds=seam_seconds, reject_cut_ties=True,
    )
    if selected is None:
        return None
    left_local = selected["pair"][0] - left_items[0][0]
    right_local = selected["pair"][1] - right_items[0][0]
    cut_left = selected["cut"][0] - left_items[0][0]
    cut_right = selected["cut"][1] - right_items[0][0]
    if (
        left_local != right_local
        or cut_left != cut_right
        or not MIN_SEAM_ANCHOR_RUN_CHARACTERS <= cut_left
        <= count - MIN_SEAM_ANCHOR_RUN_CHARACTERS
        or left_text[:cut_left] + right_text[cut_right:] != left_text
    ):
        return None
    return selected


def _ownership_cut_consistency(
    runs: list[tuple[list[tuple[int, int]], int, float]],
    left_overlap: list[tuple[int, dict[str, Any]]],
    right_overlap: list[tuple[int, dict[str, Any]]],
    *,
    left_stop: int,
    right_start: int,
) -> tuple[bool, int, int]:
    """Check that every reliable exact pair stays on one splice side.

    The final text owns ``left[:left_stop]`` and ``right[right_start:]``.  A
    matched pair split across that cut proves that known-identical content would
    be kept twice or dropped twice.  Ambiguity wholly inside either owned side is
    harmless because that side comes from only one decode.
    """

    pair_count = 0
    for run, _, _ in runs:
        for left_local, right_local in run:
            pair_count += 1
            left_index = left_overlap[left_local][0]
            right_index = right_overlap[right_local][0]
            kept_from_left = left_index < left_stop
            kept_from_right = right_index >= right_start
            if kept_from_left == kept_from_right:
                return False, len(runs), pair_count
    return True, len(runs), pair_count


def _alignment_gaps(
    alignment: list[dict[str, Any]],
    *,
    start_seconds: float,
    end_seconds: float,
) -> list[tuple[float, float]]:
    """Return every positive gap in one clipped alignment interval."""

    if not start_seconds < end_seconds:
        raise ValueError("alignment gap interval is invalid")
    intervals = sorted(
        (
            max(start_seconds, float(item["start"])),
            min(end_seconds, float(item["end"])),
        )
        for item in alignment
        if float(item["end"]) > start_seconds
        and float(item["start"]) < end_seconds
    )
    merged: list[list[float]] = []
    for interval_start, interval_end in intervals:
        if interval_end < interval_start:
            raise ValueError("alignment gap interval contains a negative item")
        if merged and interval_start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], interval_end)
        else:
            merged.append([interval_start, interval_end])

    gaps: list[tuple[float, float]] = []
    cursor = start_seconds
    for interval_start, interval_end in merged:
        if interval_start > cursor:
            gaps.append((cursor, interval_start))
        cursor = max(cursor, interval_end)
    if cursor < end_seconds:
        gaps.append((cursor, end_seconds))
    return gaps


def _left_exhausted_context_crossover(
    left_items: list[dict[str, Any]],
    right_items: list[dict[str, Any]],
    *,
    seam_seconds: float,
    shared_start: float,
    shared_end: float,
    left_ownership_start: float | None,
    tolerance_seconds: float,
) -> tuple[int, int, dict[str, Any]] | None:
    """Hand off from one provably exhausted left candidate to its survivor.

    The normal seam-local search must already have found neither an exact anchor
    nor an aligned gap.  This fallback does not widen that search globally: the
    complete shared context is used only to collect counter-evidence, while the
    takeover anchor must be unique within three seconds of the exhausted
    candidate's terminal alignment frontier.
    """

    if left_ownership_start is None or not left_items or not right_items:
        return None
    if (
        seam_seconds - shared_start > MAX_EXHAUSTED_SHARED_CONTEXT_SECONDS
        + 0.001
        or shared_end - seam_seconds > MAX_EXHAUSTED_SHARED_CONTEXT_SECONDS
        + 0.001
    ):
        return None

    default_start = max(
        shared_start,
        seam_seconds - SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
    )
    default_end = min(
        shared_end,
        seam_seconds + SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
    )
    default_left = [
        item
        for item in left_items
        if default_start <= alignment_item_midpoint(item) <= default_end
    ]
    if sum(
        len(cleaned_alignment_text(str(item["text"]))) for item in default_left
    ):
        return None

    right_before_characters = sum(
        len(cleaned_alignment_text(str(item["text"])))
        for item in right_items
        if default_start <= alignment_item_midpoint(item) < seam_seconds
    )
    right_after_characters = sum(
        len(cleaned_alignment_text(str(item["text"])))
        for item in right_items
        if seam_seconds <= alignment_item_midpoint(item) <= default_end
    )
    crossing_indices = [
        index
        for index, item in enumerate(right_items)
        if float(item["start"]) < seam_seconds < float(item["end"])
        and default_start
        <= alignment_item_midpoint(item)
        <= default_end
    ]
    if (
        right_before_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
        or right_after_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
        or not crossing_indices
    ):
        return None

    terminal_alignment_end = max(float(item["end"]) for item in left_items)
    uncovered_to_seam = seam_seconds - terminal_alignment_end
    effective_minimum_shortfall = max(
        MIN_EXHAUSTED_ALIGNMENT_SHORTFALL_SECONDS,
        0.15 * (seam_seconds - left_ownership_start),
    )
    if not (
        effective_minimum_shortfall
        <= uncovered_to_seam
        <= MAX_EXHAUSTED_ALIGNMENT_SHORTFALL_SECONDS
    ):
        return None
    left_suspicions = alignment_coverage_suspicions(
        ownership_start=left_ownership_start,
        ownership_end=seam_seconds,
        text="".join(str(item["text"]) for item in left_items),
        alignment=left_items,
        is_first_chunk=False,
        is_last_chunk=False,
    )
    if (
        len(left_suspicions) != 1
        or left_suspicions[0].get("kind") != "active-trailing-gap"
        or abs(float(left_suspicions[0]["start"]) - terminal_alignment_end)
        > 0.001
        or abs(float(left_suspicions[0]["end"]) - seam_seconds) > 0.001
    ):
        return None

    edge_start = terminal_alignment_end - SEAM_ANCHOR_SEARCH_RADIUS_SECONDS
    edge_end = terminal_alignment_end + SEAM_ANCHOR_SEARCH_RADIUS_SECONDS
    if edge_start < shared_start or edge_end > shared_end:
        return None
    edge_left = [
        (index, item)
        for index, item in enumerate(left_items)
        if edge_start <= alignment_item_midpoint(item) <= edge_end
    ]
    edge_right = [
        (index, item)
        for index, item in enumerate(right_items)
        if edge_start <= alignment_item_midpoint(item) <= edge_end
    ]
    edge_runs: list[tuple[list[tuple[int, int]], int, float]] = []
    for run in _maximal_exact_match_runs(
        edge_left,
        edge_right,
        tolerance_seconds=tolerance_seconds,
    ):
        characters = _match_run_characters(run, edge_left)
        if characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS:
            continue
        maximum_delta = _match_run_max_pair_delta(
            run,
            edge_left,
            edge_right,
        )
        edge_runs.append((run, characters, maximum_delta))
    if (
        len(edge_runs) != 1
        or edge_runs[0][2] > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS
    ):
        return None

    edge_run, edge_run_characters, edge_run_delta = edge_runs[0]
    edge_anchors: list[tuple[float, float, int, int, str]] = []
    for left_local, right_local in edge_run:
        left_index, left_item = edge_left[left_local]
        right_index, right_item = edge_right[right_local]
        left_midpoint = alignment_item_midpoint(left_item)
        right_midpoint = alignment_item_midpoint(right_item)
        anchor_midpoint = (left_midpoint + right_midpoint) / 2.0
        edge_anchors.append(
            (
                abs(anchor_midpoint - seam_seconds),
                abs(left_midpoint - right_midpoint),
                left_index,
                right_index,
                cleaned_alignment_text(str(left_item["text"])),
            )
        )
    if not edge_anchors:
        return None
    _, anchor_pair_delta, left_index, right_index, anchor_text = min(
        edge_anchors
    )
    left_midpoint = alignment_item_midpoint(left_items[left_index])
    right_midpoint = alignment_item_midpoint(right_items[right_index])
    anchor_midpoint = (left_midpoint + right_midpoint) / 2.0
    if anchor_midpoint <= seam_seconds:
        left_stop = left_index + 1
        right_start = right_index + 1
        owner = "left"
    else:
        left_stop = left_index
        right_start = right_index
        owner = "right"
    if owner != "left" or left_stop <= 0 or right_start >= len(right_items):
        return None

    survivor_right_items = right_items[right_start:]
    right_before_characters = sum(
        len(cleaned_alignment_text(str(item["text"])))
        for item in survivor_right_items
        if default_start <= alignment_item_midpoint(item) < seam_seconds
    )
    right_after_characters = sum(
        len(cleaned_alignment_text(str(item["text"])))
        for item in survivor_right_items
        if seam_seconds <= alignment_item_midpoint(item) <= default_end
    )
    crossing_indices = [
        right_start + index
        for index, item in enumerate(survivor_right_items)
        if float(item["start"]) < seam_seconds < float(item["end"])
        and default_start
        <= alignment_item_midpoint(item)
        <= default_end
    ]
    if (
        right_before_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
        or right_after_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
        or not crossing_indices
    ):
        return None
    bridge_gaps = _alignment_gaps(
        survivor_right_items,
        start_seconds=terminal_alignment_end,
        end_seconds=seam_seconds,
    )
    maximum_bridge_gap = max(
        (gap_end - gap_start for gap_start, gap_end in bridge_gaps),
        default=0.0,
    )
    bridge_probes = [
        {
            "start_seconds": rounded_seconds(gap_start),
            "end_seconds": rounded_seconds(gap_end),
            "duration_seconds": rounded_seconds(gap_end - gap_start),
            "acoustic_status": "pending",
        }
        for gap_start, gap_end in bridge_gaps
        if gap_end - gap_start
        > MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS
    ]
    bridge_gap_guard = {
        "method": EXHAUSTED_BRIDGE_GAP_GUARD,
        "status": "pending" if bridge_probes else "verified",
        "maximum_unprobed_gap_seconds": (
            MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS
        ),
        "maximum_observed_gap_seconds": rounded_seconds(maximum_bridge_gap),
        "probes": bridge_probes,
    }

    discarded_tail = left_items[left_stop:]
    discarded_tail_characters = sum(
        len(cleaned_alignment_text(str(item["text"])))
        for item in discarded_tail
    )
    last_retained_left_end = float(left_items[left_stop - 1]["end"])
    discarded_tail_duration = terminal_alignment_end - last_retained_left_end
    first_retained_right_start = float(right_items[right_start]["start"])
    handoff_gap = max(0.0, first_retained_right_start - last_retained_left_end)
    if (
        len(discarded_tail) > MAX_EXHAUSTED_DISCARDED_TAIL_ITEMS
        or discarded_tail_characters
        > MAX_EXHAUSTED_DISCARDED_TAIL_CHARACTERS
        or discarded_tail_duration > MAX_EXHAUSTED_DISCARDED_TAIL_SECONDS
        or handoff_gap > MAX_EXHAUSTED_HANDOFF_GAP_SECONDS
    ):
        return None

    full_left = [
        (index, item)
        for index, item in enumerate(left_items)
        if shared_start <= alignment_item_midpoint(item) <= shared_end
    ]
    full_right = [
        (index, item)
        for index, item in enumerate(right_items)
        if shared_start <= alignment_item_midpoint(item) <= shared_end
    ]
    _, matched_characters = _monotonic_exact_match_chain(
        full_left,
        full_right,
        tolerance_seconds=tolerance_seconds,
    )
    full_runs: list[tuple[list[tuple[int, int]], int, float]] = []
    for run in _maximal_exact_match_runs(
        full_left,
        full_right,
        tolerance_seconds=tolerance_seconds,
    ):
        characters = _match_run_characters(run, full_left)
        if characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS:
            continue
        full_runs.append(
            (
                run,
                characters,
                _match_run_max_pair_delta(run, full_left, full_right),
            )
        )
    # The full shared context is counter-evidence, not an anchor search.  Do not
    # discard or repair any reliable run before proving that every exact pair is
    # compatible with the already selected ownership cut.
    if not full_runs:
        return None

    edge_global_pairs = [
        (edge_left[left_local][0], edge_right[right_local][0])
        for left_local, right_local in edge_run
    ]

    def full_global_pairs(run: list[tuple[int, int]]) -> list[tuple[int, int]]:
        return [
            (full_left[left_local][0], full_right[right_local][0])
            for left_local, right_local in run
        ]

    if not any(
        any(
            candidate_pairs[offset : offset + len(edge_global_pairs)]
            == edge_global_pairs
            for offset in range(
                max(0, len(candidate_pairs) - len(edge_global_pairs) + 1)
            )
        )
        for candidate_pairs in map(
            full_global_pairs,
            (run for run, _, _ in full_runs),
        )
    ):
        return None
    if any(
        alignment_item_midpoint(full_left[left_local][1]) >= default_start
        or alignment_item_midpoint(full_right[right_local][1]) >= default_start
        for run, _, _ in full_runs
        for left_local, right_local in run
    ):
        return None
    consistent, checked_runs, checked_pairs = _ownership_cut_consistency(
        full_runs,
        full_left,
        full_right,
        left_stop=left_stop,
        right_start=right_start,
    )
    if not consistent:
        return None

    run_text = "".join(
        cleaned_alignment_text(str(edge_left[left_local][1]["text"]))
        for left_local, _ in edge_run
    )
    return (
        left_stop,
        right_start,
        {
            "seam_seconds": rounded_seconds(seam_seconds),
            "strategy": EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY,
            "fallback_method": EXHAUSTED_SIDE_CONTEXT_ANCHOR_METHOD,
            "matched_characters": matched_characters,
            "anchor_text": anchor_text,
            "anchor_midpoint_seconds": rounded_seconds(anchor_midpoint),
            "anchor_owner": owner,
            "anchor_run_characters": edge_run_characters,
            "anchor_run_max_pair_delta_seconds": rounded_seconds(
                edge_run_delta
            ),
            "exhausted_side": "left",
            "default_window_seconds": [
                rounded_seconds(default_start),
                rounded_seconds(default_end),
            ],
            "shared_window_seconds": [
                rounded_seconds(shared_start),
                rounded_seconds(shared_end),
            ],
            "expanded_window_seconds": [
                rounded_seconds(shared_start),
                rounded_seconds(shared_end),
            ],
            "left_terminal_item_index": len(left_items) - 1,
            "terminal_alignment_end_seconds": rounded_seconds(
                terminal_alignment_end
            ),
            "uncovered_to_seam_seconds": rounded_seconds(
                uncovered_to_seam
            ),
            "right_default_before_characters": right_before_characters,
            "right_default_after_characters": right_after_characters,
            "right_crossing_item": {
                "index": crossing_indices[0],
                "start_seconds": rounded_seconds(
                    float(right_items[crossing_indices[0]]["start"])
                ),
                "end_seconds": rounded_seconds(
                    float(right_items[crossing_indices[0]]["end"])
                ),
            },
            "left_alignment_item_count": len(left_items),
            "right_alignment_item_count": len(right_items),
            "expanded_run_count": checked_runs,
            "expanded_pair_count": checked_pairs,
            "anchor_run_text": run_text,
            "anchor_pair": [left_index, right_index],
            "anchor_pair_delta_seconds": rounded_seconds(anchor_pair_delta),
            "anchor_distance_to_seam_seconds": rounded_seconds(
                abs(anchor_midpoint - seam_seconds)
            ),
            "discarded_exhausted_tail": {
                "items": len(discarded_tail),
                "characters": discarded_tail_characters,
                "duration_seconds": rounded_seconds(discarded_tail_duration),
                "text": "".join(str(item["text"]) for item in discarded_tail),
            },
            "last_retained_left_end_seconds": rounded_seconds(
                last_retained_left_end
            ),
            "first_retained_right_start_seconds": rounded_seconds(
                first_retained_right_start
            ),
            "handoff_gap_seconds": rounded_seconds(handoff_gap),
            "left_stop": left_stop,
            "right_start": right_start,
            "ownership_cut_consistent": True,
            "bridge_gap_guard": bridge_gap_guard,
        },
    )


def _gap_crossover(
    left_items: list[dict[str, Any]],
    right_items: list[dict[str, Any]],
    *,
    seam_seconds: float,
) -> tuple[int, int, float, float] | None:
    """Return a deterministic crossover only when both decodes expose a gap."""

    def gap(items: list[dict[str, Any]]) -> tuple[float, float, int]:
        next_index = next(
            (
                index
                for index, item in enumerate(items)
                if alignment_item_midpoint(item) >= seam_seconds
            ),
            len(items),
        )
        before_end = (
            max(float(item["end"]) for item in items[:next_index])
            if next_index
            else float("-inf")
        )
        after_start = (
            min(float(item["start"]) for item in items[next_index:])
            if next_index < len(items)
            else float("inf")
        )
        return before_end, after_start, next_index

    left_before, left_after, left_cut = gap(left_items)
    right_before, right_after, right_cut = gap(right_items)
    common_gap_start = max(left_before, right_before)
    common_gap_end = min(left_after, right_after)
    if common_gap_start <= seam_seconds <= common_gap_end:
        return left_cut, right_cut, common_gap_start, common_gap_end
    return None


def seam_crossover(
    left_items: list[dict[str, Any]],
    right_items: list[dict[str, Any]],
    *,
    seam_seconds: float,
    shared_start: float,
    shared_end: float,
    left_ownership_start: float | None = None,
    right_ownership_end: float | None = None,
    tolerance_seconds: float = SEAM_MATCH_TOLERANCE_SECONDS,
) -> tuple[int, int, dict[str, Any]]:
    """Choose one exact, time-constrained ownership switch for a seam."""

    anchor_start = max(
        shared_start,
        seam_seconds - SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
    )
    anchor_end = min(
        shared_end,
        seam_seconds + SEAM_ANCHOR_SEARCH_RADIUS_SECONDS,
    )
    left_overlap = [
        (index, item)
        for index, item in enumerate(left_items)
        if anchor_start <= alignment_item_midpoint(item) <= anchor_end
    ]
    right_overlap = [
        (index, item)
        for index, item in enumerate(right_items)
        if anchor_start <= alignment_item_midpoint(item) <= anchor_end
    ]
    _, matched_characters = _monotonic_exact_match_chain(
        left_overlap,
        right_overlap,
        tolerance_seconds=tolerance_seconds,
    )
    anchors: list[tuple[float, float, int, int, str, int, float]] = []
    anchor_confidence: str | None = None
    match_runs = _maximal_exact_match_runs(
        left_overlap,
        right_overlap,
        tolerance_seconds=tolerance_seconds,
    )
    reliable_match_runs: list[
        tuple[list[tuple[int, int]], int, float]
    ] = []
    for run in match_runs:
        run_characters = sum(
            len(
                cleaned_alignment_text(
                    str(left_overlap[left_local][1]["text"])
                )
            )
            for left_local, _ in run
        )
        run_max_pair_delta = max(
            abs(
                alignment_item_midpoint(left_overlap[left_local][1])
                - alignment_item_midpoint(right_overlap[right_local][1])
            )
            for left_local, right_local in run
        )
        if run_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS:
            continue
        reliable_match_runs.append(
            (run, run_characters, run_max_pair_delta)
        )
    reliable_match_runs = _drop_strictly_dominated_match_runs(
        reliable_match_runs
    )
    runs_before_edge_repair = reliable_match_runs
    reliable_match_runs = _repair_edge_reuse_match_runs(
        reliable_match_runs,
        left_overlap,
        right_overlap,
        seam_seconds=seam_seconds,
    )
    indel_anchor_run: list[tuple[int, int]] | None = None
    indel_repair_evidence: dict[str, Any] | None = None
    zero_duration_indel_main_runs: list[list[tuple[int, int]]] | None = None
    zero_duration_indel_original_runs: list[
        tuple[list[tuple[int, int]], int, float]
    ] | None = None
    zero_duration_indel_repair_evidence: dict[str, Any] | None = None
    zero_duration_indel_checked_counts: tuple[int, int] | None = None
    single_axis_tight_runs: list[list[tuple[int, int]]] | None = None
    single_axis_repair_evidence: dict[str, Any] | None = None
    single_axis_checked_counts: tuple[int, int] | None = None
    if reliable_match_runs == runs_before_edge_repair:
        indel_repair = _repair_right_extra_repeated_token_indel_bubble(
            reliable_match_runs,
            left_overlap,
            right_overlap,
        )
        if indel_repair is not None:
            (
                reliable_match_runs,
                indel_anchor_run,
                indel_repair_evidence,
            ) = indel_repair
    if (
        reliable_match_runs == runs_before_edge_repair
        and indel_repair_evidence is None
    ):
        zero_duration_indel_repair = (
            _repair_zero_duration_right_indel_weak_bridge(
                reliable_match_runs,
                left_overlap,
                right_overlap,
            )
        )
        if zero_duration_indel_repair is not None:
            zero_duration_indel_original_runs = reliable_match_runs
            (
                reliable_match_runs,
                zero_duration_indel_main_runs,
                zero_duration_indel_repair_evidence,
            ) = zero_duration_indel_repair
            zero_duration_indel_repair_evidence["candidate_proof"] = {
                "window_seconds": [
                    rounded_seconds(anchor_start),
                    rounded_seconds(anchor_end),
                ],
                "left_items": _bounded_match_candidate_proof(
                    left_items,
                    left_overlap,
                    side="left",
                ),
                "right_items": _bounded_match_candidate_proof(
                    right_items,
                    right_overlap,
                    side="right",
                ),
            }
    if (
        indel_repair_evidence is None
        and zero_duration_indel_repair_evidence is None
    ):
        single_axis_repair = _repair_single_axis_dominated_weak_runs(
            reliable_match_runs,
            left_overlap,
            right_overlap,
            seam_seconds=seam_seconds,
        )
        if single_axis_repair is not None:
            (
                reliable_match_runs,
                single_axis_tight_runs,
                single_axis_repair_evidence,
            ) = single_axis_repair
            single_axis_repair_evidence["candidate_proof"] = {
                "window_seconds": [
                    rounded_seconds(anchor_start),
                    rounded_seconds(anchor_end),
                ],
                "left_items": _bounded_match_candidate_proof(
                    left_items,
                    left_overlap,
                    side="left",
                ),
                "right_items": _bounded_match_candidate_proof(
                    right_items,
                    right_overlap,
                    side="right",
                ),
            }
    for run, run_characters, run_max_pair_delta in reliable_match_runs:
        run_anchors: list[tuple[float, float, int, int, str, int, float]] = []
        for left_local, right_local in run:
            left_index, left_item = left_overlap[left_local]
            right_index, right_item = right_overlap[right_local]
            left_midpoint = alignment_item_midpoint(left_item)
            right_midpoint = alignment_item_midpoint(right_item)
            anchor_midpoint = (left_midpoint + right_midpoint) / 2.0
            run_anchors.append(
                (
                    abs(anchor_midpoint - seam_seconds),
                    abs(left_midpoint - right_midpoint),
                    left_index,
                    right_index,
                    cleaned_alignment_text(str(left_item["text"])),
                    run_characters,
                    run_max_pair_delta,
                )
            )
        anchors.extend(run_anchors)
    ambiguity_evidence: tuple[int, int] | None = None
    identical_window_evidence: dict[str, Any] | None = None
    if reliable_match_runs:
        try:
            _validate_unique_monotonic_match_runs(
                [run for run, _, _ in reliable_match_runs]
            )
        except ValueError as error:
            (
                _,
                _,
                provisional_left_index,
                provisional_right_index,
                _,
                _,
                _,
            ) = min(anchors)
            provisional_left_midpoint = alignment_item_midpoint(
                left_items[provisional_left_index]
            )
            provisional_right_midpoint = alignment_item_midpoint(
                right_items[provisional_right_index]
            )
            provisional_anchor_midpoint = (
                provisional_left_midpoint + provisional_right_midpoint
            ) / 2.0
            if provisional_anchor_midpoint <= seam_seconds:
                provisional_left_stop = provisional_left_index + 1
                provisional_right_start = provisional_right_index + 1
            else:
                provisional_left_stop = provisional_left_index
                provisional_right_start = provisional_right_index
            consistent, checked_runs, checked_pairs = _ownership_cut_consistency(
                reliable_match_runs,
                left_overlap,
                right_overlap,
                left_stop=provisional_left_stop,
                right_start=provisional_right_start,
            )
            if consistent:
                ambiguity_evidence = (checked_runs, checked_pairs)
            elif (identical := _identical_window_preserved_cut(
                reliable_match_runs, left_overlap, right_overlap,
                seam_seconds=seam_seconds,
            )) is not None:
                identical_window_evidence = {
                    "method": IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION,
                    "selected_anchor_pair": list(identical["pair"]),
                    "resulting_cut": {
                        "left_stop": identical["cut"][0],
                        "right_start": identical["cut"][1],
                    },
                    "candidate_proof": {
                        "window_seconds": [rounded_seconds(anchor_start), rounded_seconds(anchor_end)],
                        "left_items": _bounded_match_candidate_proof(left_items, left_overlap, side="left"),
                        "right_items": _bounded_match_candidate_proof(right_items, right_overlap, side="right"),
                    },
                }
            else:
                candidate_summary = [
                    {
                        "left": [
                            left_overlap[run[0][0]][0],
                            left_overlap[run[-1][0]][0],
                        ],
                        "right": [
                            right_overlap[run[0][1]][0],
                            right_overlap[run[-1][1]][0],
                        ],
                        "characters": run_characters,
                        "maximum_pair_delta_seconds": rounded_seconds(
                            run_max_pair_delta
                        ),
                        "text": "".join(
                            cleaned_alignment_text(
                                str(left_overlap[left_local][1]["text"])
                            )
                            for left_local, _ in run
                        ),
                    }
                    for run, run_characters, run_max_pair_delta in reliable_match_runs
                ]
                raise ValueError(
                    f"{error} at {seam_seconds:.3f}s: "
                    f"{json.dumps(candidate_summary, ensure_ascii=False)}"
                ) from error
    strict_short_anchor_runs: list[
        list[tuple[float, float, int, int, str, int, float]]
    ] = []
    if not anchors:
        for left_local in range(len(left_overlap) - 1):
            left_pair = left_overlap[left_local : left_local + 2]
            left_texts = [
                cleaned_alignment_text(str(item["text"]))
                for _, item in left_pair
            ]
            if (
                left_pair[1][0] != left_pair[0][0] + 1
                or any(len(text) != 1 for text in left_texts)
            ):
                continue
            for right_local in range(len(right_overlap) - 1):
                right_pair = right_overlap[right_local : right_local + 2]
                right_texts = [
                    cleaned_alignment_text(str(item["text"]))
                    for _, item in right_pair
                ]
                if (
                    right_pair[1][0] != right_pair[0][0] + 1
                    or left_texts != right_texts
                    or any(len(text) != 1 for text in right_texts)
                ):
                    continue
                pair_deltas = [
                    abs(
                        alignment_item_midpoint(left_pair[offset][1])
                        - alignment_item_midpoint(right_pair[offset][1])
                    )
                    for offset in range(2)
                ]
                if max(pair_deltas) > STRICT_SEAM_ANCHOR_MAX_DELTA_SECONDS:
                    continue
                run_max_pair_delta = max(pair_deltas)
                run_anchors = []
                for offset in range(2):
                    left_index, left_item = left_pair[offset]
                    right_index, right_item = right_pair[offset]
                    left_midpoint = alignment_item_midpoint(left_item)
                    right_midpoint = alignment_item_midpoint(right_item)
                    anchor_midpoint = (left_midpoint + right_midpoint) / 2.0
                    run_anchors.append(
                        (
                            abs(anchor_midpoint - seam_seconds),
                            abs(left_midpoint - right_midpoint),
                            left_index,
                            right_index,
                            left_texts[offset],
                            MIN_STRICT_SEAM_ANCHOR_RUN_CHARACTERS,
                            run_max_pair_delta,
                        )
                    )
                strict_short_anchor_runs.append(run_anchors)
        if len(strict_short_anchor_runs) == 1:
            anchors = strict_short_anchor_runs[0]
            anchor_confidence = "unique-tight-two-character-run"
    if anchors:
        (
            _,
            _,
            left_index,
            right_index,
            anchor_text,
            anchor_run_characters,
            anchor_run_max_pair_delta,
        ) = min(anchors)
        left_midpoint = alignment_item_midpoint(left_items[left_index])
        right_midpoint = alignment_item_midpoint(right_items[right_index])
        anchor_midpoint = (left_midpoint + right_midpoint) / 2.0
        if anchor_midpoint <= seam_seconds:
            left_stop = left_index + 1
            right_start = right_index + 1
            owner = "left"
        else:
            left_stop = left_index
            right_start = right_index
            owner = "right"
        if indel_repair_evidence is not None:
            if indel_anchor_run is None:
                raise ValueError("repeated-token indel repair lost its anchor run")
            indel_anchor_pairs = {
                (
                    left_overlap[left_local][0],
                    right_overlap[right_local][0],
                )
                for left_local, right_local in indel_anchor_run
            }
            if (left_index, right_index) not in indel_anchor_pairs:
                raise ValueError(
                    "repeated-token indel repair did not select its tight anchor"
                )
            consistent, checked_runs, checked_pairs = _ownership_cut_consistency(
                reliable_match_runs,
                left_overlap,
                right_overlap,
                left_stop=left_stop,
                right_start=right_start,
            )
            before_characters = 0
            after_characters = 0
            for run, _, _ in reliable_match_runs:
                for pair in run:
                    pair_characters = _match_run_characters(
                        [pair], left_overlap
                    )
                    pair_side = _match_run_pair_side(
                        [pair],
                        left_overlap,
                        right_overlap,
                        seam_seconds=seam_seconds,
                    )
                    if pair_side == "before":
                        before_characters += pair_characters
                    elif pair_side == "after":
                        after_characters += pair_characters
            if (
                not consistent
                or before_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
                or after_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
            ):
                raise ValueError(
                    "repeated-token indel repair does not prove one ownership cut"
                )
            indel_repair_evidence = {
                **indel_repair_evidence,
                "selected_anchor_pair": [left_index, right_index],
                "resulting_cut": {
                    "left_stop": left_stop,
                    "right_start": right_start,
                },
                "post_repair_run_count": checked_runs,
                "post_repair_pair_count": checked_pairs,
                "ownership_cut_consistent": True,
            }
        if zero_duration_indel_repair_evidence is not None:
            if (
                zero_duration_indel_main_runs is None
                or zero_duration_indel_original_runs is None
            ):
                raise ValueError(
                    "zero-duration indel repair lost its main-run evidence"
                )
            main_anchor_pairs = {
                (
                    left_overlap[left_local][0],
                    right_overlap[right_local][0],
                )
                for run in zero_duration_indel_main_runs
                for left_local, right_local in run
            }
            if (left_index, right_index) not in main_anchor_pairs:
                raise ValueError(
                    "zero-duration indel repair did not select a tight main anchor"
                )
            consistent, checked_runs, checked_pairs = _ownership_cut_consistency(
                reliable_match_runs,
                left_overlap,
                right_overlap,
                left_stop=left_stop,
                right_start=right_start,
            )
            original_consistent, _, _ = _ownership_cut_consistency(
                zero_duration_indel_original_runs,
                left_overlap,
                right_overlap,
                left_stop=left_stop,
                right_start=right_start,
            )
            before_characters = 0
            after_characters = 0
            for run, _, _ in reliable_match_runs:
                for pair in run:
                    pair_characters = _match_run_characters(
                        [pair], left_overlap
                    )
                    pair_side = _match_run_pair_side(
                        [pair],
                        left_overlap,
                        right_overlap,
                        seam_seconds=seam_seconds,
                    )
                    if pair_side == "before":
                        before_characters += pair_characters
                    elif pair_side == "after":
                        after_characters += pair_characters
            if (
                not consistent
                or original_consistent
                or before_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
                or after_characters < MIN_SEAM_ANCHOR_RUN_CHARACTERS
            ):
                raise ValueError(
                    "zero-duration indel repair does not prove one ownership cut"
                )
            zero_duration_indel_repair_evidence = {
                **zero_duration_indel_repair_evidence,
                "selected_anchor_source": "nearest-tight-main-run",
                "selected_anchor_pair": [left_index, right_index],
                "resulting_cut": {
                    "left_stop": left_stop,
                    "right_start": right_start,
                },
            }
            zero_duration_indel_checked_counts = (
                checked_runs,
                checked_pairs,
            )
        if single_axis_repair_evidence is not None:
            if single_axis_tight_runs is None:
                raise ValueError("single-axis repair lost its tight backbone")
            tight_pairs = {
                (
                    left_overlap[left_local][0],
                    right_overlap[right_local][0],
                )
                for run in single_axis_tight_runs
                for left_local, right_local in run
            }
            selected = _selected_match_run_anchor(
                reliable_match_runs,
                left_overlap,
                right_overlap,
                seam_seconds=seam_seconds,
                reject_cut_ties=True,
            )
            consistent, checked_runs, checked_pairs = _ownership_cut_consistency(
                reliable_match_runs,
                left_overlap,
                right_overlap,
                left_stop=left_stop,
                right_start=right_start,
            )
            if (
                selected is None
                or selected["pair"] != (left_index, right_index)
                or selected["cut"] != (left_stop, right_start)
                or (left_index, right_index) not in tight_pairs
                or not consistent
            ):
                raise ValueError(
                    "single-axis repair does not prove one tight ownership cut"
                )
            single_axis_repair_evidence = {
                **single_axis_repair_evidence,
                "selected_anchor_pair": [left_index, right_index],
                "resulting_cut": {
                    "left_stop": left_stop,
                    "right_start": right_start,
                },
            }
            single_axis_checked_counts = checked_runs, checked_pairs
        record = {
            "seam_seconds": rounded_seconds(seam_seconds),
            "strategy": "exact-time-anchor",
            "anchor_text": anchor_text,
            "anchor_midpoint_seconds": rounded_seconds(anchor_midpoint),
            "anchor_owner": owner,
            "matched_characters": matched_characters,
            "anchor_run_characters": anchor_run_characters,
            "anchor_run_max_pair_delta_seconds": rounded_seconds(
                anchor_run_max_pair_delta
            ),
        }
        if anchor_confidence is not None:
            record["anchor_confidence"] = anchor_confidence
        if ambiguity_evidence is not None:
            record.update(
                {
                    "ambiguity_resolution": (
                        OWNERSHIP_CUT_AMBIGUITY_RESOLUTION
                    ),
                    "ambiguity_checked_run_count": ambiguity_evidence[0],
                    "ambiguity_checked_pair_count": ambiguity_evidence[1],
                }
            )
        if identical_window_evidence is not None:
            record.update({
                "ambiguity_resolution": IDENTICAL_WINDOW_AMBIGUITY_RESOLUTION,
                "ambiguity_checked_run_count": len(reliable_match_runs),
                "ambiguity_checked_pair_count": sum(len(run) for run, _, _ in reliable_match_runs),
                "match_run_repair": identical_window_evidence,
            })
        if indel_repair_evidence is not None:
            record.update(
                {
                    "ambiguity_resolution": (
                        REPEATED_TOKEN_INDEL_AMBIGUITY_RESOLUTION
                    ),
                    "ambiguity_checked_run_count": indel_repair_evidence[
                        "post_repair_run_count"
                    ],
                    "ambiguity_checked_pair_count": indel_repair_evidence[
                        "post_repair_pair_count"
                    ],
                    "match_run_repair": indel_repair_evidence,
                }
            )
        if zero_duration_indel_repair_evidence is not None:
            if zero_duration_indel_checked_counts is None:
                raise ValueError("zero-duration indel repair lost its counts")
            record.update(
                {
                    "ambiguity_resolution": (
                        ZERO_DURATION_RIGHT_INDEL_AMBIGUITY_RESOLUTION
                    ),
                    "ambiguity_checked_run_count": (
                        zero_duration_indel_checked_counts[0]
                    ),
                    "ambiguity_checked_pair_count": (
                        zero_duration_indel_checked_counts[1]
                    ),
                    "match_run_repair": (
                        zero_duration_indel_repair_evidence
                    ),
                }
            )
        if single_axis_repair_evidence is not None:
            if single_axis_checked_counts is None:
                raise ValueError("single-axis repair lost its counts")
            record.update(
                {
                    "ambiguity_resolution": (
                        SINGLE_AXIS_WEAK_RUN_AMBIGUITY_RESOLUTION
                    ),
                    "ambiguity_checked_run_count": single_axis_checked_counts[0],
                    "ambiguity_checked_pair_count": single_axis_checked_counts[1],
                    "match_run_repair": single_axis_repair_evidence,
                }
            )
        return (
            left_stop,
            right_start,
            record,
        )

    gap = _gap_crossover(
        left_items,
        right_items,
        seam_seconds=seam_seconds,
    )
    if gap is not None:
        gap_start = max(shared_start, gap[2])
        gap_end = min(shared_end, gap[3])
        if not gap_start < seam_seconds < gap_end:
            raise ValueError(
                "overlapping ASR chunks have no positive aligned gap around "
                f"{seam_seconds:.3f}s"
            )
        return (
            gap[0],
            gap[1],
            {
                "seam_seconds": rounded_seconds(seam_seconds),
                "strategy": "aligned-gap",
                "matched_characters": matched_characters,
                "gap_start_seconds": rounded_seconds(gap_start),
                "gap_end_seconds": rounded_seconds(gap_end),
            },
        )
    if not reliable_match_runs and not strict_short_anchor_runs:
        exhausted_crossover = _left_exhausted_context_crossover(
            left_items,
            right_items,
            seam_seconds=seam_seconds,
            shared_start=shared_start,
            shared_end=shared_end,
            left_ownership_start=left_ownership_start,
            tolerance_seconds=tolerance_seconds,
        )
        if exhausted_crossover is not None:
            return exhausted_crossover
    raise ValueError(
        "overlapping ASR chunks have no reliable exact alignment crossover at "
        f"{seam_seconds:.3f}s"
    )


def text_for_alignment_slice(
    text: str,
    aligned_items: list[dict[str, Any]],
    *,
    start_item: int,
    stop_item: int,
) -> str:
    """Map one contiguous aligner-item slice back to the original punctuation."""

    if not 0 <= start_item <= stop_item <= len(aligned_items):
        raise ValueError("alignment ownership slice is out of bounds")
    normalized_items = [
        cleaned_alignment_text(str(item["text"])) for item in aligned_items
    ]
    if any(not item for item in normalized_items):
        raise ValueError("forced alignment returned an empty normalized item")
    expected_text = cleaned_alignment_text(text)
    if "".join(normalized_items) != expected_text:
        raise ValueError("forced-alignment text cannot be mapped back to its decode")
    if start_item == stop_item:
        return ""

    significant_positions = [
        index for index, character in enumerate(text) if is_alignment_character(character)
    ]
    item_character_offsets = [0]
    for item in normalized_items:
        item_character_offsets.append(item_character_offsets[-1] + len(item))
    if item_character_offsets[-1] != len(significant_positions):
        raise ValueError("forced-alignment character accounting mismatch")

    if start_item == 0:
        original_start = 0
    else:
        original_start = significant_positions[item_character_offsets[start_item]]
    if stop_item == len(aligned_items):
        original_stop = len(text)
    else:
        original_stop = significant_positions[item_character_offsets[stop_item]]
    owned_text = text[original_start:original_stop].strip()
    expected_owned_text = "".join(normalized_items[start_item:stop_item])
    if cleaned_alignment_text(owned_text) != expected_owned_text:
        raise ValueError("reconciled text does not match its owned alignment items")
    return owned_text


def reconcile_candidate_slices(
    candidates: list[dict[str, Any]],
) -> tuple[list[tuple[int, int]], list[dict[str, Any]]]:
    """Assign every overlap through one monotonic, auditable crossover."""

    slices = [[0, len(candidate["alignment"])] for candidate in candidates]
    seam_records: list[dict[str, Any]] = []
    for index in range(len(candidates) - 1):
        left = candidates[index]
        right = candidates[index + 1]
        seam_seconds = float(left["ownership_end"])
        if abs(seam_seconds - float(right["ownership_start"])) > 0.001:
            raise ValueError("ASR chunk ownership ranges are not contiguous")
        shared_start = max(float(left["decode_start"]), float(right["decode_start"]))
        shared_end = min(float(left["decode_end"]), float(right["decode_end"]))
        if not shared_start < seam_seconds < shared_end:
            raise ValueError("ASR chunk context does not surround its ownership seam")
        left_stop, right_start, record = seam_crossover(
            left["alignment"],
            right["alignment"],
            seam_seconds=seam_seconds,
            shared_start=shared_start,
            shared_end=shared_end,
            left_ownership_start=float(left["ownership_start"]),
            right_ownership_end=float(right["ownership_end"]),
        )
        slices[index][1] = left_stop
        slices[index + 1][0] = right_start
        seam_records.append(
            {
                "left_chunk_id": index,
                "right_chunk_id": index + 1,
                **record,
            }
        )

    previous_start = -1.0
    finalized: list[tuple[int, int]] = []
    for index, (start_item, stop_item) in enumerate(slices):
        if not 0 <= start_item <= stop_item <= len(candidates[index]["alignment"]):
            raise ValueError(f"ASR chunk {index} has an invalid ownership slice")
        for item in candidates[index]["alignment"][start_item:stop_item]:
            item_start = float(item["start"])
            if item_start + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS < previous_start:
                raise ValueError("reconciled alignment items are not globally monotonic")
            previous_start = max(previous_start, item_start)
        finalized.append((start_item, stop_item))
    return finalized, seam_records


def alignment_coverage_suspicions(
    *,
    ownership_start: float,
    ownership_end: float,
    text: str,
    alignment: list[dict[str, Any]],
    is_first_chunk: bool,
    is_last_chunk: bool,
) -> list[dict[str, Any]]:
    """Find every large ownership gap that requires an active-audio probe.

    Chunk position remains part of the call contract, but neither first/last
    position nor terminal punctuation exempts uncovered audio. The acoustic
    probe decides whether a leading, internal, or trailing gap is safe.
    """

    duration = ownership_end - ownership_start
    if duration <= 0:
        raise ValueError("alignment coverage ownership duration is invalid")
    suspicions: list[dict[str, Any]] = []
    normalized_characters = len(cleaned_alignment_text(text))
    density = normalized_characters / duration
    if duration >= 60.0 and density < 0.5:
        suspicions.append(
            {
                "kind": "sparse-text",
                "start": ownership_start,
                "end": ownership_end,
                "detail": f"{density:.3f} normalized characters/second",
            }
        )

    moderate_threshold = max(15.0, 0.15 * duration)
    coverage_intervals = sorted(
        (
            max(ownership_start, float(item["start"])),
            min(ownership_end, float(item["end"])),
        )
        for item in alignment
        if float(item["end"]) > ownership_start
        and float(item["start"]) < ownership_end
    )
    merged_intervals: list[list[float]] = []
    for interval_start, interval_end in coverage_intervals:
        if interval_end < interval_start:
            raise ValueError("alignment coverage interval is invalid")
        if merged_intervals and interval_start <= merged_intervals[-1][1]:
            merged_intervals[-1][1] = max(merged_intervals[-1][1], interval_end)
        else:
            merged_intervals.append([interval_start, interval_end])

    if not merged_intervals:
        suspicions.append(
            {
                "kind": "active-leading-gap",
                "start": ownership_start,
                "end": ownership_end,
                "detail": f"{duration:.3f}s with no aligned item",
            }
        )
        return suspicions

    first_start = merged_intervals[0][0]
    leading_gap = max(0.0, first_start - ownership_start)
    if leading_gap >= moderate_threshold:
        suspicions.append(
            {
                "kind": "active-leading-gap",
                "start": ownership_start,
                "end": first_start,
                "detail": f"{leading_gap:.3f}s before the first aligned item",
            }
        )

    for left_interval, right_interval in zip(
        merged_intervals,
        merged_intervals[1:], strict=False,
    ):
        gap_start = left_interval[1]
        gap_end = right_interval[0]
        internal_gap = max(0.0, gap_end - gap_start)
        if internal_gap >= moderate_threshold:
            suspicions.append(
                {
                    "kind": "active-internal-gap",
                    "start": gap_start,
                    "end": gap_end,
                    "detail": f"{internal_gap:.3f}s between aligned items",
                }
            )

    last_end = merged_intervals[-1][1]
    trailing_gap = max(0.0, ownership_end - last_end)
    if trailing_gap >= moderate_threshold:
        suspicions.append(
            {
                "kind": "active-trailing-gap",
                "start": last_end,
                "end": ownership_end,
                "detail": f"{trailing_gap:.3f}s after the last aligned item",
            }
        )
    return suspicions


def active_audio_statistics(
    audio: Any,
    *,
    numpy_module: Any,
    frame_seconds: float = COVERAGE_FRAME_SECONDS,
    active_dbfs: float = COVERAGE_ACTIVE_DBFS,
) -> tuple[float, float]:
    """Return active seconds and active-frame fraction for float32 mono audio."""

    frame_samples = max(1, round(frame_seconds * SAMPLE_RATE))
    active_seconds = 0.0
    total_seconds = 0.0
    active_frames = 0
    total_frames = 0
    for start in range(0, len(audio), frame_samples):
        frame = audio[start : start + frame_samples]
        if len(frame) == 0:
            continue
        centered = frame - numpy_module.mean(frame)
        rms = float(numpy_module.sqrt(numpy_module.mean(centered * centered)))
        dbfs = 20.0 * math.log10(max(rms, 1e-12))
        seconds = len(frame) / SAMPLE_RATE
        total_seconds += seconds
        total_frames += 1
        if dbfs >= active_dbfs:
            active_seconds += seconds
            active_frames += 1
    active_fraction = active_frames / total_frames if total_frames else 0.0
    return active_seconds, active_fraction


def contains_low_energy_window(
    audio: Any,
    *,
    numpy_module: Any,
    window_seconds: float = GAP_SILENCE_WINDOW_SECONDS,
    maximum_dbfs: float = GAP_SILENCE_DBFS,
) -> bool:
    """Return whether audio contains one short, genuinely low-energy window."""

    window_samples = max(1, round(window_seconds * SAMPLE_RATE))
    if len(audio) < window_samples:
        return False
    hop_samples = max(1, window_samples // 2)
    starts = list(range(0, len(audio) - window_samples + 1, hop_samples))
    final_start = len(audio) - window_samples
    if not starts or starts[-1] != final_start:
        starts.append(final_start)
    for start in starts:
        frame = audio[start : start + window_samples]
        centered = frame - numpy_module.mean(frame)
        rms = float(numpy_module.sqrt(numpy_module.mean(centered * centered)))
        dbfs = 20.0 * math.log10(max(rms, 1e-12))
        if dbfs <= maximum_dbfs:
            return True
    return False


def enforce_aligned_gap_silence(
    *,
    input_path: Path,
    seam_records: list[dict[str, Any]],
    ffmpeg: str,
    numpy_module: Any,
) -> None:
    """Permit an alignment-gap crossover only after an acoustic silence check."""

    for seam in seam_records:
        if seam.get("strategy") != "aligned-gap":
            continue
        gap_start = float(seam["gap_start_seconds"])
        gap_end = float(seam["gap_end_seconds"])
        if gap_end - gap_start < GAP_SILENCE_WINDOW_SECONDS:
            raise ValueError(
                "aligned ASR gap is too short for an acoustic silence check at "
                f"{float(seam['seam_seconds']):.3f}s"
            )
        gap_audio = decode_audio_chunk(
            input_path,
            start_seconds=gap_start,
            end_seconds=gap_end,
            ffmpeg=ffmpeg,
            numpy_module=numpy_module,
        )
        verified = contains_low_energy_window(
            gap_audio,
            numpy_module=numpy_module,
        )
        active_seconds, active_fraction = active_audio_statistics(
            gap_audio,
            numpy_module=numpy_module,
            frame_seconds=GAP_SILENCE_WINDOW_SECONDS,
            active_dbfs=COVERAGE_ACTIVE_DBFS,
        )
        del gap_audio
        if (
            not verified
            or active_seconds > GAP_MAX_ACTIVE_SECONDS
            or active_fraction > GAP_MAX_ACTIVE_FRACTION
        ):
            raise ValueError(
                "aligned ASR gap is not acoustically quiet at "
                f"{float(seam['seam_seconds']):.3f}s: "
                f"active_seconds={active_seconds:.3f}, "
                f"active_fraction={active_fraction:.3f}"
            )
        seam["acoustic_guard"] = {
            "method": ALIGNED_GAP_GUARD,
            "status": "verified",
            "window_seconds": GAP_SILENCE_WINDOW_SECONDS,
            "maximum_dbfs": GAP_SILENCE_DBFS,
            "maximum_active_seconds": GAP_MAX_ACTIVE_SECONDS,
            "maximum_active_fraction": GAP_MAX_ACTIVE_FRACTION,
        }


def enforce_exhausted_bridge_gap_silence(
    *,
    input_path: Path,
    seam_records: list[dict[str, Any]],
    ffmpeg: str,
    numpy_module: Any,
) -> None:
    """Verify every >3s survivor-bridge alignment gap is truly quiet."""

    for seam in seam_records:
        if seam.get("strategy") != EXHAUSTED_SIDE_CONTEXT_ANCHOR_STRATEGY:
            continue
        guard = seam.get("bridge_gap_guard")
        if not isinstance(guard, dict):
            raise ValueError("exhausted-side ASR seam has no bridge gap guard")
        probes = guard.get("probes")
        if not isinstance(probes, list):
            raise ValueError("exhausted-side ASR seam has invalid bridge probes")
        if not probes:
            if guard.get("status") != "verified":
                raise ValueError("bounded exhausted-side bridge was not verified")
            continue
        if guard.get("status") != "pending":
            raise ValueError("exhausted-side bridge probes have invalid state")

        verified_probes: list[dict[str, Any]] = []
        for probe in probes:
            if not isinstance(probe, dict) or set(probe) != {
                "start_seconds",
                "end_seconds",
                "duration_seconds",
                "acoustic_status",
            }:
                raise ValueError("exhausted-side bridge probe is malformed")
            probe_start = finite_document_number(
                probe.get("start_seconds"), field="bridge probe start"
            )
            probe_end = finite_document_number(
                probe.get("end_seconds"), field="bridge probe end"
            )
            duration = finite_document_number(
                probe.get("duration_seconds"), field="bridge probe duration"
            )
            if (
                probe.get("acoustic_status") != "pending"
                or probe_end <= probe_start
                or abs((probe_end - probe_start) - duration) > 0.001
                or duration <= MAX_EXHAUSTED_UNPROBED_BRIDGE_GAP_SECONDS
            ):
                raise ValueError("exhausted-side bridge probe is invalid")
            probe_audio = decode_audio_chunk(
                input_path,
                start_seconds=probe_start,
                end_seconds=probe_end,
                ffmpeg=ffmpeg,
                numpy_module=numpy_module,
            )
            contains_quiet_window = contains_low_energy_window(
                probe_audio,
                numpy_module=numpy_module,
            )
            active_seconds, active_fraction = active_audio_statistics(
                probe_audio,
                numpy_module=numpy_module,
                frame_seconds=GAP_SILENCE_WINDOW_SECONDS,
                active_dbfs=COVERAGE_ACTIVE_DBFS,
            )
            del probe_audio
            if (
                not contains_quiet_window
                or active_seconds > GAP_MAX_ACTIVE_SECONDS
                or active_fraction > GAP_MAX_ACTIVE_FRACTION
            ):
                raise ValueError(
                    "exhausted-side ASR survivor bridge is not acoustically "
                    f"quiet at {float(seam['seam_seconds']):.3f}s: "
                    f"gap={probe_start:.3f}-{probe_end:.3f}s, "
                    f"active_seconds={active_seconds:.3f}, "
                    f"active_fraction={active_fraction:.3f}"
                )
            verified_probes.append(
                {
                    "start_seconds": rounded_seconds(probe_start),
                    "end_seconds": rounded_seconds(probe_end),
                    "duration_seconds": rounded_seconds(duration),
                    "acoustic_status": "verified-quiet",
                    "window_seconds": GAP_SILENCE_WINDOW_SECONDS,
                    "maximum_dbfs": GAP_SILENCE_DBFS,
                    "maximum_active_seconds": GAP_MAX_ACTIVE_SECONDS,
                    "maximum_active_fraction": GAP_MAX_ACTIVE_FRACTION,
                    "active_seconds": rounded_seconds(active_seconds),
                    "active_fraction": rounded_seconds(active_fraction),
                }
            )
        guard["probes"] = verified_probes
        guard["status"] = "verified"


def enforce_alignment_coverage(
    *,
    input_path: Path,
    chunks: list[dict[str, Any]],
    ffmpeg: str,
    numpy_module: Any,
    final_outro_exemption_seconds: float = DEFAULT_FINAL_OUTRO_EXEMPTION_SECONDS,
    seam_records: list[dict[str, Any]] | None = None,
) -> None:
    """Fail closed when a long untranscribed region contains sustained audio."""

    final_outro_exemption_seconds = validated_final_outro_exemption_seconds(
        final_outro_exemption_seconds
    )
    if seam_records is not None:
        enforce_exhausted_bridge_gap_silence(
            input_path=input_path,
            seam_records=seam_records,
            ffmpeg=ffmpeg,
            numpy_module=numpy_module,
        )

    global_owned_alignment: list[dict[str, Any]] = []
    for index, chunk in enumerate(chunks):
        alignment = chunk.get("alignment")
        if not isinstance(alignment, list):
            raise ValueError(f"ASR chunk {index} has invalid owned alignment")
        for item_index, item in enumerate(alignment):
            if not isinstance(item, dict):
                raise ValueError(
                    f"ASR chunk {index} owned alignment {item_index} is invalid"
                )
            item_start = finite_document_number(
                item.get("start"),
                field=f"chunk {index} owned alignment {item_index} start",
            )
            item_end = finite_document_number(
                item.get("end"),
                field=f"chunk {index} owned alignment {item_index} end",
            )
            if item_end < item_start:
                raise ValueError(
                    f"ASR chunk {index} owned alignment {item_index} is invalid"
                )
            global_owned_alignment.append(item)

    for index, chunk in enumerate(chunks):
        ownership_start = float(chunk["start"])
        ownership_end = float(chunk["end"])
        core_alignment = [
            item
            for item in global_owned_alignment
            if float(item["end"]) > ownership_start
            and float(item["start"]) < ownership_end
        ]
        core_text = "".join(str(item.get("text", "")) for item in core_alignment)
        suspicions = alignment_coverage_suspicions(
            ownership_start=ownership_start,
            ownership_end=ownership_end,
            text=core_text,
            alignment=core_alignment,
            is_first_chunk=index == 0,
            is_last_chunk=index == len(chunks) - 1,
        )
        for suspicion in suspicions:
            probe_start = float(suspicion["start"])
            probe_end = float(suspicion["end"])
            if probe_end <= probe_start:
                continue
            if (
                final_outro_exemption_seconds > 0.0
                and index == len(chunks) - 1
                and suspicion["kind"] == "active-trailing-gap"
                and probe_end - probe_start
                <= final_outro_exemption_seconds + 0.001
            ):
                continue
            probe_audio = decode_audio_chunk(
                input_path,
                start_seconds=probe_start,
                end_seconds=probe_end,
                ffmpeg=ffmpeg,
                numpy_module=numpy_module,
            )
            active_seconds, active_fraction = active_audio_statistics(
                probe_audio,
                numpy_module=numpy_module,
            )
            del probe_audio
            if (
                active_seconds >= COVERAGE_MIN_ACTIVE_SECONDS
                and active_fraction >= COVERAGE_MIN_ACTIVE_FRACTION
            ):
                raise ValueError(
                    f"ASR chunk {index} failed {ALIGNMENT_COVERAGE_GUARD}: "
                    f"{suspicion['kind']} ({suspicion['detail']}), "
                    f"active_seconds={active_seconds:.3f}, "
                    f"active_fraction={active_fraction:.3f}"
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


def load_cuda_runtime() -> Any:
    return load_transformers_native_runtime()


def validate_cuda_device(
    torch_module: Any, *, device: str, dtype_name: str
) -> tuple[Any, int, str, int]:
    match = CUDA_DEVICE_RE.fullmatch(device)
    if match is None:
        raise ValueError("device must use the explicit cuda:<index> form")
    device_index = int(match.group(1))
    if not torch_module.cuda.is_available():
        raise SystemExit("CUDA is unavailable; this worker never falls back to CPU")
    if device_index >= torch_module.cuda.device_count():
        raise ValueError(f"CUDA device index is unavailable: {device}")
    if getattr(torch_module.version, "cuda", None) is None:
        raise SystemExit("the installed PyTorch build has no CUDA runtime")
    torch_module.cuda.set_device(device_index)
    if dtype_name == "bfloat16" and not torch_module.cuda.is_bf16_supported():
        raise ValueError(f"CUDA device {device} does not support bfloat16")
    dtype = getattr(torch_module, dtype_name)
    properties = torch_module.cuda.get_device_properties(device_index)
    return dtype, device_index, str(properties.name), int(properties.total_memory)


def clear_cuda(torch_module: Any) -> None:
    gc.collect()
    torch_module.cuda.empty_cache()


def cuda_synchronize(torch_module: Any, device_index: int) -> None:
    torch_module.cuda.synchronize(device_index)


def cuda_peak_memory(torch_module: Any, device_index: int) -> int:
    return int(torch_module.cuda.max_memory_allocated(device_index))


def validate_alignment_items(items: Any, *, chunk_duration: float) -> list[dict[str, Any]]:
    try:
        values = list(items)
    except TypeError as error:
        raise ValueError("Qwen3-ForcedAligner returned a non-iterable result") from error
    serialized: list[dict[str, Any]] = []
    previous_start = -1.0
    for index, item in enumerate(values):
        text = item.get("text") if isinstance(item, dict) else getattr(item, "text", None)
        if not isinstance(text, str) or not text:
            raise ValueError(f"forced-alignment item {index} has no text")
        start = finite_document_number(
            item.get("start_time")
            if isinstance(item, dict)
            else getattr(item, "start_time", None),
            field=f"alignment item {index} start",
        )
        end = finite_document_number(
            item.get("end_time")
            if isinstance(item, dict)
            else getattr(item, "end_time", None),
            field=f"alignment item {index} end",
        )
        if start < previous_start or start < 0 or end < start:
            raise ValueError(f"forced-alignment item {index} has invalid timestamps")
        if (
            start > chunk_duration + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS
            or end > chunk_duration + ALIGNMENT_TIMESTAMP_TOLERANCE_SECONDS
        ):
            raise ValueError(
                f"forced-alignment item {index} exceeds its audio chunk: "
                f"start={start}, end={end}, chunk_duration={chunk_duration}"
            )
        start = min(start, chunk_duration)
        end = min(end, chunk_duration)
        serialized.append(
            {
                "text": text,
                "start_time": rounded_seconds(start),
                "end_time": rounded_seconds(end),
            }
        )
        previous_start = start
    return serialized


def cleaned_alignment_text(text: str) -> str:
    """Match the official aligner's punctuation-removal identity."""
    return "".join(character for character in text if is_alignment_character(character))


def transformers_sentence_segments(
    *,
    text: str,
    aligned_items: list[dict[str, Any]],
    offset_seconds: float,
    chunk_id: int,
    first_segment_id: int,
    max_characters: int,
    item_source_chunk_ids: list[int] | None = None,
) -> list[dict[str, Any]]:
    """Map sentences to official native alignment items without splitting an item.

    The official processor removes punctuation from each whitespace-delimited
    token before it splits CJK characters. Consequently, text such as ``AI、ASR``
    is one alignment item. Sentence boundaries that fall inside such an item are
    safely coalesced so timestamps never invent a subdivision the aligner did not
    return.
    """
    expected_text = cleaned_alignment_text(text)
    item_texts = [cleaned_alignment_text(str(item["text"])) for item in aligned_items]
    if any(not item_text for item_text in item_texts):
        raise ValueError("forced alignment returned an empty normalized item")
    actual_text = "".join(item_texts)
    if expected_text != actual_text:
        mismatch_index = next(
            (
                index
                for index, pair in enumerate(zip(expected_text, actual_text, strict=False))
                if pair[0] != pair[1]
            ),
            min(len(expected_text), len(actual_text)),
        )
        raise ValueError(
            "forced-alignment text mismatch at character "
            f"{mismatch_index}: expected={expected_text[mismatch_index:mismatch_index + 12]!r}, "
            f"actual={actual_text[mismatch_index:mismatch_index + 12]!r}"
        )
    if not aligned_items:
        raise ValueError("forced alignment returned no timestamp items")
    if item_source_chunk_ids is not None and (
        len(item_source_chunk_ids) != len(aligned_items)
        or any(
            not isinstance(source_chunk_id, int) or source_chunk_id < 0
            for source_chunk_id in item_source_chunk_ids
        )
    ):
        raise ValueError("forced alignment has invalid source chunk ownership")
    previous_item_start = -1.0
    for index, item in enumerate(aligned_items):
        item_start = finite_document_number(
            item.get("start_time"), field=f"sentence alignment item {index} start"
        )
        item_end = finite_document_number(
            item.get("end_time"), field=f"sentence alignment item {index} end"
        )
        if item_start < previous_item_start or item_end < item_start:
            raise ValueError("forced alignment is not globally monotonic")
        previous_item_start = item_start

    item_boundaries: dict[int, int] = {}
    item_character_count = 0
    for index, item_text in enumerate(item_texts):
        item_character_count += len(item_text)
        item_boundaries[item_character_count] = index

    segments: list[dict[str, Any]] = []
    pending_text = ""
    sentence_character_count = 0
    first_item_index = 0
    for sentence in sentence_texts(text, max_characters=max_characters):
        pending_text += sentence
        sentence_character_count += len(cleaned_alignment_text(sentence))
        last_item_index = item_boundaries.get(sentence_character_count)
        if last_item_index is None:
            continue
        if last_item_index < first_item_index:
            if segments:
                segments[-1]["text"] += pending_text
                pending_text = ""
            continue
        first_item = aligned_items[first_item_index]
        last_item = aligned_items[last_item_index]
        segments.append(
            {
                "id": first_segment_id + len(segments),
                "start": rounded_seconds(
                    offset_seconds + float(first_item["start_time"])
                ),
                "end": rounded_seconds(
                    offset_seconds + float(last_item["end_time"])
                ),
                "text": pending_text,
                "source_chunk_id": (
                    chunk_id
                    if item_source_chunk_ids is None
                    else item_source_chunk_ids[first_item_index]
                ),
            }
        )
        pending_text = ""
        first_item_index = last_item_index + 1

    if pending_text:
        if not segments:
            raise ValueError("sentence boundaries could not be mapped to alignment items")
        segments[-1]["text"] += pending_text
    if first_item_index != len(aligned_items):
        raise ValueError(
            "alignment item accounting mismatch: "
            f"used={first_item_index}, available={len(aligned_items)}"
        )
    return segments


def validate_arguments(args: argparse.Namespace) -> None:
    if not math.isfinite(args.chunk_duration) or args.chunk_duration <= 0:
        raise ValueError("chunk duration must be greater than 0")
    if not math.isfinite(args.chunk_context) or args.chunk_context <= 0:
        raise ValueError("chunk context must be greater than 0")
    if args.chunk_duration + 2 * args.chunk_context > MAX_ALIGNMENT_CHUNK_SECONDS:
        raise ValueError(
            "chunk duration plus both context margins must be at most 180 seconds"
        )
    validated_final_outro_exemption_seconds(
        args.final_outro_exemption_seconds
    )
    if args.max_tokens <= 0:
        raise ValueError("max tokens must be greater than 0")
    if args.max_sentence_characters <= 0:
        raise ValueError("max sentence characters must be greater than 0")
    if args.temperature != 0.0:
        raise ValueError("the official Transformers backend supports temperature 0 only")
    if CUDA_DEVICE_RE.fullmatch(args.device) is None:
        raise ValueError("device must use the explicit cuda:<index> form")
    if args.language not in SUPPORTED_ALIGNMENT_LANGUAGES:
        raise ValueError(
            "language is not supported by Qwen3-ForcedAligner: "
            f"{args.language!r}"
        )


def main() -> int:
    args = parse_args()
    profile = validated_audio_decode_profile(
        getattr(args, "audio_decode_profile", LEGACY_AUDIO_DECODE_PROFILE)
    )
    token = AUDIO_DECODE_PROFILE.set(profile)
    try:
        return run_worker(args)
    finally:
        AUDIO_DECODE_PROFILE.reset(token)


def run_worker(args: argparse.Namespace) -> int:
    validate_arguments(args)
    input_path = args.input.resolve()
    output_path = args.output.resolve()
    aligned_output_path = args.aligned_output.resolve()
    if not input_path.is_file():
        raise FileNotFoundError(f"audio file does not exist: {input_path}")
    if len({input_path, output_path, aligned_output_path}) != 3:
        raise ValueError("input, raw output, and aligned output paths must be distinct")

    mode = resume_mode(
        raw_exists=output_path.is_file(),
        aligned_exists=aligned_output_path.is_file(),
        retranscribe=args.retranscribe,
        realign=args.realign,
    )
    audio_size_bytes = input_path.stat().st_size
    audio_sha256 = sha256_file(input_path)
    model_revision = pinned_native_revision(
        args.model, getattr(args, "model_revision", None)
    )
    aligner_revision = pinned_native_revision(
        args.aligner, getattr(args, "aligner_revision", None)
    )
    raw_options = raw_backend_options(args)
    alignment_options = aligned_backend_options(args)

    raw_document: dict[str, Any] | None = None
    loaded_raw_asr_sha256: str | None = None
    replace_final_outro_option = False
    replace_boundary_reconciliation_method = False
    replace_reconciliation_evidence = False
    if mode in {"align-only", "complete"}:
        raw_sha256_before_read = sha256_file(output_path)
        loaded_raw_document = read_json_strict(output_path)
        loaded_lineage_version = loaded_raw_document.get("lineage_schema_version")
        if loaded_lineage_version is not None and (
            type(loaded_lineage_version) is not int
            or loaded_lineage_version != LINEAGE_SCHEMA_VERSION
        ):
            raise ValueError("raw ASR has an unsupported lineage schema version")
        if mode == "align-only" and loaded_lineage_version is None:
            raise ValueError(
                "markerless legacy raw ASR cannot be aligned or realigned; "
                "pass --retranscribe to establish v2 model and aligner lineage"
            )
        loaded_options = (
            loaded_raw_document.get("options")
            if isinstance(loaded_raw_document, dict)
            else None
        )
        if loaded_lineage_version == LINEAGE_SCHEMA_VERSION and (
            loaded_raw_document.get("model") == LEGACY_MODEL
            or (
                isinstance(loaded_options, dict)
                and loaded_options.get("qwen_asr_version")
                == LEGACY_QWEN_ASR_PACKAGE_VERSION
            )
        ):
            raise ValueError(
                "qwen-asr 0.0.6 v2 raw ASR is not compatible with the "
                "Transformers-native backend; pass --retranscribe"
            )
        if args.realign and isinstance(loaded_options, dict):
            loaded_reconciliation = loaded_raw_document.get(
                "boundary_reconciliation"
            )
            loaded_option_method = loaded_options.get(
                "boundary_reconciliation"
            )
            loaded_evidence_method = (
                loaded_reconciliation.get("method")
                if isinstance(loaded_reconciliation, dict)
                else None
            )
            legacy_method_values = {
                loaded_option_method,
                loaded_evidence_method,
            }
            if LEGACY_BOUNDARY_RECONCILIATION_METHOD in legacy_method_values:
                if legacy_method_values != {
                    LEGACY_BOUNDARY_RECONCILIATION_METHOD
                }:
                    raise ValueError(
                        "legacy raw ASR boundary methods do not match exactly"
                    )
                loaded_raw_document = {
                    **loaded_raw_document,
                    "options": {
                        **loaded_options,
                        "boundary_reconciliation": (
                            BOUNDARY_RECONCILIATION_METHOD
                        ),
                    },
                    "boundary_reconciliation": {
                        **loaded_reconciliation,
                        "method": BOUNDARY_RECONCILIATION_METHOD,
                    },
                }
                loaded_options = loaded_raw_document["options"]
                replace_boundary_reconciliation_method = True
            if "final_outro_exemption_seconds" in loaded_options:
                recorded_final_outro = validated_final_outro_exemption_seconds(
                    loaded_options["final_outro_exemption_seconds"]
                )
            else:
                recorded_final_outro = None
            if recorded_final_outro != args.final_outro_exemption_seconds:
                loaded_raw_document = {
                    **loaded_raw_document,
                    "options": {
                        **loaded_options,
                        "final_outro_exemption_seconds": (
                            args.final_outro_exemption_seconds
                        ),
                    },
                }
                replace_final_outro_option = True
        markerless_legacy = loaded_lineage_version is None
        if markerless_legacy and (audio_decode_options(args) or language_conditioning_options(args)):
            raise ValueError("legacy audio preprocessing cannot change; pass --retranscribe")
        validation_model = LEGACY_MODEL if markerless_legacy else args.model
        validation_raw_options = (
            legacy_raw_backend_options(args) if markerless_legacy else raw_options
        )
        raw_document = validate_raw_document(
            loaded_raw_document,
            engine=ENGINE,
            model=validation_model,
            language=args.language,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            chunk_duration=args.chunk_duration,
            audio_size_bytes=audio_size_bytes,
            audio_sha256=audio_sha256,
            backend_options=validation_raw_options,
        )
        if raw_document.get("lineage_schema_version") == LINEAGE_SCHEMA_VERSION:
            require_requested_identity(
                raw_document.get("model_identity"),
                repository=args.model,
                requested_revision=model_revision,
                label="raw ASR model",
            )
        validate_cuda_raw_integrity(
            raw_document,
            args=args,
            backend_options=validation_raw_options,
            allow_reconciliation_evidence_refresh=args.realign,
        )
        loaded_raw_asr_sha256 = sha256_file(output_path)
        if loaded_raw_asr_sha256 != raw_sha256_before_read:
            raise ValueError("raw ASR changed while it was being loaded")
        if (
            mode == "complete"
            and raw_document["boundary_reconciliation"]["status"] == "pending"
        ):
            mode = "align-only"
        if mode == "align-only" and loaded_lineage_version is None:
            raise ValueError(
                "markerless legacy raw ASR cannot be aligned or realigned; "
                "pass --retranscribe to establish v2 model and aligner lineage"
            )
    if mode == "complete":
        if raw_document is None:
            raise AssertionError("complete ASR has no loaded raw document")
        raw_asr_sha256 = loaded_raw_asr_sha256
        if raw_asr_sha256 is None:
            raise AssertionError("complete ASR has no loaded raw identity")
        markerless_legacy = raw_document.get("lineage_schema_version") is None
        aligned_document = validate_aligned_document(
            read_json_strict(aligned_output_path),
            engine=ENGINE,
            model=LEGACY_MODEL if markerless_legacy else args.model,
            aligner=LEGACY_ALIGNER if markerless_legacy else args.aligner,
            language=args.language,
            audio_sha256=audio_sha256,
            raw_asr_sha256=raw_asr_sha256,
            raw_document=raw_document,
            max_sentence_characters=args.max_sentence_characters,
            backend_options=(
                legacy_aligned_backend_options(args)
                if markerless_legacy
                else alignment_options
            ),
        )
        if aligned_document.get("lineage_schema_version") == LINEAGE_SCHEMA_VERSION:
            require_requested_identity(
                aligned_document["source"].get("aligner_identity"),
                repository=args.aligner,
                requested_revision=aligner_revision,
                label="aligned ASR aligner",
            )
        validate_cuda_aligned_integrity(
            aligned_document,
            raw_output_path=output_path,
            raw_document=raw_document,
        )
        validate_file_identity(
            input_path,
            expected_size_bytes=audio_size_bytes,
            expected_sha256=audio_sha256,
            label="input audio",
        )
        if sha256_file(output_path) != raw_asr_sha256:
            raise ValueError("raw ASR changed while its aligned artifact was checked")
        print(
            json.dumps(
                {
                    "status": "skipped-valid",
                    "input": input_path.as_posix(),
                    "output": output_path.as_posix(),
                    "aligned_output": aligned_output_path.as_posix(),
                    "chunks": len(raw_document["segments"]),
                    "sentence_segments": len(aligned_document["segments"]),
                    "engine": ENGINE,
                },
                ensure_ascii=True,
                indent=2,
                allow_nan=False,
            )
        )
        return 0

    if mode == "fresh" and args.model_path is None:
        raise ValueError("fresh ASR requires --model-path for pinned model verification")
    if mode == "align-only" and args.model_path is None:
        raise ValueError(
            "v2 alignment requires --model-path to verify the original model identity"
        )
    if args.aligner_path is None:
        raise ValueError("alignment requires --aligner-path for pinned model verification")
    model_load_target = (
        local_model_target(args.model_path, label="model", fallback=args.model)
        if mode == "fresh"
        else None
    )
    aligner_load_target = local_model_target(
        args.aligner_path,
        label="aligner",
        fallback=args.aligner,
    )
    model_identity = (
        build_model_identity(
            repository=args.model,
            requested_revision=model_revision,
            local_path=args.model_path,
        )
        if args.model_path is not None
        else None
    )
    aligner_identity = build_model_identity(
        repository=args.aligner,
        requested_revision=aligner_revision,
        local_path=args.aligner_path,
    )
    if raw_document is not None and raw_document.get("lineage_schema_version") == 2:
        if raw_document.get("model_identity") != model_identity and model_identity is not None:
            raise ValueError("raw ASR model identity does not match the local model files")
    if args.model_path is not None and args.aligner_path is not None:
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if ffmpeg is None or ffprobe is None:
        raise SystemExit("ffmpeg and ffprobe are required for bounded CUDA audio chunks")

    runtime = load_cuda_runtime()
    np = runtime.numpy
    torch = runtime.torch
    dtype, device_index, device_name, total_memory_bytes = validate_cuda_device(
        torch, device=args.device, dtype_name=args.dtype
    )
    audio_duration_seconds = probe_audio_duration(input_path, ffprobe=ffprobe)
    load_kwargs = {
        "dtype": dtype,
        "device_map": args.device,
        "attn_implementation": args.attention_implementation,
    }

    model_load_seconds: float | None = None
    transcription_seconds: float | None = None
    transcription_peak_memory_bytes: int | None = None
    if raw_document is None:
        torch.cuda.reset_peak_memory_stats(device_index)
        model_load_started = time.perf_counter()
        asr_load_kwargs = dict(load_kwargs)
        if language_conditioning_options(args):
            asr_load_kwargs["language_conditioning"] = FORCED_PREFIX_LANGUAGE_CONDITIONING
        model = runtime.load_asr(
            model_load_target,
            **asr_load_kwargs,
        )
        cuda_synchronize(torch, device_index)
        model_load_seconds = time.perf_counter() - model_load_started

        raw_chunks: list[dict[str, Any]] = []
        text_parts: list[str] = []
        transcription_started = time.perf_counter()
        chunk_windows = list(
            audio_chunk_ranges(
                audio_duration_seconds,
                chunk_duration=args.chunk_duration,
                chunk_context=args.chunk_context,
            )
        )
        for chunk_id, window in enumerate(chunk_windows):
            if args.verbose:
                print(
                    f"transcribing chunk {chunk_id + 1} at "
                    f"{window.decode_start:.3f}s",
                    file=sys.stderr,
                    flush=True,
                )
            chunk_audio = decode_audio_chunk(
                input_path,
                start_seconds=window.decode_start,
                end_seconds=window.decode_end,
                ffmpeg=ffmpeg,
                numpy_module=np,
            )
            actual_end = min(
                audio_duration_seconds,
                window.decode_end,
                window.decode_start + len(chunk_audio) / SAMPLE_RATE,
            )
            maximum_decode_shortfall = (
                FINAL_AUDIO_DECODE_SHORTFALL_TOLERANCE_SECONDS
                if chunk_id == len(chunk_windows) - 1
                else AUDIO_DECODE_BOUNDARY_TOLERANCE_SECONDS
            )
            if window.decode_end - actual_end > maximum_decode_shortfall:
                raise ValueError(
                    "ffmpeg decoded an unexpectedly short audio chunk: "
                    f"requested_end={window.decode_end:.3f}, "
                    f"actual_end={actual_end:.3f}"
                )
            text = model.transcribe(
                audio=chunk_audio,
                language=args.language,
                max_new_tokens=args.max_tokens,
            )
            text = text.strip()
            raw_chunks.append(
                {
                    "id": chunk_id,
                    "start": rounded_seconds(window.ownership_start),
                    "end": rounded_seconds(window.ownership_end),
                    "decode_start": rounded_seconds(window.decode_start),
                    "decode_end": rounded_seconds(actual_end),
                    "decoded_text": text,
                    "text": text,
                }
            )
            text_parts.append(text)
            del chunk_audio
            clear_cuda(torch)
        cuda_synchronize(torch, device_index)
        transcription_seconds = time.perf_counter() - transcription_started
        transcription_peak_memory_bytes = cuda_peak_memory(torch, device_index)
        transcript_text = join_transcript_chunks(
            text_parts,
            language=args.language,
        )
        if not transcript_text.strip():
            raise ValueError("Qwen3-ASR returned an empty transcript")

        raw_document = {
            "schema_version": 1,
            "lineage_schema_version": LINEAGE_SCHEMA_VERSION,
            "kind": "raw-asr",
            "engine": ENGINE,
            "model": args.model,
            "model_identity": model_identity,
            "language": args.language,
            "generated_at": utc_now(),
            "audio": {
                "duration_seconds": rounded_seconds(audio_duration_seconds),
                "sample_rate_hz": SAMPLE_RATE,
                "size_bytes": audio_size_bytes,
                "sha256": audio_sha256,
            },
            "options": {
                "temperature": args.temperature,
                "max_tokens_per_chunk": args.max_tokens,
                "chunk_duration_seconds": args.chunk_duration,
                "chunk_context_seconds": args.chunk_context,
                "boundary_reconciliation": BOUNDARY_RECONCILIATION_METHOD,
                "alignment_coverage_guard": ALIGNMENT_COVERAGE_GUARD,
                "aligned_gap_guard": ALIGNED_GAP_GUARD,
                **raw_options,
            },
            "performance": {
                "model_load_seconds": rounded_seconds(model_load_seconds),
                "transcription_seconds": rounded_seconds(transcription_seconds),
                "cuda_device_name": device_name,
                "cuda_total_memory_bytes": total_memory_bytes,
                "cuda_peak_memory_bytes": transcription_peak_memory_bytes,
            },
            "boundary_reconciliation": {
                "method": BOUNDARY_RECONCILIATION_METHOD,
                "status": "pending",
                "chunk_context_seconds": args.chunk_context,
                "seams": [],
            },
            "text": transcript_text,
            "segments": raw_chunks,
        }
        validate_raw_document(
            raw_document,
            engine=ENGINE,
            model=args.model,
            language=args.language,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            chunk_duration=args.chunk_duration,
            audio_size_bytes=audio_size_bytes,
            audio_sha256=audio_sha256,
            backend_options=raw_options,
            model_identity=model_identity,
        )
        validate_cuda_raw_integrity(
            raw_document,
            args=args,
            backend_options=raw_options,
        )
        validate_file_identity(
            input_path,
            expected_size_bytes=audio_size_bytes,
            expected_sha256=audio_sha256,
            label="input audio",
        )
        if args.retranscribe:
            aligned_output_path.unlink(missing_ok=True)
        write_json_atomically(output_path, raw_document)
        loaded_raw_asr_sha256 = sha256_file(output_path)
        del model
        clear_cuda(torch)
    else:
        recorded_duration = finite_document_number(
            raw_document["audio"].get("duration_seconds"), field="audio duration"
        )
        if abs(recorded_duration - audio_duration_seconds) > 0.01:
            raise ValueError("raw ASR duration does not match the decoded input audio")

    raw_chunks = raw_document["segments"]
    torch.cuda.reset_peak_memory_stats(device_index)
    aligner_load_started = time.perf_counter()
    aligner = runtime.load_aligner(
        aligner_load_target,
        **load_kwargs,
    )
    cuda_synchronize(torch, device_index)
    aligner_load_seconds = time.perf_counter() - aligner_load_started

    aligned_candidates: list[dict[str, Any]] = []
    alignment_started = time.perf_counter()
    for chunk in raw_chunks:
        decode_start = float(chunk["decode_start"])
        decode_end = float(chunk["decode_end"])
        decoded_text = str(chunk["decoded_text"]).strip()
        if not decoded_text:
            aligned_candidates.append(
                {
                    "chunk": chunk,
                    "ownership_start": float(chunk["start"]),
                    "ownership_end": float(chunk["end"]),
                    "decode_start": decode_start,
                    "decode_end": decode_end,
                    "alignment_seconds": 0.0,
                    "relative_alignment": [],
                    "alignment": [],
                }
            )
            continue
        if args.verbose:
            print(
                f"aligning chunk {int(chunk['id']) + 1} at {decode_start:.3f}s",
                file=sys.stderr,
                flush=True,
            )
        chunk_audio = decode_audio_chunk(
            input_path,
            start_seconds=decode_start,
            end_seconds=decode_end,
            ffmpeg=ffmpeg,
            numpy_module=np,
        )
        chunk_alignment_started = time.perf_counter()
        aligned_items = validate_alignment_items(
            aligner.align(
                audio=chunk_audio,
                text=decoded_text,
                language=args.language,
            ),
            chunk_duration=decode_end - decode_start,
        )
        chunk_alignment_seconds = time.perf_counter() - chunk_alignment_started
        absolute_alignment = [
            {
                "text": item["text"],
                "start": rounded_seconds(
                    decode_start + float(item["start_time"])
                ),
                "end": rounded_seconds(decode_start + float(item["end_time"])),
            }
            for item in aligned_items
        ]
        aligned_candidates.append(
            {
                "chunk": chunk,
                "ownership_start": float(chunk["start"]),
                "ownership_end": float(chunk["end"]),
                "decode_start": decode_start,
                "decode_end": decode_end,
                "alignment_seconds": rounded_seconds(chunk_alignment_seconds),
                "relative_alignment": aligned_items,
                "alignment": absolute_alignment,
            }
        )
        del aligned_items, absolute_alignment, chunk_audio
        clear_cuda(torch)
    cuda_synchronize(torch, device_index)
    alignment_seconds = time.perf_counter() - alignment_started
    alignment_peak_memory_bytes = cuda_peak_memory(torch, device_index)

    ownership_slices, seam_records = reconcile_candidate_slices(
        aligned_candidates
    )
    enforce_aligned_gap_silence(
        input_path=input_path,
        seam_records=seam_records,
        ffmpeg=ffmpeg,
        numpy_module=np,
    )
    reconciled_raw_chunks: list[dict[str, Any]] = []
    aligned_chunks: list[dict[str, Any]] = []
    for candidate, (start_item, stop_item) in zip(
        aligned_candidates, ownership_slices, strict=False
    ):
        chunk = candidate["chunk"]
        relative_alignment = candidate["relative_alignment"]
        owned_text = text_for_alignment_slice(
            str(chunk["decoded_text"]),
            relative_alignment,
            start_item=start_item,
            stop_item=stop_item,
        )
        reconciled_chunk = {
            **chunk,
            "text": owned_text,
            "owned_item_start": start_item,
            "owned_item_stop": stop_item,
        }
        reconciled_raw_chunks.append(reconciled_chunk)
        aligned_chunks.append(
            {
                **reconciled_chunk,
                "alignment_seconds": candidate["alignment_seconds"],
                "alignment": candidate["alignment"][start_item:stop_item],
            }
        )

    enforce_alignment_coverage(
        input_path=input_path,
        chunks=aligned_chunks,
        ffmpeg=ffmpeg,
        numpy_module=np,
        final_outro_exemption_seconds=args.final_outro_exemption_seconds,
        seam_records=seam_records,
    )

    reconciled_text = join_transcript_chunks(
        [str(chunk["text"]) for chunk in reconciled_raw_chunks],
        language=args.language,
    )
    if not reconciled_text.strip():
        raise ValueError("boundary reconciliation returned an empty transcript")
    global_alignment: list[dict[str, Any]] = []
    global_source_chunk_ids: list[int] = []
    for chunk in aligned_chunks:
        source_chunk_id = int(chunk["id"])
        for item in chunk["alignment"]:
            global_alignment.append(
                {
                    "text": item["text"],
                    "start_time": item["start"],
                    "end_time": item["end"],
                }
            )
            global_source_chunk_ids.append(source_chunk_id)
    all_segments = transformers_sentence_segments(
        text=reconciled_text,
        aligned_items=global_alignment,
        offset_seconds=0.0,
        chunk_id=0,
        first_segment_id=0,
        max_characters=args.max_sentence_characters,
        item_source_chunk_ids=global_source_chunk_ids,
    )
    for chunk in aligned_chunks:
        chunk["sentence_segment_ids"] = [
            segment["id"]
            for segment in all_segments
            if segment["source_chunk_id"] == chunk["id"]
        ]
    reconciliation = {
        "method": BOUNDARY_RECONCILIATION_METHOD,
        "status": "complete",
        "chunk_context_seconds": args.chunk_context,
        "seams": seam_records,
    }
    reconciled_raw_document = {
        **raw_document,
        "boundary_reconciliation": reconciliation,
        "text": reconciled_text,
        "segments": reconciled_raw_chunks,
    }
    validate_raw_document(
        reconciled_raw_document,
        engine=ENGINE,
        model=args.model,
        language=args.language,
        temperature=args.temperature,
        max_tokens=args.max_tokens,
        chunk_duration=args.chunk_duration,
        audio_size_bytes=audio_size_bytes,
        audio_sha256=audio_sha256,
        backend_options=raw_options,
        model_identity=model_identity,
    )
    validate_cuda_raw_integrity(
        reconciled_raw_document,
        args=args,
        backend_options=raw_options,
    )
    if raw_document["boundary_reconciliation"]["status"] == "complete":
        if raw_document != reconciled_raw_document:
            previous_segments = raw_document.get("segments")
            changed_chunk_ids = [
                index
                for index, (previous, current) in enumerate(
                    zip(
                        previous_segments
                        if isinstance(previous_segments, list)
                        else [],
                        reconciled_raw_chunks, strict=False,
                    )
                )
                if previous != current
            ]
            previous_reconciliation = raw_document.get("boundary_reconciliation")
            previous_seams = (
                previous_reconciliation.get("seams")
                if isinstance(previous_reconciliation, dict)
                else None
            )
            changed_seam_ids = [
                index
                for index, (previous, current) in enumerate(
                    zip(
                        previous_seams if isinstance(previous_seams, list) else [],
                        seam_records, strict=False,
                    )
                )
                if previous != current
            ]
            previous_without_reconciliation = dict(raw_document)
            previous_without_reconciliation.pop("boundary_reconciliation", None)
            current_without_reconciliation = dict(reconciled_raw_document)
            current_without_reconciliation.pop("boundary_reconciliation", None)
            if (
                args.realign
                and previous_without_reconciliation
                == current_without_reconciliation
            ):
                replace_reconciliation_evidence = True
            else:
                raise ValueError(
                    "completed raw ASR does not reproduce its reconciliation: "
                    f"text_changed={raw_document.get('text') != reconciled_text}, "
                    f"changed_chunk_ids={changed_chunk_ids}, "
                    f"changed_seam_ids={changed_seam_ids}"
                )
        if (
            loaded_raw_asr_sha256 is None
            or sha256_file(output_path) != loaded_raw_asr_sha256
        ):
            raise ValueError("raw ASR changed while forced alignment was running")
        if (
            replace_final_outro_option
            or replace_boundary_reconciliation_method
            or replace_reconciliation_evidence
        ):
            validate_file_identity(
                input_path,
                expected_size_bytes=audio_size_bytes,
                expected_sha256=audio_sha256,
                label="input audio",
            )
            write_json_atomically(output_path, reconciled_raw_document)
            raw_asr_sha256 = sha256_file(output_path)
        else:
            raw_asr_sha256 = loaded_raw_asr_sha256
    else:
        if (
            loaded_raw_asr_sha256 is None
            or not output_path.is_file()
            or sha256_file(output_path) != loaded_raw_asr_sha256
        ):
            raise ValueError("raw ASR changed while forced alignment was running")
        validate_file_identity(
            input_path,
            expected_size_bytes=audio_size_bytes,
            expected_sha256=audio_sha256,
            label="input audio",
        )
        write_json_atomically(output_path, reconciled_raw_document)
        raw_asr_sha256 = sha256_file(output_path)
    raw_document = reconciled_raw_document
    raw_chunks = reconciled_raw_chunks

    aligned_document = {
        "schema_version": 1,
        "kind": "aligned-asr",
        "language": args.language,
        "source": {
            "raw_asr_path": repository_path(output_path),
            "engine": ENGINE,
            "model": args.model,
            "aligner": args.aligner,
            "audio_sha256": audio_sha256,
            "raw_asr_sha256": raw_asr_sha256,
        },
        "generated_at": utc_now(),
        "options": {
            "max_sentence_characters": args.max_sentence_characters,
            **alignment_options,
        },
        "performance": {
            "aligner_load_seconds": rounded_seconds(aligner_load_seconds),
            "alignment_seconds": rounded_seconds(alignment_seconds),
            "cuda_device_name": device_name,
            "cuda_total_memory_bytes": total_memory_bytes,
            "cuda_peak_memory_bytes": alignment_peak_memory_bytes,
        },
        "statistics": {
            "source_chunks": len(raw_chunks),
            "aligned_chunks": len(aligned_chunks),
            "alignment_items": sum(
                len(chunk["alignment"]) for chunk in aligned_chunks
            ),
            "sentence_segments": len(all_segments),
        },
        "text": raw_document["text"],
        "chunks": aligned_chunks,
        "segments": all_segments,
    }
    if raw_document.get("lineage_schema_version") == LINEAGE_SCHEMA_VERSION:
        aligned_document["lineage_schema_version"] = LINEAGE_SCHEMA_VERSION
        aligned_document["source"]["model_identity"] = raw_document["model_identity"]
        aligned_document["source"]["aligner_identity"] = aligner_identity
    validate_aligned_document(
        aligned_document,
        engine=ENGINE,
        model=args.model,
        aligner=args.aligner,
        language=args.language,
        audio_sha256=audio_sha256,
        raw_asr_sha256=raw_asr_sha256,
        raw_document=raw_document,
        max_sentence_characters=args.max_sentence_characters,
        backend_options=alignment_options,
        model_identity=model_identity,
        aligner_identity=aligner_identity,
    )
    validate_cuda_aligned_integrity(
        aligned_document,
        raw_output_path=output_path,
        raw_document=raw_document,
    )
    validate_file_identity(
        input_path,
        expected_size_bytes=audio_size_bytes,
        expected_sha256=audio_sha256,
        label="input audio",
    )
    if sha256_file(output_path) != raw_asr_sha256:
        raise ValueError("raw ASR changed while forced alignment was running")
    write_json_atomically(aligned_output_path, aligned_document)

    del aligner
    clear_cuda(torch)
    status = (
        "aligned-from-existing-raw"
        if mode == "align-only"
        else "transcribed-and-aligned"
    )
    print(
        json.dumps(
            {
                "status": status,
                "input": input_path.as_posix(),
                "output": output_path.as_posix(),
                "aligned_output": aligned_output_path.as_posix(),
                "engine": ENGINE,
                "model": args.model,
                "aligner": args.aligner,
                "duration_seconds": rounded_seconds(audio_duration_seconds),
                "chunks": len(raw_chunks),
                "sentence_segments": len(all_segments),
                "model_load_seconds": (
                    rounded_seconds(model_load_seconds)
                    if model_load_seconds is not None
                    else None
                ),
                "transcription_seconds": (
                    rounded_seconds(transcription_seconds)
                    if transcription_seconds is not None
                    else None
                ),
                "aligner_load_seconds": rounded_seconds(aligner_load_seconds),
                "alignment_seconds": rounded_seconds(alignment_seconds),
            },
            ensure_ascii=True,
            indent=2,
            allow_nan=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
