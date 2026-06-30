import logging
import time
import threading

# --- PREREQUISITES ---
# (We simulate a Pipecat/LiveKit Voice Streaming Pipeline)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class VoicePipeline:
    def __init__(self):
        self.is_user_speaking = False
        self.ai_is_speaking = False
        self.interrupt_flag = False
        
    def vad_detect_barge_in(self):
        """Simulates Voice Activity Detection (VAD) listening for interruptions."""
        time.sleep(1.5) # User interrupts 1.5 seconds into the AI talking
        logging.warning("\n   🚨 [VAD]: User is speaking! BARGE-IN DETECTED!")
        self.interrupt_flag = True
        
    def simulate_llm_to_tts_stream(self):
        """Simulates streaming chunks of audio instantly, rather than waiting."""
        self.ai_is_speaking = True
        self.interrupt_flag = False
        
        words = ["Hello,", "how", "can", "I", "help", "you", "today?"]
        
        logging.info("   🤖 [AI]: (Streaming Audio...)")
        for word in words:
            if self.interrupt_flag:
                logging.error("   🛑 [PIPELINE]: Flushing TTS buffer. AI stopped talking.")
                break
            
            # Stream a single word (simulating ultra-low latency WebRTC chunks)
            print(f"      🎵 {word}")
            time.sleep(0.5)
            
        self.ai_is_speaking = False

def run_voice_agent_demo():
    print("\n" + "=" * 50)
    print("🚀 VOICE AGENTS (STREAMING & BARGE-IN)")
    print("=" * 50)
    
    pipeline = VoicePipeline()
    
    logging.info("▶️ [SCENARIO]: AI is talking, but the user interrupts.")
    
    # Run the VAD listener in the background
    vad_thread = threading.Thread(target=pipeline.vad_detect_barge_in)
    vad_thread.start()
    
    # Run the LLM/TTS stream in the foreground
    pipeline.simulate_llm_to_tts_stream()
    
    vad_thread.join()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot build Voice Agents using standard REST APIs. You must use")
    print("WebRTC (LiveKit) and streaming frameworks (Pipecat). The LLM output must")
    print("be streamed to the TTS engine word-by-word, and the system must have")
    print("Voice Activity Detection (VAD) constantly listening so it can instantly")
    print("halt the audio stream if the user interrupts ('Barge-in').")

if __name__ == "__main__":
    print("\n=== TOPIC 14-22: VOICE AGENTS ===\n")
    run_voice_agent_demo()
