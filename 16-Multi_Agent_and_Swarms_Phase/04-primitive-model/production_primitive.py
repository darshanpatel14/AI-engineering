import logging
import time

# --- PREREQUISITES ---
# (Simulating the OpenAI Swarm "Primitive" Handoff pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Agent:
    def __init__(self, name: str, instructions: str):
        self.name = name
        self.instructions = instructions
        self.handoff_target = None
        
    def set_handoff(self, target_agent):
        self.handoff_target = target_agent

class SwarmEngine:
    def __init__(self, starting_agent: Agent):
        self.current_agent = starting_agent
        
    def run(self, user_input: str):
        logging.info(f"\n   👤 [USER]: '{user_input}'")
        logging.info(f"   🤖 [CURRENT AGENT: {self.current_agent.name}]: Thinking...")
        time.sleep(1)
        
        # Simulate LLM deciding to handoff based on keywords
        if "buy" in user_input.lower() and self.current_agent.handoff_target:
            logging.info(f"   🔄 [TOOL CALL]: transfer_to_{self.current_agent.handoff_target.name}()")
            
            # The Magic of the Primitive Model: Returning the next Agent
            self.current_agent = self.current_agent.handoff_target
            
            logging.info(f"   ✨ [ORCHESTRATOR]: Handoff complete. Next turn belongs to {self.current_agent.name}.")
            return f"Hello, I am {self.current_agent.name}. How can I help you buy something?"
            
        else:
            return f"[{self.current_agent.name}]: I can help you with general questions."

def run_primitive_demo():
    print("\n" + "=" * 50)
    print("🚀 THE PRIMITIVE MODEL (HANDOFFS)")
    print("=" * 50)
    
    # 1. Define Agents (Primitives)
    sales_agent = Agent("Sales_Bot", "You sell things.")
    receptionist = Agent("Receptionist_Bot", "You greet people and transfer them.")
    
    # 2. Define Handoff capabilities
    receptionist.set_handoff(sales_agent)
    
    # 3. Start Swarm
    engine = SwarmEngine(starting_agent=receptionist)
    
    # Scenario 1: No handoff needed
    resp1 = engine.run("Hello, what are your hours?")
    logging.info(f"   💬 [RESPONSE]: {resp1}")
    
    # Scenario 2: Handoff triggered!
    resp2 = engine.run("I want to buy a product.")
    logging.info(f"   💬 [RESPONSE]: {resp2}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("The 'Primitive Model' simplifies Multi-Agent systems. Instead of complex")
    print("graphs, you just give an Agent a tool called `transfer()`. When the LLM")
    print("calls that tool, the Orchestrator swaps the active Agent pointer and")
    print("continues the loop. This is the cleanest architecture for building")
    print("multi-department conversational AI chatbots.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-04: PRIMITIVE MODEL ===\n")
    run_primitive_demo()
