import logging
import json

# --- PREREQUISITES ---
# (We simulate forcing an LLM to output strict JSON matching a schema)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# In JS/TypeScript, you would use Zod for this:
# const UserSchema = z.object({ name: z.string(), age: z.number() })
# In Python, we use Pydantic (simulated here via simple dictionary for demo).
USER_SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "number"},
        "is_developer": {"type": "boolean"}
    },
    "required": ["name", "age", "is_developer"]
}

def simulate_llm_structured_output(prompt: str, schema: dict) -> str:
    """
    Simulates an LLM returning guaranteed JSON.
    The engine forces the LLM to respect the schema provided.
    """
    logging.info(f"   ⚙️ [ENGINE]: Enforcing strict JSON grammar decoding...")
    
    # Even if the LLM *wanted* to say "Sure! Here is the data:", it is blocked.
    # It must output valid JSON.
    mock_json_string = '{"name": "Darshan", "age": 28, "is_developer": true}'
    return mock_json_string

def run_structured_demo():
    print("\n" + "=" * 50)
    print("🚀 STRUCTURED OUTPUTS (JSON MODE)")
    print("=" * 50)
    
    prompt = "Extract info from: Darshan is a 28 year old dev."
    
    logging.info("▶️ [SENDING PROMPT WITH SCHEMA]")
    logging.info(f"   Schema Required: {list(USER_SCHEMA['properties'].keys())}")
    
    # 1. Get raw string from LLM
    raw_output = simulate_llm_structured_output(prompt, USER_SCHEMA)
    logging.info(f"\n▶️ [RAW LLM OUTPUT]:\n   {raw_output}")
    
    # 2. Parse into native object (Python `json.loads` is identical to `JSON.parse`)
    parsed_object = json.loads(raw_output)
    
    logging.info("\n✅ [PARSED OBJECT]")
    # Now we can safely access properties without string parsing
    logging.info(f"   Name: {parsed_object['name']} (Type: {type(parsed_object['name']).__name__})")
    logging.info(f"   Age: {parsed_object['age']} (Type: {type(parsed_object['age']).__name__})")
    logging.info(f"   Dev: {parsed_object['is_developer']} (Type: {type(parsed_object['is_developer']).__name__})")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("To build AI apps, the LLM must return data structures, not text.")
    print("Always use libraries like Zod (JS) or Pydantic (Python) alongside")
    print("'Structured Outputs' API features. This guarantees the LLM will return")
    print("100% parsable JSON matching your exact schema, completely eliminating")
    print("the need for Regex or messy string splitting.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-03: STRUCTURED OUTPUTS ===\n")
    run_structured_demo()
