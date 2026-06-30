import logging
import cv2
import numpy as np
from PIL import Image
import os

# --- PREREQUISITES ---
# pip install opencv-python numpy pillow torch transformers
# (We simulate the extraction process for the lab)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def extract_frames_from_video(video_path: str, num_frames_to_extract: int = 8) -> list[Image.Image]:
    """
    [ENTERPRISE COMPONENT]: Safe Video Frame Extraction
    Extracts exactly `num_frames_to_extract` uniformly spaced frames from a video.
    """
    logging.info(f"🎞️ Opening video: {video_path}")
    
    # We use a mock video capture for the lab so we don't need a real mp4
    # In production: cap = cv2.VideoCapture(video_path)
    
    # --- MOCK DATA ---
    total_frames = 300 # A 10 second video at 30fps
    fps = 30
    logging.info(f"   Original Video: 10 seconds, 30 FPS ({total_frames} total frames)")
    
    # [WORST CASE MITIGATION]: We do NOT process 300 frames. We pick exactly 8.
    indices_to_extract = np.linspace(0, total_frames - 1, num_frames_to_extract, dtype=int)
    logging.info(f"   Extracting frames at indices: {indices_to_extract}")
    
    extracted_images = []
    
    # MOCK EXTRACTION
    for idx in indices_to_extract:
        # cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        # ret, frame = cap.read()
        # if ret:
        #     rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        #     extracted_images.append(Image.fromarray(rgb_frame))
        
        # We just create a blank PIL image for the simulation
        extracted_images.append(Image.new('RGB', (224, 224), color = (idx, idx, idx)))
        
    # cap.release()
    logging.info(f"✅ Safely extracted {len(extracted_images)} frames.")
    return extracted_images

def run_onevision_demo():
    """Demonstrates formatting video frames for a unified VLM."""
    
    frames = extract_frames_from_video("mock_driving_video.mp4", num_frames_to_extract=8)
    
    # ==========================================
    # ENTERPRISE COMPONENT 2: INTERLEAVED VIDEO PROMPT
    # ==========================================
    # We must construct the prompt by injecting the <image> tag 8 times!
    
    logging.info("\n🔨 Constructing LLaVA-OneVision Video Prompt...")
    
    prompt_text = "USER: "
    for i in range(len(frames)):
        prompt_text += f"<image>\n"
    
    prompt_text += "Watch this video sequence. Summarize what happens in 2 sentences.\nASSISTANT:"
    
    print("\n" + "=" * 50)
    print("📈 FINAL MULTIMODAL PROMPT")
    print("=" * 50)
    print(prompt_text)
    print("=" * 50)
    
    print(f"\nWe pass this string + the list of {len(frames)} PIL Images to the `processor()`")
    print("The model treats the 8 frames as a single unified sequence!")

if __name__ == "__main__":
    print("\n=== TOPIC 12-08: LLaVA ONEVISION (VIDEO PROCESSING) ===\n")
    run_onevision_demo()
