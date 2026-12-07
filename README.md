# Kids YouTube Automation

A free-first production project for an English-language kids channel with two formats:
1. Realistic, family-safe baby moments.
2. Original 3D animated nursery rhymes and educational songs.

Target: four 3–5 minute videos per week, split evenly between the two formats.

## Current implementation status

The GitHub Actions workflow currently checks configuration and creates a weekly production brief. It does **not** yet render MP4 videos, generate 3D animation, provide narration/music, or upload to YouTube. No successful render should be inferred from a successful planning run.

## Creative direction

See [docs/creative_direction.md](docs/creative_direction.md) for the format rules, visual direction, rights requirements and weekly mix.

## Planned production pipeline

1. Write original episode scripts, lyrics and storyboards.
2. For baby-moment compilations, source only licensed or parent/guardian-consented footage.
3. For 3D rhymes, create original consistent characters, environments and animated scenes.
4. Add original narration/music or assets whose licences explicitly permit the intended YouTube use.
5. Assemble and validate 1080p MP4s with FFmpeg.
6. Run visual, audio, rights and child-safety review.
7. Upload through YouTube OAuth only after a human approves the pilot.

## Free-first policy

- FFmpeg: free, open-source video assembly.
- GitHub Actions: orchestration within account quotas; not a free GPU render farm.
- Hosted AI video/3D inference: availability and free quotas vary; do not assume unlimited free generation.
- Stock footage/music: verify each asset's licence and attribution requirements before use.
- Do not use unlicensed baby footage, copyrighted characters, copied songs or unlicensed music.
- No paid API calls are configured or made automatically.

## Secrets

Add credentials only through **Settings → Secrets and variables → Actions**. Never paste secrets into chat, source files, issues or logs. The preflight checks only whether expected secrets exist; it must never print values.

| Secret | Purpose | Required now |
|---|---|---:|
| `GEMINI_API_KEY` | Optional script/storyboard assistance | No |
| `HF_TOKEN` | Optional Hugging Face access | No |
| `YOUTUBE_CLIENT_ID` | YouTube OAuth | Later |
| `YOUTUBE_CLIENT_SECRET` | YouTube OAuth | Later |
| `YOUTUBE_REFRESH_TOKEN` | YouTube upload authorization | Later |

## Run

GitHub → Actions → **Kids Video Pipeline - Preflight** → Run workflow.

## Status

- [x] Create repository and preflight.
- [x] Generate weekly four-episode brief with both formats.
- [ ] Test a lawful, no-cost source-footage route for baby compilations.
- [ ] Test a genuinely free 3D animation/rendering route.
- [ ] Build and review a real 3–5 minute pilot of each format.
- [ ] Enable upload only after successful pilot review.

## Child-directed content

Set YouTube's audience correctly (including Made for Kids where applicable). Do not collect children's personal information. Use respectful, safe, age-appropriate material.
