import logging
import math

# --- PREREQUISITES ---
# (We simulate text embeddings and Cosine Similarity math)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_embedding(text: str) -> list[float]:
    """
    Simulates converting text into a mathematical vector (array of floats).
    In JS, this would be a Float32Array.
    """
    # For demo purposes, we hardcode the mathematical coordinates
    if "dog" in text.lower() or "puppy" in text.lower():
        # High on the 'pet' axis (index 0), low on the 'vehicle' axis (index 1)
        return [0.9, 0.1, 0.5] 
    elif "car" in text.lower():
        # Low on 'pet', high on 'vehicle'
        return [0.1, 0.9, 0.2]
    else:
        return [0.5, 0.5, 0.5]

def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """
    The standard math formula to compare two Vectors.
    It measures the angle between them. 1.0 means identical, 0.0 means completely unrelated.
    """
    # JS: `vec_a.reduce((sum, val, i) => sum + (val * vec_b[i]), 0)`
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    
    # Calculate magnitude (length) of the vectors
    mag_a = math.sqrt(sum(a * a for a in vec_a))
    mag_b = math.sqrt(sum(b * b for b in vec_b))
    
    return dot_product / (mag_a * mag_b)

def run_embeddings_demo():
    print("\n" + "=" * 50)
    print("🚀 EMBEDDINGS & SEMANTIC SEARCH")
    print("=" * 50)
    
    query = "Where is the puppy?"
    doc_1 = "The dog is in the yard."
    doc_2 = "The car is in the garage."
    
    logging.info("▶️ [CONVERTING TEXT TO VECTORS (Float32Arrays)]")
    vec_query = simulate_embedding(query)
    vec_doc_1 = simulate_embedding(doc_1)
    vec_doc_2 = simulate_embedding(doc_2)
    
    logging.info(f"   Query ('{query}')   -> {vec_query}")
    logging.info(f"   Doc 1 ('{doc_1}') -> {vec_doc_1}")
    logging.info(f"   Doc 2 ('{doc_2}') -> {vec_doc_2}")
    
    logging.info("\n▶️ [CALCULATING COSINE SIMILARITY]")
    
    # Compare Query to Doc 1
    score_1 = cosine_similarity(vec_query, vec_doc_1)
    logging.info(f"   Query vs Doc 1 ('dog'): {score_1:.2f} (High Similarity)")
    
    # Compare Query to Doc 2
    score_2 = cosine_similarity(vec_query, vec_doc_2)
    logging.info(f"   Query vs Doc 2 ('car'): {score_2:.2f} (Low Similarity)")
    
    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Embeddings solve the problem that computers don't understand words.")
    print("By converting strings into mathematical arrays (Vectors), we can use")
    print("basic geometry (Cosine Similarity) to find text that means the same")
    print("thing, even if they share zero keywords. This is the foundation of")
    print("RAG (Retrieval-Augmented Generation) and modern AI search engines.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-04: EMBEDDINGS ===\n")
    run_embeddings_demo()
