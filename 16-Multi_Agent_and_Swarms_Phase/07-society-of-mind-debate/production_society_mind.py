import logging
import time

# --- PREREQUISITES ---
# (Simulating a Multi-Agent Debate to reduce hallucinations)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class DebaterAgent:
    def __init__(self, name: str, stance: str):
        self.name = name
        self.stance = stance
        
    def generate_argument(self, topic: str, opponent_arg: str = None):
        logging.info(f"   🗣️ [{self.name}]: Formulating argument...")
        time.sleep(0.5)
        
        if opponent_arg:
            return f"My opponent is wrong because {self.stance}. The real answer is X."
        return f"Based on {self.stance}, I believe the answer is Y."

class JudgeAgent:
    def evaluate_debate(self, transcript: list):
        logging.info("   ⚖️ [JUDGE AGENT]: Analyzing the debate transcript...")
        time.sleep(1)
        logging.info("      -> Extracting the logical consensus.")
        return "Final Verdict: X is the mathematically correct answer."

def run_debate_demo():
    print("\n" + "=" * 50)
    print("🚀 SOCIETY OF MIND (MULTI-AGENT DEBATE)")
    print("=" * 50)
    
    # 1. Heterogeneous Agents
    agent_a = DebaterAgent("GPT-4", "Optimistic approach")
    agent_b = DebaterAgent("Claude-3", "Pessimistic / Security-first approach")
    judge = JudgeAgent()
    
    topic = "Should we deploy this code to production?"
    logging.info(f"▶️ [TOPIC]: {topic}\n")
    
    transcript = []
    
    # Round 1
    logging.info("--- ROUND 1 ---")
    arg_a = agent_a.generate_argument(topic)
    transcript.append(arg_a)
    
    # Round 2 (Agent B responds to A)
    logging.info("\n--- ROUND 2 ---")
    arg_b = agent_b.generate_argument(topic, opponent_arg=arg_a)
    transcript.append(arg_b)
    
    # Verdict
    logging.info("\n--- VERDICT ---")
    final_answer = judge.evaluate_debate(transcript)
    logging.info(f"   ✅ {final_answer}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("A single LLM will often hallucinate confidently. By pitting two LLMs")
    print("against each other in a controlled debate, you force them to critique")
    print("each other's logic. This 'Society of Mind' approach drastically reduces")
    print("hallucinations in complex reasoning tasks. Ensure the debaters are")
    print("heterogeneous (different base models, different system prompts).")

if __name__ == "__main__":
    print("\n=== TOPIC 16-07: SOCIETY OF MIND ===\n")
    run_debate_demo()
