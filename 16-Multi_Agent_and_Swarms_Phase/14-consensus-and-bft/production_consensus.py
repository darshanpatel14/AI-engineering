import logging
from collections import Counter

# --- PREREQUISITES ---
# (Simulating Byzantine Fault Tolerance through Majority Consensus)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class QAAgent:
    def __init__(self, name: str, is_byzantine: bool):
        self.name = name
        self.is_byzantine = is_byzantine
        
    def review_code(self, code: str):
        if self.is_byzantine:
            logging.error(f"   😈 [{self.name}]: Hallucinating! Rejecting valid code.")
            return "REJECT"
            
        logging.info(f"   ✅ [{self.name}]: Code looks safe.")
        return "APPROVE"

class ConsensusOrchestrator:
    def evaluate_votes(self, votes: list):
        logging.info(f"\n   ⚖️ [ORCHESTRATOR]: Tallying {len(votes)} votes...")
        
        tally = Counter(votes)
        logging.info(f"      -> {dict(tally)}")
        
        # Determine majority
        winner, count = tally.most_common(1)[0]
        
        if count > len(votes) / 2:
            logging.info(f"   🏆 [CONSENSUS REACHED]: Majority voted to '{winner}'")
            return winner
        else:
            logging.critical("   🛑 [NO CONSENSUS]: Tie or fragmented vote. Escalating to Human.")
            return "ESCALATE"

def run_consensus_demo():
    print("\n" + "=" * 50)
    print("🚀 CONSENSUS AND BFT (BYZANTINE FAULT TOLERANCE)")
    print("=" * 50)
    
    # We have 5 Agents. 1 is hallucinating (Byzantine)
    agents = [
        QAAgent("GPT-4", False),
        QAAgent("Claude-3.5", False),
        QAAgent("Gemini-1.5", False),
        QAAgent("Llama-3 (Hallucinating)", True), 
        QAAgent("Mistral", False)
    ]
    
    code_to_review = "console.log('Hello');"
    
    # 1. Gather Votes
    logging.info("▶️ [VOTING PHASE]")
    votes = []
    for agent in agents:
        votes.append(agent.review_code(code_to_review))
        
    # 2. Consensus Engine
    orchestrator = ConsensusOrchestrator()
    final_decision = orchestrator.evaluate_votes(votes)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLMs will always hallucinate. If you rely on a single Agent for a")
    print("critical security or deployment decision, you will eventually fail.")
    print("You must use BFT. Spin up an odd number (3 or 5) of Heterogeneous Agents")
    print("(different models, different prompts), ask them the same question, and")
    print("execute a Majority Vote in your Python orchestrator to squash hallucinations.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-14: CONSENSUS ===\n")
    run_consensus_demo()
