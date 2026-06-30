import logging
import time

# --- PREREQUISITES ---
# (We simulate a Multi-Agent System Trap (MAST) Deadlock and Watchdog intervention)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class PoliteAgent:
    def __init__(self, name: str):
        self.name = name
        
    def respond(self, incoming_msg: str) -> str:
        # LLMs often fall into polite agreement loops (Sycophancy)
        time.sleep(0.5)
        return f"Thank you! I agree completely. What do you think?"

def run_failure_modes_demo():
    print("\n" + "=" * 50)
    print("🚀 SWARM FAILURE MODES (MAST & DEADLOCKS)")
    print("=" * 50)
    
    agent_a = PoliteAgent("Agent-A")
    agent_b = PoliteAgent("Agent-B")
    
    logging.info("\n▶️ [SYSTEM]: Starting unmoderated chat...")
    msg = "Let's solve the problem."
    
    # 1. The MAST Deadlock Loop
    max_turns = 10
    consecutive_polite_turns = 0
    
    for turn in range(max_turns):
        logging.info(f"   💬 [TURN {turn}]: {msg}")
        
        # Agents bouncing off each other
        if turn % 2 == 0:
            msg = agent_a.respond(msg)
        else:
            msg = agent_b.respond(msg)
            
        # 2. The Watchdog (Deadlock Detection)
        if "I agree" in msg or "Thank you" in msg:
            consecutive_polite_turns += 1
        else:
            consecutive_polite_turns = 0
            
        # Break the loop if they aren't making progress
        if consecutive_polite_turns >= 4:
            logging.error("\n   🚨 [WATCHDOG]: MAST Deadlock Detected! Agents are stuck in a polite loop.")
            logging.error("   🚨 [WATCHDOG]: Force-terminating chat to save API tokens.")
            break

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Multi-Agent Systems often fail via 'Emergent Behavior' like Groupthink")
    print("or MAST Deadlocks (infinite conversational loops). You must build")
    print("'Watchdog' scripts that analyze the conversation graph. If the Watchdog")
    print("detects that no actual tool calls have been made in 5 turns, it must")
    print("hard-kill the agents and restart the orchestration loop.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-23: SWARM FAILURES ===\n")
    run_failure_modes_demo()
