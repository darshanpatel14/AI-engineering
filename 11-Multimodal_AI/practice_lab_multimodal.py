import logging
import time
from PIL import Image
import requests
from io import BytesIO

# --- PREREQUISITES ---
# 1. Install Hugging Face Transformers and PyTorch:
#    `pip install transformers torch pillow`

logging.basicConfig(level=logging.INFO, format='%(message)s')

# --- WORST CASE SCENARIO: HARDWARE CRASH ---
# You requested to run Hugging Face locally. 
# If you try to load "llava-hf/llava-1.5-7b-hf" (A massive multimodal model) on a laptop with <16GB RAM:
# 1. Python will try to allocate 14GB of RAM for the model weights.
# 2. Your OS will start swapping memory to your hard drive (making your computer freeze entirely).
# 3. The OS Kernel will step in and forcefully assassinate the Python process to save the machine.
#
# -> SOLUTION: We are using "Salesforce/blip-image-captioning-base". It is tiny (~900MB) 
#              and perfectly safe to run on local laptops for testing.

def run_local_vision_model():
    """
    Downloads a lightweight Hugging Face Multimodal model locally 
    and asks it to caption an image.
    """
    logging.info("--- Step 1: Loading Local Multimodal Model ---")
    start_time = time.time()
    
    try:
        # JS Equivalent: import { pipeline } from '@xenova/transformers';
        from transformers import pipeline
        
        # The first time this runs, it will download ~1GB of weights to your ~/.cache/huggingface folder.
        # Subsequent runs will load it instantly from disk.
        vision_pipeline = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")
        
        logging.info(f"Model loaded successfully in {time.time() - start_time:.2f} seconds.")
    except Exception as e:
        logging.error(f"Failed to load Hugging Face model locally: {e}")
        logging.error("Did you run: pip install transformers torch pillow")
        return

    logging.info("\n--- Step 2: Fetching Image ---")
    image_url = "https://images.unsplash.com/photo-1517849845537-4d257902454a" # A picture of a dog
    try:
        # JS Equivalent: const res = await fetch(url); const buffer = await res.arrayBuffer();
        response = requests.get(image_url)
        img = Image.open(BytesIO(response.content))
        logging.info("Image downloaded successfully.")
    except Exception as e:
        logging.error(f"Failed to fetch image: {e}")
        return

    logging.info("\n--- Step 3: Local Multimodal Inference ---")
    logging.info("Feeding pixels into the Vision Transformer...")
    
    # Run the model locally
    try:
        # JS Equivalent: const result = await vision_pipeline(img);
        result = vision_pipeline(img)
        caption = result[0]['generated_text']
        logging.info(f"\n[AI OUTPUT] -> '{caption}'")
    except Exception as e:
        logging.error(f"Inference crashed: {e}")


def test_corner_cases():
    """
    TODO: TESTING - Multimodal Hallucinations (Worst Case)
    """
    logging.info("\n=== CORNER CASES: Multimodal Hallucinations ===")
    logging.info("WORST CASE: If an image is too blurry, or if an attacker hides adversarial noise in the pixels,")
    logging.info("the Vision Transformer might completely hallucinate. ")
    logging.info("Imagine using a VLM to read medical X-Rays, and it confidently misdiagnoses a shadow as a tumor.")
    logging.info("Mitigation: Always implement a human-in-the-loop for high-risk multimodal outputs.")

if __name__ == "__main__":
    logging.info("=== HUGGING FACE MULTIMODAL LAB ===")
    logging.info("Warning: If you have never run this, it will download ~1GB of data.")
    run_local_vision_model()
    test_corner_cases()
