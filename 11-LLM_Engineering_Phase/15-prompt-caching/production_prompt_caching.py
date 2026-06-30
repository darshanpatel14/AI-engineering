import logging

# --- PREREQUISITES ---
# (We simulate structuring a prompt for optimal Prompt Caching)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_openai_cache(previous_prompt: str, new_prompt: str) -> bool:
    """
    Simulates OpenAI's prefix-matching cache logic.
    If the first 1000 characters of the new prompt exactly match the previous prompt,
    it triggers a massive discount.
    """
    # Simple simulation: Check if the first 20 chars match exactly
    if previous_prompt[:20] == new_prompt[:20]:
        return True
    return False

def run_prompt_caching_demo():
    print("\n" + "=" * 50)
    print("🚀 PROMPT CACHING (PREFIX MATCHING)")
    print("=" * 50)
    
    heavy_document = "THIS IS A 100,000 WORD DOCUMENT..." * 2
    
    logging.info("▶️ [SCENARIO A: THE WRONG WAY (Dynamic Prefix)]")
    # Placing the changing user question at the TOP breaks the prefix match
    bad_prompt_1 = f"User Question: What is page 1?\n\n{heavy_document}"
    bad_prompt_2 = f"User Question: What is page 2?\n\n{heavy_document}"
    
    hit = simulate_openai_cache(bad_prompt_1, bad_prompt_2)
    logging.info(f"   Prompt 1: {bad_prompt_1[:40]}...")
    logging.info(f"   Prompt 2: {bad_prompt_2[:40]}...")
    logging.info(f"   Result: Cache Hit = {hit} (Paid full price for 100k tokens twice! ❌)")
    
    logging.info("\n▶️ [SCENARIO B: THE RIGHT WAY (Static Prefix)]")
    # Placing the massive, static document at the TOP ensures the prefix matches perfectly
    good_prompt_1 = f"{heavy_document}\n\nUser Question: What is page 1?"
    good_prompt_2 = f"{heavy_document}\n\nUser Question: What is page 2?"
    
    hit = simulate_openai_cache(good_prompt_1, good_prompt_2)
    logging.info(f"   Prompt 1: {good_prompt_1[:40]}...")
    logging.info(f"   Prompt 2: {good_prompt_2[:40]}...")
    logging.info(f"   Result: Cache Hit = {hit} (Got a 50% discount on the second call! ✅)")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Prompt Caching is an automatic feature in modern APIs, but it only")
    print("works if the *prefix* of your prompt remains identical across calls.")
    print("If you inject a timestamp or a dynamic user question at the very top")
    print("of your System Prompt, the API will see it as a brand new string and")
    print("charge you full price. Always place massive, static context documents")
    print("at the top, and append the dynamic user question at the very bottom.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-15: PROMPT CACHING ===\n")
    run_prompt_caching_demo()
