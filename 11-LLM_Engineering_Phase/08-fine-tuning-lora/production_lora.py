import logging
import torch

# --- PREREQUISITES ---
# (We simulate how a tiny LoRA adapter modifies a massive frozen neural network layer)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_lora_forward_pass():
    print("\n" + "=" * 50)
    print("🚀 FINE-TUNING (LoRA - Low Rank Adaptation)")
    print("=" * 50)
    
    # Simulate a single input token (a 4-dimensional math vector)
    x = torch.tensor([[1.0, 2.0, 3.0, 4.0]])
    logging.info(f"▶️ [INPUT (X)]: {x.tolist()}")
    
    # 1. THE MASSIVE FROZEN BASE MODEL
    # In reality, this is a 4096 x 4096 matrix. It is FROZEN (requires_grad=False).
    # We cannot change these numbers because it takes too much RAM to calculate the gradients.
    W_base = torch.randn(4, 4) 
    
    # Standard output: input multiplied by the base weights
    # (JS: a massive matrix multiplication loop)
    base_output = torch.matmul(x, W_base)
    
    # 2. THE TINY LoRA ADAPTER
    # Instead of making a new 4x4 matrix, LoRA uses two tiny matrices (4x1 and 1x4).
    # 4x1 + 1x4 = 8 parameters to train. 
    # If we trained a 4x4, it would be 16 parameters to train.
    # In a 4096x4096 layer, the savings are astronomical (99% fewer parameters to train).
    
    # Matrix A (Down-projection)
    LoRA_A = torch.randn(4, 1) # Only 4 numbers!
    
    # Matrix B (Up-projection)
    # Starts at exactly zero so before training begins, the LoRA does absolutely nothing.
    LoRA_B = torch.zeros(1, 4) 
    
    logging.info("\n▶️ [BEFORE TRAINING (LoRA B is Zero)]")
    # Math: X * A * B
    lora_output_untrained = torch.matmul(torch.matmul(x, LoRA_A), LoRA_B)
    
    # Final Output = Base Output + LoRA Output
    final_untrained = base_output + lora_output_untrained
    
    # Notice it is mathematically identical to the base model!
    logging.info(f"   Base Output: {base_output.tolist()[0]}")
    logging.info(f"   Final Output: {final_untrained.tolist()[0]}")
    
    logging.info("\n▶️ [AFTER TRAINING (LoRA B learns values)]")
    # We simulate the AI learning over time. LoRA_B now has numbers in it.
    LoRA_B_trained = torch.randn(1, 4)
    
    lora_output_trained = torch.matmul(torch.matmul(x, LoRA_A), LoRA_B_trained)
    final_trained = base_output + lora_output_trained
    
    logging.info(f"   Base Output (FROZEN): {base_output.tolist()[0]}")
    logging.info(f"   LoRA Adapter Output:  {lora_output_trained.tolist()[0]}")
    logging.info(f"   Final Altered Output: {final_trained.tolist()[0]}")
    
    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Fine-tuning requires massive VRAM because you have to store the 'Gradients'")
    print("(math updates) for every single weight. LoRA freezes the massive base")
    print("model so you don't calculate gradients for it. Instead, you attach tiny")
    print("'sidecar' matrices (Adapters) and only train them. The final output is")
    print("simply the Base Model Output + The Adapter Output. This allows you to")
    print("train a 70B model on a single consumer GPU in a few hours.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-08: LoRA ===\n")
    simulate_lora_forward_pass()
