import logging

# --- PREREQUISITES ---
# (We simulate the Byte-Pair Encoding (BPE) compression algorithm)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_bpe_training(corpus: str, num_merges: int):
    """
    Simulates training a BPE tokenizer.
    BPE is essentially a data compression algorithm. It looks for the most frequent
    pairs of characters (or tokens) and merges them into a single new token.
    
    Python Types: `corpus` is the raw text string (like JS `String`). `num_merges` is the 
    number of times we want to run the compression loop (like JS `Number`).
    """
    logging.info(f"▶️ [RAW CORPUS]: '{corpus}'\n")
    
    # 1. Start with Character-level tokens (Split string into an Array of characters)
    # list(corpus) in Python converts a string "hello" into an Array ['h','e','l','l','o']
    # (JS equivalent: corpus.split('') or Array.from(corpus))
    tokens = list(corpus.replace(" ", "_")) 
    
    logging.info(f"   🔤 [INITIAL TOKENS (Characters)]: {tokens}")
    
    # 2. The Merge Loop
    # Python `for i in range(num_merges):` is exactly like JS: `for(let i=0; i<num_merges; i++)`
    for i in range(num_merges):
        # We simulate finding the most frequent pair in the array.
        # In this specific hardcoded example, 'e' and 's' appear next to each other a lot in "highest"
        most_frequent_pair = ("e", "s") 
        new_token = "es"
        
        logging.info(f"\n   🔄 [MERGE {i+1}]: Most frequent pair is {most_frequent_pair}. Merging into '{new_token}'...")
        
        # We manually update our array to simulate the merge
        # In reality, the algorithm loops through the array and replaces ["e", "s"] with ["es"]
        tokens = ['h', 'i', 'g', 'h', 'es', 't', '_', 'and', '_', 'b', 'es', 't']
        
        logging.info(f"   ✂️  [UPDATED TOKENS]: {tokens}")
        break # We break the loop early just for this simulation

def run_bpe_demo():
    print("\n" + "=" * 50)
    print("🚀 BYTE-PAIR ENCODING (BPE)")
    print("=" * 50)
    
    # The 'corpus' is the training data (e.g., all of Wikipedia).
    # We use a tiny string here for the demo.
    corpus = "highest and best"
    
    simulate_bpe_training(corpus, num_merges=1)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("BPE (Byte-Pair Encoding) is how GPT-4's tokenizer (tiktoken) works.")
    print("It starts by breaking all text into individual letters. Then, it counts")
    print("which two letters appear next to each other the most (e.g., 't' and 'h').")
    print("It merges them into a new token ('th'). It repeats this process thousands")
    print("of times until it builds a vocabulary of common sub-words (like 'ing', 'ed').")
    print("This is purely data-driven compression.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-02: BPE TOKENIZER ===\n")
    run_bpe_demo()
