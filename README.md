# Bangla Animation Studio

**A free-first, quality-gated production workspace for original Bengali animated mystery and suspense stories.**

The canonical project lives in this GitHub repository. Production code, scene manifests, CI checks and deliverables belong here; no external animation editor is the source of truth.

## Production pipeline
1. Story room — hook, escalation, character motivation, twist, Bengali dialogue and scene timing.
2. Visual bible — recurring character turnarounds, proportions, costume/colour locks, expression sheets, props and backgrounds.
3. Storyboard & animatic — shot IDs, shot sizes, camera angles, screen direction, staging, timing and transitions.
4. Animation — OpenBone reusable 2D character rigs for repeatable acting; Blender for selected 3D/2.5D staging; ComfyUI adapters for compatible AI video workflows.
5. Bengali voice & lip-sync — Mithi v2 Flash local Bengali TTS candidate, transcript-linked viseme timeline and full-track listening review.
6. Sound — dialogue cleanup, ambience, Foley, suspense cues, score, ducking, fades and loudness checks.
7. Edit & subtitles — FFmpeg assembly, Bengali subtitle/font checks, transitions and credits.
8. Thumbnail & metadata — readable 16:9 thumbnail, title options, description and upload checklist.
9. Quality control — manifest consistency, subtitle timing, codec/resolution/fps/duration, audio peaks, continuity and asset-license manifest.

## Local free-stack setup
See [docs/setup_and_benchmark.md](docs/setup_and_benchmark.md).

- OpenBone generator: scripts/create_openbone_character.mjs
- OpenBone MCP: .mcp.json
- Local Bengali TTS: scripts/mithi_tts.py
- TTS dependencies: requirements-tts-mithi.txt
- Audio continuity checks: studio/audio_qc.py
- Model hardware preflight: studio/model_preflight.py
- Local ComfyUI workflow runner: studio/comfyui_adapter.py
- Windows setup: scripts/setup_free_stack.ps1

OpenBone dependencies and a reusable character rig generator are added. The Mithi runner is wired, but model weights still need to be downloaded locally. The ComfyUI runner is wired to the local ComfyUI API; a model-specific API-format workflow, custom nodes, model weights and suitable GPU are still required. These are not represented as already-installed AI models.

## AI video model research
See [docs/ai_video_research_2026-12-26.md](docs/ai_video_research_2026-12-26.md) and [config/ai_video_providers.json](config/ai_video_providers.json) for LTX-2.5, Wan 2.2, SCAIL-2, OpenBone, free hosted GPU routes and Bengali TTS research. Open-source weights do not include free unlimited compute. LTX/Wan remain local ComfyUI candidates until a real model workflow passes.

## Creator reference analysis
See [docs/reference_analysis_free_workflow.md](docs/reference_analysis_free_workflow.md) for findings from Bengali story-animation channels, a transparent evidence boundary, and a zero-subscription toolchain. The analysis does not claim that every creator uses the same software.

## Research-backed upstream toolchain
See docs/TOOLCHAIN_CATALOG.md and config/toolchain.json. The catalogue is a curated compatibility map, not a claim that every upstream app is installed or integrated. Blender + FFmpeg form the render spine; optional tools are selected by task and tested before promotion.

- Blender: https://github.com/blender/blender
- OpenToonz: https://github.com/opentoonz/opentoonz
- OpenBone: https://github.com/UXCentury/open-bone
- LTX video nodes: https://github.com/Lightricks/ComfyUI-LTXVideo
- Mithi Bengali TTS: https://huggingface.co/Oomni/mithi-v2-flash

## Executable checks
- python3 studio/check_toolchain.py
- python3 -m unittest discover -s tests -v
- python3 studio/model_preflight.py
- python3 studio/episode_qc.py --manifest examples/episode.template.json
- npm run character:build
- npm run character:validate
- npm run character:render
- blender --background --factory-startup --python studio/smoke_scene.py -- --frames-dir output/frames

The episode QC tool can additionally validate final MP4 and SRT files using --manifest, --subtitles and --video arguments.

## Current validation boundary
GitHub Actions smoke workflows are tests, not proof of finished episode quality. OpenBone rig validation does not prove premium acting. Mithi must be run and auditioned on the target computer. LTX/Wan workflows must be run with their actual weights and hardware. Review every shot and listen to the full Bengali dialogue before release.

## Free-resource and licensing rules
- Free/open-source does not mean unlimited compute. GitHub Actions CPU runners are for tests, not unlimited GPU rendering or AI inference.
- Model weights, voices, datasets, fonts and assets may have licenses separate from repository code. Verify exact terms before publishing.
- Do not clone a real person's voice without permission.
- Do not commit API keys, tokens, private voice samples, model weights or copyrighted source assets.
- Keep suspense atmospheric and non-graphic.
