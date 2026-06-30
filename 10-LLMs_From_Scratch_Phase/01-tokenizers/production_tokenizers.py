import logging # Similar to `console` in Node.js, used for printing output.

# --- PREREQUISITES ---
# (We simulate how an LLM Tokenizer works in production)

# Configure the logging system (think of this as setting up a custom console.log format)
logging.basicConfig(level=logging.INFO, format='%(message)s')

# Python Type Hinting: `text: str` means 'text' should be a string (like TypeScript: `text: string`)
# `-> list[str]` means the function returns an Array of strings (like `string[]` in TypeScript).
def simulate_word_tokenization(text: str) -> list[str]:
    """
    Simulates a basic Word-level tokenizer.
    (This is the old, bad way of tokenizing).
    """
    logging.info(f"   📝 [RAW TEXT]: '{text}'") # f-strings in Python are like Template Literals in JS: `...${text}...`
    
    # .split(" ") works exactly like string.split(" ") in JS. 
    # It chops the string into an Array based on spaces.
    tokens = text.split(" ")
    
    logging.info(f"   ✂️  [WORD TOKENS]: {tokens}")
    logging.info(f"   📊 [VOCAB SIZE]: 1,000,000+ words required (Very Bad)")
    return tokens

def simulate_subword_tokenization(text: str) -> list[str]:
    """
    Simulates Sub-word tokenization (BPE/WordPiece) used by GPT-4 and Llama.
    (This is the modern, good way of tokenizing).
    """
    logging.info(f"\n   📝 [RAW TEXT]: '{text}'")
    
    # In reality, a tokenizer uses a massive dictionary (Vocabulary) trained on gigabytes of data.
    # We are mocking the result here. Notice how "Tokenizer" is split into pieces.
    # In JS, this would just be an Array of strings: ["The", "Token", "izer", ...]
    sub_word_tokens = ["The", "Token", "izer", "can", "handle", "un", "known", "words", "!"]
    
    logging.info(f"   ✂️  [SUB-WORD TOKENS]: {sub_word_tokens}")
    logging.info(f"   📊 [VOCAB SIZE]: ~50,000 to 100,000 tokens (Optimal)")
    return sub_word_tokens

def run_demo():
    # In Python, multiplication on a string `"=" * 50` creates a string of 50 equals signs.
    # (JS equivalent: "=".repeat(50))
    print("\n" + "=" * 50)
    print("🚀 TOKENIZER SIMULATION")
    print("=" * 50)
    
    sample_text = "The Tokenizer can handle unknown words!"
    
    logging.info("▶️ [SCENARIO A: WORD TOKENIZATION]")
    simulate_word_tokenization(sample_text)
    
    logging.info("\n▶️ [SCENARIO B: SUB-WORD TOKENIZATION (BPE)]")
    simulate_subword_tokenization(sample_text)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("A Neural Network cannot read English text (strings). It can only read numbers (Math).")
    print("Tokenizers convert Strings into Arrays of Numbers (Token IDs).")
    print("Modern LLMs use Sub-Word Tokenization (like BPE) because it keeps the vocabulary")
    print("size small (approx 50k - 100k) while never encountering an 'Unknown' word, because")
    print("it can always break a weird word down into individual letters if needed.")

# In Python, `if __name__ == "__main__":` is the standard way to define the "entry point" of a script.
# It means "If this file is run directly (not imported as a module), execute this code."
# It is very similar to `if (require.main === module)` in Node.js.
if __name__ == "__main__":
    print("\n=== TOPIC 10-01: TOKENIZERS ===\n")
    run_demo()
