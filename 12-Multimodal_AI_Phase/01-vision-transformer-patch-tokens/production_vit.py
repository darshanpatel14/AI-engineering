import logging

# --- PREREQUISITES ---
# (We simulate how an Image is chopped into Patches for an LLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_patch_extraction(image_width: int, image_height: int, patch_size: int):
    """
    Simulates a Vision Transformer (ViT) chopping an image into a grid of tokens.
    """
    logging.info(f"   🖼️ [INPUT IMAGE]: {image_width}x{image_height} pixels")
    logging.info(f"   🔪 [PATCH SIZE]: {patch_size}x{patch_size} pixels")
    
    # Calculate how many patches fit across and down
    # Python `//` is floor division (JS: `Math.floor(width / patch_size)`)
    grid_w = image_width // patch_size
    grid_h = image_height // patch_size
    
    total_patches = grid_w * grid_h
    logging.info(f"   🧩 [TOTAL PATCHES]: {total_patches} (Grid: {grid_w}x{grid_h})")
    
    # We simulate converting these visual patches into mathematical "Tokens"
    # JS: `const visual_tokens = new Array(total_patches).fill("Float32Array")`
    visual_tokens = [f"<Math_Vector_For_Patch_{i}>" for i in range(total_patches)]
    
    return visual_tokens

def run_vit_demo():
    print("\n" + "=" * 50)
    print("🚀 VISION TRANSFORMERS (ViT) - THE 'PIZZA SLICE' METHOD")
    print("=" * 50)
    
    # Standard ViT resolution
    w, h = 224, 224
    patch_size = 16
    
    tokens = simulate_patch_extraction(w, h, patch_size)
    
    logging.info("\n▶️ [WHAT THE LLM ACTUALLY SEES]")
    logging.info(f"   First 3 Tokens: {tokens[:3]}")
    logging.info(f"   Last 3 Tokens:  {tokens[-3:]}")
    
    logging.info("\n▶️ [COMBINING VISION AND TEXT]")
    # Because images are now just lists of Tokens, we can append text tokens to them!
    # JS: `const final_prompt = [...visual_tokens, "What", "is", "this", "?"]`
    final_prompt_length = len(tokens) + 4 # 4 text words
    logging.info(f"   We send {final_prompt_length} total tokens into the standard LLM.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("To make an LLM 'see', we don't invent new math. We just chop the image")
    print("into a grid of squares, convert those squares into Vectors (just like")
    print("we do with words), and feed them into the exact same Transformer engine.")
    print("To a modern AI, a 16x16 pixel square is literally just another word.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-01: VISION TRANSFORMERS ===\n")
    run_vit_demo()
