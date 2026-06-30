import logging
import time

# --- PREREQUISITES ---
# (We simulate Speculative Decoding: Draft -> Verify -> Accept)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class DraftModel:
    def __init__(self):
        self.latency = 0.01 # Fast! (e.g., A tiny 1B parameter model)
        
    def guess_next_k(self, context: str, k: int = 4) -> list:
        # Time taken to generate 4 tokens sequentially on the tiny model
        time.sleep(self.latency * k)
        logging.info(f"   🏎️ [DRAFT MODEL]: Guessed 4 tokens instantly.")
        return ["sat", "on", "the", "dog"] # Guessed wrong on the 4th token

class TargetModel:
    def __init__(self):
        self.latency = 0.1 # Slow! (e.g., A massive 70B parameter model)
        
    def verify_parallel(self, context: str, drafted_tokens: list) -> list:
        # Crucial concept: Verifying 4 tokens in PARALLEL (as a batch) takes the SAME amount of
        # time as generating 1 single token from scratch, because LLM generation is bottlenecked 
        # by Memory Bandwidth (loading weights from VRAM), not raw GPU math.
        time.sleep(self.latency) 
        
        accepted = []
        expected_true_sequence = ["sat", "on", "the", "mat"]
        
        logging.info(f"   🧠 [TARGET MODEL]: Verifying batch in parallel...")
        
        # Python `enumerate(array)` gives both index `i` and `token` (JS: `array.entries()`)
        for i, token in enumerate(drafted_tokens):
            if token == expected_true_sequence[i]:
                # .append is like JS .push()
                accepted.append(token)
            else:
                logging.info(f"      ❌ Rejected token '{token}'. Halted acceptance.")
                # We also get the correct token for free from the rejection state calculations
                accepted.append(expected_true_sequence[i]) 
                break
                
        return accepted

def run_speculative_demo():
    print("\n" + "=" * 50)
    print("🚀 SPECULATIVE DECODING")
    print("=" * 50)
    
    draft = DraftModel()
    target = TargetModel()
    
    context = "The cat "
    
    logging.info("\n▶️ [WITHOUT SPECULATIVE DECODING]")
    start = time.time()
    # Generating 4 tokens sequentially
    # Python `_` is used when you don't care about the index variable
    for _ in range(4):
        time.sleep(target.latency)
    logging.info(f"   Time taken: {time.time() - start:.2f}s")
    
    logging.info("\n▶️ [WITH SPECULATIVE DECODING]")
    start = time.time()
    
    # 1. Draft guesses 4 tokens
    guesses = draft.guess_next_k(context, k=4)
    
    # 2. Target verifies in parallel
    accepted_tokens = target.verify_parallel(context, guesses)
    
    logging.info(f"   ✅ Accepted sequence: {accepted_tokens}")
    logging.info(f"   Time taken: {time.time() - start:.2f}s (Massive Speedup!)")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Because LLM generation is Memory-Bandwidth bound, evaluating a batch")
    print("of 5 tokens takes almost the exact same time as evaluating 1 token.")
    print("Speculative Decoding exploits this. A tiny model 'drafts' 5 tokens")
    print("in milliseconds. The massive model evaluates all 5 in parallel.")
    print("Even if it rejects the last 2, you just generated 3 perfect tokens")
    print("in the time it normally takes to generate 1.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-15: SPECULATIVE DECODING ===\n")
    run_speculative_demo()
