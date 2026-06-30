import logging
import torch # PyTorch: The standard math/AI library (Think of it as a massive NumPy or Math object on steroids)

# --- PREREQUISITES ---
# (We simulate creating Input (X) and Target (Y) data batches for an LLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_dataloader():
    print("\n" + "=" * 50)
    print("🚀 DATA PIPELINES (Autoregressive Data Slicing)")
    print("=" * 50)
    
    # 1. A simulated document converted into Token IDs (Numbers)
    # torch.tensor is PyTorch's version of an Array. It represents a matrix of numbers that
    # the GPU can process extremely fast. 
    # (JS equivalent: A typed array like Float32Array or a standard Array [101, 102...])
    document_tokens = torch.tensor([101, 102, 103, 104, 105, 106, 107])
    logging.info(f"▶️ [RAW DOCUMENT TOKENS]: {document_tokens.tolist()}") # .tolist() converts tensor back to standard Python List/Array
    
    # We want a context window (batch size) of 4 tokens.
    context_length = 4
    
    logging.info(f"\n   ⚙️ [SLICING BATCHES]: Context Window = {context_length}")
    
    # Python array slicing: `array[start:end]`. (JS equivalent: `array.slice(start, end)`)
    # Autoregressive means "predict the next token". 
    # So if Input is Tokens 1-4, Target (Label) is Tokens 2-5 (shifted right by 1).
    
    # X is the Input we give the model
    x_batch = document_tokens[0 : context_length]
    
    # Y is the correct Answer (Label) we want the model to predict
    # Notice it is shifted by exactly 1 position compared to X.
    y_batch = document_tokens[1 : context_length + 1]
    
    logging.info(f"   🟢 [INPUT (X)]:  {x_batch.tolist()}")
    logging.info(f"   🔴 [TARGET (Y)]: {y_batch.tolist()}")
    
    logging.info("\n   🧠 [WHAT THE MODEL LEARNS]:")
    
    # Python `zip(list1, list2)` iterates over two arrays simultaneously.
    # JS equivalent: `x_batch.forEach((x, i) => { const y = y_batch[i]; ... })`
    for i, (context, target) in enumerate(zip(x_batch, y_batch)):
        # x_batch[:i+1] gets all elements from start up to current index
        context_so_far = x_batch[:i+1].tolist()
        logging.info(f"      Given context: {context_so_far}  -> Must predict: {target.item()}") # .item() gets the raw JS-like Number from the PyTorch tensor

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("LLMs are 'Autoregressive' (they predict the Next Token).")
    print("To train them, you don't need humans to label data. You just take a")
    print("document, slice a chunk of text as the Input (X), and take the exact same")
    print("chunk shifted by 1 token to the right as the Target (Y). This is called")
    print("'Self-Supervised Learning' and it is why we can train on the entire Internet.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-03: DATA PIPELINES ===\n")
    simulate_dataloader()
