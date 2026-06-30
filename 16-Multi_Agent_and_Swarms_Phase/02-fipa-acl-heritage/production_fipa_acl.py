import logging
import json

# --- PREREQUISITES ---
# (Simulating FIPA-style structured message passing between Agents)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SwarmOrchestrator:
    def route_message(self, fipa_envelope: dict):
        logging.info(f"   📬 [ORCHESTRATOR]: Routing message from {fipa_envelope['sender']} to {fipa_envelope['receiver']}")
        
        # We can make routing decisions purely based on the Performative (Intent)
        # without needing to pay an LLM to read the content!
        performative = fipa_envelope.get("performative")
        
        if performative == "REJECT":
            logging.warning(f"      -> 🚨 Alert: {fipa_envelope['receiver']} rejected the code. Routing back to Coder.")
            return "ROUTE_BACK_TO_CODER"
            
        elif performative == "INFORM":
            logging.info(f"      -> ℹ️ Info: Delivering payload to {fipa_envelope['receiver']}.")
            return f"DELIVER_{fipa_envelope['receiver']}"

def run_fipa_demo():
    print("\n" + "=" * 50)
    print("🚀 FIPA ACL HERITAGE (STRUCTURED MESSAGING)")
    print("=" * 50)
    
    orchestrator = SwarmOrchestrator()
    
    # 1. Instead of raw text: "Hey QA, this code is ready."
    # We use a structured envelope:
    message_1 = {
        "sender": "Coder_Agent",
        "receiver": "QA_Agent",
        "performative": "INFORM",
        "content": "function add() { return 2+2; }"
    }
    
    logging.info("▶️ [MESSAGE 1]")
    orchestrator.route_message(message_1)
    
    print("")
    
    # 2. QA Agent rejects the code
    message_2 = {
        "sender": "QA_Agent",
        "receiver": "Coder_Agent",
        "performative": "REJECT",
        "content": "Missing type annotations."
    }
    
    logging.info("▶️ [MESSAGE 2]")
    orchestrator.route_message(message_2)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not let Agents 'chat' with each other using raw text. Modern Swarms")
    print("borrow from the 1990s FIPA ACL spec. Force your agents to output JSON")
    print("envelopes containing 'Sender', 'Receiver', and a 'Performative' (Intent).")
    print("This allows your hardcoded Python/JS Orchestrator to route messages")
    print("deterministically and reliably, without paying LLM token costs.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-02: FIPA ACL HERITAGE ===\n")
    run_fipa_demo()
