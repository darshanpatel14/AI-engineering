import logging
import json

# --- PREREQUISITES ---
# (Simulating A2A Protocol with strict schema validation)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ValidatorMiddleware:
    def validate_a2a_payload(self, payload: dict):
        logging.info("   🛡️ [MIDDLEWARE]: Validating A2A Payload schema...")
        
        # Simulating a Pydantic / Zod schema check
        required_keys = {"intent", "data"}
        if not required_keys.issubset(payload.keys()):
            logging.error("      🚨 [VALIDATION FAILED]: Missing required A2A keys.")
            return False
            
        logging.info("      ✅ [VALIDATION PASSED]: Payload is clean.")
        return True

class BackendAgent:
    def process_a2a(self, payload: dict):
        logging.info(f"   🤖 [BACKEND AGENT]: Processing raw data. Intent: {payload['intent']}")
        return "Task Complete."

def run_a2a_demo():
    print("\n" + "=" * 50)
    print("🚀 A2A PROTOCOL (AGENT-TO-AGENT)")
    print("=" * 50)
    
    middleware = ValidatorMiddleware()
    backend = BackendAgent()
    
    # 1. Front-end Agent translates human text into A2A JSON
    logging.info("▶️ [FRONTEND AGENT]: Translating 'Book me a flight' into A2A JSON...")
    
    good_payload = {
        "intent": "BOOK_FLIGHT",
        "data": {"destination": "NYC"}
    }
    
    # 2. Validation
    if middleware.validate_a2a_payload(good_payload):
        # 3. Backend Execution
        backend.process_a2a(good_payload)
        
    print("")
    
    # Scenario 2: Hallucinated Schema
    logging.info("▶️ [FRONTEND AGENT]: Hallucinating a bad payload...")
    bad_payload = {
        "action_item": "BOOK_FLIGHT" # Missing 'intent' and 'data'
    }
    
    if not middleware.validate_a2a_payload(bad_payload):
        logging.warning("   🛑 [SYSTEM]: Payload rejected. Returning error to Frontend Agent.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Agents should not speak conversational English to each other. It wastes")
    print("tokens and causes unpredictable behavior. Implement an A2A Protocol.")
    print("Force your agents to communicate via strict JSON payloads, and use")
    print("Zod/Pydantic middleware to validate the payloads before they reach the")
    print("target agent. This brings traditional software reliability to LLM Swarms.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-12: A2A PROTOCOL ===\n")
    run_a2a_demo()
