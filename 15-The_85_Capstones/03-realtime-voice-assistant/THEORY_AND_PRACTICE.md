# Capstone 03: Real-Time Voice Assistant

## 1. High-Level Theory: The Latency Problem
A Text-based Chatbot can afford to take 3 seconds to generate an answer. A Voice Assistant cannot. If you ask a Voice Assistant a question and it takes 3 seconds to respond, the illusion of human conversation is completely destroyed.

The standard pipeline is:
1. **ASR (Automatic Speech Recognition):** User speaks -> Audio -> Text.
2. **LLM (Large Language Model):** Text -> AI generates a response -> Text.
3. **TTS (Text-to-Speech):** Text -> Audio -> User hears response.

If you run these sequentially, the latency stacks: `1s (ASR) + 2s (LLM) + 1s (TTS) = 4 second delay`.

### The Solution: Streaming and Chunking
To make it "Real-Time", you must **stream** the output. 
As the LLM generates the very first 5 words (`"I think that the best..."`), you immediately send those 5 words to the TTS engine to start speaking. While the TTS engine is playing the audio for the first 5 words, the LLM is concurrently generating the next 5 words.

## 2. Industry Frameworks: WebRTC and WebSockets
In production, you do not use standard HTTP REST APIs for Voice Assistants. HTTP has too much overhead. You use **WebSockets** for persistent, bidirectional text streaming, or **WebRTC** for real-time audio/video streaming with zero buffering.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Interrupt Collision (Half-Duplex vs Full-Duplex)**
> What happens if the AI is speaking a long paragraph, and the user suddenly says "Wait, stop!"? 
> A poorly designed system will keep talking over the user. 
> **Production Fix:** Implement **Full-Duplex Audio** with a VAD (Voice Activity Detector). If the VAD detects the user speaking, the backend must instantly send an `ABORT` signal to the LLM generation loop and the TTS audio queue, flushing the buffers immediately.

> [!WARNING]
> **Sentence Boundary TTS Glitches**
> If you chunk your LLM stream blindly every 5 words, you might send `"I went to the"` to the TTS engine, and then `"store."` in the next chunk. The TTS engine doesn't know what the next word is, so the intonation will sound robotic and unnatural.
> **Production Fix:** You must buffer the LLM stream until you hit a natural punctuation mark (comma, period, question mark) before sending it to the TTS engine. This ensures natural prosody.

## 4. Practice Lab
The `production_voice_agent.py` file demonstrates the backend logic for streaming LLM tokens into a mock TTS queue, including the critical Punctuation Boundary logic.
