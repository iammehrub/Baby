# Kids YouTube Automation

A free-first, cloud-based workflow for planning and assembling original, child-safe 3–5 minute videos. Target: four videos per week. This repository starts with a safe preflight and production scaffold; it does **not** claim that free GPU inference or fully automated 4-video production is guaranteed.

## Current phase: foundation

- GitHub Actions runs a preflight check on demand and on the planned weekly cadence.
- No paid APIs, GPU endpoints, or subscriptions are called automatically.
- Secrets are checked by name only; values are never printed.
- Video generation/upload stays disabled until the required providers are tested and the owner adds credentials.

## Planned pipeline

1. Plan original scripts, lyrics, and storyboard.
2. Create/reuse consistent character and background assets.
3. Try Wan 2.2 through a genuinely free hosted demo/endpoint when available.
4. Assemble scenes, narration, music, captions, and transitions with FFmpeg.
5. Run duration, format, audio, and child-safety checks.
6. Upload through YouTube OAuth only after a successful manual pilot.

## Free-first tool policy

- FFmpeg: free, open-source assembly.
- GitHub Actions: cloud orchestration within account quotas.
- Hugging Face: model discovery and limited community demos; free GPU capacity is not guaranteed.
- Google AI Studio/Gemini: optional script-planning API; free-tier limits and terms can change.
- YouTube Audio Library: music/SFX subject to each asset's attribution/licence terms.
- Pixabay: optional assets; check the licence for every downloaded item.

**Important:** Suno's free plan is not suitable for commercial-use uploads. Do not use its free-tier output in monetized videos unless the applicable licence explicitly permits it. No third-party asset should be used without checking its licence.

## GitHub Actions secrets

Add these only when ready, under **Settings → Secrets and variables → Actions**:

| Secret | Required now? | Purpose |
|---|---:|---|
| `GEMINI_API_KEY` | No | Optional script/storyboard assistance |
| `HF_TOKEN` | No | Optional Hugging Face authenticated access |
| `YOUTUBE_CLIENT_ID` | Later | YouTube OAuth |
| `YOUTUBE_CLIENT_SECRET` | Later | YouTube OAuth |
| `YOUTUBE_REFRESH_TOKEN` | Later | Upload authorization |

Do not put keys in source files, issues, commits, or chat messages. Never expose secret values in Actions logs.

## Run

GitHub → Actions → **Kids Video Pipeline - Preflight** → Run workflow.

This first version only checks configuration and prints a safe readiness report. It does not generate or upload videos yet.

## Next milestones

- [ ] Confirm repository and Actions permissions
- [ ] Run preflight successfully
- [ ] Test one no-cost image/animation route
- [ ] Assemble one 3–5 minute pilot from licensed assets
- [ ] Verify YouTube upload permissions
- [ ] Enable the four-per-week schedule only after pilot quality passes

## Child-safety and originality

Create original scripts and characters. Avoid collecting children's personal information, using copyrighted songs/characters without permission, or generating unsafe/inappropriate scenes. Mark uploads as **Made for Kids** when the content is directed to children.
