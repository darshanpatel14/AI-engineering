import logging
import math

# --- PREREQUISITES ---
# (We simulate CLIP's shared embedding space)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """Standard math to compare two vectors. 1.0 is identical, 0.0 is unrelated."""
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    mag_a = math.sqrt(sum(a * a for a in vec_a))
    mag_b = math.sqrt(sum(b * b for b in vec_b))
    return dot / (mag_a * mag_b)

def simulate_clip_encoders(image_type: str, text: str):
    """
    Simulates CLIP converting an Image into a Vector, and Text into a Vector.
    In real CLIP, these are two massive Neural Networks (A ViT and a Text Transformer).
    """
    # Hardcoded vectors for demonstration (JS: Float32Array)
    # [Pet_Axis, Vehicle_Axis]
    
    # 1. The Image Encoder (ViT)
    if image_type == "dog_photo":
        img_vector = [0.95, 0.05]
    elif image_type == "car_photo":
        img_vector = [0.05, 0.95]
        
    # 2. The Text Encoder
    if text == "a photo of a dog":
        txt_vector = [0.90, 0.10]
    elif text == "a photo of a car":
        txt_vector = [0.10, 0.90]
        
    logging.info(f"   🖼️ Image Vector: {img_vector}")
    logging.info(f"   📝 Text Vector:  {txt_vector}")
    
    # Calculate how close the Image is to the Text in math space!
    score = cosine_similarity(img_vector, txt_vector)
    return score

def run_clip_demo():
    print("\n" + "=" * 50)
    print("🚀 CLIP (CONTRASTIVE PRETRAINING)")
    print("=" * 50)
    
    logging.info("▶️ [SCENARIO A: MATCHING PAIR]")
    logging.info("   Checking: Dog Photo vs Text 'a photo of a dog'")
    score_a = simulate_clip_encoders("dog_photo", "a photo of a dog")
    logging.info(f"   ✅ Similarity Score: {score_a:.2f} (Highly related!)")
    
    logging.info("\n▶️ [SCENARIO B: MISMATCHED PAIR]")
    logging.info("   Checking: Dog Photo vs Text 'a photo of a car'")
    score_b = simulate_clip_encoders("dog_photo", "a photo of a car")
    logging.info(f"   ❌ Similarity Score: {score_b:.2f} (Unrelated!)")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Before CLIP, an AI identifying a dog just outputted the class 'Dog'.")
    print("With CLIP, the AI outputs a math vector that perfectly aligns with the")
    print("text vector for 'Dog'. This allows you to do 'Zero-Shot' classification.")
    print("You don't need to train the model to recognize a new product; you just")
    print("compare the image vector to the text vector of the product name!")

if __name__ == "__main__":
    print("\n=== TOPIC 12-02: CLIP ===\n")
    run_clip_demo()
