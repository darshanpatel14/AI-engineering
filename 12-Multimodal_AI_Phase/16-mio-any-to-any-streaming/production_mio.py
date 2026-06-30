import logging
import time

# --- PREREQUISITES ---
# (We simulate Full-Duplex Speech-to-Speech AI streaming like Moshi/GPT-4o)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_full_duplex_stream():
    """
    Simulates the AI speaking and listening AT THE SAME TIME.
    """
    ai_sentence = ["I", "am", "so", "excited", "to", "tell", "you", "about", "quantum", "physics."]
    
    logging.info("   🎙️ [AI IS SPEAKING]:")
    
    for i, word in enumerate(ai_sentence):
        # The AI outputs a word
        print(f"      AI: {word}")
        time.sleep(0.5) # Simulate 500ms audio generation
        
        # AT THE SAME TIME, it is listening to the user stream!
        if i == 4: # Mid-sentence!
            logging.info("\n   🗣️ [USER INTERRUPTS!]: 'Wait, actually talk about space instead.'")
            
            # The AI doesn't crash or restart. It pivots instantly!
            logging.info("   🧠 [AI ADJUSTS ON THE FLY]")
            
            # Update the remaining sentence stream
            ai_sentence = ai_sentence[:i+1] + ["Oh,", "sure!", "Space", "is", "amazing.", "Black", "holes..."]
            
        if i >= len(ai_sentence) - 1:
            break

def run_mio_demo():
    print("\n" + "=" * 50)
    print("🚀 MIO / MOSHI (FULL-DUPLEX STREAMING)")
    print("=" * 50)
    
    logging.info("▶️ [INITIATING WEB-RTC AUDIO STREAM]")
    simulate_full_duplex_stream()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Standard AI Voice apps use 3 separate models: Whisper (Audio->Text),")
    print("GPT-4 (Text->Text), and TTS (Text->Audio). This creates 3 seconds of lag.")
    print("Any-to-Any models like Moshi process Audio->Audio directly, and stream")
    print("in Full-Duplex (Listening and Speaking simultaneously). This allows for")
    print("real-time interruptions and conversational pacing that feels 100% human.")
    print("However, you must use WebRTC to handle the network routing.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-16: ANY-TO-ANY STREAMING ===\n")
    run_mio_demo()
