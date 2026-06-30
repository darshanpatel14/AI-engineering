import logging

# --- PREREQUISITES ---
# pip install torch transformers peft trl datasets
# Requires a GPU (CUDA) or a Mac with Apple Silicon (MPS).

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments
    from peft import LoraConfig, get_peft_model
    from trl import SFTTrainer
    from datasets import Dataset
except ImportError:
    logging.error("Missing libraries! Run: pip install torch transformers peft trl datasets")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: DATA PREPARATION
# ==========================================
def load_mock_dataset():
    """
    In production, you load JSONL files with thousands of examples.
    Here we create a tiny mock dataset demonstrating Instruction Tuning.
    """
    logging.info("📊 [DATASET] Loading instruction-tuning dataset...")
    data = {
        "text": [
            "### Instruction: What is the capital of France?\n### Response: The capital is Paris.",
            "### Instruction: Who wrote Hamlet?\n### Response: William Shakespeare wrote Hamlet.",
            "### Instruction: What is 2+2?\n### Response: The answer is 4."
        ]
    }
    return Dataset.from_dict(data)

# ==========================================
# ENTERPRISE COMPONENT 2: THE LORA CONFIG
# ==========================================
def setup_model_for_lora(model_name: str = "gpt2"):
    """
    Loads a base model and injects the Low-Rank Adaptation (LoRA) matrices.
    Using 'gpt2' here just so it runs fast on a laptop, but in production, 
    you would use 'meta-llama/Llama-3-8b'.
    """
    logging.info(f"🧠 [MODEL] Loading base model: {model_name}")
    
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    tokenizer.pad_token = tokenizer.eos_token # Crucial for batching
    
    # Load base model
    model = AutoModelForCausalLM.from_pretrained(model_name)
    
    # The LoRA Configuration
    # r=8 means the rank of the adapter matrices. Smaller = faster but less expressive.
    # target_modules defines WHERE to attach the adapters. Usually "q_proj" and "v_proj" (Attention heads).
    lora_config = LoraConfig(
        r=8,
        lora_alpha=32,
        target_modules=["c_attn"], # 'c_attn' is specific to GPT-2's architecture. Llama uses q_proj/v_proj.
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM"
    )
    
    # This magically freezes the base model and attaches the trainable adapters!
    peft_model = get_peft_model(model, lora_config)
    peft_model.print_trainable_parameters()
    
    return peft_model, tokenizer

# ==========================================
# ENTERPRISE COMPONENT 3: THE TRAINING LOOP
# ==========================================
def run_training_pipeline():
    dataset = load_mock_dataset()
    model, tokenizer = setup_model_for_lora()
    
    logging.info("\n⚙️ [TRAINING] Configuring SFTTrainer...")
    
    # [WORST CASE MITIGATION]: To prevent OOM crashes, we keep per_device_train_batch_size=1
    # and use gradient_accumulation_steps=4.
    training_args = TrainingArguments(
        output_dir="./lora_results",
        per_device_train_batch_size=1,
        gradient_accumulation_steps=4,
        learning_rate=2e-4,
        logging_steps=1,
        max_steps=10, # Just for testing
        save_strategy="no", # Don't fill up the hard drive
        optim="adamw_torch"
    )
    
    # SFTTrainer handles all the nasty PyTorch tensor math automatically.
    trainer = SFTTrainer(
        model=model,
        train_dataset=dataset,
        dataset_text_field="text", # Tell it which column holds the prompt
        max_seq_length=128,
        args=training_args,
    )
    
    logging.info("🚀 [TRAINING] Starting Fine-Tuning process...")
    # trainer.train() # <--- UNCOMMENT THIS TO ACTUALLY TRAIN THE MODEL!
    logging.info("✅ Training simulation complete. (Uncomment trainer.train() to execute)")
    
    logging.info("💾 [SAVE] In production, use model.save_pretrained('./final_adapter') to save the LoRA weights.")

if __name__ == "__main__":
    print("\n=== PROJECT 07: END-TO-END FINE-TUNING PIPELINE ===\n")
    run_training_pipeline()
