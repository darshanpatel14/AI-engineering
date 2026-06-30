import logging
import torch

# --- PREREQUISITES ---
# (We simulate the forward pass of a Transformer during Pre-Training)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_transformer_forward_pass():
    print("\n" + "=" * 50)
    print("🚀 PRE-TRAINING (TRANSFORMER ARCHITECTURE)")
    print("=" * 50)
    
    # 1. Input Data
    # Shape: (1 Batch, 3 Tokens)
    input_tokens = torch.tensor([[101, 102, 103]])
    logging.info(f"▶️ [INPUT TOKENS]: {input_tokens.tolist()}")
    
    # 2. Token Embeddings (Vector Lookup)
    # We simulate converting Token IDs into dense Math Vectors (Embeddings)
    # The GPU doesn't understand "101". It understands an array of 5 floats: [0.1, -0.4, 0.8...]
    hidden_dim = 5
    logging.info(f"\n   ⚙️ [EMBEDDING LAYER]: Converting tokens to {hidden_dim}D Vectors...")
    # torch.randn generates a matrix of random numbers (like Math.random() but for whole arrays)
    # Shape becomes: (Batch 1, Tokens 3, Dimension 5)
    embedded_x = torch.randn(1, 3, hidden_dim) 
    
    # 3. Transformer Block (Self-Attention + MLP)
    # In reality, this is where the O(N^2) Math happens. The tokens look at each other
    # and update their values based on context.
    logging.info("   ⚙️ [TRANSFORMER BLOCKS]: Executing Self-Attention and MLP layers...")
    # We simulate the math by just multiplying the vectors by a random "weights" matrix
    # torch.matmul is Matrix Multiplication (The core math operation of all AI)
    weights = torch.randn(hidden_dim, hidden_dim)
    transformer_output = torch.matmul(embedded_x, weights) 
    
    # 4. Linear Head (Predicting the next token)
    # We project the 5-dimensional math vectors back into a massive array representing our entire Vocabulary
    vocab_size = 1000
    logging.info(f"   ⚙️ [LINEAR HEAD]: Projecting {hidden_dim}D vectors into {vocab_size}D Vocabulary Logits...")
    
    # The output is "Logits" - raw, unnormalized scores for every single word in the dictionary
    head_weights = torch.randn(hidden_dim, vocab_size)
    logits = torch.matmul(transformer_output, head_weights) 
    
    # We just look at the predictions for the final token (Index -1 in Python means the last element of the array. JS equivalent: array[array.length - 1])
    final_token_logits = logits[0, -1, :] 
    
    # 5. Softmax (Converting raw scores to Probabilities)
    # Softmax is a math function that takes an array of numbers and squashes them so they all sum up to exactly 1.0 (100%)
    # This turns raw scores into Percentages (e.g., 80% chance the next word is "cat")
    probabilities = torch.softmax(final_token_logits, dim=-1)
    
    # torch.argmax finds the index of the highest number in the array. 
    # (JS equivalent: Math.max(...array) and finding its index)
    predicted_token_id = torch.argmax(probabilities).item()
    confidence = probabilities[predicted_token_id].item() * 100
    
    logging.info(f"\n✅ [MODEL PREDICTION]: Predicted Token ID {predicted_token_id} with {confidence:.2f}% confidence.")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("The Pre-Training pipeline: Token IDs are converted into floating-point Vectors.")
    print("These vectors pass through Transformer blocks (Self-Attention) where they mix")
    print("context. Finally, a Linear Head projects the vectors into 'Logits' (scores for")
    print("every word in the dictionary). The word with the highest score is the prediction.")
    print("If it guesses wrong, PyTorch uses calculus (Backpropagation) to adjust the weights.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-04: PRE-TRAINING ===\n")
    simulate_transformer_forward_pass()
