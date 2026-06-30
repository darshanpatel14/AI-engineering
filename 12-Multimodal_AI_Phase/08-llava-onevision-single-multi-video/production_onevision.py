import logging

# --- PREREQUISITES ---
# (We simulate the Unified LLaVA-OneVision architecture processing images and video)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_image_encoder(source: str, is_high_res: bool = True):
    """
    Simulates converting an image into tokens.
    High-res images use 1000 tokens. Low-res (for video) use 100 tokens.
    """
    token_count = 1000 if is_high_res else 100
    logging.info(f"   🖼️ [ENCODER]: Encoded {source} into {token_count} visual tokens.")
    return token_count

def run_onevision_demo():
    print("\n" + "=" * 50)
    print("🚀 LLaVA-ONEVISION (UNIFIED MULTIMODAL)")
    print("=" * 50)
    
    max_context_window = 16000 # Max tokens the LLM can hold
    
    logging.info("▶️ [SCENARIO A: SINGLE IMAGE]")
    tokens = simulate_image_encoder("Chart_A.png", is_high_res=True)
    logging.info(f"   ✅ Success: Passed {tokens} tokens to LLM (Limit: {max_context_window})")
    
    logging.info("\n▶️ [SCENARIO B: MULTI-IMAGE (COMPARISON)]")
    tokens_a = simulate_image_encoder("Chart_A.png", is_high_res=True)
    tokens_b = simulate_image_encoder("Chart_B.png", is_high_res=True)
    total = tokens_a + tokens_b
    logging.info(f"   ✅ Success: Passed {total} tokens to LLM to compare charts.")
    
    logging.info("\n▶️ [SCENARIO C: VIDEO (30 SECONDS)]")
    # A 30s video at 1 FPS = 30 frames. 
    # If we used high-res, 30 * 1000 = 30,000 tokens! That would crash the LLM.
    # We must downsample video frames to low-res.
    video_frames = 30
    total_video_tokens = 0
    for i in range(video_frames):
        # We process each frame as a low-res image (100 tokens)
        frame_tokens = simulate_image_encoder(f"Frame_{i}.jpg", is_high_res=False)
        total_video_tokens += frame_tokens
        
    logging.info(f"   🎬 [VIDEO COMPILED]: 30 frames packed sequentially.")
    if total_video_tokens < max_context_window:
         logging.info(f"   ✅ Success: Passed {total_video_tokens} tokens to LLM to analyze video.")
    else:
         logging.error(f"   ❌ CRASH: Out of Memory! {total_video_tokens} exceeds {max_context_window}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("To a modern Multimodal AI, a video is nothing special. It is simply")
    print("an array of images packed sequentially into the prompt. The Unified")
    print("Architecture uses the exact same Vision Encoder for everything, but")
    print("in production, you must aggressively lower the resolution of video")
    print("frames, otherwise the sheer volume of tokens will crash the server.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-08: LLaVA ONEVISION ===\n")
    run_onevision_demo()
