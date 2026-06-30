import logging

# --- PREREQUISITES ---
# (We simulate the OpenAI Swarm 'Handoff' Architecture)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# --- Define the Agents ---
# In Swarm, Agents are just lightweight data structures.

sales_agent = {
    "name": "Sales Agent",
    "instructions": "You sell products. If they want a refund, transfer them."
}

refund_agent = {
    "name": "Refund Agent",
    "instructions": "You process refunds. Ask for their order ID."
}

# --- Define the Handoff Tool ---
def transfer_to_refunds():
    """This tool doesn't return data. It returns ANOTHER AGENT."""
    logging.info("   🔄 [SYSTEM]: Handoff triggered! Transferring context to Refund Agent...")
    return refund_agent

def simulate_swarm_engine(active_agent: dict, user_message: str):
    """The lightweight Swarm loop."""
    logging.info(f"\n   🤖 [{active_agent['name']}]: Processing user message...")
    
    if "refund" in user_message.lower() and active_agent["name"] == "Sales Agent":
        # The Sales agent decides to use its handoff tool
        logging.info("      -> Decided to use tool: transfer_to_refunds()")
        
        # The engine executes the tool, which returns the new agent
        new_agent = transfer_to_refunds()
        
        # We recursively call the engine with the NEW agent taking over!
        return simulate_swarm_engine(new_agent, user_message)
        
    elif active_agent["name"] == "Refund Agent":
        return "I can help with that refund. What is your Order ID?"
        
    else:
        return "I can help you buy a product!"

def run_swarm_demo():
    print("\n" + "=" * 50)
    print("🚀 OPENAI AGENTS SDK (SWARM / HANDOFFS)")
    print("=" * 50)
    
    # We always start with a generic Triage/Receptionist agent
    starting_agent = sales_agent
    
    logging.info("▶️ [USER]: 'I hated this product. I want a refund.'")
    
    # Run the engine
    final_response = simulate_swarm_engine(starting_agent, "I hated this product. I want a refund.")
    
    logging.info(f"\n   ✅ [FINAL OUTPUT]: {final_response}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You don't always need heavy graphs or complex orchestrators to build")
    print("multi-agent systems. The 'Swarm' architecture uses the Handoff Pattern:")
    print("You just give Agent A a tool called `transfer_to_agent_b`. When the LLM")
    print("calls that tool, the framework pauses Agent A, passes the chat history")
    print("to Agent B, and Agent B takes over. It's perfectly decentralized.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-16: OPENAI AGENTS (SWARM) ===\n")
    run_swarm_demo()
