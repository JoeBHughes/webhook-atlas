---
id: mux.endpoints.robots.jobs
title: robots/jobs endpoints
doc_type: endpoint
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/api.md"
related:
  - guide.verify-webhook-signatures
summary: 58 Mux operations in robots/jobs.
---

# robots/jobs endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/robots/v1/jobs` | `client.robots.jobs.list({ ...params })` | JobSummariesBasePage |
| POST | `/robots/v1/jobs/{JOB_ID}/cancel` | `client.robots.jobs.cancel(jobID)` | JobSummary |
| POST | `/robots/v1/jobs/analyze-structure` | `client.robots.jobs.analyzeStructure.create({ ...params })` | AnalyzeStructureJob |
| GET | `/robots/v1/jobs/analyze-structure/{JOB_ID}` | `client.robots.jobs.analyzeStructure.retrieve(jobID)` | AnalyzeStructureJob |
| POST | `/robots/v1/jobs/ask-questions` | `client.robots.jobs.askQuestions.create({ ...params })` | AskQuestionsJob |
| GET | `/robots/v1/jobs/ask-questions/{JOB_ID}` | `client.robots.jobs.askQuestions.retrieve(jobID)` | AskQuestionsJob |
| POST | `/robots/v1/jobs/generate-chapters` | `client.robots.jobs.generateChapters.create({ ...params })` | GenerateChaptersJob |
| GET | `/robots/v1/jobs/generate-chapters/{JOB_ID}` | `client.robots.jobs.generateChapters.retrieve(jobID)` | GenerateChaptersJob |
| POST | `/robots/v1/jobs/find-key-moments` | `client.robots.jobs.findKeyMoments.create({ ...params })` | FindKeyMomentsJob |
| GET | `/robots/v1/jobs/find-key-moments/{JOB_ID}` | `client.robots.jobs.findKeyMoments.retrieve(jobID)` | FindKeyMomentsJob |
| POST | `/robots/v1/jobs/moderate` | `client.robots.jobs.moderate.create({ ...params })` | ModerateJob |
| GET | `/robots/v1/jobs/moderate/{JOB_ID}` | `client.robots.jobs.moderate.retrieve(jobID)` | ModerateJob |
| POST | `/robots/v1/jobs/summarize` | `client.robots.jobs.summarize.create({ ...params })` | SummarizeJob |
| GET | `/robots/v1/jobs/summarize/{JOB_ID}` | `client.robots.jobs.summarize.retrieve(jobID)` | SummarizeJob |
| POST | `/robots/v1/jobs/translate-captions` | `client.robots.jobs.translateCaptions.create({ ...params })` | TranslateCaptionsJob |
| GET | `/robots/v1/jobs/translate-captions/{JOB_ID}` | `client.robots.jobs.translateCaptions.retrieve(jobID)` | TranslateCaptionsJob |
| POST | `/robots/v1/jobs/edit-captions` | `client.robots.jobs.editCaptions.create({ ...params })` | EditCaptionsJob |
| GET | `/robots/v1/jobs/edit-captions/{JOB_ID}` | `client.robots.jobs.editCaptions.retrieve(jobID)` | EditCaptionsJob |
| POST | `/robots/v1/jobs/find-best-thumbnails` | `client.robots.jobs.findBestThumbnails.create({ ...params })` | FindBestThumbnailsJob |
| GET | `/robots/v1/jobs/find-best-thumbnails/{JOB_ID}` | `client.robots.jobs.findBestThumbnails.retrieve(jobID)` | FindBestThumbnailsJob |
| POST | `/robots/v1/jobs/generate-contextual-text` | `client.robots.jobs.generateContextualText.create({ ...params })` | GenerateContextualTextJob |
| GET | `/robots/v1/jobs/generate-contextual-text/{JOB_ID}` | `client.robots.jobs.generateContextualText.retrieve(jobID)` | GenerateContextualTextJob |
| POST | `/robots/v1/jobs/generate-engagement-insights` | `client.robots.jobs.generateEngagementInsights.create({ ...params })` | GenerateEngagementInsightsJob |
| GET | `/robots/v1/jobs/generate-engagement-insights/{JOB_ID}` | `client.robots.jobs.generateEngagementInsights.retrieve(jobID)` | GenerateEngagementInsightsJob |
| POST | `/robots/v1/jobs/generate-premium-captions` | `client.robots.jobs.generatePremiumCaptions.create({ ...params })` | GeneratePremiumCaptionsJob |
| GET | `/robots/v1/jobs/generate-premium-captions/{JOB_ID}` | `client.robots.jobs.generatePremiumCaptions.retrieve(jobID)` | GeneratePremiumCaptionsJob |
| POST | `/robots/v1/jobs/translate-audio` | `client.robots.jobs.translateAudio.create({ ...params })` | TranslateAudioJob |
| GET | `/robots/v1/jobs/translate-audio/{JOB_ID}` | `client.robots.jobs.translateAudio.retrieve(jobID)` | TranslateAudioJob |
| GET | `/robots/v0/jobs` | `client.robotsV0.jobs.list({ ...params })` | JobSummariesBasePage |
| POST | `/robots/v0/jobs/{JOB_ID}/cancel` | `client.robotsV0.jobs.cancel(jobID)` | JobSummary |
| POST | `/robots/v0/jobs/analyze-structure` | `client.robotsV0.jobs.analyzeStructure.create({ ...params })` | AnalyzeStructureJob |
| GET | `/robots/v0/jobs/analyze-structure/{JOB_ID}` | `client.robotsV0.jobs.analyzeStructure.retrieve(jobID)` | AnalyzeStructureJob |
| POST | `/robots/v0/jobs/ask-questions` | `client.robotsV0.jobs.askQuestions.create({ ...params })` | AskQuestionsJob |
| GET | `/robots/v0/jobs/ask-questions/{JOB_ID}` | `client.robotsV0.jobs.askQuestions.retrieve(jobID)` | AskQuestionsJob |
| POST | `/robots/v0/jobs/generate-chapters` | `client.robotsV0.jobs.generateChapters.create({ ...params })` | GenerateChaptersJob |
| GET | `/robots/v0/jobs/generate-chapters/{JOB_ID}` | `client.robotsV0.jobs.generateChapters.retrieve(jobID)` | GenerateChaptersJob |
| POST | `/robots/v0/jobs/find-key-moments` | `client.robotsV0.jobs.findKeyMoments.create({ ...params })` | FindKeyMomentsJob |
| GET | `/robots/v0/jobs/find-key-moments/{JOB_ID}` | `client.robotsV0.jobs.findKeyMoments.retrieve(jobID)` | FindKeyMomentsJob |
| POST | `/robots/v0/jobs/moderate` | `client.robotsV0.jobs.moderate.create({ ...params })` | ModerateJob |
| GET | `/robots/v0/jobs/moderate/{JOB_ID}` | `client.robotsV0.jobs.moderate.retrieve(jobID)` | ModerateJob |
| POST | `/robots/v0/jobs/summarize` | `client.robotsV0.jobs.summarize.create({ ...params })` | SummarizeJob |
| GET | `/robots/v0/jobs/summarize/{JOB_ID}` | `client.robotsV0.jobs.summarize.retrieve(jobID)` | SummarizeJob |
| POST | `/robots/v0/jobs/translate-captions` | `client.robotsV0.jobs.translateCaptions.create({ ...params })` | TranslateCaptionsJob |
| GET | `/robots/v0/jobs/translate-captions/{JOB_ID}` | `client.robotsV0.jobs.translateCaptions.retrieve(jobID)` | TranslateCaptionsJob |
| POST | `/robots/v0/jobs/edit-captions` | `client.robotsV0.jobs.editCaptions.create({ ...params })` | EditCaptionsJob |
| GET | `/robots/v0/jobs/edit-captions/{JOB_ID}` | `client.robotsV0.jobs.editCaptions.retrieve(jobID)` | EditCaptionsJob |
| POST | `/robots/v0/jobs/find-best-thumbnails` | `client.robotsV0.jobs.findBestThumbnails.create({ ...params })` | FindBestThumbnailsJob |
| GET | `/robots/v0/jobs/find-best-thumbnails/{JOB_ID}` | `client.robotsV0.jobs.findBestThumbnails.retrieve(jobID)` | FindBestThumbnailsJob |
| POST | `/robots/v0/jobs/find-scenes` | `client.robotsV0.jobs.findScenes.create({ ...params })` | FindScenesJob |
| GET | `/robots/v0/jobs/find-scenes/{JOB_ID}` | `client.robotsV0.jobs.findScenes.retrieve(jobID)` | FindScenesJob |
| POST | `/robots/v0/jobs/generate-contextual-text` | `client.robotsV0.jobs.generateContextualText.create({ ...params })` | GenerateContextualTextJob |
| GET | `/robots/v0/jobs/generate-contextual-text/{JOB_ID}` | `client.robotsV0.jobs.generateContextualText.retrieve(jobID)` | GenerateContextualTextJob |
| POST | `/robots/v0/jobs/generate-engagement-insights` | `client.robotsV0.jobs.generateEngagementInsights.create({ ...params })` | GenerateEngagementInsightsJob |
| GET | `/robots/v0/jobs/generate-engagement-insights/{JOB_ID}` | `client.robotsV0.jobs.generateEngagementInsights.retrieve(jobID)` | GenerateEngagementInsightsJob |
| POST | `/robots/v0/jobs/generate-premium-captions` | `client.robotsV0.jobs.generatePremiumCaptions.create({ ...params })` | GeneratePremiumCaptionsJob |
| GET | `/robots/v0/jobs/generate-premium-captions/{JOB_ID}` | `client.robotsV0.jobs.generatePremiumCaptions.retrieve(jobID)` | GeneratePremiumCaptionsJob |
| POST | `/robots/v0/jobs/translate-audio` | `client.robotsV0.jobs.translateAudio.create({ ...params })` | TranslateAudioJob |
| GET | `/robots/v0/jobs/translate-audio/{JOB_ID}` | `client.robotsV0.jobs.translateAudio.retrieve(jobID)` | TranslateAudioJob |
