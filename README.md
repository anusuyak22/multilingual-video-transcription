# Multilingual Video Transcription Pipeline

A reproducible Python project for converting educational videos into searchable, traceable text transcripts using **Faster-Whisper**. The pipeline supports CPU and NVIDIA GPU execution, automatic language detection or an explicitly selected language, plain-text and subtitle output, and per-video metadata.

This project was developed as a practical speech-processing workflow for building a carefully sourced educational-content corpus. It is a transcription project—not a medical question-answering system and not a clinical validation tool.

## 1. Project goals

- Convert an authorised local video or audio file into a transcript.
- Use Faster-Whisper for automatic speech recognition (ASR).
- Use an NVIDIA GPU when CUDA is correctly configured, with CPU as a fallback.
- Preserve segment start/end times in an SRT subtitle file.
- Save a clean UTF-8 TXT transcript for reading and downstream text processing.
- Record provenance and processing settings in a JSON metadata file.
- Keep source videos, transcripts and generated research data separate.
- Make the workflow repeatable across English, Hindi, Marathi, Tamil and other supported languages.

## 2. How it works

```text
Authorised video/audio file
          |
          v
Faster-Whisper loads audio and performs ASR
          |
          v
Detected language + timestamped speech segments
          |
          +--------------------+
          |                    |
          v                    v
    transcript.txt        transcript.srt
          |
          v
  metadata.json (source and processing details)
          |
          v
Human review -> approved transcript -> downstream corpus / RAG preparation
```

## 3. Repository structure

```text
video-transcription-tool/
├── src/
│   └── transcribe.py
├── docs/
│   ├── workflow.md
│   ├── data-dictionary.md
│   ├── quality-control.md
│   ├── technical-notes.md
│   └── project-report.md
├── examples/
│   └── metadata.example.json
├── .gitignore
├── requirements.txt
├── requirements-gpu-colab.txt
├── LICENSE
└── README.md
```

The project intentionally does not include source videos or a large transcript corpus. Add only data that you have permission to redistribute.

## 4. Requirements

- Python 3.10 or later (the tested Colab environment used Python 3.13).
- FFmpeg is recommended for broad media-format support. Faster-Whisper uses PyAV to decode media.
- Internet access for the first model download.
- Optional: NVIDIA GPU with a compatible CUDA runtime and cuDNN libraries for GPU inference.

### Install for CPU

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### Install in Google Colab with an NVIDIA GPU

Select **Runtime → Change runtime type → T4 GPU** (or another available GPU), then run:

```python
!pip install -q -r requirements-gpu-colab.txt
```

If Colab reports a CUDA library loading error, use the troubleshooting steps in `docs/technical-notes.md`. Restart the runtime after changing low-level CUDA/PyAV dependencies.

## 5. Run the transcription script

From the repository root:

```bash
python src/transcribe.py "path/to/video.mp4" --output-dir outputs --model medium --device cuda --compute-type float16
```

For CPU:

```bash
python src/transcribe.py "path/to/video.mp4" --output-dir outputs --model small --device cpu --compute-type int8
```

For a known language, pass a Whisper language code:

```bash
python src/transcribe.py "path/to/video.mp4" --language hi --output-dir outputs
```

For automatic language detection, omit `--language`.

### Available options

| Option | Purpose | Default |
|---|---|---|
| `input` | Path to one video/audio file | Required |
| `--output-dir` | Folder for generated files | `outputs` |
| `--model` | Whisper model size: tiny, base, small, medium, large-v3, etc. | `medium` |
| `--device` | `cuda` or `cpu` | `cuda` |
| `--compute-type` | Inference precision, e.g. `float16` or `int8` | `float16` |
| `--language` | Language code such as `en`, `hi`, `mr`, `ta` | Auto-detect |
| `--beam-size` | Beam-search width; larger can improve decoding but costs time | `5` |
| `--vad-filter` | Filter non-speech intervals | Enabled |
| `--no-vad-filter` | Disable VAD filtering | — |
| `--source-url` | Original source URL for provenance | Empty |
| `--source-title` | Original title | Input filename |
| `--source-institution` | Publishing institution/channel | Empty |

If the GPU is unavailable or CUDA is not configured, use `--device cpu`. Do not assume that setting `device="cuda"` alone installs CUDA libraries.

## 6. Output files

For an input named `video_001.mp4`, the script creates:

```text
outputs/
├── video_001.txt
├── video_001.srt
└── video_001.metadata.json
```

- **TXT:** readable transcript text in the original spoken language.
- **SRT:** timestamped subtitle segments, useful for checking a statement against the video.
- **Metadata JSON:** source provenance, detected language, model and processing configuration, review status, and output filenames.

The script does not translate the transcript. It records speech in the detected or selected language.

## 7. Data quality and medical-content safeguards

Automatic speech recognition can mishear names, drug names, anatomical terms, abbreviations, numbers, and mixed-language speech. A fluent-looking transcript is not proof of correctness.

For educational or healthcare content:

1. Keep the original source URL, title, institution/creator and access date.
2. Review the transcript against the video, especially medical terminology, numbers, dosage-like statements and safety instructions.
3. Mark the transcript as `reviewed` only after a human has checked it.
4. Do not convert an unreviewed transcript into a medically approved answer.
5. Keep generated questions, generated draft answers and clinician-approved answers as separate fields.
6. Preserve video timestamps for every passage used downstream.

See `docs/quality-control.md` and `docs/workflow.md`.

## 8. Ethical, privacy and licensing considerations

- Process only videos you are authorised to access and transcribe.
- Follow the dataset/provider licence and any retention or redistribution conditions.
- A public video is not automatically free to republish as a transcript.
- Do not commit patient-identifiable, confidential, restricted or copyrighted source material without permission.
- Keep API keys and credentials out of source code and Git history.
- This repository contains code and documentation, not the source video collection.

## 9. Limitations

- ASR does not establish medical accuracy or clinical approval.
- Performance varies with accent, background noise, audio quality, overlapping speakers and specialist vocabulary.
- Automatic language detection may be wrong, especially with short clips or code-switching.
- VAD can omit quiet speech or speech-like sounds; inspect the output.
- Whisper model size affects speed, memory use and recognition quality.
- This version processes one file per command. Batch orchestration and corpus-level evaluation can be added later.

## 10. Reproducibility

Record the model name, device, compute type, language setting, date, source and review status. Model downloads may be cached locally by Faster-Whisper/CTranslate2. Exact results can vary with library versions, hardware and decoding configuration.

## 11. Next steps

- Add a batch-processing wrapper for a directory of authorised videos.
- Create a small, manually checked evaluation set and measure word error rate (WER) where reference transcripts are available.
- Add terminology review for cancer and radiotherapy vocabulary.
- Convert approved transcript segments into traceable evidence chunks for a separate retrieval-augmented generation (RAG) project.

## 12. Acknowledgement

Built as a learning and research-support project to practise Python, automatic speech recognition, GPU inference, media processing, metadata management and responsible dataset preparation.
