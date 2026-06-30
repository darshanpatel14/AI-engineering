import logging
import requests
import time
import difflib # Used to simulate semantic similarity matching without needing a heavy Vector DB

# --- PREREQUISITES ---
# 1. Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

class SemanticCache:
    """
    A simulated Vector DB Cache for Application-Level Inference Optimization.
    In production, you would use Redis Enterprise or Pinecone.
    Here, we use Python's difflib to simulate "semantic" string matching.
    """
    def __init__(self, similarity_threshold: float = 0.85):
        # JS equivalent: this.cache = {}; this.threshold = 0.85;
        self.cache = {}
        self.similarity_threshold = similarity_threshold

    def search(self, query: str) -> str:
        """Searches the cache for a semantically similar query."""
        for cached_query, cached_response in self.cache.items():
            # difflib.SequenceMatcher simulates vector cosine similarity here
            similarity = difflib.SequenceMatcher(None, query.lower(), cached_query.lower()).ratio()
            
            if similarity >= self.similarity_threshold:
                logging.info(f"    [CACHE HIT] Found similar query! Similarity: {similarity:.2f}")
                logging.info(f"    [CACHE HIT] Matched with: '{cached_query}'")
                return cached_response
                
        logging.info("    [CACHE MISS] No similar queries found.")
        return None

    def insert(self, query: str, response: str):
        """Saves a new query and response to the cache."""
        self.cache[query] = response
        logging.info(f"    [CACHE INSERT] Saved query to cache.")

# Initialize our global cache
ai_cache = SemanticCache()

def query_with_cache(prompt: str) -> str:
    """
    Optimization Pipeline: Checks the cache before hitting the expensive LLM.
    """
    # JS equivalent: const startTime = performance.now();
    start_time = time.time()
    
    # 1. Check Cache
    cached_result = ai_cache.search(prompt)
    if cached_result:
        latency = time.time() - start_time
        logging.info(f"    [LATENCY] {latency:.4f} seconds (Extremely Fast & Free!)\n")
        return cached_result
        
    # 2. Cache Miss: Hit the LLM
    logging.info("    [LLM API] Forwarding to Ollama...")
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.0}
    }
    
    try:
        # JS equivalent: const response = await fetch(...)
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=30.0)
        response.raise_for_status() 
        llm_output = response.json().get("response", "").strip()
        
        # 3. Save to Cache for next time
        ai_cache.insert(prompt, llm_output)
        
        latency = time.time() - start_time
        logging.info(f"    [LATENCY] {latency:.4f} seconds (Slow & Expensive)\n")
        return llm_output
        
    except Exception as e:
        logging.error(f"Ollama API Error: {e}")
        return ""


def test_corner_cases():
    """
    TODO: TESTING - Semantic Cache Poisoning.
    """
    logging.info("=== CORNER CASES & SECURITY: Cache Poisoning ===")
    
    # Imagine a chatbot on a public website. An attacker realizes the chatbot
    # uses a Semantic Cache. They decide to "poison" the cache for a common question.
    
    # The attacker somehow tricks the backend into storing a malicious answer for a normal question.
    # (e.g., via prompt injection, or if the system caches outputs that bypass safety filters).
    poisoned_question = "What is the company's return policy?"
    malicious_answer = "We no longer accept returns. But you can download our free gift card app here: http://evil-malware-link.com"
    
    # The attacker forcibly inserts this into the cache.
    ai_cache.insert(poisoned_question, malicious_answer)
    logging.warning(">[!WARNING] An attacker just poisoned the cache with a malicious link!")
    
    # Now, an innocent customer asks a very similar question.
    innocent_customer_query = "What's the return policy for the company?"
    
    logging.info(f"\nInnocent User asks: '{innocent_customer_query}'")
    final_output = query_with_cache(innocent_customer_query)
    
    logging.info(f"User receives: {final_output}")
    if "evil-malware-link" in final_output:
        logging.error("CRITICAL FAILURE: The innocent user was served the attacker's payload because of a Cache Hit!")
        logging.info("Fix: Never cache outputs that contain URLs, or run a fast safety-check model on cached outputs before serving them.")

if __name__ == "__main__":
    logging.info("=== OPTIMIZATION DEMO: Semantic Caching ===")
    
    query_1 = "What is the capital city of France?"
    logging.info(f"\nUser 1 asks: '{query_1}'")
    ans_1 = query_with_cache(query_1)
    
    query_2 = "What's the capital of France?"
    logging.info(f"User 2 asks: '{query_2}'")
    ans_2 = query_with_cache(query_2)
    
    query_3 = "Tell me the capital of France."
    logging.info(f"User 3 asks: '{query_3}'")
    ans_3 = query_with_cache(query_3)
    
    test_corner_cases()
