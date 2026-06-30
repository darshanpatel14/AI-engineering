# Topic 09: Qwen-VL Family & Dynamic FPS

## 1. High-Level Theory: Smart Video Parsing
As we learned in Topic 08 (LLaVA OneVision), passing raw video to an LLM is a token nightmare. A 60-second video at 30 Frames Per Second (FPS) is 1,800 frames. If you pass 1,800 frames to an LLM, your GPU will crash instantly.

**Qwen-VL (Qwen2-VL)** solved this using **Dynamic FPS (Frames Per Second)** and Temporal Sub-sampling.
Instead of extracting 1 frame every second statically, the model looks at the video intelligently:
- If a video shows a guy sleeping for 30 seconds, it might only extract 2 frames total (because nothing changed).
- If a video shows a high-speed car chase for 5 seconds, it might extract 15 frames (because things are changing rapidly).

### Why this matters
By dynamically choosing *which* frames to extract based on visual motion, Qwen-VL can compress a 3-minute video down to just 60 highly-relevant frames. This saves massive amounts of tokens and allows the model to analyze extremely long videos (20+ minutes) without crashing.

## 2. Industry Standard Frameworks
- **Qwen2-VL (Alibaba Cloud):** The open-source king of Video-Language Models.
- **FFmpeg:** The standard underlying C++ library used to physically extract frames from mp4 files before passing them to the AI.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Audio Blindspot**
> A massive trap in Video AI is forgetting that Videos have *audio*. Qwen2-VL only looks at the visual frames. If a user uploads a video of a politician giving a speech and asks: "What is he saying?", Qwen-VL will fail completely because it cannot hear the speech.
> **Production Fix:** You must run the video through an audio-transcription model (like OpenAI Whisper) in parallel, and inject that text transcript into the prompt alongside the visual frames.

## 4. Practice Lab
The `production_qwen_vl.py` file simulates the Dynamic FPS algorithm, showing how a system can save tokens by ignoring redundant frames in a video.
