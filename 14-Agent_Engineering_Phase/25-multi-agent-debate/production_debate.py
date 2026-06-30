import logging

# --- PREREQUISITES ---
# (We simulate Multi-Agent Debate to force high-quality consensus)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class DebaterAgent:
    def __init__(self, role: str, perspective: str):
        self.role = role
        self.perspective = perspective
        
    def generate_initial_thought(self):
        logging.info(f"   🗣️ [{self.role}]: (Focusing on {self.perspective}) -> 'We should do X.'")
        return f"Proposal based on {self.perspective}"
        
    def critique_peers(self, peer_thoughts: list):
        logging.info(f"   🤔 [{self.role}]: Reading peer proposals...")
        logging.info(f"      -> 'I disagree with the other proposal because it ignores {self.perspective}.'")

def run_debate_demo():
    print("\n" + "=" * 50)
    print("🚀 MULTI-AGENT DEBATE (SOCIETY OF MIND)")
    print("=" * 50)
    
    logging.info("▶️ [USER]: 'How should we build the new app?'\n")
    
    # 1. Spawn diverse agents
    security_agent = DebaterAgent("Security Expert", "Data Protection")
    ux_agent = DebaterAgent("UX Designer", "User Experience")
    
    # 2. Round 1: Initial Thoughts
    logging.info("--- ROUND 1: INITIAL PROPOSALS ---")
    thought_1 = security_agent.generate_initial_thought()
    thought_2 = ux_agent.generate_initial_thought()
    
    # 3. Round 2: Debate
    logging.info("\n--- ROUND 2: DEBATE ---")
    security_agent.critique_peers([thought_2])
    ux_agent.critique_peers([thought_1])
    
    # 4. Synthesizer
    logging.info("\n--- CONSENSUS ---")
    logging.info("   ✅ [SYNTHESIZER AGENT]: Combining the best of both arguments.")
    logging.info("   ✅ [FINAL ANSWER]: 'We will build a secure app that maintains a clean UX.'")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("For highly subjective or complex logic problems, a single LLM prompt")
    print("is insufficient. By spawning 3 agents with distinct personas (e.g., Security,")
    print("UX, Performance) and forcing them into a Group Chat Debate, the agents")
    print("will critique each other's blind spots. The final synthesized answer")
    print("will be vastly superior to a single zero-shot generation.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-25: MULTI-AGENT DEBATE ===\n")
    run_debate_demo()
