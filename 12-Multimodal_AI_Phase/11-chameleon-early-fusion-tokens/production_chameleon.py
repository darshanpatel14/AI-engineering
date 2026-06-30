import logging
import random

# --- PREREQUISITES ---
# (We simulate Meta Chameleon's Unified Discrete Vocabulary)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedUnifiedTokenizer:
    """
    Simulates a tokenizer where words and image patches share the exact same ID space.
    """
    def __init__(self):
        # Tokens 0-100 are Text. Tokens 101-200 are Image Patches.
        self.vocab = {
            "Here": 1, "is": 2, "a": 3, "dog": 4, ".": 5,
            "<IMG_PATCH_FUR>": 101, "<IMG_PATCH_EYE>": 102, "<IMG_PATCH_NOSE>": 103
        }
        
    def decode(self, token_id: int) -> str:
        for text, tid in self.vocab.items():
            if tid == token_id:
                return text
        return "<UNKNOWN>"

def simulate_chameleon_generation(tokenizer: SimulatedUnifiedTokenizer):
    """
    Because vision and text share the same vocabulary, the model just predicts
    the next token ID. It doesn't care if it's drawing or typing.
    """
    logging.info("   🧠 [CHAMELEON MODEL]: Predicting the next sequence of tokens...")
    
    # The model decides to output: "Here is a dog." followed by drawing a picture of a dog.
    # Notice it is just a single array of integers! (JS: `const output = [1, 2, 3, 4, 5, 101, 102, 103]`)
    generated_token_ids = [1, 2, 3, 4, 5, 101, 102, 103]
    
    logging.info(f"      Raw Output Array: {generated_token_ids}")
    
    # We decode the integers back into reality
    decoded_output = []
    for tid in generated_token_ids:
        decoded = tokenizer.decode(tid)
        if tid > 100:
            decoded_output.append(f"🎨[DRAWING: {decoded}]")
        else:
            decoded_output.append(decoded)
            
    return " ".join(decoded_output)

def run_chameleon_demo():
    print("\n" + "=" * 50)
    print("🚀 CHAMELEON (UNIFIED VOCABULARY)")
    print("=" * 50)
    
    tokenizer = SimulatedUnifiedTokenizer()
    
    # Standard LLMs call external APIs (like DALL-E) to draw.
    # Chameleon just predicts image tokens natively.
    logging.info("▶️ [USER PROMPT]: Please show me a dog.")
    
    final_result = simulate_chameleon_generation(tokenizer)
    
    logging.info(f"\n   ✅ [FINAL RENDERED OUTPUT]:\n   {final_result}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Meta Chameleon proves that if you map images to discrete integer IDs")
    print("(just like we do with words), a standard Transformer can natively")
    print("learn to read and draw images without any special architectural hacks.")
    print("It treats 'drawing a picture' exactly the same as 'typing a sentence'.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-11: CHAMELEON ===\n")
    run_chameleon_demo()
