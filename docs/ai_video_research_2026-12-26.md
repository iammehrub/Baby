# AI video generation research for Baby
**Research snapshot:** 26 December 2026  
**Status:** research candidates only; none is wired into production until a real benchmark passes.

## Decision

The previous Baby preview path must not be used as a finished-video renderer. It produced 720×405 artwork, authored motion at 8 fps, duplicated frames to reach 15 fps, and used an eSpeak placeholder voice. That explains weak motion and chopped/unnatural narration. Keep that path only for timing tests.

A better free-first architecture is hybrid:
- Reference-conditioned AI video for selected cinematic shots.
- Reusable 2D character rigs for recurring characters, dialogue and repeatable movement.
- A separate Bengali voice benchmark and complete-track audio QC.
- Blender/FFmpeg for predictable scene assembly, sound mix and export.

No dependable free cloud service was found that guarantees unlimited high-quality AI video generation. Free demos are for short tests; long episodes require significant GPU compute.

## Video-generation candidates

### LTX-2.5 — first quality benchmark
- Code: https://github.com/Lightricks/LTX-2
- Weights: https://huggingface.co/Lightricks/LTX-2.5
- Requirements: https://docs.ltx.io/open-source-model/getting-started/system-requirements/
- Text/image-to-video, synchronized audio/video and multi-shot workflows.
- Official requirements: at least 32 GB NVIDIA VRAM, 32 GB system RAM and 100 GB storage; A100 80 GB/H100 recommended. Not suitable for the current low-spec laptop.
- Code is Apache-2.0, but weights use a separate LTX-2.x Community License. Check that licence before publishing; weights are not Apache-licensed.
- Hosted test: https://huggingface.co/spaces/kotices/LTX-2.5-demo
- Use the hosted Space for a short pilot only; uptime, GPU queue and quota are not guaranteed.

### Wan 2.2 TI2V-5B — second video benchmark
- Official code: https://github.com/Wan-Video/Wan2.2
- TI2V-5B supports text/image-to-video up to 720p at 24 fps. Official 720p example recommends at least 24 GB VRAM.
- Wan2.2 model weights are Apache-2.0 according to model cards.
- Official project announced a public TI2V-5B Hugging Face Space: https://huggingface.co/spaces/Wan-AI/Wan-2.2-5B. Check current availability before use.
- More practical than 14B/22B models, but still not a low-spec laptop model.

### Wan 2.2 Animate-14B — reference-driven character animation
- Included in https://github.com/Wan-Video/Wan2.2
- Transfers body/face motion from a driving video to a character reference image; supports animation/replacement modes.
- Large model; experimental until a suitable hosted GPU is available and a test passes.

### SCAIL-2 — controlled character animation
- Repo: https://github.com/zai-org/SCAIL-2
- Apache-2.0 repository; check exact model, dataset and asset terms separately.
- Uses reference image(s) plus a driving video for controlled character motion. Multi-reference views can help preserve clothing, face and appearance.
- Model/inference and ComfyUI integration released in 2026; a MotionPair-60K dataset subset was posted 20 Dec 2026.
- Requires pose preprocessing and a large-model inference stack; no simple low-spec minimum is documented in the main README. Research-only until benchmarked.

### WanGP — local model launcher
- Official repo: https://github.com/deepbeepmeep/WanGP
- Supports several video/image/audio models, quantized checkpoints, queues, upscaling and frame interpolation.
- Project reports that selected workflows can run at low VRAM, but this is not true for every model or quality setting. It still needs the user's own GPU, model downloads and storage.
- Not the primary option for a laptop that already hangs. Do not assume a 4 GB card can run LTX-2.5 or Wan TI2V-5B at recommended settings.

## Consistent character animation

### OpenBone — strongest practical 2D character lane
- Repo: https://github.com/UXCentury/open-bone
- Docs: https://openbone.io/
- MIT-licensed skeletal 2D animation: bones, weighted meshes, inverse kinematics, constraints, facial/lip-sync controls, sound and video export.
- An agent/MCP workflow can edit and animate the project.
- This is not prompt-to-video. Its strength is reusing the same rig, clothes, proportions, face and mouth shapes across multiple scenes.
- Use for recurring dialogue, walking, idle, reactions and predictable character acting; reserve AI video for selected cinematic shots.

## Free hosted GPU / websites

### Hugging Face Spaces / ZeroGPU
- Docs: https://huggingface.co/docs/hub/spaces-zerogpu
- Current free logged-in quota documented as 5 GPU minutes/day; unauthenticated access is 2 minutes/day. xlarge hardware consumes quota faster.
- Public Spaces can queue, pause, fail or change models. Suitable for a short proof-of-concept, not an unlimited episode renderer.

### Wan2.Video
- https://wan2.video/
- Browser access to public Wan/LTX demos via third-party GPU queues. Queue and usage limits apply; not an official guaranteed production API. Use for manual short tests, not Baby's core dependency.

### Kaggle Notebooks
- Official guide: https://www.kaggle.com/docs/efficient-gpu-usage
- Free NVIDIA P100 GPU availability and weekly usage quota are documented, subject to demand/account status.
- P100 memory is below the official recommended VRAM for LTX-2.5 and Wan TI2V-5B at 720p. It may still be useful for smaller/quantized experiments, not guaranteed premium video generation.

### ModelScope
- Public announcement: https://modelscope.ai/posts/434366
- Advertises free daily API calls and image/video generation resources. Exact applicable video quota and model availability were not confirmed from public details; experimental until tested.

## Bengali voice and chopped-audio fix

### Mithi v2 Flash — first TTS benchmark
- Model: https://huggingface.co/Oomni/mithi-v2-flash
- About 99M parameters / 199 MB; Bengali among supported languages; 10 voices; 24 kHz mono; Apache-2.0; CPU inference supported.
- First low-resource candidate to audition, but CPU performance and Bangladeshi pronunciation/emotion must be tested on the actual machine.

### Chatterbox Bangla / Kothon'52 — second TTS benchmark
- Model: https://huggingface.co/BosonLab/chatterbox-bangla
- Desktop app: https://github.com/webmechanicx/kothon-52-bangla-tts
- Bengali fine-tune with reference voice support; model card lists MIT, but verify base model, dataset and voice rights. Heavier setup than Mithi.

### Mandatory audio rules
- Generate a complete paragraph or speaker turn per audio chunk—not one file per word or short fragment.
- Preserve punctuation, natural pauses and sentence endings.
- Join chunks with room tone/short silence and gentle crossfades; never cut a phoneme or consonant.
- If a line is wrong, regenerate the whole speaker turn.
- Listen to the full merged audio before animation. QC clipping, start/end cuts, loudness variation, silence and pronunciation.
- Keep dialogue, ambience, Foley and music on separate stems; duck music below dialogue.

## Baby implementation plan

1. Build a benchmark harness: same 5–8 second shot, same reference character, same action prompt.
2. Test LTX-2.5 hosted demo and Wan2.2 TI2V-5B Space; record queue time, usable output, identity consistency, motion quality and availability.
3. Test OpenBone with one recurring character: idle, walk, turn, hand gesture, facial expressions and mouth shapes.
4. Generate the same 20–30 second Bengali dialogue with Mithi and Chatterbox; compare pronunciation, emotional delivery and continuous audio.
5. Only promote a candidate when an actual file is generated, visually inspected and audio-listened.
6. Keep Blender/FFmpeg for deterministic staging and final edit; GitHub Actions only for tests, not GPU inference.
7. Reject output with character drift, frozen/duplicated motion, cut audio, wrong lip-sync, poor subtitles or mismatched scene timing.

## Limitations

- This is a broad scan of relevant public projects and services, not a literal audit of every website on the internet.
- Open-source model weights do not supply free compute.
- Free hosted demos have queues, daily quotas and uncertain uptime.
- A full 8–10 minute high-quality episode cannot honestly be promised as reliably free and unlimited.
- No API keys, passwords or secrets belong in the repository.
- Do not mark any model as integrated until a live benchmark is actually completed.
