# Tool research and selection notes

Research snapshot: 25 December 2026. Re-check upstream documentation and model licences before each production release.

## Animation
- **Blender** is the primary automation choice because its scene, camera, object animation, compositing and rendering can be scripted. Its official manual describes the render → compositor → sequencer workflow. CPU rendering remains a time constraint.
- **OpenToonz** is a free/open-source 2D animation application with drawing, timeline/Xsheet, camera, effects and character tools. It is a good optional artist-led pass, but is not the default headless CI renderer.

## Bengali speech
- **Oomni/Mithi v2 Flash** lists Bengali support, 10 voices, a roughly 199 MB model and Apache-2.0 licensing. It can run on CPU, but its model card does not establish that every Bengali line will sound natural. We must audition the actual dialogue and names before choosing it for the final video.
- **Oomni/Mithi Edge** is a smaller CPU-friendly candidate (about 39 MB weights) with Bengali support and Apache-2.0. Its model card explicitly warns that intonation can be flatter and rare names may be mispronounced.
- **AI4Bharat Indic Parler-TTS** supports Bengali but requires a larger model/dependency stack and gated model access acceptance; it is a research alternative, not the default.
- A Bangladeshi fine-tuned IndicF5 result was found with a research-only, non-commercial licence. It is excluded from any public/monetized production unless the rights holder grants written permission.

## Lip sync
- English-first phoneme recognizers must not be assumed to align Bengali correctly. The studio will use a transcript-linked Bengali viseme timeline with manual correction. Automated mouth timing is an assist, not a quality guarantee.

## Post-production
- FFmpeg provides reproducible editing/encoding and the `loudnorm` filter for EBU R128 loudness normalization. Use two-pass measurement for final audio mastering where appropriate.

## Quality policy
A repository workflow passing a technical smoke test is not evidence of professional acting, a finished story, good Bengali pronunciation or correct lip-sync. Those require a real pilot and human review.
