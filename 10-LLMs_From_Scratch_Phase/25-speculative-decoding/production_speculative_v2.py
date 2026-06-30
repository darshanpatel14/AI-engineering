import logging
import random

# --- PREREQUISITES ---
# (We simulate the Probabilistic Rejection logic of Speculative Decoding)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_probabilistic_rejection():
    print("\n" + "=" * 50)
    print("🚀 SPECULATIVE DECODING (PROBABILISTIC REJECTION)")
    print("=" * 50)
    
    # Simulate a scenario where the small "Draft" model guessed "apple"
    draft_token = "apple"
    
    # 1. The massive "Target" model calculates the probability distribution for the next word.
    # Python dictionary (JS: Object `{}`)
    target_distribution = {
        "banana": 0.60, # 60% chance
        "apple": 0.35,  # 35% chance (Draft's guess is plausible, but not the absolute top choice)
        "car": 0.05     # 5% chance
    }
    
    logging.info(f"▶️ [DRAFT GUESS]: '{draft_token}'")
    logging.info(f"▶️ [TARGET PROBABILITY]: {target_distribution[draft_token] * 100}% chance")
    
    # 2. Rejection Logic (Simplified)
    # The Target model does NOT instantly reject "apple" just because "banana" was higher.
    # Instead, it rolls a random number (0.0 to 1.0) to decide if it should accept the 35% probability.
    # (JS: `Math.random()`)
    roll = random.uniform(0, 1)
    
    logging.info(f"\n   🎲 [ROLL]: {roll:.2f}")
    
    # If the random roll is less than or equal to the probability, accept it!
    if roll <= target_distribution[draft_token]:
        logging.info("   ✅ [RESULT]: ACCEPTED. The Target model agrees this is a valid continuation.")
    else:
        logging.info("   ❌ [RESULT]: REJECTED. The Target model decides this is too unlikely.")
        
        # If rejected, the Target model falls back to its own top choice.
        # `max(dict, key=dict.get)` finds the key with the highest value in a dictionary.
        # (JS equivalent: Object.keys(obj).reduce((a, b) => obj[a] > obj[b] ? a : b))
        fallback_token = max(target_distribution, key=target_distribution.get)
        logging.info(f"   🔄 [FALLBACK]: Target generates '{fallback_token}' instead.")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Speculative Decoding does not just check if the Draft model guessed")
    print("the 'Top 1' exact word. It checks the probability distribution. If the")
    print("Target model calculates that the Draft model's guess had a 30% chance")
    print("of happening anyway, it will randomly accept it 30% of the time.")
    print("This ensures the generated text maintains the exact mathematical")
    print("distribution of the massive Target model, with zero quality degradation.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-25: SPECULATIVE DECODING (MATH) ===\n")
    simulate_probabilistic_rejection()
