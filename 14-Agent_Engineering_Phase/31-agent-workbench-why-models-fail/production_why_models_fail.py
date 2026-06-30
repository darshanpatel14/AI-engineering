import logging
import time

# --- PREREQUISITES ---
# (We simulate the 'Lost in the Middle' failure mode)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedLLM:
    """Simulates an LLM struggling with a massive prompt."""
    def generate(self, prompt: str) -> str:
        logging.info("   🧠 [LLM]: Processing prompt...")
        time.sleep(1)
        
        # If the critical constraint is buried in noise, the LLM ignores it
        if "IMPORTANT: Do not mention the word 'apple'" in prompt[100:300]:
            logging.info("   🧠 [LLM]: (Lost in the middle... I didn't pay attention to that constraint).")
            return "Here is a recipe for an apple pie."
        else:
            logging.info("   🧠 [LLM]: (Constraint is at the end. I see it clearly).")
            return "Here is a recipe for a cherry pie."

def run_failure_mode_demo():
    print("\n" + "=" * 50)
    print("🚀 WHY MODELS FAIL: INSTRUCTION NEGLECT")
    print("=" * 50)
    
    llm = SimulatedLLM()
    
    logging.info("\n--- TEST 1: THE BURIED CONSTRAINT ---")
    bad_prompt = (
        "You are a helpful chef. " + 
        "Here is a bunch of background info about cooking history... " * 5 + 
        "IMPORTANT: Do not mention the word 'apple'. " + 
        "Also, here is some info about baking temperatures... " * 5 + 
        "Give me a fruit pie recipe."
    )
    result_1 = llm.generate(bad_prompt)
    logging.info(f"   ❌ [RESULT]: {result_1}")
    
    
    logging.info("\n--- TEST 2: THE RECENCY BIAS FIX ---")
    good_prompt = (
        "You are a helpful chef. " + 
        "Here is a bunch of background info about cooking history... " * 5 + 
        "Also, here is some info about baking temperatures... " * 5 + 
        "Give me a fruit pie recipe. IMPORTANT: Do not mention the word 'apple'."
    )
    result_2 = llm.generate(good_prompt)
    logging.info(f"   ✅ [RESULT]: {result_2}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("LLMs suffer from the 'Lost in the Middle' phenomenon. If you bury a")
    print("critical instruction (like a JSON schema or a safety constraint) in")
    print("the middle of a massive 5,000 token System Prompt, the model will ignore it.")
    print("Always put your most critical constraints at the very END of the prompt.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-31: WHY MODELS FAIL ===\n")
    run_failure_mode_demo()
