# Production roadmap

## Target
Four original, child-safe 3–5 minute videos per week. Initial milestone is one pilot video, not bulk publishing.

## Production stages

### Stage 1 — Preflight (implemented)
- GitHub Actions checks that the repository and Python environment are usable.
- Secret presence is reported without displaying secret values.
- No third-party generation or upload endpoint is called.

### Stage 2 — Script and storyboard
- Optional Gemini API integration for original scripts, lyrics, shot lists, and age-appropriate vocabulary.
- Human review before production.
- Avoid copyrighted characters, copied melodies, and unlicensed lyrics.

### Stage 3 — Visual assets
- Prefer original reusable character designs and backgrounds.
- Use free assets only when the asset licence explicitly allows the intended use.
- Store an asset manifest with source URL, author, licence, and attribution requirements.
- Wan 2.2 is an experimental animation route. A free public demo may be rate-limited, unavailable, or unsuitable for repeat production. Do not assume free GPU inference is unlimited.

### Stage 4 — Audio
- Use original narration and music with documented commercial-use permission.
- YouTube Audio Library assets must be checked for attribution requirements.
- Do not use Suno free-tier tracks for monetized videos unless its current licence explicitly grants the necessary rights.

### Stage 5 — Assembly and quality checks
- Use FFmpeg to assemble licensed images/video, narration, music, captions, and transitions.
- Validate final duration (180–300 seconds), 16:9 aspect ratio, audio presence, and successful MP4 encoding.
- Keep a human approval gate before publishing.

### Stage 6 — YouTube
- Use YouTube OAuth and the YouTube Data API.
- Upload as private/unlisted for the pilot.
- Verify Made for Kids designation where applicable.
- Enable scheduled publishing only after the pilot is reviewed.

## Free-tier reality

Free model weights do not mean free inference. Cloud GPU availability, daily quotas, model queue time, API limits, and commercial-use terms can change. If a free service cannot reliably produce the needed shots, use a lower-motion FFmpeg assembly fallback rather than silently calling a paid endpoint.

## Rollout gates

1. Preflight passes.
2. Script/asset workflow works with no paid service.
3. One complete pilot is rendered.
4. Pilot is checked for licensing, quality, duration, audio, and child safety.
5. YouTube private upload succeeds.
6. Only then consider enabling a four-video weekly schedule.
