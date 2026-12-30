# Data collection and transcription workflow

## Purpose

This document defines a repeatable process for converting authorised educational videos into transcript records. It is designed to preserve the original source and make later review possible.

## Stage 1 — Source selection and permission

For every candidate video, record:

- A unique internal video ID.
- Exact title and original URL or dataset record identifier.
- Publishing institution, channel or creator.
- Language(s) spoken.
- Access date and applicable licence/usage conditions.
- Whether downloading, transcription, storage and redistribution are permitted.

Do not infer permission from the fact that a video can be viewed online. Follow the dataset provider's terms and any restrictions attached to the source.

## Stage 2 — Acquire the media

Use an authorised download or local file supplied by the dataset/provider. Keep the original file in controlled storage while processing. Do not put large source videos in the public Git repository.

The transcription script accepts common video/audio formats supported by PyAV/FFmpeg.

## Stage 3 — Generate transcript

Run `src/transcribe.py` on one file. Select:

- `medium` as a practical starting model when resources permit.
- `cuda` with `float16` for a compatible NVIDIA GPU.
- `cpu` with `int8` when no working GPU runtime is available.
- An explicit language code if the language is known and automatic detection is unreliable.

The program creates TXT, SRT and metadata JSON files.

## Stage 4 — Preserve source traceability

Keep the TXT and SRT files together with metadata. The SRT file is important: it allows reviewers to locate a phrase in the original video. Do not remove the original URL/title/institution details when cleaning transcript text.

Suggested corpus layout:

```text
corpus/
├── English/
│   ├── BC_EN_001.txt
│   ├── BC_EN_001.srt
│   └── BC_EN_001.metadata.json
├── Hindi/
│   ├── BC_HI_001.txt
│   ├── BC_HI_001.srt
│   └── BC_HI_001.metadata.json
├── Marathi/
└── Tamil/
```

Language folders are organisational only. The metadata should still contain a language code and detected language.

## Stage 5 — Human transcript review

Review against the video, not merely by reading the generated text. Check:

- Medical and anatomical terms.
- Cancer type, treatment names and procedure names.
- Numbers, dates, percentages and units.
- Negation (for example, “is” versus “is not”).
- Speaker changes and incomplete sentences.
- Mixed-language phrases and proper nouns.
- Missing speech caused by noise, low volume or VAD filtering.

Use `pending`, `reviewed` or `needs_correction` for transcript review status. Record reviewer and date. A reviewed transcript is not automatically a clinically approved answer.

## Stage 6 — Prepare knowledge records

Only after transcript review:

1. Divide the transcript into coherent passages.
2. Keep each passage linked to video ID and start/end timestamps.
3. Draft questions only when they can be answered from the passage.
4. Store the evidence passage and source reference beside each draft.
5. Have a qualified clinician review medical answers before treating them as approved knowledge.
6. Keep generated drafts and approved answers in separate fields.

Suggested fields for a later Q&A dataset:

`record_id`, `video_id`, `language`, `topic`, `question_draft`, `answer_draft`, `evidence_text`, `start_time`, `end_time`, `source_url`, `review_status`, `approved_answer`, `reviewer`, `review_date`.

## Stage 7 — Retention and GitHub

Keep source videos only as long as permitted and operationally necessary. If the research workflow retains only transcripts locally, preserve source metadata and timestamp references. Do not delete source files if the licence, research protocol or audit requirements require retention.

GitHub should contain code, documentation and small permitted examples—not private videos, restricted transcripts, credentials or patient information.
