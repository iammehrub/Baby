# Bangla Animation Studio

**A free-first, quality-gated production workspace for original Bengali 2D/2.5D animated mystery and suspense stories.**

This repository was previously a kids-channel planning project. It is being repurposed as the **Bangla Animation Studio** at the owner's request. The GitHub repository slug remains `Baby` for now.

## Production goal
Create original Bengali animated stories with recurring characters, cinematic staging and a polished soundscape. The planned first story is a Japanese school-bathroom legend that follows a Japanese woman to Bangladesh. Keep suspense atmospheric and non-graphic.

## Production pipeline
1. Story room — hook, escalation, character motivation, twist, payoff, Bengali dialogue and scene timing.
2. Visual bible — turnarounds, proportions, costume/colour locks, expression sheets, prop and background continuity.
3. Storyboard & animatic — shot sizes, camera angles, screen direction, staging, timing and transitions.
4. Character animation — Blender rigs, body acting, facial controls, gestures, walk/turn/idle cycles and secondary motion.
5. Bengali voice & lip-sync — compare Bengali-capable TTS candidates; align approved dialogue to visemes; manually review every line.
6. Sound design — dialogue cleanup, ambience, Foley, suspense cues, score, ducking, fades and loudness checks.
7. Edit & subtitles — FFmpeg assembly, Bengali subtitle timing/font checks, transitions and credits.
8. Thumbnail & metadata — readable 16:9 thumbnail, title options, description and upload checklist.
9. Quality control — technical validation, continuity, audio peaks, subtitle review and asset-license manifest.

## 30-repository toolchain
See [Toolchain catalogue](docs/TOOLCHAIN_CATALOG.md) and machine-readable [config/toolchain.json](config/toolchain.json). It contains 30 distinct upstream repositories grouped into Core, Optional and Experimental tiers. This is a curated compatibility map, **not** a claim that all 30 are installed or automatically run. Only tools that pass task-specific checks are promoted to the default pipeline.

## Current executable test
GitHub Actions smoke test renders a short procedural Blender corridor scene, encodes a test MP4 with FFmpeg, validates the output, and uploads an artifact. It does not yet validate story animation, Bengali TTS, Bengali lip-sync, final subtitles, thumbnails or complete episode quality.

Run locally:
```bash
python3 studio/check_toolchain.py
blender --background --factory-startup --python studio/smoke_scene.py -- --frames-dir output/frames
```

## Resource and licensing rules
- Free/open-source does not mean unlimited compute. GitHub Actions CPU runners are for tests, not unlimited GPU rendering or AI inference.
- Model weights, voices, datasets, fonts and assets may have licenses separate from the repository code. Verify exact terms before publishing.
- No real-person voice cloning without permission. Human review is required before public release.
- Do not commit API keys, tokens, private voice samples or copyrighted source assets.

## Roadmap
See [production roadmap](docs/PRODUCTION_ROADMAP.md), [creative direction](docs/creative_direction.md), and [tool research](docs/tool_research.md).
