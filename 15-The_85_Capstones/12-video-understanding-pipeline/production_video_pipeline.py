import logging
import os
import base64

# --- PREREQUISITES ---
# pip install langchain langchain-community opencv-python pillow
# Ollama running locally: `ollama run llama3.2-vision` (MUST BE A VISION MODEL)

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    import cv2
    from langchain_community.chat_models import ChatOllama
    from langchain_core.messages import HumanMessage
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain opencv-python pillow")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: DOWNSAMPLED FRAME EXTRACTION
# ==========================================
def extract_frames(video_path: str, output_folder: str, frames_per_second: int = 1) -> list:
    """
    Uses OpenCV to slice an MP4 into static JPEG images.
    Crucially, it downsamples to prevent Context Window Explosions.
    """
    logging.info(f"🎞️ [VIDEO ENGINE] Extracting {frames_per_second} frames per second from video...")
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    # Mocking OpenCV logic if no actual video is provided for the lab
    if not os.path.exists(video_path):
        logging.warning("No video found! Generating mock frames for the lab.")
        from PIL import Image
        mock_paths = []
        for i in range(3): # Create 3 mock frames
            path = os.path.join(output_folder, f"frame_{i}.jpg")
            img = Image.new('RGB', (100, 100), color = 'blue')
            img.save(path)
            mock_paths.append(path)
        return mock_paths

    # --- REAL OPENCV LOGIC ---
    video = cv2.VideoCapture(video_path)
    fps = round(video.get(cv2.CAP_PROP_FPS))
    frame_interval = max(1, fps // frames_per_second)
    
    extracted_paths = []
    frame_count = 0
    saved_count = 0
    
    while True:
        success, frame = video.read()
        if not success:
            break
            
        if frame_count % frame_interval == 0:
            path = os.path.join(output_folder, f"frame_{saved_count}.jpg")
            cv2.imwrite(path, frame)
            extracted_paths.append(path)
            saved_count += 1
            
        frame_count += 1
        
        # [WORST CASE MITIGATION]: Hard cap to prevent memory overflow
        if saved_count >= 10: 
            logging.warning("Hit hard limit of 10 frames to protect LLM context window.")
            break
            
    video.release()
    return extracted_paths

# ==========================================
# ENTERPRISE COMPONENT 2: THE MULTIMODAL FUSION
# ==========================================
def analyze_video(frames: list, whisper_transcript: str):
    """
    Combines the visual frames and the audio transcript into a single prompt for the VLM.
    """
    logging.info("\n🧠 [VLM ENGINE] Fusing modalities and generating analysis...")
    
    vlm = ChatOllama(model="llama3.2-vision", temperature=0.1)
    
    # Construct the Multimodal Message Array
    content_array = [
        {"type": "text", "text": "You are a Video Analysis AI. I am providing you with 1-second interval frames from a video, alongside the audio transcript."},
        {"type": "text", "text": f"Audio Transcript:\n{whisper_transcript}\n\nTask: Summarize the video based on both the visuals and the audio."},
    ]
    
    # Inject all the frames into the prompt
    for frame_path in frames:
        with open(frame_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
            content_array.append(
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded_string}"}}
            )
            
    message = HumanMessage(content=content_array)
    
    try:
        response = vlm.invoke([message])
        print("\n" + "="*50)
        print("🎬 VIDEO ANALYSIS REPORT")
        print("="*50)
        print(response.content)
    except Exception as e:
        logging.error(f"Vision Model failed: {e}")

if __name__ == "__main__":
    print("\n=== PROJECT 12: VIDEO UNDERSTANDING PIPELINE ===\n")
    
    # 1. Extract Visuals
    frame_paths = extract_frames("sample_video.mp4", "./temp_frames")
    
    # 2. Extract Audio (Mocking the Whisper ASR output)
    transcript = "[00:00] Presenter: Welcome to the tech keynote. As you can see on the screen behind me, our new architecture is completely serverless."
    
    # 3. Fuse Modalities
    analyze_video(frame_paths, transcript)
