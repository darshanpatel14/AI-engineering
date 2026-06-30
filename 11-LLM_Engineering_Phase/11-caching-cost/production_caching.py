import logging
import time

# --- PREREQUISITES ---
# (We simulate a Semantic Cache preventing redundant API calls)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedSemanticCache:
    def __init__(self):
        # We store previous questions and their LLM answers
        # JS: `this.cache = [{question: "...", answer: "..."}]`
        self.cache = []
        
    def check_cache(self, user_query: str) -> str:
        """
        Simulates checking if a semantically similar question was already asked.
        """
        logging.info("   🔍 [SEMANTIC CACHE]: Checking for similar questions...")
        
        for item in self.cache:
            # We simulate Vector Math (Cosine Similarity > 0.95) using simple keyword checks
            if "refund" in user_query.lower() and "refund" in item["question"].lower():
                logging.info("   ✅ [CACHE HIT]: Semantic match found! (Similarity > 0.95)")
                return item["answer"]
                
        logging.info("   ❌ [CACHE MISS]: Unique question. Routing to LLM API.")
        return None
        
    def save(self, user_query: str, answer: str):
        self.cache.append({"question": user_query, "answer": answer})

def run_caching_demo():
    print("\n" + "=" * 50)
    print("🚀 SEMANTIC CACHING (COST & LATENCY)")
    print("=" * 50)
    
    semantic_cache = SimulatedSemanticCache()
    
    # User 1 asks a question
    user_1_query = "What is the refund policy?"
    logging.info(f"\n▶️ [USER 1]: '{user_1_query}'")
    
    cached_answer = semantic_cache.check_cache(user_1_query)
    
    if not cached_answer:
        # We hit the expensive LLM
        logging.info("   💸 [API CALL]: Calling GPT-4... ($0.05 cost, 3s latency)")
        time.sleep(1) # Simulate slow API
        llm_answer = "You have 30 days to request a full refund."
        
        # Save it to the cache for next time
        semantic_cache.save(user_1_query, llm_answer)
        logging.info(f"   🤖 Output: {llm_answer}")
        
    # User 2 asks the EXACT SAME QUESTION, but worded differently
    user_2_query = "How do refunds work?"
    logging.info(f"\n▶️ [USER 2]: '{user_2_query}'")
    
    start_time = time.time()
    
    cached_answer = semantic_cache.check_cache(user_2_query)
    
    if cached_answer:
        latency = (time.time() - start_time) * 1000 # Convert to milliseconds
        logging.info(f"   ⚡️ [INSTANT RETURN]: No API call made! ($0.00 cost, {latency:.1f}ms latency)")
        logging.info(f"   🤖 Output: {cached_answer}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Standard Redis caches fail in AI because users rarely type the exact")
    print("same string twice. Semantic Caching uses Vector Math (Embeddings) to")
    print("detect that 'How do refunds work?' and 'What is the refund policy?'")
    print("mean the exact same thing. It intercepts the second question and returns")
    print("the cached answer instantly, saving massive API costs and reducing")
    print("latency to near zero.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-11: SEMANTIC CACHING ===\n")
    run_caching_demo()
