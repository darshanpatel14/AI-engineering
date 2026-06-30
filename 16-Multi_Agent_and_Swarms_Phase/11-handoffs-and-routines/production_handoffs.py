import logging
import time

# --- PREREQUISITES ---
# (We simulate OpenAI Swarm's "Routine and Handoff" primitives)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Agent:
    def __init__(self, name: str, instructions: str):
        self.name = name
        self.instructions = instructions

# 1. Define the Agents (Routines)
billing_agent = Agent(
    name="Billing",
    instructions="You handle refunds and invoices."
)

tech_support_agent = Agent(
    name="TechSupport",
    instructions="You handle server crashes and login issues."
)

triage_agent = Agent(
    name="Triage",
    instructions="You route the user to the correct department."
)

# 2. Define the Handoff Functions
def transfer_to_billing():
    logging.info("   🔄 [TRIAGE AGENT]: Transferring to Billing...")
    time.sleep(0.5)
    return billing_agent

def transfer_to_tech_support():
    logging.info("   🔄 [TRIAGE AGENT]: Transferring to Tech Support...")
    time.sleep(0.5)
    return tech_support_agent

def run_swarm_loop(initial_agent: Agent, user_input: str):
    logging.info(f"\n▶️ [USER]: '{user_input}'")
    current_agent = initial_agent
    
    # Simulate LLM Tool Calling logic
    logging.info(f"   🤖 [{current_agent.name}]: Analyzing request...")
    time.sleep(1)
    
    if "refund" in user_input.lower():
        # Agent calls the handoff tool
        current_agent = transfer_to_billing()
    elif "crash" in user_input.lower():
        # Agent calls the handoff tool
        current_agent = transfer_to_tech_support()
        
    logging.info(f"   💬 [{current_agent.name}]: How can I help you with this issue?")

def run_handoff_demo():
    print("\n" + "=" * 50)
    print("🚀 HANDOFFS AND ROUTINES (SWARM PATTERN)")
    print("=" * 50)
    
    run_swarm_loop(triage_agent, "I need a refund for my last invoice.")
    run_swarm_loop(triage_agent, "My database just crashed!")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("OpenAI Swarm simplifies Multi-Agent systems. Instead of complex graph")
    print("state machines, Agents simply call tools that return other Agents.")
    print("This 'Handoff' pattern mimics human call centers and is extremely")
    print("lightweight and stateless, making it perfect for rapid prototyping.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-11: HANDOFFS ===\n")
    run_handoff_demo()
