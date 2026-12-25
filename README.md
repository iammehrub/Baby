# Bangla Animation Studio

**A free-first, quality-gated production workspace for original Bengali 2D/2.5D animated mystery and suspense stories.**

This repository was previously a kids-channel planning project. It is being repurposed as the **Bangla Animation Studio** at the owner's request. The GitHub repository slug remains `Baby` for now; the studio identity and pipeline live here. No old project files are silently deleted.

## Production goal

Create original Bengali animated stories with recurring characters, cinematic staging and a polished soundscape. The first planned story is the Japanese school-bathroom legend that follows a Japanese woman to Bangladesh. Keep suspense atmospheric and non-graphic.

## Studio pipeline

1. **Story room** — premise, hook, escalation, character motivation, twist, payoff, Bengali dialogue and scene-by-scene timing.
2. **Visual bible** — character turnaround, proportions, costume/colour locks, expression sheets, prop library, background bible and continuity notes.
3. **Storyboard & animatic** — shot sizes, camera angles, screen direction, staging, timing, transitions and scratch dialogue before expensive animation.
4. **Animation** — Blender-based 2.5D scenes, reusable rigs, key poses, walk cycles, facial expressions, hand gestures, eye-lines, secondary motion and camera movement. OpenToonz remains an optional hand-drawn finishing tool.
5. **Bengali performance** — Mithi Bengali TTS is the first CPU-friendly candidate; human voice recording remains the quality fallback. Model voice naturalness and pronunciation must be auditioned before approval.
6. **Dialogue animation** — transcript-linked viseme timing, mouth-shape library and manual correction. English-first phoneme recognizers are not assumed to work accurately for Bengali.
7. **Cinematic sound** — room tone, location ambience, Foley, designed suspense cues, restrained score, dialogue ducking, fades and loudness/peak checks.
8. **Post-production** — layered parallax, lighting, colour grade, depth of field where useful, motion blur where safe, subtitles, title cards, transitions and end credits.
9. **Quality gates** — visual continuity, motion, frame flicker, subtitle timing, audio clarity, clipping, render integrity, asset licensing and final human review.

## Current implementation status

- [x] Repository inspected and repurposing documented.
- [x] Free-first tool research documented.
- [x] Automated Blender/FFmpeg smoke-test workflow added.
- [ ] Bengali TTS audition and pronunciation review.
- [ ] Bengali viseme timing validated against real dialogue.
- [ ] Full story pilot rendered and human-reviewed.
- [ ] Final export profile approved.

A successful smoke test proves that the render and post-production path works. It does **not** prove that a finished story, natural Bengali acting, accurate lip-sync or professional character animation is ready.

## Free-first tool choices

| Stage | Candidate | Reason / limitation |
|---|---|---|
| Main animation | Blender | Scriptable camera, keyframes, compositing and headless rendering; CPU rendering can be slow. |
| Hand-drawn finishing | OpenToonz | Free/open-source 2D animation; best used when a hand-drawn pass is actually needed. |
| Bengali TTS | Mithi v2 Flash / Mithi Edge | Bengali support, Apache-2.0, CPU option; audition required because compact TTS can sound flat. |
| Dialogue timing | Transcript + Bengali viseme map + manual correction | Avoids trusting English-only phoneme recognition for Bengali. |
| Edit / audio mastering | FFmpeg | Reproducible encode, audio mix, loudness normalization and subtitle burn-in. |
| Planning | JSON scene/asset manifests | Keeps character, prop, shot and licence continuity traceable. |

No paid API is configured. Free GitHub Actions runners are CPU runners, not an unlimited GPU farm. Large AI video generation is not assumed to be free.

## Run the smoke test

GitHub → Actions → **Bangla Animation Studio — Render Smoke Test** → Run workflow.

The test renders a short original 2.5D corridor scene, adds a generated ambience test track, validates MP4 metadata and uploads the result as a workflow artifact. It does not use a finished story or a generated Bengali voice.

## Security and rights

- Never commit API keys, OAuth tokens, private voice samples or personal data.
- Record source URL, creator, licence, attribution and permitted use for every external asset.
- Use only original or properly licensed music, sound effects, fonts and visual assets.
- Do not clone a real person's voice without explicit permission.
- Human review is required before any public upload.
