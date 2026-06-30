import logging
import math

# --- PREREQUISITES ---
# (We simulate the Any-Resolution Patch-n-Pack algorithm)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def calculate_dynamic_patches(img_w: int, img_h: int, base_res: int = 336):
    """
    Simulates how models like LLaVA-NeXT chop a massive image into base_res chunks
    to avoid stretching or cropping.
    """
    logging.info(f"   🖼️ [USER UPLOAD]: {img_w}x{img_h} pixels")
    
    # 1. We always generate 1 "Thumbnail" of the whole image for global context
    total_chunks = 1
    logging.info("   📸 Created 1 Thumbnail (Global Context)")
    
    # 2. Calculate how many base_res chunks we need across and down
    # Python `math.ceil` rounds up to ensure we cover the whole image
    # (JS: `Math.ceil(img_w / base_res)`)
    grid_x = math.ceil(img_w / base_res)
    grid_y = math.ceil(img_h / base_res)
    
    detail_chunks = grid_x * grid_y
    total_chunks += detail_chunks
    
    logging.info(f"   🔪 Chopped into {grid_x}x{grid_y} grid ({detail_chunks} Detail Chunks)")
    
    # 3. Calculate Token Cost (Assume 1 chunk = 256 LLM tokens)
    token_cost = total_chunks * 256
    
    return total_chunks, token_cost

def run_patch_demo():
    print("\n" + "=" * 50)
    print("🚀 ANY-RESOLUTION (PATCH-N-PACK)")
    print("=" * 50)
    
    # Scenario A: Standard Square Image
    logging.info("▶️ [SCENARIO A: STANDARD IMAGE (672x672)]")
    chunks, cost = calculate_dynamic_patches(672, 672)
    logging.info(f"   💰 Total LLM Cost: {chunks} image chunks = {cost} Tokens\n")
    
    # Scenario B: Tall, Skinny Receipt
    logging.info("▶️ [SCENARIO B: TALL RECEIPT (336x2000)]")
    chunks, cost = calculate_dynamic_patches(336, 2000)
    logging.info(f"   💰 Total LLM Cost: {chunks} image chunks = {cost} Tokens\n")
    
    # Scenario C: 4K Image (The Token Trap)
    logging.info("▶️ [SCENARIO C: 4K MONITOR IMAGE (3840x2160)]")
    chunks, cost = calculate_dynamic_patches(3840, 2160)
    logging.info(f"   🚨 💰 MASSIVE COST: {chunks} image chunks = {cost} Tokens!")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Old models forced every image into a 336x336 square, destroying text")
    print("readability. Modern Any-Resolution models dynamically slice the image")
    print("into multiple native-resolution squares and feed ALL of them to the LLM.")
    print("This allows the AI to read tiny receipts perfectly, but WARNING: High-res")
    print("images will consume thousands of tokens instantly. Downscale in production!")

if __name__ == "__main__":
    print("\n=== TOPIC 12-06: ANY-RESOLUTION ===\n")
    run_patch_demo()
