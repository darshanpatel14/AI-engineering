import logging
import time
import json

# --- PREREQUISITES ---
# (We simulate FIPA ACL structured message routing between Agents)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ACLMessage:
    """A standard FIPA-compliant message object."""
    def __init__(self, performative: str, sender: str, receiver: str, content: dict):
        self.performative = performative # e.g., REQUEST, INFORM, FAILURE
        self.sender = sender
        self.receiver = receiver
        self.content = content
        
    def to_json(self):
        return json.dumps(self.__dict__, indent=2)

class WorkerAgent:
    def __init__(self, name: str):
        self.name = name
        
    def receive_message(self, msg: ACLMessage) -> ACLMessage:
        logging.info(f"   📥 [{self.name}] Received {msg.performative} from {msg.sender}")
        time.sleep(0.5)
        
        if msg.performative == "REQUEST":
            logging.info(f"   ⚙️ [{self.name}] Executing requested task: {msg.content['task']}")
            time.sleep(1)
            # Send an INFORM message back with the result
            return ACLMessage(
                performative="INFORM",
                sender=self.name,
                receiver=msg.sender,
                content={"status": "complete", "result": 42}
            )
        else:
            return ACLMessage("FAILURE", self.name, msg.sender, {"error": "Unknown performative"})

class OrchestratorAgent:
    def __init__(self, name: str, worker: WorkerAgent):
        self.name = name
        self.worker = worker
        
    def delegate_task(self):
        # Create a FIPA-style REQUEST message
        msg = ACLMessage(
            performative="REQUEST",
            sender=self.name,
            receiver=self.worker.name,
            content={"task": "calculate_meaning_of_life"}
        )
        
        logging.info(f"   📤 [{self.name}] Sending Message:\n{msg.to_json()}\n")
        
        # Route to worker
        response = self.worker.receive_message(msg)
        
        logging.info(f"\n   📥 [{self.name}] Received Response:\n{response.to_json()}\n")
        
        if response.performative == "INFORM":
            logging.info(f"   ✅ [{self.name}] Task completed successfully. Result: {response.content['result']}")

def run_fipa_demo():
    print("\n" + "=" * 50)
    print("🚀 FIPA ACL HERITAGE (STRUCTURED COMMS)")
    print("=" * 50)
    
    worker = WorkerAgent("Worker-1")
    orchestrator = OrchestratorAgent("Supervisor", worker)
    
    orchestrator.delegate_task()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Unstructured chat between agents leads to ambiguity and expensive")
    print("LLM parsing loops. By adopting decades-old FIPA ACL standards,")
    print("we tag every payload with a strict 'Performative' (REQUEST, INFORM,")
    print("PROPOSE). This allows lightweight python routers to handle the message")
    print("logic without invoking an LLM just to figure out what the message means.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-02: FIPA ACL ===\n")
    run_fipa_demo()
