import logging
import math

# --- PREREQUISITES ---
# (We simulate Cross-Modal Vector Search in a Vector Database)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def cosine_similarity(v1, v2):
    dot = sum(a * b for a, b in zip(v1, v2))
    m1 = math.sqrt(sum(a * a for a in v1))
    m2 = math.sqrt(sum(a * a for a in v2))
    return dot / (m1 * m2)

class SimulatedVectorDB:
    def __init__(self):
        # We store Images in the database, represented by Vectors
        self.db = {
            "image_blue_shirt.jpg": [0.8, 0.2, 0.1],
            "image_red_shoes.jpg": [0.1, 0.9, 0.2],
            "image_black_hat.jpg": [0.2, 0.1, 0.9]
        }
        
    def cross_modal_search(self, text_query_vector: list, top_k: int = 1):
        """
        The user provides a TEXT vector. We search against IMAGE vectors.
        Because of CLIP, they share the same math space!
        """
        logging.info("   🔍 [VECTOR DB]: Searching images using text vector...")
        
        results = []
        for img_name, img_vector in self.db.items():
            score = cosine_similarity(text_query_vector, img_vector)
            results.append((img_name, score))
            
        # Sort by highest similarity
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]

def run_mmrag_demo():
    print("\n" + "=" * 50)
    print("🚀 MULTIMODAL RAG (CROSS-MODAL SEARCH)")
    print("=" * 50)
    
    db = SimulatedVectorDB()
    
    # 1. User types a text query
    user_query = "I am looking for red footwear."
    
    # 2. Embedding Model converts text to vector (Simulated)
    # Notice this vector [0.15, 0.85, 0.1] is mathematically very close
    # to the image_red_shoes.jpg vector [0.1, 0.9, 0.2]
    query_vector = [0.15, 0.85, 0.1]
    
    logging.info(f"▶️ [USER QUERY]: '{user_query}'")
    
    # 3. Retrieve the Image
    top_results = db.cross_modal_search(query_vector)
    
    logging.info(f"\n   ✅ [BEST MATCH]: {top_results[0][0]} (Score: {top_results[0][1]:.2f})")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Because modern embedding models map Text and Images into the exact same")
    print("mathematical coordinate system, you can build E-Commerce search engines")
    print("where users search using photos to find text descriptions, or search using")
    print("text to find un-captioned photos. This is Cross-Modal RAG.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-24: CROSS-MODAL RAG ===\n")
    run_mmrag_demo()
