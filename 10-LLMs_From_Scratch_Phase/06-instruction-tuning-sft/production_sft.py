import logging
import torch

# --- PREREQUISITES ---
# (We simulate ChatML formatting and Target Masking for SFT)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# Type hints: Takes 3 strings, returns 1 string
def format_chatml(system_msg: str, user_msg: str, assistant_msg: str) -> str:
    """
    Wraps raw text in standard ChatML special tokens.
    This tells the LLM the difference between the User speaking and the Assistant speaking.
    """
    # f-strings allow multi-line string interpolation, exactly like JS template literals (`)
    prompt = (
        f"<|system|>\n{system_msg}<|end|>\n"
        f"<|user|>\n{user_msg}<|end|>\n"
        f"<|assistant|>\n{assistant_msg}<|end|>"
    )
    return prompt

def simulate_target_masking():
    print("\n" + "=" * 50)
    print("🚀 INSTRUCTION TUNING (SFT & MASKING)")
    print("=" * 50)
    
    sys = "You are a helpful AI."
    user = "What is 2+2?"
    assistant = "The answer is 4."
    
    chatml_string = format_chatml(sys, user, assistant)
    logging.info("▶️ [FORMATTED TRAINING STRING]:\n")
    logging.info(chatml_string)
    
    # 2. Simulate Tokenization and Masking
    # In reality, this is done by checking Token IDs (Numbers) against the <|assistant|> token ID.
    logging.info("\n▶️ [LOSS MASKING]:")
    
    # We assign -100 to tokens we DO NOT want to train the model to predict.
    # Why -100? Because PyTorch's `CrossEntropyLoss` function is hardcoded to ignore the label `-100`.
    # (Think of it as setting a flag `shouldTrain: false` in JS)
    
    # We only want the model to learn to predict the Assistant's answer, NOT the user's question!
    mask = [
        {"token": "<|system|>", "label": -100},
        {"token": "You are a helpful AI.", "label": -100},
        {"token": "<|user|>", "label": -100},
        {"token": "What is 2+2?", "label": -100},
        {"token": "<|assistant|>", "label": -100}, # The prompt ends here
        {"token": "The", "label": 1},   # Start training here!
        {"token": "answer", "label": 1},
        {"token": "is", "label": 1},
        {"token": "4.", "label": 1},
        {"token": "<|end|>", "label": 1},
    ]
    
    # Python `for item in mask:` is like JS `for (const item of mask) { ... }`
    for item in mask:
        if item["label"] == -100:
            logging.info(f"   🚫 IGNORE LOSS: '{item['token']}'")
        else:
            logging.info(f"   ✅ TRAIN ON:   '{item['token']}'")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Base models only know how to auto-complete text. SFT (Instruction Tuning)")
    print("teaches them the Q&A format. Crucially, during training, you must 'mask'")
    print("out the user's prompt (setting PyTorch labels to -100). The model should")
    print("only be mathematically penalized for failing to predict the Assistant's")
    print("response, otherwise it will try to learn how to imitate the User.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-06: INSTRUCTION TUNING (SFT) ===\n")
    simulate_target_masking()
