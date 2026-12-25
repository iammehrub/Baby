# Toolchain catalogue (30 upstream repositories)

This is a curated tool map, not a claim that every project is installed or integrated. The **Core** set is the default production spine; **Optional** tools are selected per shot/task; **Experimental** tools require a benchmark before production. Avoid installing overlapping editors and large AI models on the same runner.

## Default production spine
- **Blender** — scene blocking, reusable rigs, character acting, camera, lighting and render.
- **FFmpeg** — final encode, audio mix, subtitle burn-in, loudness and technical QC.
- **Pillow** — deterministic thumbnail/title-card/contact-sheet generation.
- **Google Fonts** — Bengali font source; check the exact font's license.
- **Storyboarder** — optional storyboard/animatic stage before rendering.

## Tool map

| # | Repository | Job | Tier | Integration status / caution |
|---:|---|---|---|---|
| 1 | [blender/blender](https://github.com/blender/blender) | 3D/2.5D scene, character rigs, camera, lighting, render | core | smoke-tested renderer; story scenes pending |
| 2 | [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz) | 2D cel animation, compositing, hand-drawn effects | optional | manual interchange; not in CI |
| 3 | [synfig/synfig](https://github.com/synfig/synfig) | 2D vector tweening and bone-based motion | optional | candidate for selected 2D shots |
| 4 | [KDE/krita](https://github.com/KDE/krita) | Painted backgrounds, props, expression sheets, frame animation | optional | art asset workflow |
| 5 | [pencil2d/pencil](https://github.com/pencil2d/pencil) | Traditional frame-by-frame 2D animation | optional | fallback hand-drawn workflow |
| 6 | [WonderUnit/storyboarder](https://github.com/WonderUnit/storyboarder) | Storyboard panels, shot planning, animatic | optional | pre-production |
| 7 | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | Video assembly, codecs, transitions, audio mix, loudness, subtitles | core | used by smoke workflow |
| 8 | [audacity/audacity](https://github.com/audacity/audacity) | Dialogue cleanup, noise inspection, waveform editing | optional | manual audio finishing |
| 9 | [KDE/kdenlive](https://github.com/KDE/kdenlive) | Timeline editing, titles, final human review | optional | manual finishing editor |
| 10 | [mltframework/shotcut](https://github.com/mltframework/shotcut) | Alternative timeline editing and filters | optional | alternative to Kdenlive; choose one |
| 11 | [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) | Simple edit assembly and keyframed titles | optional | beginner-friendly editor alternative |
| 12 | [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | Subtitle timing, spell-check and format conversion | optional | human-reviewed Bengali subtitle QA |
| 13 | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Offline speech recognition and draft transcript | optional | Bengali accuracy must be benchmarked |
| 14 | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Speech recognition and word timestamps | optional | CPU/quantized option; benchmark Bengali |
| 15 | [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | Local neural TTS runtime | experimental | only if a suitable Bengali voice/model license is verified |
| 16 | [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | TTS framework and model experimentation | experimental | Bengali model availability and model terms vary |
| 17 | [AI4Bharat/Indic-TTS](https://github.com/AI4Bharat/Indic-TTS) | Indic-language TTS research including Bengali | experimental | model setup is heavy; benchmark voice quality and terms |
| 18 | [Rhubarb-Lip-Sync/Rhubarb-Lip-Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | Audio-to-mouth-cue lip-sync | experimental | English-oriented recognition; not trusted for Bengali without review |
| 19 | [morevnaproject/papagayo-ng](https://github.com/morevnaproject/papagayo-ng) | Manual phoneme/viseme timing | optional | manual Bengali viseme timing candidate |
| 20 | [Charley3d/lip-sync](https://github.com/Charley3d/lip-sync) | Blender 2D mouth-shape animation workflow | optional | adapt only after Bengali viseme validation |
| 21 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Node-based image generation and image workflow orchestration | experimental | not run on free CI; optional external GPU required |
| 22 | [danielgatis/rembg](https://github.com/danielgatis/rembg) | Background removal for approved character/prop assets | optional | asset-prep utility |
| 23 | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | Image restoration/upscaling for artwork | experimental | optional; avoid over-sharpening and verify model terms |
| 24 | [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | Thumbnail layout, title cards, image QA and contact sheets | core | planned deterministic asset tooling |
| 25 | [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | Batch image conversion, montage, resize and format QA | optional | asset utility |
| 26 | [librosa/librosa](https://github.com/librosa/librosa) | Audio analysis, silence detection and timing diagnostics | optional | audio QA candidate |
| 27 | [jiaaro/pydub](https://github.com/jiaaro/pydub) | Dialogue and effects clip editing/assembly | optional | audio utility; FFmpeg backend |
| 28 | [google/fonts](https://github.com/google/fonts) | Bengali typography and subtitle font source | core | font selection only after per-font license check |
| 29 | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Motion-graphic explainers, diagrams and title sequences | optional | not primary character animation |
| 30 | [Zulko/moviepy](https://github.com/Zulko/moviepy) | Python-based clip assembly and automated edits | optional | alternative orchestration; FFmpeg remains primary |

## Production design by detail
1. **Story & continuity:** storyboard panels, scene/shot IDs, character bible, prop/background continuity and a timed animatic before final animation.
2. **Movement:** Blender rigs with reusable walk/turn/reach/idle cycles; body weight, anticipation, follow-through, eye-lines and hand acting; camera blocking and parallax layers.
3. **Face & lip-sync:** dialogue transcript is the source of truth. Create Bengali viseme cues from phoneme groups, align them to the approved voice track, then manually inspect every spoken line. English-first auto lip-sync output is only a draft.
4. **Bangla voice:** benchmark Mithi/Indic-TTS/other candidate voices on the same Bengali test script. Compare pronunciation, stress, pacing, emotion, names and noise. Never clone a real person's voice without explicit permission. Model and voice licenses are separate from code licenses.
5. **Subtitles:** create SRT from approved dialogue, check Bengali Unicode/font shaping, line length, timing, safe margins and spelling; use Subtitle Edit or a human review pass.
6. **Sound:** dialogue cleanup in Audacity, ambience/Foley/music layers, ducking under dialogue, fades, peak checks and FFmpeg EBU R128 loudness measurement.
7. **Visual finish:** paint/prepare assets in Krita; remove backgrounds with rembg only where needed; upscale with Real-ESRGAN only if quality improves; grade and composite in Blender/OpenToonz.
8. **Thumbnail & title:** generate a high-contrast 16:9 thumbnail with one readable focal subject, no tiny text, Bengali font check, then export a small-size readability contact sheet. Titles should promise a specific mystery without misleading claims.
9. **Final QC:** verify codec, frame rate, resolution, duration, audio stream, clipping/peaks, subtitle timing, black frames, missing assets, credits and license manifest.

## Why not install all 30?
- Blender + FFmpeg are enough to run the current smoke test. Other apps are desktop tools or optional model runtimes.
- Large models and ComfyUI require compute that free GitHub Actions does not guarantee. No free unlimited GPU is assumed.
- Some speech/lip-sync models have weak Bengali coverage or separate model/data restrictions. A repository's software license does not automatically license its weights, voices, datasets or generated assets.
- Multiple video editors are alternatives, not a stack. Choose Kdenlive, Shotcut or OpenShot only if needed.
- This catalog includes 30 distinct upstream projects; only the smoke-test path is currently wired into CI. See `config/toolchain.json` for machine-readable tiers and status.
