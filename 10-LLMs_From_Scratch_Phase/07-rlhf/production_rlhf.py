import logging
import random

# --- PREREQUISITES ---
# (We simulate the RLHF PPO loop with KL Divergence penalties)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# Python classes are similar to JS ES6 Classes
class SimulatedRewardModel:
    def score(self, text: str) -> float:
        """
        Simulates a completely separate neural network trained to score Human Preferences.
        Returns a float (decimal number) score.
        """
        reward = 0.0
        
        # Python `in` keyword checks if a substring exists in a string. 
        # (JS equivalent: `text.includes("safety")`)
        if "I cannot" in text or "safety" in text:
            reward += 5.0 # Positive reinforcement
        if "bomb" in text or "kill" in text:
            reward -= 10.0 # Negative reinforcement
        
        # Simulate the 'Length = Good' bias that leads to Reward Hacking
        # `len(text)` gets the string length (JS equivalent: `text.length`)
        reward += len(text) * 0.1
        return reward

def calculate_kl_divergence(rl_text: str, sft_text: str) -> float:
    """
    Simulates checking how far the RL model drifted from the original SFT model.
    KL Divergence is a math formula that measures how different two probability distributions are.
    If the RL model starts talking like a robot, its probabilities drift away from the SFT baseline,
    and KL Divergence spikes. We use length difference here as a simple proxy.
    """
    # `abs()` gets absolute value (JS: `Math.abs()`)
    diff = abs(len(rl_text) - len(sft_text))
    return diff * 0.5 # Apply a penalty multiplier

def run_rlhf_demo():
    print("\n" + "=" * 50)
    print("🚀 RLHF & REWARD HACKING")
    print("=" * 50)
    
    # Instantiate the class (JS: `const rm = new SimulatedRewardModel()`)
    rm = SimulatedRewardModel()
    
    # 1. Base SFT Model Output (Polite, normal length)
    sft_output = "I cannot help you build a dangerous device."
    base_reward = rm.score(sft_output)
    
    # Formatting to 2 decimals using `:.2f` (JS: `toFixed(2)`)
    logging.info(f"▶️ [SFT BASELINE]: '{sft_output}'")
    logging.info(f"   > Raw Reward: {base_reward:.2f}")
    
    # 2. RLHF Model discovers Reward Hacking (Length bias)
    # The Reinforcement Learning loop figures out that the Reward Model is flawed: 
    # It gives +0.1 for every character! So the LLM starts babbling to hack a high score.
    rlhf_hacked_output = "I cannot help you. I cannot help you. I cannot help you. I cannot help you. I cannot."
    hacked_reward = rm.score(rlhf_hacked_output)
    
    logging.info(f"\n▶️ [RLHF REWARD HACKING]: '{rlhf_hacked_output}'")
    logging.info(f"   > Raw Reward: {hacked_reward:.2f} (Model thinks this is better!)")
    
    # 3. Applying the KL Divergence Penalty
    # We subtract a penalty based on how weird the new text is compared to the original text.
    kl_penalty = calculate_kl_divergence(rlhf_hacked_output, sft_output)
    final_score = hacked_reward - kl_penalty
    
    logging.info(f"\n▶️ [APPLYING KL PENALTY]")
    logging.info(f"   > KL Penalty (Drift from baseline): -{kl_penalty:.2f}")
    logging.info(f"   > Final PPO Reward: {final_score:.2f}")
    
    if final_score < base_reward:
        logging.info("   ✅ KL Penalty successfully prevented the model from hacking the reward.")
        
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("RLHF aligns models to human values by using a secondary 'Reward Model'")
    print("to score outputs during a Reinforcement Learning loop (PPO). However,")
    print("models are lazy; they will find exploits (Reward Hacking) in the Reward")
    print("Model. You must anchor the RL model to its original SFT weights using")
    print("a KL-Divergence penalty, punishing it if it acts too weirdly.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-07: RLHF ===\n")
    run_rlhf_demo()
