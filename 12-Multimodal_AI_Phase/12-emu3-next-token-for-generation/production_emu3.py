import logging
import time

# --- PREREQUISITES ---
# (We simulate Emu3 generating different modalities using ONE core function)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class UnifiedTransformer:
    """
    Simulates a model like Emu3 that only knows how to do one thing: Predict the next token.
    It doesn't know what a 'Video' or an 'Image' is. It just knows Token IDs.
    """
    def __init__(self):
        pass
        
    def predict_next_token(self, context_array: list) -> str:
        """
        The core math of the universe (Autoregressive Generation).
        JS: `context_array.push(predicted_token)`
        """
        # If the context is text, predict text tokens
        if "Write a poem" in context_array[0]:
            return "[TEXT: Roses are red]"
            
        # If the context is an image request, predict image tokens
        elif "Draw a cat" in context_array[0]:
            return "[IMG_TOKEN_7342 (Whiskers)]"
            
        # If the context is a video request, predict video frame tokens
        elif "Make a video of a car" in context_array[0]:
            return "[VIDEO_FRAME_TOKEN_104 (Tire moving)]"
            
        return "[END]"

def run_emu3_demo():
    print("\n" + "=" * 50)
    print("🚀 EMU3 (NEXT-TOKEN PREDICTION FOR EVERYTHING)")
    print("=" * 50)
    
    model = UnifiedTransformer()
    
    # 1. TEXT GENERATION
    logging.info("▶️ [TASK: TEXT GENERATION]")
    prompt_1 = ["Write a poem"]
    output = model.predict_next_token(prompt_1)
    logging.info(f"   🤖 Model output: {output}\n")
    
    # 2. IMAGE GENERATION (No Diffusion used!)
    logging.info("▶️ [TASK: IMAGE GENERATION]")
    prompt_2 = ["Draw a cat"]
    output = model.predict_next_token(prompt_2)
    logging.info(f"   🤖 Model output: {output}\n")
    
    # 3. VIDEO GENERATION (No Diffusion used!)
    logging.info("▶️ [TASK: VIDEO GENERATION]")
    prompt_3 = ["Make a video of a car"]
    output = model.predict_next_token(prompt_3)
    logging.info(f"   🤖 Model output: {output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("For years, we thought generating images required complex Diffusion math,")
    print("while text used Transformers. Emu3 proved that if you quantize images")
    print("and video into discrete tokens, a standard Transformer can generate")
    print("everything using simple Next-Token Prediction. The AI industry is")
    print("converging into a single unified architecture.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-12: EMU3 ===\n")
    run_emu3_demo()
