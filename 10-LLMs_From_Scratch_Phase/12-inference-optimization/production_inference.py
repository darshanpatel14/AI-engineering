import logging
import time

# --- PREREQUISITES ---
# (We simulate the concept of KV Caching to speed up autoregressive generation)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedInferenceEngine:
    def __init__(self):
        # Python dictionaries `{}` are like JS Objects `{}` or `Map`s.
        # This acts as our KV Cache (storing previous calculations in memory)
        self.kv_cache = {} 
        
    def generate_token_slow(self, context: list[str]) -> tuple[str, float]:
        """Simulates generation WITHOUT KV Cache (Re-calculates everything)"""
        start = time.time() # JS equivalent: `performance.now()` or `Date.now()`
        
        logging.info(f"   🐌 [SLOW GEN]: Processing FULL context: {context}")
        
        # Simulate heavy math: The longer the context array, the longer it sleeps.
        # This is because Attention is O(N^2) complexity.
        time.sleep(0.1 * len(context)) 
        
        duration = time.time() - start
        return "next_word", duration
        
    def generate_token_fast(self, new_token: str, position: int) -> tuple[str, float]:
        """Simulates generation WITH KV Cache (Only processes the new token)"""
        start = time.time()
        
        logging.info(f"   ⚡️ [FAST GEN (KV CACHE)]: Fetching pos 0-{position-1} from cache. Processing ONLY: '{new_token}'")
        
        # Save the "calculation" for this specific token to the cache object
        self.kv_cache[position] = f"math_for_{new_token}"
        
        # Simulate light math: It ALWAYS takes 0.1s because it's only processing 1 token!
        # It doesn't matter if the conversation is 10 tokens or 10,000 tokens long.
        time.sleep(0.1) 
        
        duration = time.time() - start
        return "next_word", duration

def run_inference_demo():
    print("\n" + "=" * 50)
    print("🚀 INFERENCE OPTIMIZATION (KV CACHING)")
    print("=" * 50)
    
    engine = SimulatedInferenceEngine()
    prompt_tokens = ["I", "love", "machine", "learning"]
    
    logging.info("\n▶️ [SCENARIO A: NO KV CACHE (The bad way)]")
    # For every new token, the model re-reads the entire previous context
    # Python `range(1, 5)` loops from 1 to 4.
    for i in range(1, len(prompt_tokens) + 1):
        # Python array slicing `[:i]` takes from start up to index i (JS: `.slice(0, i)`)
        context = prompt_tokens[:i]
        _, dur = engine.generate_token_slow(context)
        logging.info(f"      Time taken: {dur:.4f}s")
        
    logging.info("\n▶️ [SCENARIO B: WITH KV CACHE (The vLLM way)]")
    # The model caches previous math. It only processes the newest token.
    for i in range(len(prompt_tokens)):
        token = prompt_tokens[i]
        _, dur = engine.generate_token_fast(token, i)
        logging.info(f"      Time taken: {dur:.4f}s")
        
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Generating text in an LLM is 'Autoregressive' (token by token).")
    print("Without a KV Cache, generating Token #100 requires re-calculating")
    print("Tokens 1 through 99. A KV Cache saves the intermediate math (Keys/Values)")
    print("in VRAM, so Token #100 only takes O(1) time instead of O(N). Frameworks")
    print("like vLLM optimize this KV Cache aggressively (PagedAttention) to serve")
    print("thousands of users simultaneously.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-12: INFERENCE (KV CACHING) ===\n")
    run_inference_demo()
