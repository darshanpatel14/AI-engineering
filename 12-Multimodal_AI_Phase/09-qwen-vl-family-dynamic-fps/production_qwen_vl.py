import logging

# --- PREREQUISITES ---
# (We simulate Qwen-VL's Dynamic FPS / Smart Frame Extraction)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_dynamic_fps_extraction(video_timeline: list[str]) -> list[str]:
    """
    Simulates extracting frames ONLY when the scene actually changes.
    JS Analogy: `video_timeline.filter((frame, index) => frame !== video_timeline[index-1])`
    """
    logging.info(f"   🎬 [VIDEO PROCESSING]: Analyzing {len(video_timeline)} total frames...")
    
    extracted_frames = []
    previous_frame = None
    
    for i, frame_content in enumerate(video_timeline):
        # We only keep the frame if it is semantically different from the last one we kept.
        # (In reality, this uses pixel-diffing math or cheap Embeddings).
        if frame_content != previous_frame:
            extracted_frames.append(f"Frame_{i}: {frame_content}")
            previous_frame = frame_content
            
    return extracted_frames

def run_qwen_vl_demo():
    print("\n" + "=" * 50)
    print("🚀 QWEN-VL (DYNAMIC FPS & VIDEO COMPRESSION)")
    print("=" * 50)
    
    # Simulate a 10-second video at 1 FPS (10 frames total)
    # The first 4 seconds are just a title screen. The next 6 are fast action.
    raw_video = [
        "Title Screen", "Title Screen", "Title Screen", "Title Screen", # Redundant
        "Car starts", 
        "Car turns left", 
        "Car turns right", 
        "Car crashes", 
        "Smoke appears", 
        "Ambulance arrives"
    ]
    
    logging.info("▶️ [SCENARIO A: STATIC FPS (Naive Approach)]")
    # A naive model takes every single frame.
    static_frames = raw_video
    logging.info(f"   Extracted {len(static_frames)} frames. (Token Cost: {len(static_frames) * 100})")
    
    logging.info("\n▶️ [SCENARIO B: DYNAMIC FPS (Qwen-VL Approach)]")
    # Qwen-VL detects that the first 4 frames are identical and drops 3 of them.
    smart_frames = simulate_dynamic_fps_extraction(raw_video)
    
    logging.info(f"   Extracted {len(smart_frames)} frames. (Token Cost: {len(smart_frames) * 100})")
    logging.info("   Selected Frames:")
    for f in smart_frames:
        logging.info(f"      {f}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Video is just a massive array of images. Most of those images are")
    print("completely redundant. By using a pre-processing step to filter out")
    print("duplicate frames (Dynamic FPS), you can drastically reduce the number")
    print("of tokens sent to the LLM. This makes processing 30-minute videos")
    print("cheap, fast, and completely immune to context-window crashes.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-09: QWEN-VL ===\n")
    run_qwen_vl_demo()
