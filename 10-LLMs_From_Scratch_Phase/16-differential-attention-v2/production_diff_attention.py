import logging
import torch
import torch.nn.functional as F

# --- PREREQUISITES ---
# (We simulate Differential Attention vs Standard Softmax Attention)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_standard_attention(scores: torch.Tensor):
    """
    Standard Softmax Attention.
    Softmax is a math function that squashes an array of numbers so they sum up to 1.0 (100%).
    """
    # The scores represent how much the current word cares about previous words.
    # F.softmax computes it. `dim=-1` means we apply it across the last dimension (the array of words).
    attention = F.softmax(scores, dim=-1)
    return attention

def simulate_differential_attention(scores_head_1: torch.Tensor, scores_head_2: torch.Tensor):
    """
    Differential Attention (Subtracting the noise baseline).
    Instead of one Attention Head, we use two, and subtract them.
    """
    # Head 1 calculates standard attention
    attn_1 = F.softmax(scores_head_1, dim=-1)
    
    # Head 2 calculates the 'noise' or baseline attention
    attn_2 = F.softmax(scores_head_2, dim=-1)
    
    # Subtracting cancels out the uniform noise.
    # torch.relu is an activation function: it turns any negative number into 0.
    # (JS equivalent: `Math.max(0, val)`)
    diff_attn = torch.relu(attn_1 - attn_2)
    return diff_attn

def run_diff_attn_demo():
    print("\n" + "=" * 50)
    print("🚀 DIFFERENTIAL ATTENTION (NOISE CANCELLATION)")
    print("=" * 50)
    
    # Simulate raw attention scores. Index 2 (5.0) is the highly relevant "Needle".
    # The others are irrelevant "Haystack" distractors.
    raw_scores_1 = torch.tensor([1.0, 1.2, 5.0, 1.1, 0.9])
    raw_scores_2 = torch.tensor([1.1, 1.1, 1.1, 1.1, 1.1]) # The uniform noise baseline
    
    logging.info("\n▶️ [STANDARD ATTENTION (Softmax)]")
    std_attn = simulate_standard_attention(raw_scores_1)
    
    # Python List Comprehension: `[f(x) for x in array]` 
    # (JS Equivalent: `array.map(x => f(x))`)
    formatted_std = [f"{x:.3f}" for x in std_attn.tolist()]
    logging.info(f"   Scores: {formatted_std}")
    logging.info(f"   > The distractors still steal ~6% of the focus due to Softmax.")
    
    logging.info("\n▶️ [DIFFERENTIAL ATTENTION (Subtraction)]")
    diff_attn = simulate_differential_attention(raw_scores_1, raw_scores_2)
    
    # Notice how the distractors are mathematically forced exactly to 0.000
    formatted_diff = [f"{x:.3f}" for x in diff_attn.tolist()]
    logging.info(f"   Scores: {formatted_diff}")
    logging.info(f"   > The distractors are mathematically zeroed out. Pure signal.")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Standard Softmax Attention forces all probabilities to sum to 1.0.")
    print("This means irrelevant words always get a tiny fraction of attention,")
    print("which creates massive noise in 100k+ context windows. Differential")
    print("Attention uses two heads and subtracts them. This cancels out the")
    print("baseline noise, allowing the model to focus 100% on the true signal,")
    print("drastically reducing hallucinations in long documents.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-16: DIFFERENTIAL ATTENTION ===\n")
    run_diff_attn_demo()
