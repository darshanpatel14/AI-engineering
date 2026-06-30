# Topic 08: LLaVA OneVision (Single, Multi, Video)

## 1. High-Level Theory: The Unified Architecture
Historically, companies built three separate AIs:
1. One model for single images (Image QA).
2. One model for multiple images (Comparing two charts).
3. One model for video (Analyzing frames over time).

This is a maintenance nightmare.
**LLaVA-OneVision** unified all three tasks into a single architecture. 

### How it works:
It uses the **Any-Resolution Patch-n-Pack** technique (from Topic 06) and applies it to everything.
- **Single Image:** Chops the image into a grid of patches.
- **Multi-Image:** Chops Image A into patches, chops Image B into patches, and packs them sequentially into the LLM context.
- **Video:** A video is just a lot of images! OneVision extracts 1 frame per second (e.g., 30 frames for a 30-second video). It converts each frame into patches, and packs all 30 frames into the context window. 

Because the LLM is just looking at a massive sequence of mathematical visual tokens, it can naturally reason about time and changes between frames.

## 2. Industry Standard Frameworks
- **Qwen2-VL / LLaVA-OneVision:** The current State of the Art for unified multimodal reasoning.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Collapse (Video OOM)**
> A 1-minute video at 1 frame-per-second is 60 frames. If each frame is encoded at high resolution (1000 tokens), that is 60,000 tokens. This will instantly cause an Out-Of-Memory (OOM) error on standard consumer GPUs.
> **Production Fix:** You must dynamically adjust the resolution of video frames. For video, downsample the frames aggressively. The LLM needs temporal context (how things move), not 4K pixel perfection on every single frame.

## 4. Practice Lab
The `production_onevision.py` file demonstrates how the exact same architecture processes Single Images, Multiple Images, and Videos by manipulating arrays of tokens.
