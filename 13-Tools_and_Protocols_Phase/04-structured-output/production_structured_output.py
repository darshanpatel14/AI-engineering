import logging
import json

# --- PREREQUISITES ---
# (We simulate the difference between Prompting for JSON and Structured Output)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_legacy_json_prompt():
    """The old way: Begging the LLM to output JSON."""
    logging.info("   ▶️ [LEGACY PROMPTING (2022 Era)]")
    
    # The LLM tries to be helpful, but includes markdown and conversational text.
    llm_output = "```json\n{\n  \"name\": \"Alice\",\n  \"age\": 30\n}\n```\nHope this helps!"
    
    try:
        data = json.loads(llm_output)
        logging.info("      ✅ Success (Miracle)")
    except Exception as e:
        logging.error(f"      ❌ JSON Parse Error: {e}")

def simulate_structured_output():
    """The new way: Constrained Decoding (Strict True)"""
    logging.info("\n   ▶️ [STRUCTURED OUTPUT (Modern Era)]")
    
    # The API engine physically prevents the LLM from outputting anything but JSON.
    # It mathematically forces the output to match your Pydantic/Zod schema.
    llm_output = '{"name": "Alice", "age": 30}'
    
    try:
        data = json.loads(llm_output)
        logging.info(f"      ✅ Success! Data is perfectly typed: {data}")
    except Exception as e:
        logging.error(f"      ❌ JSON Parse Error: {e}")

def run_structured_output_demo():
    print("\n" + "=" * 50)
    print("🚀 STRUCTURED OUTPUT (CONSTRAINED DECODING)")
    print("=" * 50)
    
    simulate_legacy_json_prompt()
    simulate_structured_output()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never write prompts that say 'Return ONLY JSON'. Instead, use the")
    print("modern `response_format` or `structured_outputs` parameters in the API.")
    print("By passing a Zod or Pydantic schema, the inference engine applies")
    print("Constrained Decoding, making it mathematically impossible for the LLM")
    print("to return a string when your database expects an integer.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-04: STRUCTURED OUTPUT ===\n")
    run_structured_output_demo()
