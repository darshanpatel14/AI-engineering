import logging
import math

# --- PREREQUISITES ---
# (We simulate the shared embedding space to demonstrate the math of Cross-Modal Retrieval)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def mock_clip_embedding(modality: str, content: str) -> list[float]:
    """
    Simulates a CLIP model embedding different modalities into the SAME vector space.
    """
    # Let's say the concept of "ocean" lives around [0.8, 0.2] in our 2D vector space.
    if "ocean" in content.lower() or "wave" in content.lower() or "water" in content.lower():
        if modality == "text":
            return [0.81, 0.21]
        elif modality == "image":
            return [0.79, 0.19]
        elif modality == "audio":
            return [0.82, 0.18]
    
    # "City" lives around [-0.5, 0.9]
    if "city" in content.lower() or "car" in content.lower():
        return [-0.5, 0.9]
        
    return [0.0, 0.0]

def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
    """Calculates similarity between two vectors."""
    dot_product = sum(v1 * v2 for v1, v2 in zip(vec1, vec2))
    mag1 = math.sqrt(sum(v ** 2 for v in vec1))
    mag2 = math.sqrt(sum(v ** 2 for v in vec2))
    if mag1 == 0 or mag2 == 0: return 0.0
    return dot_product / (mag1 * mag2)

def run_multimodal_rag_demo():
    """Demonstrates Cross-Modal Retrieval."""
    
    print("\n" + "=" * 50)
    print("🚀 MULTIMODAL RAG (CROSS-MODAL RETRIEVAL)")
    print("=" * 50)
    
    # 1. Populate our Mock Vector Database with different modalities
    database = [
        {"id": "doc_1", "type": "text", "content": "The waves crashed against the shore.", "vector": mock_clip_embedding("text", "The waves crashed against the shore.")},
        {"id": "img_1", "type": "image", "content": "picture_of_ocean.jpg", "vector": mock_clip_embedding("image", "picture of ocean")},
        {"id": "img_2", "type": "image", "content": "picture_of_city.jpg", "vector": mock_clip_embedding("image", "picture of city")},
        {"id": "aud_1", "type": "audio", "content": "sound_of_water.mp3", "vector": mock_clip_embedding("audio", "water sounds")},
    ]
    
    # 2. User searches using TEXT
    user_query = "I want to go to the ocean."
    logging.info(f"🗣️ [USER QUERY]: '{user_query}'")
    query_vector = mock_clip_embedding("text", user_query)
    
    # 3. Search across all modalities simultaneously
    logging.info("\n🔍 [VECTOR DB]: Searching across Text, Images, and Audio...")
    
    results = []
    for item in database:
        sim = cosine_similarity(query_vector, item["vector"])
        results.append((sim, item))
        
    # Sort by highest similarity
    results.sort(reverse=True, key=lambda x: x[0])
    
    print("\n" + "=" * 50)
    print("📈 RETRIEVAL RESULTS")
    print("=" * 50)
    for sim, item in results:
        if sim > 0.9:
            print(f"✅ MATCH (Score: {sim:.3f}) | Type: {item['type'].upper():<5} | Content: {item['content']}")
        else:
            print(f"❌ FAIL  (Score: {sim:.3f}) | Type: {item['type'].upper():<5} | Content: {item['content']}")
            
    print("\nNotice how a TEXT query successfully retrieved an IMAGE and an AUDIO file!")
    print("This is the magic of a shared Multi-Modal Embedding Space (like CLIP).")

if __name__ == "__main__":
    print("\n=== TOPIC 12-24: MULTIMODAL RAG ===\n")
    run_multimodal_rag_demo()
