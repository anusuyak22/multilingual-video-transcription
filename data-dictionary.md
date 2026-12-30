# Data dictionary

## Video-level metadata

| Field | Type | Description | Example |
|---|---|---|---|
| `file_name` | string | Local source media filename | `BC_EN_001.mp4` |
| `source_title` | string | Exact title shown by the source | `Breast cancer awareness session` |
| `source_institution_or_creator` | string | Publisher, hospital, institution or creator | `Example Cancer Centre` |
| `source_url` | string | Original source URL or stable dataset record | `https://...` |
| `method` | string | Transcription system used | `Faster-Whisper ASR` |
| `model` | string | Model size/name | `medium` |
| `device` | string | Processing device | `cuda` |
| `compute_type` | string | Numeric inference precision | `float16` |
| `requested_language` | string | Language passed to model, or auto-detect | `hi` |
| `detected_language` | string | Model-detected language code | `hi` |
| `language_probability` | number | Model's language confidence estimate | `0.97` |
| `segment_count` | integer | Number of timestamped segments | `125` |
| `processed_at_utc` | datetime | Processing time in UTC | ISO 8601 timestamp |
| `transcript_review_status` | enum | `pending`, `reviewed`, `needs_correction` | `pending` |
| `medical_content_verified` | boolean | Whether clinical content has separate expert verification | `false` |

## Segment-level fields for downstream retrieval

| Field | Description |
|---|---|
| `video_id` | Stable identifier linking to video metadata |
| `segment_id` | Unique segment identifier |
| `start_seconds` | Start time in source video |
| `end_seconds` | End time in source video |
| `text` | Transcript text for the segment |
| `language` | Language code |
| `review_status` | Review state of the segment |
| `review_note` | Correction or terminology note |

## Important distinctions

- `detected_language` is a model output, not a human language certification.
- `language_probability` is not a transcript accuracy score.
- `transcript_review_status=reviewed` means a human reviewed the transcript; it does not mean a clinician approved the medical claims.
- `medical_content_verified=true` should only be set after a documented, appropriate clinical review.
- The SRT timestamps are the bridge between transcript evidence and the original video.
