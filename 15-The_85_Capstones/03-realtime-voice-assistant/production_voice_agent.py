import logging
import time
import queue
import threading

# --- PREREQUISITES ---
# pip install langchain langchain-community
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.callbacks import BaseCallbackHandler
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: THE TTS AUDIO QUEUE
# ==========================================
# We use a Thread-Safe Queue to hold sentences. 
# While the LLM is generating Sentence 3, the Audio Engine is playing Sentence 1.
audio_queue = queue.Queue()

def mock_tts_engine():
    """
    Simulates a background process that reads sentences and "speaks" them.
    In production, this would call ElevenLabs API or a local XTTSv2 model.
    """
    logging.info("🔊 [TTS ENGINE] Background worker started...")
    while True:
        sentence = audio_queue.get()
        if sentence == "STOP_ENGINE":
            break
            
        logging.info(f"🔊 [TTS SPEAKING] -> {sentence}")
        # Simulate the time it takes to speak the audio
        time.sleep(len(sentence) * 0.05) 
        audio_queue.task_done()

# ==========================================
# ENTERPRISE COMPONENT 2: THE STREAMING HANDLER
# ==========================================
# This is where the magic happens. We intercept tokens ONE BY ONE as the LLM generates them.
class PunctuationStreamingHandler(BaseCallbackHandler):
    def __init__(self):
        self.current_buffer = ""
        # We only send text to the TTS engine when we hit these natural pauses.
        self.punctuation_marks = ['.', '?', '!', '\n'] 

    def on_llm_new_token(self, token: str, **kwargs) -> None:
        """Called every time the LLM outputs a single word/token."""
        self.current_buffer += token
        
        # [WORST CASE MITIGATION]: Sentence Boundary TTS Glitches
        # If we send half a sentence to the TTS engine, the intonation sounds awful.
        # We wait until a punctuation mark to send the chunk.
        if any(p in token for p in self.punctuation_marks):
            sentence = self.current_buffer.strip()
            if sentence:
                # Send to the background TTS worker instantly!
                audio_queue.put(sentence)
                self.current_buffer = "" # Reset buffer for the next sentence

# ==========================================
# ENTERPRISE COMPONENT 3: THE PIPELINE
# ==========================================
def run_voice_assistant(user_spoken_text: str):
    """
    Simulates the pipeline after ASR (Whisper) has converted the user's voice to text.
    """
    logging.info(f"🎤 [ASR OUTPUT] User said: '{user_spoken_text}'")
    
    # 1. Start the TTS Engine in the background
    tts_thread = threading.Thread(target=mock_tts_engine, daemon=True)
    tts_thread.start()
    
    # 2. Initialize LLM WITH STREAMING ENABLED
    stream_handler = PunctuationStreamingHandler()
    llm = ChatOllama(
        model="llama3.2:1b", 
        temperature=0.7,
        streaming=True, # CRITICAL for voice latency
        callbacks=[stream_handler]
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful voice assistant. Keep your answers conversational and concise."),
        ("human", "{input}"),
    ])
    
    chain = prompt | llm
    
    logging.info("🧠 [LLM] Generating response...")
    start_time = time.time()
    
    # Execute the chain. The stream_handler will catch tokens mid-generation!
    chain.invoke({"input": user_spoken_text})
    
    logging.info(f"\n⏱️ [TELEMETRY] Total generation time: {time.time() - start_time:.2f} seconds")
    
    # 3. Clean up
    audio_queue.put("STOP_ENGINE")
    tts_thread.join()

if __name__ == "__main__":
    print("\n--- PROJECT 03: REAL-TIME VOICE ASSISTANT PIPELINE ---")
    
    # In reality, this string came from a Microphone -> Whisper model
    transcribed_audio = "Can you explain how black holes work in just two sentences?"
    run_voice_assistant(transcribed_audio)
