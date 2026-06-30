import logging

# --- PREREQUISITES ---
# (We simulate a strict Agent-to-Agent Protocol)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Agent:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role

    def send_message(self, receiver, message_type: str, content: str):
        logging.info(f"\n   📤 [{self.name} -> {receiver.name}] (Type: {message_type})")
        logging.info(f"      Content: '{content}'")
        
        # Format the strict A2A JSON payload
        payload = {
            "sender": self.name,
            "type": message_type,
            "content": content
        }
        
        receiver.receive_message(self, payload)

    def receive_message(self, sender, payload: dict):
        if payload["type"] == "TERMINATE":
            logging.info(f"   🛑 [{self.name}]: Received TERMINATE signal. Stopping communication.")
            return

        if self.role == "coder" and payload["type"] == "request":
            logging.info(f"   🧠 [{self.name}]: Writing code...")
            self.send_message(sender, "inform", "Here is the code: print('Hello')")
            
        elif self.role == "qa" and payload["type"] == "inform":
            logging.info(f"   🧠 [{self.name}]: Testing code...")
            # We strictly send a TERMINATE signal when done to prevent loops!
            self.send_message(sender, "TERMINATE", "Code passed tests.")

def run_a2a_demo():
    print("\n" + "=" * 50)
    print("🚀 AGENT-TO-AGENT (A2A) PROTOCOL")
    print("=" * 50)
    
    coder = Agent("Alice", "coder")
    qa = Agent("Bob", "qa")
    
    # QA asks Coder to write a script
    qa.send_message(coder, "request", "Write a hello world script.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("When building Multi-Agent systems (like AutoGen or CrewAI), agents do")
    print("not just dump raw markdown at each other. They communicate using strict")
    print("JSON envelopes containing 'message types' and explicit 'TERMINATE' signals")
    print("to prevent infinite loops. This is the A2A Protocol.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-19: A2A PROTOCOL ===\n")
    run_a2a_demo()
