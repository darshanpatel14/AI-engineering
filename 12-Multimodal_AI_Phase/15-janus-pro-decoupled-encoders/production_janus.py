import logging

# --- PREREQUISITES ---
# (We simulate the Janus-Pro Decoupled Encoder Architecture)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedJanusPro:
    def __init__(self):
        # We load two distinct vision modules into memory.
        self.understanding_encoder = "SigLIP (Semantic Genius)"
        self.generation_tokenizer = "VQ-VAE (Pixel Artist)"
        self.brain = "DeepSeek LLM"
        
    def process_request(self, task_type: str, data: str):
        """
        The central LLM routes the task to the specialized vision module.
        """
        logging.info(f"   🧠 [JANUS BRAIN]: Received '{task_type}' task.")
        
        if task_type == "READ_IMAGE":
            # We use the Understanding Encoder to parse the image
            logging.info(f"      🔄 Routing to {self.understanding_encoder}...")
            parsed_semantics = f"Extracted semantic meaning: 'A dog in a park'."
            
            # The Brain generates text based on those semantics
            return f"Answer: {parsed_semantics}"
            
        elif task_type == "DRAW_IMAGE":
            # The brain generates a plan, then routes to the Generation Tokenizer
            logging.info(f"      🧠 Brain says: 'I need to draw {data}.'")
            logging.info(f"      🔄 Routing to {self.generation_tokenizer}...")
            
            drawn_pixels = f"[HIGH_RES_PIXELS_OF_{data.upper()}]"
            return f"Generated Image: {drawn_pixels}"

def run_janus_demo():
    print("\n" + "=" * 50)
    print("🚀 JANUS-PRO (DECOUPLED ENCODERS)")
    print("=" * 50)
    
    janus = SimulatedJanusPro()
    
    logging.info("▶️ [SCENARIO A: VISUAL QUESTION ANSWERING]")
    output_a = janus.process_request("READ_IMAGE", "IMG_001.jpg")
    logging.info(f"   ✅ {output_a}\n")
    
    logging.info("▶️ [SCENARIO B: IMAGE GENERATION]")
    output_b = janus.process_request("DRAW_IMAGE", "a futuristic city")
    logging.info(f"   ✅ {output_b}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Forcing one neural network to be a genius at reading (semantics) AND a")
    print("genius at drawing (pixels) creates a bottleneck. Janus-Pro proved that")
    print("by splitting the 'Eyes' into two separate modules (one for reading, one")
    print("for drawing) and plugging them both into the same LLM Brain, you get")
    print("state-of-the-art performance in both tasks without architectural compromises.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-15: JANUS-PRO ===\n")
    run_janus_demo()
