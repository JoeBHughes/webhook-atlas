---
id: mux.endpoints.video.transcription-vocabularies
title: video/transcription-vocabularies endpoints
doc_type: endpoint
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/api.md"
related:
  - guide.verify-webhook-signatures
summary: 5 Mux operations in video/transcription-vocabularies.
---

# video/transcription-vocabularies endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/video/v1/transcription-vocabularies/{TRANSCRIPTION_VOCABULARY_ID}` | `client.video.transcriptionVocabularies.retrieve(transcriptionVocabularyID)` | TranscriptionVocabulary |
| POST | `/video/v1/transcription-vocabularies` | `client.video.transcriptionVocabularies.create({ ...params })` | TranscriptionVocabulary |
| DELETE | `/video/v1/transcription-vocabularies/{TRANSCRIPTION_VOCABULARY_ID}` | `client.video.transcriptionVocabularies.delete(transcriptionVocabularyID)` | void |
| PUT | `/video/v1/transcription-vocabularies/{TRANSCRIPTION_VOCABULARY_ID}` | `client.video.transcriptionVocabularies.update(transcriptionVocabularyID, { ...params })` | TranscriptionVocabulary |
| GET | `/video/v1/transcription-vocabularies` | `client.video.transcriptionVocabularies.list({ ...params })` | TranscriptionVocabulariesBasePage |
