# Capstone 12: Video Understanding Pipeline

## 1. High-Level Theory: LLMs Cannot "Watch" MP4s
Large Language Models, even Vision models, cannot fundamentally "watch" a video file like an `.mp4`. They only understand static images and text.
To make an AI understand a YouTube video, you must physically deconstruct the video into formats the LLM can parse.

### The Decoupling Architecture
A Production Video Pipeline runs two parallel jobs:
1. **The Audio Track:** Use `ffmpeg` to strip the `.mp3` audio from the video. Send the audio to a Speech-to-Text model (like OpenAI's Whisper) to generate a full text transcript.
2. **The Visual Track:** Use `OpenCV` to slice the video into static images. Since videos run at 30 or 60 Frames Per Second (FPS), a 10-minute video contains 36,000 frames. We cannot send 36,000 images to an LLM. We must heavily downsample, typically extracting exactly **1 Frame Per Second (1 FPS)**.

Finally, we pass both the 1-FPS Images and the Audio Transcript into a Vision-Language Model to generate a complete understanding of the video.

## 2. Industry Frameworks: OpenCV and Whisper
In Python, `cv2` (OpenCV) is the industry standard for ripping frames from video files at blazing fast speeds using C++ bindings.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Window Explosion (The 36,000 Frame Problem)**
> If an amateur engineer extracts 30 frames per second and sends 1,000 images to GPT-4o Vision, the API request will instantly fail due to exceeding the maximum payload size, or it will cost $50 for a single API call.
> **Production Fix:** You must enforce a hard limit on frame extraction. In production, we use "Keyframe Extraction" or "Scene Change Detection" algorithms. Instead of extracting 1 frame every second blindly, the algorithm only extracts a frame when the camera angle physically cuts to a new scene.

> [!WARNING]
> **Desyncing Modalities**
> If a person in the video points to a chart and says *"Look at this spike here"*, the LLM needs to know *which* frame matches the word "here". If your transcript lacks timestamps, the LLM will hallucinate the correlation.
> **Production Fix:** When querying Whisper, you must request `timestamp_granularities="word"`. You then pass the LLM a mapped JSON object: `[00:05] Transcript: "Look at this spike", Attached Frame: frame_5.jpg`.

## 4. Practice Lab
The `production_video_pipeline.py` file demonstrates how to safely extract downsampled frames using OpenCV, mock the Whisper transcript, and fuse them into a local Vision model.
