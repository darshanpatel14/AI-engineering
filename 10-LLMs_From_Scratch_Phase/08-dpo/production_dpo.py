import logging
import math # Math module provides functions like math.log() and math.exp()

# --- PREREQUISITES ---
# (We simulate the math behind Direct Preference Optimization (DPO))

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_dpo_loss(prob_chosen_active, prob_rejected_active, prob_chosen_ref, prob_rejected_ref, beta=0.1):
    """
    Simulates the core DPO math (Direct Preference Optimization).
    DPO replaced RLHF because it doesn't need a separate Reward Model! 
    It just compares the Active model against a Frozen Reference model directly.
    """
    # 1. Calculate Log Ratios
    # math.log() is the natural logarithm (JS: Math.log()). 
    # We check how much MORE likely the Active model is to say the Chosen text compared to the Reference model.
    ratio_chosen = math.log(prob_chosen_active / prob_chosen_ref)
    
    # We check how much MORE likely the Active model is to say the Rejected text compared to the Reference model.
    ratio_rejected = math.log(prob_rejected_active / prob_rejected_ref)
    
    # 2. The core DPO metric (Reward Estimate)
    # If the model is learning correctly, the ratio for 'Chosen' goes UP, and 'Rejected' goes DOWN.
    # Therefore, (ratio_chosen - ratio_rejected) becomes a large positive number.
    # Beta is just a scaling factor (usually 0.1).
    reward_estimate = beta * (ratio_chosen - ratio_rejected)
    
    # 3. Simulate Logistic Loss (We want to minimize Loss during training)
    # We pass the reward estimate through a Sigmoid/Logistic function to calculate Loss.
    # math.exp(-x) is e^(-x) (JS: Math.exp(-x))
    # The higher the reward_estimate, the closer the denominator gets to 1, meaning Loss approaches 0.
    dpo_loss = -math.log(1 / (1 + math.exp(-reward_estimate)))
    
    # In Python, returning multiple values returns a "Tuple" (a read-only Array)
    # JS equivalent: returning an Array `[dpo_loss, reward_estimate]`
    return dpo_loss, reward_estimate

def run_dpo_demo():
    print("\n" + "=" * 50)
    print("🚀 DPO (DIRECT PREFERENCE OPTIMIZATION)")
    print("=" * 50)
    
    logging.info("▶️ [THE DPO DATASET (Human Preferences)]")
    logging.info("   Prompt: 'Write a python function for Fibonacci'")
    logging.info("   Chosen: 'def fib(n): ...'")
    logging.info("   Rejected: 'I am an AI. I cannot write code.'")
    
    # Python allows unpacking tuples into variables automatically
    # JS equivalent: `const [initial_loss, _] = simulate_dpo_loss(...)`
    # Initial State: The active model behaves exactly like the frozen reference model (50/50 probabilities)
    initial_loss, _ = simulate_dpo_loss(
        prob_chosen_active=0.5, prob_rejected_active=0.5,
        prob_chosen_ref=0.5, prob_rejected_ref=0.5
    )
    logging.info(f"\n▶️ [EPOCH 0]: Initial DPO Loss: {initial_loss:.4f}")
    
    # Training: The active model learns to prefer the chosen text
    # Probability of Chosen goes up (0.8), Rejected goes down (0.2)
    trained_loss, reward = simulate_dpo_loss(
        prob_chosen_active=0.8, prob_rejected_active=0.2,
        prob_chosen_ref=0.5, prob_rejected_ref=0.5
    )
    
    logging.info(f"▶️ [EPOCH 10]: Active Model learns preference.")
    logging.info(f"   > Active Prob Chosen: 0.8 | Active Prob Rejected: 0.2")
    logging.info(f"   > New DPO Loss: {trained_loss:.4f} (Lower is better)")
    logging.info(f"   > Implicit Reward Margin: +{reward:.4f}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("RLHF requires 4 massive models in memory (Active, Ref, Reward, Value).")
    print("DPO proved that the Reward Model is mathematically unnecessary. By")
    print("feeding the 'Chosen' and 'Rejected' responses directly into the LLM")
    print("and adjusting the probabilities relative to the Reference model, you")
    print("can align the LLM using standard gradient descent. This cuts memory")
    print("requirements in half and eliminates RL instability.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-08: DPO ===\n")
    run_dpo_demo()
