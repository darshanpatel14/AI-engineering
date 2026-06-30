import logging

# --- PREREQUISITES ---
# (We simulate the BLIP-2 Q-Former compression bridge)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_vit_image_encoder():
    """Simulates a Vision model outputting 256 massive patch tokens."""
    logging.info("   👁️ [ViT ENCODER]: Processing image...")
    # JS: `new Array(256).fill("Raw_Image_Patch")`
    return ["Raw_Image_Patch"] * 256 

def simulate_q_former_bridge(vit_tokens: list):
    """
    The Q-Former looks at the 256 raw patches and compresses them.
    It extracts ONLY the semantic meaning needed for text.
    """
    logging.info(f"   🌉 [Q-FORMER BRIDGE]: Receiving {len(vit_tokens)} raw tokens.")
    logging.info("   🌉 [Q-FORMER BRIDGE]: Compressing data (Extracting language semantics)...")
    
    # Compress 256 down to exactly 32 tokens.
    compressed_tokens = ["Distilled_Visual_Concept"] * 32
    return compressed_tokens

def simulate_frozen_llm(visual_tokens: list, text_prompt: str):
    """The LLM only has to process 32 visual tokens instead of 256!"""
    logging.info(f"   🧠 [FROZEN LLM]: Received {len(visual_tokens)} visual tokens + Text: '{text_prompt}'")
    return "The image contains a dog playing in a park."

def run_blip2_demo():
    print("\n" + "=" * 50)
    print("🚀 BLIP-2 (Q-FORMER COMPRESSION BRIDGE)")
    print("=" * 50)
    
    user_prompt = "Describe this image."
    
    # 1. The Heavy Vision Engine
    raw_patches = simulate_vit_image_encoder()
    
    # 2. The Bridge (Compression)
    distilled_tokens = simulate_q_former_bridge(raw_patches)
    
    # 3. The Brain (LLM)
    final_output = simulate_frozen_llm(distilled_tokens, user_prompt)
    
    logging.info(f"\n   ✅ [OUTPUT]: {final_output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLM Context Windows are expensive. You don't want to waste 1,000 tokens")
    print("just to let the LLM look at a single picture. BLIP-2 introduced the")
    print("Q-Former bridge, a tiny neural network that sits between the 'Eyes' and")
    print("the 'Brain' and compresses the visual data into just 32 highly-dense tokens.")
    print("This makes Multimodal AI fast, cheap, and capable of running on small GPUs.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-03: BLIP-2 Q-FORMER ===\n")
    run_blip2_demo()
