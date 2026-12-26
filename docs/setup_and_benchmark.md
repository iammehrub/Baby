# Baby setup and model benchmark

## What is actually integrated in this repository

- OpenBone: project dependencies, MCP configuration, repeatable character-rig generator, CLI validation and a CI smoke workflow.
- Mithi v2 Flash: local Bengali TTS runner and isolated dependency file. Model weights must be downloaded separately.
- ComfyUI: local API-format workflow runner that queues a workflow, polls its history, and downloads generated clips. It has no cloud API key and does not pay for an external generation service.
- Audio QC: checks WAV duration, clipping, loudness, and edge silence. Human listening is still mandatory.
- Model preflight: checks local Node.js, NVIDIA VRAM and free storage before downloading large models.

The image/video models are not included in Git because weights are very large and each has separate licence terms. No model is marked as downloaded or fully integrated until it runs on the target machine.

## One-time setup (Windows)

1. Install Node.js 20 or newer.
2. Open PowerShell in the repository root.
3. Run:

    powershell -ExecutionPolicy Bypass -File scripts/setup_free_stack.ps1

This installs the OpenBone packages, creates the sample reusable character rig, and validates it.

The rig source is scripts/create_openbone_character.mjs; its output is examples/character/baby_hero.obone.

Useful commands:

- npm run character:build
- npm run character:validate
- npm run character:render
- python studio/model_preflight.py

The .mcp.json file starts the OpenBone MCP server with the Baby Hero project. It requires Node.js 20+. OpenBone's server can read and write files available to the current user; only enable it in this trusted repository/workspace.

## Bengali TTS (optional)

Mithi v2 Flash is a small open model (99.1M parameters, about 199 MB) that lists Bengali among 11 languages and supports CPU inference. Its model card states that it may mispronounce rare names and that long text is processed sentence-by-sentence, so listen to every generated turn.

Run the optional dependency/model setup:

    powershell -ExecutionPolicy Bypass -File scripts/setup_free_stack.ps1 -InstallMithi

Then create examples/dialogue.txt in UTF-8 and run:

    python scripts/mithi_tts.py --text-file examples/dialogue.txt --out output/voice/dialogue.wav --voice anirban --device cpu --threads 4

Run:

    python studio/audio_qc.py output/voice/dialogue.wav

Generate each character's full paragraph or speaker turn, not a file for every word. Keep dialogue, ambience, Foley and music on separate tracks. Do not strip every pause; fix only pauses that genuinely interrupt a sentence. Listen to the entire joined track before animation.

## Local AI image/video generation with ComfyUI

ComfyUI itself and model weights must be installed on a machine with suitable hardware. Start ComfyUI and open its API-format workflow export.

For LTX-2.5, the official ComfyUI guide requires a CUDA GPU with 32 GB+ VRAM, 100 GB+ free disk, Python 3.12+, and the LTXVideo node pack. The official templates include text-to-video and image-to-video workflows. This is not a realistic fit for a low-spec laptop.

For Wan 2.2 TI2V-5B, the official 720p example recommends at least 24 GB VRAM. Do not try to download multi-dozen-GB weights before running the preflight and checking available disk/RAM.

ComfyUI workflow preparation:

1. Install the model's ComfyUI custom nodes and weights according to that model's official repository/docs.
2. Load the official template in ComfyUI.
3. Export an API-format workflow JSON.
4. In the prompt text field, replace the actual prompt with the literal token __BABY_PROMPT__.
5. For image-to-video, set the Load Image node filename to __BABY_IMAGE__.
6. Optional: use __BABY_SEED__ in the seed field.
7. Save the API workflow JSON outside any secrets directory.
8. Start ComfyUI locally, then run:

    python studio/comfyui_adapter.py --workflow workflows/ltx_i2v_api.json --prompt "A slow cinematic camera push toward the same character, subtle breathing and eye movement" --input-image examples/character/reference.png

Use --input-image only when the workflow has an Image Loader node. For text-to-video, omit it. Workflow node names and inputs vary by model; the adapter does not invent or configure missing model nodes.

ComfyUI local default address: http://127.0.0.1:8188. This adapter only connects to your local server; it does not call a paid cloud API.

## Free compute and honest constraints

- OpenBone is a local 2D rig/animation engine; it is not an AI cinematic text-to-video generator.
- Mithi is local CPU/GPU text-to-speech; inference speed depends on hardware.
- LTX-2.5 and Wan 2.2 are large models. Open weights do not provide free GPU time.
- Hugging Face Spaces and other shared demos have queues/quotas and are suitable only for small experiments.
- GitHub Actions runs the OpenBone/logic smoke tests only. It is not used for large video-model inference.
- Do not commit models/, ComfyUI model weights, generated audio/video, private samples, or credentials.
- Do not publish an episode solely because the automated checks pass. Watch each scene, listen to all dialogue, verify Bengali spelling and check asset/model licences.
