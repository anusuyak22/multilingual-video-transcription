#!/usr/bin/env python3
"""Transcribe one authorised video/audio file with Faster-Whisper.

Creates:
  <stem>.txt           readable transcript
  <stem>.srt           timestamped subtitle segments
  <stem>.metadata.json provenance and processing metadata

This script does not translate, summarise, or medically validate the content.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from faster_whisper import WhisperModel


def format_srt_timestamp(seconds: float) -> str:
    """Convert seconds to SRT timestamp: HH:MM:SS,mmm."""
    total_ms = max(0, round(float(seconds) * 1000))
    hours, remainder = divmod(total_ms, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    whole_seconds, milliseconds = divmod(remainder, 1000)
    return f"{hours:02}:{minutes:02}:{whole_seconds:02},{milliseconds:03}"


def write_outputs(
    segments: list[Any],
    output_stem: Path,
    metadata: dict[str, Any],
) -> tuple[Path, Path, Path]:
    """Write TXT, SRT and JSON metadata files."""
    txt_path = output_stem.with_suffix(".txt")
    srt_path = output_stem.with_suffix(".srt")
    metadata_path = output_stem.with_name(output_stem.name + ".metadata.json")

    transcript_lines = [segment.text.strip() for segment in segments]
    transcript = "\n".join(line for line in transcript_lines if line)
    txt_path.write_text(transcript + ("\n" if transcript else ""), encoding="utf-8")

    with srt_path.open("w", encoding="utf-8") as handle:
        for index, segment in enumerate(segments, start=1):
            handle.write(f"{index}\n")
            handle.write(
                f"{format_srt_timestamp(segment.start)} --> "
                f"{format_srt_timestamp(segment.end)}\n"
            )
            handle.write(segment.text.strip() + "\n\n")

    metadata["outputs"] = {
        "transcript_txt": txt_path.name,
        "subtitles_srt": srt_path.name,
    }
    metadata_path.write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return txt_path, srt_path, metadata_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Transcribe one video/audio file using Faster-Whisper."
    )
    parser.add_argument("input", type=Path, help="Input video or audio file")
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    parser.add_argument("--model", default="medium",
                        help="Whisper model name (default: medium)")
    parser.add_argument("--device", choices=("cuda", "cpu"), default="cuda")
    parser.add_argument("--compute-type", default="float16")
    parser.add_argument("--language", default=None,
                        help="Optional language code, e.g. en, hi, mr, ta")
    parser.add_argument("--beam-size", type=int, default=5)
    parser.add_argument("--vad-filter", dest="vad_filter", action="store_true",
                        help="Enable voice activity detection (default)")
    parser.add_argument("--no-vad-filter", dest="vad_filter", action="store_false")
    parser.set_defaults(vad_filter=True)
    parser.add_argument("--source-url", default="")
    parser.add_argument("--source-title", default="")
    parser.add_argument("--source-institution", default="")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path = args.input.expanduser().resolve()

    if not input_path.is_file():
        print(f"ERROR: input file does not exist: {input_path}", file=sys.stderr)
        return 2
    if args.beam_size < 1:
        print("ERROR: --beam-size must be at least 1", file=sys.stderr)
        return 2

    args.output_dir.mkdir(parents=True, exist_ok=True)
    output_stem = args.output_dir / input_path.stem

    print(f"Input: {input_path}")
    print(f"Loading model '{args.model}' on {args.device} ...")
    model = WhisperModel(
        args.model,
        device=args.device,
        compute_type=args.compute_type,
    )

    print("Transcribing ...")
    segments_iter, info = model.transcribe(
        str(input_path),
        task="transcribe",
        language=args.language,
        beam_size=args.beam_size,
        vad_filter=args.vad_filter,
    )
    # Faster-Whisper returns a lazy generator. Materialise it so decoding
    # completes before writing files and accessing all segment values.
    segments = list(segments_iter)

    metadata: dict[str, Any] = {
        "source": {
            "file_name": input_path.name,
            "source_title": args.source_title or input_path.stem,
            "source_institution_or_creator": args.source_institution,
            "source_url": args.source_url,
        },
        "transcription": {
            "method": "Faster-Whisper automatic speech recognition",
            "task": "transcribe",
            "model": args.model,
            "device": args.device,
            "compute_type": args.compute_type,
            "requested_language": args.language or "auto-detect",
            "detected_language": info.language,
            "language_probability": round(float(info.language_probability), 4),
            "beam_size": args.beam_size,
            "vad_filter": args.vad_filter,
            "segment_count": len(segments),
            "processed_at_utc": datetime.now(timezone.utc).isoformat(),
        },
        "quality_control": {
            "transcript_review_status": "pending",
            "medical_content_verified": False,
            "reviewer": "",
            "review_date": "",
            "notes": "ASR output requires human review; not clinically validated.",
        },
    }

    txt_path, srt_path, metadata_path = write_outputs(
        segments, output_stem, metadata
    )

    print("\nTranscription complete.")
    print(f"Detected language: {info.language} "
          f"(probability: {info.language_probability:.3f})")
    print(f"Segments: {len(segments)}")
    print(f"TXT: {txt_path}")
    print(f"SRT: {srt_path}")
    print(f"Metadata: {metadata_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
