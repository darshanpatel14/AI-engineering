import logging

# --- PREREQUISITES ---
# (We simulate the VRAM vs Compute tradeoff of Gradient Checkpointing)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_training(num_layers: int, use_checkpointing: bool):
    """
    Simulates training a Neural Network with and without Gradient Checkpointing.
    Gradient Checkpointing throws away intermediate math data to save VRAM, 
    but has to recalculate it later, costing CPU/GPU time.
    """
    vram_used = 0
    compute_time = 0
    
    # Python `not` keyword (JS: `!use_checkpointing`)
    if not use_checkpointing:
        logging.info("\n▶️ [STANDARD TRAINING (No Checkpointing)]")
        
        # Forward pass: Save all activations (Math outputs from each layer)
        # Python `range(N)` loops from 0 to N-1 (JS: `for(let i=0; i<N; i++)`)
        for layer in range(num_layers):
            vram_used += 10 # 10MB per layer activation
            compute_time += 1 # 1 unit of time
        logging.info("   Forward Pass Complete. VRAM heavily utilized.")
        
        # Backward pass: Uses saved activations to calculate Gradients (updates weights)
        for layer in range(num_layers):
            compute_time += 1 # Fast, we have the data
            vram_used -= 10 # Free memory as we go backwards
            
    else:
        logging.info("\n▶️ [GRADIENT CHECKPOINTING (Every 10th Layer)]")
        
        # Forward pass: Only save every 10th activation
        for layer in range(num_layers):
            compute_time += 1
            # Python Modulo `%` operator checks for remainder (JS: `layer % 10 === 0`)
            if layer % 10 == 0:
                vram_used += 10 # Only save a checkpoint here!
            # Throw away other activations to save massive VRAM!
            
        logging.info("   Forward Pass Complete. VRAM usage is minimal.")
        
        # Backward pass: Must re-calculate missing activations
        for layer in range(num_layers):
            if layer % 10 != 0:
                # We threw this away. Must recalculate the math!
                # This is the "Compute Penalty" for saving VRAM.
                compute_time += 0.5 
            compute_time += 1
            if layer % 10 == 0:
                vram_used -= 10

    # Returns a Tuple (Array) of two values
    return vram_used, compute_time

def run_checkpointing_demo():
    print("\n" + "=" * 50)
    print("🚀 GRADIENT CHECKPOINTING")
    print("=" * 50)
    
    layers = 100
    
    # 1. Standard Training
    std_vram, std_time = simulate_training(layers, False)
    
    # The max VRAM is hit right at the end of the forward pass
    logging.info(f"   🔴 Max VRAM required: 1000 MB")
    logging.info(f"   ⚡ Compute Time: {std_time} units")
    
    # 2. Checkpointing Training
    chk_vram, chk_time = simulate_training(layers, True)
    
    # We only stored 10 checkpoints instead of 100 activations
    logging.info(f"   🟢 Max VRAM required: 100 MB (90% Savings!)")
    logging.info(f"   🐌 Compute Time: {chk_time} units (20% Slower)")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("During training, the Forward Pass generates massive 'Activations'")
    print("that are required for the Backward Pass. Storing them causes OOM errors.")
    print("Gradient Checkpointing throws away 90% of these activations to save")
    print("VRAM, and simply re-calculates them on the fly during the backward pass.")
    print("It is the ultimate trick to train a 70B model on an 80GB GPU. You trade")
    print("a 20% slowdown in speed for a massive reduction in memory.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-34: GRADIENT CHECKPOINTING ===\n")
    run_checkpointing_demo()
