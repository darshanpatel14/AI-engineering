import logging
import torch

# --- PREREQUISITES ---
# (We simulate the memory savings of Sparse Attention vs Dense Attention)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_dense_attention(seq_length: int) -> int:
    """
    Calculates compute operations for standard O(N^2) attention.
    'Dense' means every single token mathematically interacts with every other token.
    """
    # Math: (N * N) / 2
    # We divide by 2 because in causal language models, you can't look at FUTURE tokens,
    # so half the matrix is masked out (zeroed out).
    operations = (seq_length * seq_length) / 2 
    return int(operations) # `int()` drops the decimal (JS: `Math.floor()`)

def simulate_sparse_local_attention(seq_length: int, window_size: int) -> int:
    """
    Calculates compute operations for Sparse Local attention O(N * W).
    'Sparse' means we only do math for a small 'window' of tokens.
    """
    # Every token ONLY looks at the 'window_size' previous tokens.
    # The math scales linearly: N * window_size.
    operations = seq_length * window_size
    return int(operations)

def run_sparse_demo():
    print("\n" + "=" * 50)
    print("🚀 NATIVE SPARSE ATTENTION (O(N^2) BUSTING)")
    print("=" * 50)
    
    # Simulate a context window of 16,000 tokens (A short book)
    seq_length = 16000
    logging.info(f"▶️ [SEQUENCE LENGTH]: {seq_length} tokens\n")
    
    # 1. Dense Attention (The bottleneck)
    dense_ops = simulate_dense_attention(seq_length)
    # The `:,` formatting adds commas to large numbers (JS: `Number.toLocaleString()`)
    logging.info(f"   🔴 [DENSE O(N^2) COMPUTE]: {dense_ops:,} matrix operations")
    
    # 2. Sparse Attention (Local Window of 512 tokens)
    window = 512
    sparse_ops = simulate_sparse_local_attention(seq_length, window)
    logging.info(f"   🟢 [SPARSE O(N*W) COMPUTE]: {sparse_ops:,} matrix operations")
    
    # 3. Calculate Savings
    savings = (1 - (sparse_ops / dense_ops)) * 100
    logging.info(f"\n   ✅ [COMPUTE SAVINGS]: {savings:.2f}% reduction in math")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Standard Attention scales quadratically. If you double the context,")
    print("the math increases by 4x. This makes massive context windows (1M+ tokens)")
    print("computationally impossible with Dense matrices. Sparse Attention (like")
    print("BigBird or Longformer) forces the matrix to ignore 90%+ of the distant")
    print("tokens, turning an O(N^2) problem into a linear O(N) problem, saving")
    print("massive amounts of VRAM and Compute.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-17: SPARSE ATTENTION ===\n")
    run_sparse_demo()
