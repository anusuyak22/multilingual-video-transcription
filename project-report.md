# Project report: Multilingual Video Transcription Pipeline

## Abstract

This project implements a Python-based workflow for transcribing authorised educational video and audio material using Faster-Whisper. It was developed to practise automatic speech recognition, GPU-based inference, media decoding, structured metadata capture and preparation of traceable text resources. The system produces a plain-text transcript, timestamped SRT subtitles and a JSON metadata record for each input file.

## Problem

Educational video collections can contain useful spoken information, but video is difficult to search, organise and process as text. Manually copying captions or typing transcripts is time-consuming and may not be available for every language or video. A repeatable transcription workflow can make this material easier to review and prepare for later research use.

## Aim

To develop and document a reusable Python tool that converts authorised video/audio files into UTF-8 transcripts while preserving timestamps and source metadata.

## Objectives

1. Configure and use Faster-Whisper for automatic speech recognition.
2. Demonstrate transcription on an NVIDIA GPU using CUDA where available.
3. Support automatic language detection and optional language selection.
4. Generate both readable TXT and timestamped SRT outputs.
5. Record source and processing metadata in JSON.
6. Define human-review and provenance procedures for responsible downstream use.

## Tools and technologies

- Python
- Faster-Whisper
- CTranslate2
- PyAV for media decoding
- NVIDIA CUDA and cuDNN for GPU inference
- Google Colab with NVIDIA T4 GPU for the demonstration
- UTF-8 text, SRT and JSON formats

## Implementation summary

The user selects an authorised local media file and loads a Whisper model. The model transcribes speech in the original language. The returned segment generator is materialised into a list so that all segment text and timestamps are available. The application writes the combined transcript to a TXT file and each timed segment to an SRT file. It also records source details, model configuration, detected language, processing date and review status in a JSON file.

## Technical challenges addressed

### Media-library compatibility

An incompatibility between the installed PyAV and Faster-Whisper versions caused a `metadata_errors` argument error. Pinning a compatible PyAV version resolved the issue in the demonstration environment.

### CUDA shared-library loading

The GPU model initially failed to load because the CUDA runtime could not locate `libcublas.so.12`. Installing the required NVIDIA pip libraries and configuring the system dynamic linker allowed the CUDA libraries to load. The model then loaded on the T4 GPU and transcription completed.

### Language and transcript handling

The workflow keeps the transcript in its original spoken language. UTF-8 output supports scripts such as Devanagari and Tamil. SRT timestamps are retained to support source checking.

## Outputs

For each input file:

- `<video_id>.txt`: complete readable transcript.
- `<video_id>.srt`: timestamped transcript segments.
- `<video_id>.metadata.json`: source, model, language and review metadata.

## Responsible use

ASR output may contain errors, especially in medical terminology, names, numbers, negation and noisy speech. Transcripts must be checked against the source. A transcript is source material, not a verified medical answer. Any downstream medical Q&A requires separate clinical review. Source licensing and redistribution permissions must be checked before storing or sharing transcripts.

## Limitations

The project processes one file per command and does not provide translation, speaker diarisation, medical fact-checking or clinical validation. Recognition quality depends on the audio and model configuration. GPU use requires a compatible environment.

## Future improvements

- Batch transcription of a directory.
- Manual evaluation using a reference transcript and word error rate.
- Domain-specific terminology review.
- Speaker diarisation where appropriate.
- Structured segment export for retrieval and RAG.
- Automated checks for empty or unusually short transcripts.

## Learning outcomes

The project demonstrates practical use of Python libraries, command-line arguments, file I/O, JSON metadata, media decoding, lazy generators, ASR, GPU inference and debugging of dependency/runtime issues.
