# Creator reference analysis and free production workflow

**Review date:** 26 December 2026  
**Purpose:** apply lessons from Bengali story-animation channels to the Baby studio without copying stories, characters, artwork, or voices.

## Evidence boundary

The connected YouTube metadata/transcript service exposed public video details and auto-generated transcripts. Full visual playback through the browser could not be completed because the connected browser service reported insufficient credits. Therefore this is a **story, format, and disclosed-workflow analysis**, not a verified frame-by-frame visual audit of every episode. Tool names are stated only where the creator publicly disclosed them.

## Channel notes

### Bulbul Islam — @BulbulIslam-BM

The channel publishes long-form Bengali family stories and animated story episodes. Its creator description says the scripts, characters, scenes, and animation are produced by the creator; the primary voice uses the creator's own AI voice clone made with ElevenLabs. The creator's production tutorial breaks the workflow into story, voiceover, and video generation. It recommends a strong opening hook, careful script review, listening for Bengali pronunciation errors, storyboard review, fixing render mistakes, and designing the thumbnail/title after the story is complete.

**Cost finding:** the tutorial explicitly uses Claude Pro and describes ElevenLabs Pro for own-voice cloning. This is not a fully free workflow. The useful transferable lessons are the production stages and quality-review loop—not those paid subscriptions.

### Imran's Qasas — @ImransQasas

The sampled recent story, “জ্বীনের বোতলে লেখা ছিল আমার বউয়ের নাম!”, is a roughly ten-minute story built around an ordinary household object, a family misunderstanding, escalating clues, and a moral resolution. It is a useful reference for making the central mystery understandable and giving the ending a clear payoff. Publicly retrieved information did not establish which animation software the channel uses.

### আমাগো ঘর — @AmagoGhor

The sampled “বৃষ্টির রাইতে যেই রিক্সায় উঠলাম, প্যাডেল মারতেছিল আমার আব্বা” story uses a repeated rickshaw-bell sound as a clue, then connects that clue to a family reveal. The practical lesson is that one recognizable sound can carry story meaning, not merely fill silence. The available public material did not establish the channel's exact animation software.

### মনের ভূত — @MonerBhoot

The sampled “Called Three Times... Yet It’s Not Mom!” story establishes a simple supernatural rule, repeats a voice clue, changes the meaning of that rule, and builds toward a final reveal. The useful lesson is a clear rule + repeated clue + escalation + payoff. Publicly retrieved information did not establish the exact software or production stack.

## Production lessons to carry into Baby

1. **Hook first:** the first seconds should pose one clear question or show one unusual event.
2. **One memorable clue:** use a repeated sound, object, phrase, or visual detail that later changes meaning.
3. **Scene purpose:** each shot should reveal information, show a character decision, or change the emotion. Avoid filler shots.
4. **Acting and continuity:** preserve character design, clothing, proportions, screen direction, and eyelines. Include anticipation, gestures, blinks, and reactions.
5. **Sound has a job:** dialogue is foregrounded; ambience establishes place; Foley marks actions; silence creates space before a reveal.
6. **Review before export:** listen to the full Bengali voice track, inspect subtitle line breaks, check every scene cut, and correct title/thumbnail readability.

## Zero-subscription toolchain

| Production stage | Free-first option | Important constraint |
|---|---|---|
| Script and story structure | ChatGPT/Gemini free app tiers + human rewrite | Free app limits can change; do not assume unlimited usage. |
| Voiceover | Record original narration on a phone; clean/edit in Audacity | Usually the best no-subscription starting point; pronunciation and emotion still need human review. |
| Bengali TTS experiment | Oomni Mithi v2 Flash or Mithi Tiny | Bengali is listed and the model is Apache-2.0; model size, hardware, inference speed, and pronunciation quality must be tested. |
| 2D animation | OpenToonz | Official project says it is free for commercial and non-commercial use. It still takes drawing, rigging, and animation work. |
| 2D/3D and 2.5D scenes | Blender | Free/open-source, but heavier than a simple 2D workflow. |
| Editing, subtitles, transitions | Kdenlive | Free/open-source; includes subtitle and keyframe/effects workflows. |
| Audio and final encode | Audacity + FFmpeg | Use properly licensed or original music/SFX; measure voice loudness before export. |

### Recommended no-subscription route

**Story outline → Bengali script pass → shot list/storyboard → character/background asset pack → original phone-recorded voice → OpenToonz 2D acting/lip-sync → Audacity cleanup → Kdenlive edit/subtitles → FFmpeg final MP4 → human QC.**

Mithi is a candidate to benchmark, not a promise of natural Bangladeshi Bengali speech. A 199 MB model may be inconvenient on a low-resource machine; Tiny is smaller but quality must be auditioned. A free model license does not mean free unlimited compute.

GitHub Actions should run tests and lightweight previews, not be treated as unlimited GPU rendering or an unlimited AI-video service. Do not add paid APIs or commit private voice samples, tokens, or copyrighted source assets.

## Preview v3 record

- Story: “দরজার ওপাশে কে?” — an original, non-graphic suspense setup built around a clock stopped at 2:17, three knocks, a repeated voice, and a mirror reveal.
- Duration: 60 seconds.
- Output: MP4, H.264 video, AAC stereo, 1280×720 container, 15 fps output.
- Render trade-off: scene artwork was drawn at 720×405 and scaled to 1280×720; 8 fps source frames were converted to a 15 fps output by frame-rate conversion. This is a concept animatic, not native 720p frame-by-frame animation.
- Voice: local eSpeak Bengali placeholder. It is synthetic and not studio-natural.
- Sound: original generated rain/room tone, door taps, clock ticks, and a short chime.
- Quality boundary: the preview demonstrates story timing, scene changes, captions, basic character acting, and sound cues. It does **not** prove professional character rigging, natural Bengali delivery, accurate automatic Bengali lip-sync, or production-ready episode quality.

## References

- Bulbul Islam channel: https://www.youtube.com/@BulbulIslam-BM
- Bulbul Islam production tutorial: https://www.youtube.com/watch?v=oUet0G1h4ug
- Imran's Qasas: https://www.youtube.com/@ImransQasas
- আমাগো ঘর: https://www.youtube.com/@AmagoGhor
- মনের ভূত: https://www.youtube.com/@MonerBhoot
- OpenToonz: https://opentoonz.github.io/e/
- Blender: https://www.blender.org/
- Kdenlive: https://kdenlive.org/en/
- Mithi v2 Flash: https://huggingface.co/Oomni/mithi-v2-flash
- Audacity: https://www.audacityteam.org/faq/ — free, open-source audio recording and editing.

Re-check model cards, software releases, and third-party asset licenses before a public release.
