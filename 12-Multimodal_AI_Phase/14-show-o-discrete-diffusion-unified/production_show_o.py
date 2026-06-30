import logging
import time

# --- PREREQUISITES ---
# (We simulate generating TEXT using Image Diffusion math)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_discrete_text_diffusion(target_sentence: str):
    """
    Simulates Show-o. It doesn't generate left-to-right.
    It generates the whole sentence at once, starting with noise (masks).
    """
    words = target_sentence.split()
    total_words = len(words)
    
    logging.info(f"   ⚙️ [SHOW-O MODEL]: Initializing {total_words} discrete tokens...")
    
    # Step 0: 100% Noise (All Masks)
    # JS: `let sequence = new Array(total_words).fill("<MASK>")`
    sequence = ["<MASK>"] * total_words
    logging.info(f"   Step 0 (100% Noise): {' '.join(sequence)}")
    
    # Step 1: 50% Denoised
    time.sleep(0.5)
    sequence[0] = words[0] # The
    sequence[-1] = words[-1] # ball
    logging.info(f"   Step 1 ( 50% Noise): {' '.join(sequence)}")
    
    # Step 2: 10% Denoised (Fixing a mistake!)
    time.sleep(0.5)
    sequence[1] = "red" # Whoops, it guessed red.
    sequence[2] = words[2]
    logging.info(f"   Step 2 ( 10% Noise): {' '.join(sequence)}  <- (Notice the mistake 'red')")
    
    # Step 3: 0% Noise (Final Result)
    # Because it is diffusion, it can go back and fix the word 'red' to 'blue'
    time.sleep(0.5)
    sequence[1] = words[1]
    logging.info(f"   Step 3 (  0% Noise): {' '.join(sequence)}  <- (Mistake fixed!)")
    
    return " ".join(sequence)

def run_show_o_demo():
    print("\n" + "=" * 50)
    print("🚀 SHOW-O (DISCRETE DIFFUSION FOR TEXT)")
    print("=" * 50)
    
    target = "The blue bouncy ball"
    
    logging.info("▶️ [GENERATING TEXT VIA DIFFUSION]")
    final_output = simulate_discrete_text_diffusion(target)
    
    logging.info(f"\n   ✅ [FINAL OUTPUT]: {final_output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Standard LLMs are like typewriters: they only move forward. If they")
    print("make a mistake, they cannot backspace. Show-o treats Text exactly like")
    print("a blurry Image. It generates the entire sentence at once, and refines it")
    print("over multiple passes. This allows the AI to self-correct grammar and logic")
    print("flaws before you ever see the final output, at the cost of slower generation.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-14: SHOW-O ===\n")
    run_show_o_demo()
