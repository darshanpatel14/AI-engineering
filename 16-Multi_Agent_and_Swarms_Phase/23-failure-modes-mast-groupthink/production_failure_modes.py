import logging
import time

# --- PREREQUISITES ---
# (Simulating an Orchestrator detecting a Death Spiral Failure Mode)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ConfusedAgent:
    def __init__(self, name: str):
        self.name = name
        
    def talk(self, message: str):
        time.sleep(0.5)
        # The agent is trapped in a logical loop
        logging.info(f"   🤖 [{self.name}]: I cannot proceed without the schema. Please provide it.")
        return "I cannot proceed without the schema. Please provide it."

class SafeOrchestrator:
    def __init__(self):
        self.history = []
        
    def manage_conversation(self, agent_a: ConfusedAgent, agent_b: ConfusedAgent):
        logging.info("   👔 [ORCHESTRATOR]: Starting Agent-to-Agent interaction...")
        
        last_message = "Initial Request"
        
        for turn in range(10):
            logging.info(f"\n--- Turn {turn+1} ---")
            
            # Agent A speaks
            last_message = agent_a.talk(last_message)
            self.history.append(last_message)
            
            # Agent B speaks
            last_message = agent_b.talk(last_message)
            self.history.append(last_message)
            
            # DEATH SPIRAL DETECTION
            # If the last 4 messages are identical (or semantically similar)
            if len(self.history) >= 4:
                recent_messages = self.history[-4:]
                if all(msg == recent_messages[0] for msg in recent_messages):
                    logging.critical("   🚨 [ORCHESTRATOR ALERT]: Death Spiral Detected!")
                    logging.critical("      -> Agents are trapped in an infinite loop.")
                    logging.critical("      -> Hard-terminating conversation to save API tokens.")
                    return False
                    
        return True

def run_failures_demo():
    print("\n" + "=" * 50)
    print("🚀 FAILURE MODES (THE DEATH SPIRAL)")
    print("=" * 50)
    
    agent_a = ConfusedAgent("Coder_Bot")
    agent_b = ConfusedAgent("DB_Bot")
    
    orchestrator = SafeOrchestrator()
    
    logging.info("▶️ [SCENARIO: Both agents waiting on each other]")
    
    orchestrator.manage_conversation(agent_a, agent_b)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Multi-Agent systems will frequently get stuck in 'Death Spirals' where")
    print("Agent A and Agent B get confused and repeat the same error to each other")
    print("infinitely. You MUST program your Orchestrator with an explicit 'Spiral")
    print("Detector' (tracking consecutive duplicate intents) and hard-terminate the")
    print("loop to protect your API budget.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-23: FAILURE MODES ===\n")
    run_failures_demo()
