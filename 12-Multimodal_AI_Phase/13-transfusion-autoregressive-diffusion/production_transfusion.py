import logging
import random

# --- PREREQUISITES ---
# (We simulate Meta Transfusion switching between Text and Diffusion Math)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedTransfusionModel:
    """
    A single unified model that can do both Next-Token (Text) and Denoising (Images).
    """
    def generate(self, user_prompt: str):
        logging.info(f"   🧠 [TRANSFUSION MODEL]: Analyzing prompt: '{user_prompt}'")
        
        sequence = []
        
        # 1. Text Generation Mode (Discrete Tokens)
        logging.info("      Mode Switch: 📝 TEXT (Autoregressive Next-Token)")
        sequence.append("Here")
        sequence.append("is")
        sequence.append("your")
        sequence.append("picture:")
        
        # 2. Image Generation Mode (Continuous Diffusion)
        logging.info("      Mode Switch: 🎨 IMAGE (Continuous Diffusion Denoising)")
        # Simulating the Diffusion process: starting from static noise and clearing it up
        noise_level = 100
        while noise_level > 0:
            noise_level -= 50
            logging.info(f"         Denoising... (Noise remaining: {noise_level}%)")
            
        # The Diffusion process outputs a continuous image block
        sequence.append("[HIGH_RES_DIFFUSION_IMAGE_BLOCK]")
        
        # 3. Back to Text!
        logging.info("      Mode Switch: 📝 TEXT (Autoregressive Next-Token)")
        sequence.append("Hope")
        sequence.append("you")
        sequence.append("like")
        sequence.append("it.")
        
        return " ".join(sequence)

def run_transfusion_demo():
    print("\n" + "=" * 50)
    print("🚀 TRANSFUSION (AUTOREGRESSIVE + DIFFUSION)")
    print("=" * 50)
    
    model = SimulatedTransfusionModel()
    
    logging.info("▶️ [USER REQUESTING INTERLEAVED CONTENT]")
    final_output = model.generate("Please draw me a cat and explain it.")
    
    logging.info(f"\n   ✅ [FINAL OUTPUT]:\n   {final_output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Transfusion proves that you don't have to force images into discrete")
    print("integer tokens to build a unified model. You can train a single Transformer")
    print("to switch math functions on the fly. It writes text like ChatGPT (one word")
    print("at a time), and draws images like Midjourney (denoising a massive block of")
    print("continuous math), all within the exact same Neural Network layer.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-13: TRANSFUSION ===\n")
    run_transfusion_demo()
