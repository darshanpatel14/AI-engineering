import logging

# --- PREREQUISITES ---
# (We simulate the difference between pure transcription and native audio understanding)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_generation_1_whisper(audio_wave: dict):
    """
    Simulates Whisper. It ONLY extracts text. It drops all emotion.
    """
    logging.info("   ▶️ [PIPELINE: GEN 1 (Whisper)]")
    
    # It extracts the words but ignores the 'tone' field completely.
    transcription = audio_wave["words"]
    
    # The LLM only sees the text
    logging.info(f"      LLM Received: '{transcription}'")
    
    if "great" in transcription.lower():
        return "Sentiment: POSITIVE 😊"
    return "Sentiment: NEUTRAL 😐"

def simulate_generation_2_audio_llm(audio_wave: dict):
    """
    Simulates Audio-Flamingo (AF3) or GPT-4o. It processes the RAW wave.
    """
    logging.info("   ▶️ [PIPELINE: GEN 2 (AudioLLM)]")
    
    # The LLM processes the words AND the tone simultaneously
    logging.info(f"      LLM Received: [Words: '{audio_wave['words']}'] + [Tone: {audio_wave['tone']}]")
    
    if "great" in audio_wave["words"].lower() and audio_wave["tone"] == "Sarcastic":
        return "Sentiment: NEGATIVE (User is being sarcastic) 😠"
    return "Sentiment: POSITIVE 😊"

def run_audio_demo():
    print("\n" + "=" * 50)
    print("🚀 AUDIO-LANGUAGE (WHISPER vs NATIVE AUDIO)")
    print("=" * 50)
    
    # A customer is very angry, but the literal words are positive.
    sarcastic_audio = {
        "words": "Oh, great. That is just wonderful.",
        "tone": "Sarcastic"
    }
    
    # Scenario A: The Old Way
    gen1_result = simulate_generation_1_whisper(sarcastic_audio)
    logging.info(f"   🤖 [AI OUTPUT]: {gen1_result} (FAILED!)\n")
    
    # Scenario B: The New Way
    gen2_result = simulate_generation_2_audio_llm(sarcastic_audio)
    logging.info(f"   🤖 [AI OUTPUT]: {gen2_result} (CORRECT!)")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Speech-to-Text APIs (like Whisper or Google Speech) strip away 50% of")
    print("human communication: tone, pacing, hesitation, and emotion. If you are")
    print("building an AI therapist, sales coach, or customer service bot, do not")
    print("use Whisper. You must use a native Audio-Language model that feeds the")
    print("actual sound wave math directly into the LLM so it can hear emotion.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-19: AUDIO LANGUAGE ===\n")
    run_audio_demo()
