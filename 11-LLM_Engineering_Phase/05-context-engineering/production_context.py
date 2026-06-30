import logging

# --- PREREQUISITES ---
# (We simulate the 'Lost in the Middle' effect and Context Re-ranking)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_attention(context_array: list[dict]) -> str:
    """
    Simulates how much attention an LLM pays to chunks of text based on their position.
    In JS, this would be an Array of Objects `[{id: 1, text: "..."}]`
    """
    # The LLM pays 100% attention to the first item (Top)
    # It pays 100% attention to the last item (Bottom)
    # It pays only 20% attention to the items in the middle
    
    for i, chunk in enumerate(context_array):
        if i == 0:
            attention = 1.0
        elif i == len(context_array) - 1:
            attention = 1.0
        else:
            attention = 0.2 # Lost in the middle!
            
        logging.info(f"      Chunk {chunk['id']}: LLM Attention = {attention*100}%")
        
        # If the crucial 'Needle' is in the middle, it might get missed.
        if chunk["is_needle"] and attention < 0.5:
            return "HALLUCINATION: I couldn't find the answer."
            
    return "SUCCESS: I found the answer!"

def run_context_demo():
    print("\n" + "=" * 50)
    print("🚀 CONTEXT ENGINEERING (LOST IN THE MIDDLE)")
    print("=" * 50)
    
    # We have 5 chunks of text. Chunk 3 contains the actual answer we want (is_needle=True).
    chunks = [
        {"id": 1, "text": "Irrelevant info...", "is_needle": False, "relevance_score": 0.1},
        {"id": 2, "text": "Irrelevant info...", "is_needle": False, "relevance_score": 0.2},
        {"id": 3, "text": "THE ACTUAL ANSWER!", "is_needle": True,  "relevance_score": 0.99}, # The Needle
        {"id": 4, "text": "Irrelevant info...", "is_needle": False, "relevance_score": 0.3},
        {"id": 5, "text": "Irrelevant info...", "is_needle": False, "relevance_score": 0.1},
    ]
    
    logging.info("▶️ [SCENARIO A: NAIVE CHRONOLOGICAL ORDERING]")
    logging.info("   Injecting chunks into prompt in their natural order (1 -> 5)")
    result_a = simulate_llm_attention(chunks)
    logging.info(f"   🤖 Output: {result_a}\n")
    
    logging.info("▶️ [SCENARIO B: CONTEXT RE-RANKING]")
    # We re-order the array so the most relevant chunk is placed at the very END (Index 4)
    # Python `sort(key=...)` is like JS `array.sort((a,b) => a.score - b.score)`
    # This ensures the highest score ends up at the bottom of the array.
    reordered_chunks = sorted(chunks, key=lambda x: x["relevance_score"])
    
    logging.info("   Re-ordered chunks based on relevance score (Most relevant at the bottom)")
    result_b = simulate_llm_attention(reordered_chunks)
    logging.info(f"   🤖 Output: {result_b}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLMs suffer from 'Lost in the Middle' syndrome. They pay extreme")
    print("attention to the very start of a prompt and the very end of a prompt,")
    print("but glaze over the middle. In production, you must use a Re-ranker")
    print("to sort your context arrays, ensuring the most highly relevant data")
    print("is placed at the very end of the prompt, right before the LLM generates.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-05: CONTEXT ENGINEERING ===\n")
    run_context_demo()
