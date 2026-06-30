import logging
import time
import random

# --- PREREQUISITES ---
# (We simulate a Multi-Agent Debate to arrive at a superior architectural decision)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class DebaterAgent:
    def __init__(self, name: str, persona: str, initial_stance: str):
        self.name = name
        self.persona = persona
        self.stance = initial_stance
        
    def generate_argument(self, round_num: int, previous_context: str) -> str:
        logging.info(f"   🗣️ [{self.name} ({self.persona})]: Formulating argument...")
        time.sleep(1)
        
        # Simulate convergence. By round 3, they agree on a hybrid.
        if round_num >= 3:
            return "I concede. A hybrid approach of microservices for compute and monolith for data is best."
            
        return f"My stance is {self.stance}. Your approach is flawed because..."

def run_debate_demo():
    print("\n" + "=" * 50)
    print("🚀 SOCIETY OF MIND (MULTI-AGENT DEBATE)")
    print("=" * 50)
    
    topic = "Should we build this as a Monolith or Microservices?"
    logging.info(f"\n▶️ [TOPIC]: {topic}\n")
    
    # 1. Enforce Diversity in Personas
    agents = [
        DebaterAgent("Alice", "Startup Hacker", "Monolith (Fast iteration)"),
        DebaterAgent("Bob", "Enterprise Architect", "Microservices (Scalability)"),
        DebaterAgent("Charlie", "Skeptical Reviewer", "Neither, both have single points of failure")
    ]
    
    context_history = ""
    max_rounds = 3
    
    # 2. The Debate Loop
    for round_num in range(1, max_rounds + 1):
        logging.info(f"\n--- DEBATE ROUND {round_num} ---")
        
        round_arguments = []
        for agent in agents:
            arg = agent.generate_argument(round_num, context_history)
            logging.info(f"      > {arg}")
            round_arguments.append(arg)
            
        # Append to shared context so they 'hear' each other
        context_history += " | ".join(round_arguments)
        
        # Check for consensus
        if "hybrid" in round_arguments[0].lower():
            logging.info("\n✅ [CONSENSUS REACHED]: The swarm has converged on a hybrid architecture.")
            break
            
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("A single LLM will often confidently hallucinate a bad architecture.")
    print("By spawning a 'Society of Mind'—multiple LLMs with diverse, opposing")
    print("personas—and forcing them to critique each other's outputs in a")
    print("debate loop, the final converged answer is statistically far superior.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-07: SOCIETY OF MIND ===\n")
    run_debate_demo()
