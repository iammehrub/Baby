# Tool research and selection notes

Research snapshot: 25 December 2026. Re-check upstream documentation, release activity and model/asset licences before each production release.

## Animation and production architecture
- **Blender** is the primary automation renderer because scenes, cameras, object animation, lighting, compositing and rendering can be scripted. It is the single render engine in the default pipeline; do not combine multiple renderers in one film without a deliberate interchange plan.
- **OpenToonz** is an optional artist-led 2D/cel animation and compositing application. It is not required on the headless GitHub Actions runner.
- **piyalbasak/2d-animation-skill** is a useful production-method reference: lock character design, create a short test render before a full episode, inspect the final render, and fix voice timing rather than hiding poor lip-sync with fast cuts. It is guidance, not a runtime dependency.
- **NurMohammadDuari/ricksclips-animation-skill** is a useful reference for measurable shot/quality gates and a mixed 3D-environment/2D-character approach. Its CC-BY-4.0 licence requires attribution if its material is reused; this studio does not copy its episode/story assets.
- **Storyboarder** remains a pre-production option. It should generate planning data, not become a second renderer.

## Bengali speech
- **Oomni/Mithi v2 Flash** currently lists Bengali among 11 languages, 10 voices and approximately 199 MB of weights, under Apache-2.0. It is a promising first candidate for a local/CPU benchmark, not a guarantee of natural Bangladeshi delivery. Audition the same script for pronunciation, stress, pacing, emotion and proper names.
- **Oomni/Mithi v1 Flash** lists Bengali, two voices and approximately 197 MB of weights under Apache-2.0. Compare it with v2 rather than assuming newer always sounds better.
- **Oomni/Mithi Tiny** is under 10 MB and lists Bengali plus on-device/browser use. It is a low-resource fallback; small size does not guarantee voice quality.
- **Mithi Edge** is another compact candidate; its model card notes possible flatter intonation and rare-name pronunciation issues.
- **AI4Bharat Indic Parler-TTS** supports Bengali but requires a larger model/dependency stack and gated model access acceptance; it is a research alternative, not the default.
- A Bangladeshi fine-tuned IndicF5 result was found with a research-only, non-commercial licence. It is excluded from public/monetized production unless the rights holder grants written permission.

## Lip-sync
- **DanielSWolf/rhubarb-lip-sync** can generate mouth cues from recordings and is useful for 2D animation. Its recognizer is English-oriented; do not trust its automatic Bengali phoneme recognition as final.
- **NickTiny/blender-rhubarb-2d-lipsync** is a Blender 2D add-on that maps Rhubarb cues to mouth-shape/time-offset animation. It still inherits the upstream recognizer's language limitations and needs a Bengali viseme review pass.
- **OpenToonz + Rhubarb** is a documented combination, but Bengali phoneme accuracy still requires manual correction.
- Production rule: approved Bengali transcript is the source of truth. Map Bengali phoneme groups to a compact viseme set, align cue timing to the approved voice track, then inspect every spoken line. Automatic cues are a draft, not a guarantee.

## Post-production
- **FFmpeg** is the deterministic final assembly/encode path. Use its audio filters for dialogue/music mixing, fades and loudness measurement; preserve a clean master before final encode.
- **Pillow** can generate contact sheets and thumbnail layouts; Bengali font shaping and small-size readability must be checked in rendered output.
- **Audacity** is an optional manual dialogue cleanup tool. Avoid adding multiple competing timeline editors to the automated core.

## What is actually integrated
- Blender + FFmpeg: connected in GitHub Actions smoke workflow.
- Toolchain registry: 30 upstream repositories listed with core/optional/experimental status.
- Episode manifest + SRT/MP4 QC: implemented in studio/episode_qc.py, with unit tests.
- Bengali TTS, Bengali viseme alignment, final character rigs, thumbnail generator and full episode rendering: research/design stage or pending implementation; do not mark these complete until tested.

## Quality policy
A repository workflow passing a technical smoke test is not evidence of professional acting, a finished story, good Bengali pronunciation or correct lip-sync. Those require a real pilot and human review.
