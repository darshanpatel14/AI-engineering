# Topic 22: Voice Agents (Pipecat & LiveKit)

## 1. High-Level Theory: Ultra-Low Latency
Building a Voice Agent by chaining separate APIs is a terrible idea:
`Whisper (Speech-to-Text) -> LLM (Text) -> ElevenLabs (Text-to-Speech)`.
If each step takes 1 second, the user experiences a 3-second delay. In human conversation, a 3-second delay feels like an eternity. The user will think the AI broke and start talking over it.

To build real Voice Agents, you must use **WebRTC** and **Streaming Data Pipelines**.

### How it works
1. **WebRTC:** The user's browser streams raw audio chunks to the server in real-time (not waiting for them to finish the sentence).
2. **VAD (Voice Activity Detection):** The server constantly listens for the user to stop talking (silence detection).
3. **Pipelining:** As soon as the LLM generates the first *word* of the response, it is immediately streamed to the TTS (Text-to-Speech) engine, which immediately streams the audio chunk back to the browser via WebRTC.

By streaming chunks instead of waiting for full sentences, latency drops from 3000ms to ~300ms.

## 2. Industry Standard Frameworks
- **LiveKit:** The open-source WebRTC infrastructure used by OpenAI for their Advanced Voice Mode.
- **Pipecat:** An open-source Python framework for building realtime multimodal streaming pipelines (VAD -> STT -> LLM -> TTS).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Interruption Bug (Barge-in)**
> If the AI is talking, and the user interrupts and says "Wait, stop!", a bad pipeline will keep talking because the LLM already generated the text. 
> **Production Fix:** Voice Agents MUST implement "Barge-in" (Interruption handling). If the VAD detects the user speaking while the AI is speaking, the pipeline must immediately flush (clear) the TTS audio buffer and cancel the ongoing LLM generation.

## 4. Practice Lab
The `production_voice_agents.py` file simulates a real-time streaming pipeline, demonstrating how WebRTC chunking and Barge-in mechanisms work.
