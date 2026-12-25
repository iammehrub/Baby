# Bangla Animation Studio — Production Roadmap

## Phase 0 — Reuse the existing repository
The existing `iammehrub/Baby` repository is retained and repurposed. Existing files remain in history. The old kids-channel workflow is replaced by a manual/push-triggered animation smoke test; no automatic publishing schedule remains.

## Phase 1 — Reproducible render foundation
- Blender headless scene creation and frame rendering.
- FFmpeg encode and audio mux.
- Automated checks for codec, frame size, frame rate, duration and audio stream.
- Save the smoke-test MP4 as a GitHub Actions artifact.

## Phase 2 — Story and visual development
- One-page story premise, hook and ending reveal.
- Character bible: front/side/three-quarter views, silhouette, scale, costume, palette and expression sheet.
- Location bible: school corridor, bathroom, Bangladesh home and transitional spaces.
- Shot list with lens/framing, camera movement, screen direction, lighting and timing.
- Animatic review before full animation.

## Phase 3 — Bengali dialogue
- Audition Mithi v2 Flash voices in Bengali; compare pronunciation of names, colloquial dialogue, pauses and emotional range.
- If the compact model sounds flat, use recorded human dialogue rather than forcing it.
- Maintain a pronunciation dictionary for names and Japanese/Bengali words.
- Store line IDs, speaker IDs, text, audio path and reviewed timestamps.
- Build Bengali viseme timing from the reviewed transcript/audio; manually correct ambiguous syllables.

## Phase 4 — Character animation and cinematic craft
- Reusable character rigs with head, torso, arms, hands, legs and facial controls.
- Key poses, anticipation, follow-through, easing, weight shifts, walk cycles and secondary motion.
- Eye-line, blinking, expression changes, hand acting and interaction with props.
- Camera language: establishing wides, over-shoulder shots, inserts, reaction close-ups, controlled push-ins and motivated cuts.
- Multi-plane backgrounds and parallax; consistent perspective and screen direction.
- Lighting continuity, colour scripts, practical light sources, fog/dust only where motivated.

## Phase 5 — Sound and post
- Dialogue cleanup, room tone, location ambience, Foley, transitions and original/licensed score.
- Dialogue-first mix; duck ambience/music under speech.
- FFmpeg loudness and true-peak checks; no clipping or unintelligible dialogue.
- Bengali subtitles with correct line breaks, timing and safe margins.
- Colour grade, title cards, credits, thumbnail still and final encode.

## Phase 6 — Release gate
- Visual review for character/prop/background continuity, motion glitches, flicker and awkward holds.
- Audio review for pronunciation, performance, volume balance, clipping and cue timing.
- Subtitle review and asset-rights audit.
- Human approval before any upload. Upload integration remains disabled.

## Honest free-tier limits
GitHub Actions standard runners are CPU-based and time-limited. They can run smoke tests and modest renders, but are not a free unlimited AI video/GPU service. AI model weights may be free while compute is not. No service is considered integrated until a real end-to-end test passes.
