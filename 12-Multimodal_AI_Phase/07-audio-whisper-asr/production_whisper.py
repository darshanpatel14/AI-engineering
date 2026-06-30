import logging

# --- PREREQUISITES ---
# pip install torch transformers librosa soundfile datasets

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    import torch
    import librosa
    from transformers import WhisperProcessor, WhisperForConditionalGeneration
    from datasets import load_dataset
except ImportError:
    logging.error("Missing libraries! Run: pip install torch transformers librosa soundfile datasets")
    exit()

def run_whisper_demo():
    """Demonstrates Automatic Speech Recognition using OpenAI Whisper."""
    
    # ==========================================
    # ENTERPRISE COMPONENT 1: LOAD MODEL
    # ==========================================
    model_name = "openai/whisper-tiny.en" # Tiny English-only model for fast lab execution
    logging.info(f"🧠 Loading Whisper Pipeline ({model_name})...")
    
    processor = WhisperProcessor.from_pretrained(model_name)
    model = WhisperForConditionalGeneration.from_pretrained(model_name)
    model.config.forced_decoder_ids = None # Let the model decide the language
    
    # ==========================================
    # ENTERPRISE COMPONENT 2: AUDIO ACQUISITION
    # ==========================================
    logging.info("📥 Downloading sample audio file...")
    # We use a tiny dataset from huggingface to get a raw audio array
    dataset = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")
    sample = dataset[0]["audio"]
    
    raw_audio_array = sample["array"]
    original_sampling_rate = sample["sampling_rate"]
    
    logging.info(f"   Original Audio length: {len(raw_audio_array)} samples")
    logging.info(f"   Original Sample Rate: {original_sampling_rate} Hz")
    
    # ==========================================
    # ENTERPRISE COMPONENT 3: RESAMPLING & SPECTROGRAM
    # ==========================================
    # [WORST CASE MITIGATION]: Whisper STRICTLY requires 16,000 Hz.
    TARGET_RATE = 16000
    if original_sampling_rate != TARGET_RATE:
        logging.warning(f"🚨 Resampling audio from {original_sampling_rate} to {TARGET_RATE} Hz...")
        raw_audio_array = librosa.resample(
            raw_audio_array, 
            orig_sr=original_sampling_rate, 
            target_sr=TARGET_RATE
        )
    
    logging.info("🎨 Processor converting 1D audio into 2D Mel-Spectrogram...")
    # The processor computes the FFT and generates the 2D image-like tensor
    input_features = processor(
        raw_audio_array, 
        sampling_rate=TARGET_RATE, 
        return_tensors="pt"
    ).input_features
    
    logging.info(f"   Spectrogram Shape: {input_features.shape}")
    
    # ==========================================
    # ENTERPRISE COMPONENT 4: TRANSCRIPTION
    # ==========================================
    logging.info("\n🤖 Model decoding spectrogram into text...")
    
    with torch.no_grad():
        predicted_ids = model.generate(input_features)
        
    transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]
    
    print("\n" + "=" * 50)
    print("📈 WHISPER TRANSCRIPTION RESULTS")
    print("=" * 50)
    print(f"Transcription: '{transcription.strip()}'")
    print("=" * 50)

if __name__ == "__main__":
    print("\n=== TOPIC 12-07: AUDIO WHISPER ASR ===\n")
    run_whisper_demo()
