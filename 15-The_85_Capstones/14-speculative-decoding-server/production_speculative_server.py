import logging
import time

# --- PREREQUISITES ---
# pip install torch transformers accelerate
# Note: You need a GPU/MPS to see actual speedups. On a pure CPU, the overhead of 
# managing two models might actually make it slower.

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
except ImportError:
    logging.error("Missing libraries! Run: pip install torch transformers accelerate")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: LOAD THE MODELS
# ==========================================
def setup_speculative_decoding():
    """
    Loads both the massive Target Model and the tiny Draft Model.
    In a real production environment, this is usually handled by vLLM.
    Here we use HuggingFace Transformers for demonstration.
    """
    # For a local laptop lab, we use small models. 
    # Production: Target = Llama-3-70b, Draft = Llama-3-8b
    target_model_name = "gpt2-large" # ~770M params (The "Smart" Model)
    draft_model_name = "gpt2"        # ~124M params (The "Fast" Model)
    
    logging.info(f"🧠 [TARGET] Loading {target_model_name}...")
    tokenizer = AutoTokenizer.from_pretrained(target_model_name)
    target_model = AutoModelForCausalLM.from_pretrained(target_model_name)
    
    logging.info(f"⚡ [DRAFT] Loading {draft_model_name}...")
    draft_model = AutoModelForCausalLM.from_pretrained(draft_model_name)
    
    return tokenizer, target_model, draft_model

# ==========================================
# ENTERPRISE COMPONENT 2: BENCHMARKING
# ==========================================
def generate_and_benchmark(tokenizer, target_model, prompt: str, draft_model=None):
    """
    Generates text and calculates the Tokens Per Second (TPS).
    If draft_model is provided, it uses Speculative Decoding.
    """
    inputs = tokenizer(prompt, return_tensors="pt")
    
    # [WORST CASE MITIGATION]: If the draft model shares a different tokenizer, 
    # it will guess tokens the target model doesn't understand! 
    # (GPT2 and GPT2-Large share the same tokenizer, so we are safe).
    
    start_time = time.time()
    
    if draft_model:
        logging.info("\n🚀 Running SPECULATIVE Decoding (Target + Draft)...")
        # MAGIC: HuggingFace supports speculative decoding simply by passing assistant_model!
        outputs = target_model.generate(
            **inputs, 
            max_new_tokens=50, 
            assistant_model=draft_model, # This enables the Draft Model guessing!
            do_sample=False # Speculative decoding works best with greedy search (temperature=0)
        )
    else:
        logging.info("\n🐢 Running STANDARD Autoregressive Decoding (Target only)...")
        outputs = target_model.generate(
            **inputs, 
            max_new_tokens=50,
            do_sample=False
        )
        
    end_time = time.time()
    
    # Calculate Latency
    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    num_tokens = len(outputs[0]) - len(inputs["input_ids"][0])
    time_taken = end_time - start_time
    tps = num_tokens / time_taken
    
    print("-" * 50)
    print(f"Output: {generated_text}...")
    print(f"⏱️ Generation Time: {time_taken:.2f} seconds")
    print(f"🏎️ Tokens Per Second (TPS): {tps:.2f} tokens/sec")
    print("-" * 50)

# ==========================================
# ENTERPRISE COMPONENT 3: RUN LAB
# ==========================================
if __name__ == "__main__":
    print("\n=== PROJECT 14: SPECULATIVE DECODING SERVER ===\n")
    
    tokenizer, target, draft = setup_speculative_decoding()
    prompt = "The future of artificial intelligence in enterprise software architecture is"
    
    # Run the slow way
    generate_and_benchmark(tokenizer, target, prompt, draft_model=None)
    
    # Run the fast way
    generate_and_benchmark(tokenizer, target, prompt, draft_model=draft)
