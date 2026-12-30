# Transcript quality-control checklist

Use this checklist for each transcript before it is included in a research corpus.

## A. Source and provenance

- [ ] Source title copied accurately.
- [ ] Original URL or dataset identifier retained.
- [ ] Institution/creator recorded.
- [ ] Source licence and permitted use checked.
- [ ] Spoken language recorded; multilingual/code-switching noted.

## B. ASR output

- [ ] Transcript opens correctly as UTF-8.
- [ ] Correct language was detected or explicitly selected.
- [ ] Beginning and end of the video are represented.
- [ ] No obvious missing sections.
- [ ] SRT timestamps are plausible and align with the video.
- [ ] Repeated words, false starts and punctuation have been handled consistently.

## C. Healthcare terminology

- [ ] Cancer type and anatomical terms checked.
- [ ] Treatment and procedure names checked.
- [ ] Medical abbreviations expanded or documented where needed.
- [ ] Numbers, percentages, units and dates checked.
- [ ] Negations and warnings checked carefully.
- [ ] No uncertain ASR phrase has been silently guessed.

## D. Review record

- [ ] Review status updated.
- [ ] Reviewer and review date recorded.
- [ ] Corrections documented.
- [ ] Unclear sections flagged for re-listening.
- [ ] Clinical claims requiring expert review are flagged.

## E. Use in downstream RAG

- [ ] Chunk has a stable video ID.
- [ ] Chunk has start and end timestamps.
- [ ] Evidence text is retained verbatim or with documented cleaning.
- [ ] Generated Q&A is clearly marked as draft.
- [ ] Clinician-approved answer is stored separately from generated draft.
- [ ] Source attribution is retained in retrieval output.

## Suggested review states

| Status | Meaning |
|---|---|
| `pending` | ASR output has not yet been reviewed |
| `needs_correction` | Errors or unclear sections were found |
| `reviewed` | A human checked the transcript against the source |
| `clinically_reviewed` | A qualified clinical reviewer assessed the relevant medical content |

Do not use `clinically_reviewed` unless the reviewer role and review process are documented.
