# Toolchain catalogue (30 upstream repositories)

This is a curated tool map, not a claim that every project is installed or integrated. The Core set is the default production spine; Optional tools are selected per shot/task; Experimental tools require a benchmark before production. Avoid installing overlapping editors and large AI models on the same runner.

## Default production spine
- Blender — scene blocking, reusable rigs, character acting, camera, lighting and render.
- FFmpeg — final encode, audio mix, subtitle burn-in, loudness and technical QC.
- Pillow — deterministic thumbnail/contact-sheet generation.
- Google Fonts — Bengali typography; verify the exact font licence.
- Storyboarder — optional storyboard/animatic stage.

## Tool map
| # | Repository | Job | Tier | Integration status / caution |
|---:|---|---|---|---|
| 1 | [blender/blender](https://github.com/blender/blender) | 3D/2.5D scene, rigs, camera, lighting, render | core | smoke-tested renderer; story scenes pending |
| 2 | [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz) | 2D cel animation and compositing | optional | artist-led interchange |
| 3 | [synfig/synfig](https://github.com/synfig/synfig) | 2D vector tweening and bone motion | optional | selected 2D shots |
| 4 | [KDE/krita](https://github.com/KDE/krita) | Painted backgrounds, props, expression sheets | optional | art asset workflow |
| 5 | [pencil2d/pencil](https://github.com/pencil2d/pencil) | Frame-by-frame 2D animation | optional | hand-drawn fallback |
| 6 | [WonderUnit/storyboarder](https://github.com/WonderUnit/storyboarder) | Storyboard panels and animatic | optional | pre-production |
| 7 | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | Video encode, transitions, audio mix, loudness, subtitles | core | used by CI |
| 8 | [audacity/audacity](https://github.com/audacity/audacity) | Dialogue cleanup and waveform inspection | optional | manual audio finishing |
| 9 | [KDE/kdenlive](https://github.com/KDE/kdenlive) | Timeline editing and final human review | optional | choose instead of other editors |
| 10 | [mltframework/shotcut](https://github.com/mltframework/shotcut) | Timeline editing and filters | optional | alternative to Kdenlive |
| 11 | [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) | Edit assembly and keyframed titles | optional | alternative editor |
| 12 | [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | Subtitle timing and format conversion | optional | Bengali human review required |
| 13 | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Offline speech recognition | optional | benchmark Bengali accuracy |
| 14 | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Speech recognition and timestamps | optional | CPU/quantized option |
| 15 | [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | Local neural TTS runtime | experimental | Bengali model licence must be checked |
| 16 | [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | TTS framework | experimental | model terms vary |
| 17 | [AI4Bharat/Indic-TTS](https://github.com/AI4Bharat/Indic-TTS) | Indic-language TTS research | experimental | heavy setup/model terms vary |
| 18 | [DanielSWolf/rhubarb-lip-sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | Audio-to-mouth cues | experimental | English-oriented; not trusted for Bengali unreviewed |
| 19 | [morevnaproject/papagayo-ng](https://github.com/morevnaproject/papagayo-ng) | Manual phoneme/viseme timing | optional | Bengali manual timing candidate |
| 20 | [Charley3d/lip-sync](https://github.com/Charley3d/lip-sync) | Blender mouth-shape animation | optional | validate before use |
| 21 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Node-based image workflow | experimental | requires external GPU for serious generation |
| 22 | [danielgatis/rembg](https://github.com/danielgatis/rembg) | Approved asset background removal | optional | asset-prep utility |
| 23 | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | Artwork restoration/upscaling | experimental | model/data terms vary |
| 24 | [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | Thumbnail/contact-sheet generation | core | QC integration pending |
| 25 | [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | Batch image conversion and montage | optional | utility |
| 26 | [librosa/librosa](https://github.com/librosa/librosa) | Audio analysis and timing diagnostics | optional | benchmark before CI |
| 27 | [jiaaro/pydub](https://github.com/jiaaro/pydub) | Dialogue/effects clip assembly | optional | FFmpeg backend |
| 28 | [google/fonts](https://github.com/google/fonts) | Bengali typography | core | per-font licence check |
| 29 | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Motion-graphic explainers | optional | not primary character animation |
| 30 | [Zulko/moviepy](https://github.com/Zulko/moviepy) | Python clip assembly | optional | alternative orchestration; FFmpeg remains primary |

## Task-level design
1. Story & continuity: timed shot manifest, character bible, prop/background continuity and animatic before final render.
2. Movement: Blender rigs with reusable walk/turn/reach/idle cycles; anticipation, follow-through, eye-lines, hand acting, camera blocking and parallax.
3. Face & lip-sync: transcript-linked Bengali viseme cues, with manual review; Rhubarb output is only a draft.
4. Bangla voice: benchmark Mithi versions on the same test script; compare pronunciation, stress, pace, emotion and names. Model weights/voice terms are separate from code licences.
5. Subtitles: UTF-8 SRT, Bengali glyph shaping, line length, timing, safe margins and spelling review.
6. Sound: dialogue, ambience, Foley and score on separate stems; duck music under speech, measure loudness and check peaks.
7. Visual finish: painted assets, compositing, colour grade, controlled grain and continuity checks.
8. Thumbnail & metadata: one readable focal subject, high contrast, 16:9 layout and small-size readability review.
9. Final QC: validate codecs, frame rate, resolution, duration, audio, subtitles, missing assets, credits and asset licences.

## Why not install all 30?
- Blender + FFmpeg are enough to run the current CI smoke test. Other apps are desktop tools or optional model runtimes.
- Large models and ComfyUI require compute that free GitHub Actions does not guarantee.
- Some speech/lip-sync models have weak Bengali coverage or separate model/data restrictions.
- Multiple video editors are alternatives, not a stack. Pick one only if a manual finishing workflow requires it.
- The 30 entries are upstream references; only components explicitly listed as integrated in README/research notes should be considered wired into CI.