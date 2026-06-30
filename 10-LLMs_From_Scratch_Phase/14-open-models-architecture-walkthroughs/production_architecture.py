import logging
import random
import time

# --- PREREQUISITES ---
# (We simulate the Router in a Mixture of Experts (MoE) Architecture like Mixtral)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ExpertMLP:
    """
    An 'Expert' is just a standard Neural Network block (Multi-Layer Perceptron).
    Instead of one massive one, MoE models use several smaller ones.
    """
    def __init__(self, name: str):
        self.name = name
        
    def process(self, token: str):
        time.sleep(0.1) # Simulate compute time
        logging.info(f"      > [{self.name}] processed token '{token}'")
        return f"processed_{token}"

class MoERouter:
    def __init__(self):
        # 4 total experts in the network
        self.experts = [
            ExpertMLP("Expert-Math"),
            ExpertMLP("Expert-Coding"),
            ExpertMLP("Expert-Language"),
            ExpertMLP("Expert-Reasoning")
        ]
        
    def route_token(self, token: str):
        # In reality, a neural network layer called the 'Router' calculates probabilities 
        # (Softmax) to pick the Top-K experts for a specific token.
        # We simulate a Top-2 routing here.
        if token == "def": # Code token
            top_2_experts = [self.experts[1], self.experts[3]]
        elif token == "Bonjour": # Language token
            top_2_experts = [self.experts[2], self.experts[3]]
        else: # Random token
            # Python's `random.sample` picks N unique items from an array
            top_2_experts = random.sample(self.experts, 2)
            
        logging.info(f"   🔀 [ROUTER]: Token '{token}' sent to: {top_2_experts[0].name}, {top_2_experts[1].name}")
        
        # Only compute on the 2 selected experts, saving 50% compute time
        # (If there were 8 experts like Mixtral, it would save 75% compute time!)
        out1 = top_2_experts[0].process(token)
        out2 = top_2_experts[1].process(token)
        return f"{out1}_{out2}"

def run_moe_demo():
    print("\n" + "=" * 50)
    print("🚀 MIXTURE OF EXPERTS (MoE ARCHITECTURE)")
    print("=" * 50)
    
    router = MoERouter()
    
    tokens = ["Bonjour", "def", "Quantum"]
    
    # Python `for item in array:` (JS: `for (const item of array)`)
    for token in tokens:
        logging.info(f"\n▶️ [INPUT TOKEN]: {token}")
        router.route_token(token)

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Standard LLMs run EVERY token through EVERY parameter (Dense Network).")
    print("Models like Mixtral use MoE (Sparse Network). A Router network looks")
    print("at the token and sends it to only the top 2 'Experts' (MLP layers) out of 8.")
    print("This means a 47B parameter model runs at the speed of a 12B model, drastically")
    print("reducing latency while maintaining high intelligence. However, it still")
    print("requires the VRAM of a 47B model because all experts must sit in memory.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-14: MIXTURE OF EXPERTS ===\n")
    run_moe_demo()
