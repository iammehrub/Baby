# Bangla Animation Studio

**A free-first, quality-gated production workspace for original Bengali animated mystery and suspense stories.**

The canonical project lives in this GitHub repository. Production code, scene manifests, CI checks and deliverables belong here; no external animation editor is the source of truth.

## Production pipeline
1. Story room — hook, escalation, character motivation, twist, Bengali dialogue and scene timing.
2. Visual bible — recurring character turnarounds, proportions, costume/colour locks, expression sheets, props and backgrounds.
3. Storyboard & animatic — shot IDs, shot sizes, camera angles, screen direction, staging, timing and transitions.
4. Animation — Blender scene/character rigs, body acting, facial controls, gestures, walk/turn/idle cycles, secondary motion and motivated camera movement.
5. Bengali voice & lip-sync — benchmark Bengali-capable TTS, align approved dialogue to a transcript-linked viseme timeline, manually review every line.
6. Sound — dialogue cleanup, ambience, Foley, suspense cues, score, ducking, fades and loudness checks.
7. Edit & subtitles — FFmpeg assembly, Bengali subtitle/font checks, transitions and credits.
8. Thumbnail & metadata — readable 16:9 thumbnail, title options, description and upload checklist.
9. Quality control — manifest consistency, subtitle timing, codec/resolution/fps/duration, audio peaks, continuity and asset-license manifest.

## AI video model research
See [docs/ai_video_research_2026-12-26.md](docs/ai_video_research_2026-12-26.md) and [config/ai_video_providers.json](config/ai_video_providers.json) for the new research on LTX-2.5, Wan 2.2, SCAIL-2, OpenBone, free hosted GPU routes and Bengali TTS candidates. These are research candidates, not claimed integrations; run and review the benchmark before promoting any provider.

## Creator reference analysis
See [docs/reference_analysis_free_workflow.md](docs/reference_analysis_free_workflow.md) for findings from Bengali story-animation channels, a transparent evidence boundary, and a zero-subscription toolchain. The analysis does not claim that every creator uses the same software.

## Research-backed upstream toolchain
See docs/TOOLCHAIN_CATALOG.md and config/toolchain.json. The catalogue is a curated compatibility map, not a claim that every upstream app is installed or integrated. Blender + FFmpeg form the render spine; optional tools are selected by task and tested before promotion.

- Blender: https://github.com/blender/blender — scripted 3D/2.5D scenes and rendering.
- OpenToonz: https://github.com/opentoonz/opentoonz — hand-drawn/cel animation and compositing.
- Rhubarb Lip Sync: https://github.com/DanielSWolf/rhubarb-lip-sync — useful mouth-cue generator, but its recognizer is not assumed to understand Bengali.
- Mithi Bengali TTS: https://huggingface.co/Oomni/mithi-v2-flash — Bengali-capable model candidate; voice quality must be auditioned.
- 2D animation workflow reference: https://github.com/piyalbasak/2d-animation-skill — production discipline, test renders and Bangla-specific guidance.

## Executable checks
- python3 studio/check_toolchain.py
- python3 -m unittest discover -s tests -v
- python3 studio/episode_qc.py --manifest examples/episode.template.json
- blender --background --factory-startup --python studio/smoke_scene.py -- --frames-dir output/frames

The episode QC tool can additionally validate final MP4 and SRT files using --manifest, --subtitles and --video arguments.

## Current validation boundary
GitHub Actions smoke workflows are automated test targets. Check the latest run status and logs before claiming the Blender → FFmpeg → MP4 path passes. A successful technical smoke test would not prove finished character acting, Bengali TTS quality, Bengali lip-sync accuracy, a completed story, or professional episode quality. Those require a real pilot, frame-by-frame review and a human Bengali language pass.

## Free-resource and licensing rules
- Free/open-source does not mean unlimited compute. GitHub Actions CPU runners are for tests, not unlimited GPU rendering or AI inference.
- Model weights, voices, datasets, fonts and assets may have licenses separate from repository code. Verify exact terms before publishing.
- Do not clone a real person's voice without permission.
- Do not commit API keys, tokens, private voice samples or copyrighted source assets.
- Keep suspense atmospheric and non-graphic.
