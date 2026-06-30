import logging
import time

# --- PREREQUISITES ---
# (We simulate a Multi-Token Prediction (MTP) architecture generating 3 tokens at once)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedMTPModel:
    def __init__(self):
        self.latency_per_pass = 0.1 # Takes 0.1s to do a forward pass (GPU math)
        
    def forward_pass_standard(self, context: str) -> tuple:
        """
        Simulates standard Next-Token Prediction (1 token per pass).
        This is the classic "Autoregressive" loop.
        """
        time.sleep(self.latency_per_pass)
        return "The", self.latency_per_pass
        
    def forward_pass_mtp(self, context: str) -> tuple:
        """
        Simulates Multi-Token Prediction (3 tokens per pass).
        DeepSeek and Llama 3 use this. The model has multiple output layers (heads) 
        that predict N+1, N+2, and N+3 simultaneously.
        """
        time.sleep(self.latency_per_pass)
        # Returns an array of 3 tokens (Head 1, Head 2, Head 3)
        return ["The", "cat", "sat"], self.latency_per_pass

def run_mtp_demo():
    print("\n" + "=" * 50)
    print("🚀 MULTI-TOKEN PREDICTION (MTP)")
    print("=" * 50)
    
    model = SimulatedMTPModel()
    target_sentence_length = 9
    
    logging.info("\n▶️ [SCENARIO A: STANDARD AUTOREGRESSIVE]")
    start = time.time()
    generated = []
    
    # We must do 9 separate forward passes to get 9 words.
    for _ in range(target_sentence_length):
        token, _ = model.forward_pass_standard("context")
        generated.append(token) # JS: `.push()`
    
    duration = time.time() - start
    # `' '.join(array)` joins array elements with a space (JS: `array.join(' ')`)
    logging.info(f"   Output: {' '.join(generated)}")
    logging.info(f"   Time taken: {duration:.2f}s (9 Forward Passes)")
    
    logging.info("\n▶️ [SCENARIO B: MULTI-TOKEN PREDICTION (3 Heads)]")
    start = time.time()
    generated = []
    
    # Python `range(start, stop, step)` (JS: `for(let i=0; i<9; i+=3)`)
    # We step by 3 because we generate 3 tokens per pass
    for _ in range(0, target_sentence_length, 3):
        tokens, _ = model.forward_pass_mtp("context")
        # `.extend(array)` pushes an entire array into another array (JS: `generated.push(...tokens)`)
        generated.extend(tokens) 
        
    duration = time.time() - start
    logging.info(f"   Output: {' '.join(generated)}")
    logging.info(f"   Time taken: {duration:.2f}s (3 Forward Passes. Massive Speedup!)")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Standard LLMs are stuck in a sequential bottleneck: they can only")
    print("predict one word at a time. Multi-Token Prediction (MTP) adds multiple")
    print("output heads to the neural network. Head 1 predicts word N+1, Head 2")
    print("predicts N+2, etc. This allows the model to generate multiple tokens in")
    print("a single forward pass, slashing inference latency. It also forces the")
    print("model to 'plan ahead' during training, improving overall intelligence.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-18: MULTI-TOKEN PREDICTION ===\n")
    run_mtp_demo()
