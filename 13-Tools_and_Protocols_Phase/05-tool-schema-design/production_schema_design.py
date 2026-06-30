import logging
import json

# --- PREREQUISITES ---
# (We simulate how an LLM reacts to poorly designed vs well designed schemas)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_with_lazy_schema(user_prompt: str):
    """
    A lazy schema uses generic names and no descriptions.
    (JS Analogy: `z.object({ date: z.string(), curr: z.string() })`)
    """
    logging.info("   ▶️ [LAZY SCHEMA]:")
    lazy_schema = {
        "date": "string",
        "curr": "string"
    }
    
    # The LLM has to guess what format you want.
    # It might output "next tuesday" and "dollars", which will crash your database.
    predicted_args = {"date": "next tuesday", "curr": "dollars"}
    logging.info(f"      LLM Guessed: {predicted_args}")
    logging.info("      ❌ CRASH: Database expected 'YYYY-MM-DD' and 'USD'.")

def simulate_llm_with_engineered_schema(user_prompt: str):
    """
    An engineered schema uses explicit names, enums, and heavy descriptions.
    """
    logging.info("\n   ▶️ [ENGINEERED SCHEMA]:")
    engineered_schema = {
        "execution_date_iso8601": {
            "type": "string",
            "description": "The exact date to execute the trade, formatted strictly as YYYY-MM-DD."
        },
        "target_currency": {
            "type": "string",
            "enum": ["USD", "EUR", "GBP"],
            "description": "The currency ticker. If the user says 'dollars', use USD."
        }
    }
    
    # The LLM's attention mechanism is forced to obey the explicit constraints.
    predicted_args = {"execution_date_iso8601": "2023-11-14", "target_currency": "USD"}
    logging.info(f"      LLM Generated: {predicted_args}")
    logging.info("      ✅ SUCCESS: Perfect data types and formatting.")

def run_schema_demo():
    print("\n" + "=" * 50)
    print("🚀 TOOL SCHEMA DESIGN (PROMPT ENGINEERING JSON)")
    print("=" * 50)
    
    user_request = "I want to buy some dollars next tuesday."
    logging.info(f"👤 [USER]: '{user_request}'\n")
    
    simulate_llm_with_lazy_schema(user_request)
    simulate_llm_with_engineered_schema(user_request)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("If your AI Agent is failing to call tools correctly, 99% of the time")
    print("it is NOT the LLM's fault. It is your schema's fault. You must treat")
    print("your Zod/Pydantic schemas as literal English instructions for the AI.")
    print("Use Enums instead of strings wherever possible. Use highly descriptive")
    print("key names. Write full paragraphs for your field descriptions.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-05: SCHEMA DESIGN ===\n")
    run_schema_demo()
