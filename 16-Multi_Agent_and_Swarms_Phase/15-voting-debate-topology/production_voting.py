import logging
import time
from collections import Counter

# --- PREREQUISITES ---
# (Simulating a Town Hall: Debate + Voting + Tie-Breakers)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class TownHallAgent:
    def __init__(self, name: str, will_approve: bool):
        self.name = name
        self.will_approve = will_approve
        
    def critique(self, proposal: str):
        logging.info(f"   🗣️ [{self.name}]: Critiquing '{proposal}'...")
        time.sleep(0.5)
        if self.will_approve:
            return f"[{self.name}]: It has minor flaws, but looks solid."
        return f"[{self.name}]: This is fundamentally flawed because X."
        
    def vote(self):
        vote = "APPROVE" if self.will_approve else "REJECT"
        logging.info(f"      -> 🗳️ [{self.name}] voted: {vote}")
        return vote

class TownHallOrchestrator:
    def __init__(self, agents: list):
        self.agents = agents
        
    def run_town_hall(self, proposal: str):
        logging.info(f"\n▶️ [TOWN HALL INITIATED]: Proposal -> '{proposal}'")
        
        # 1. Debate Phase
        logging.info("\n--- DEBATE PHASE ---")
        for agent in self.agents:
            agent.critique(proposal)
            
        # 2. Voting Phase
        logging.info("\n--- VOTING PHASE ---")
        votes = [agent.vote() for agent in self.agents]
        
        tally = Counter(votes)
        approvals = tally.get("APPROVE", 0)
        
        # 3. Supermajority Check (Requires 3/4 to pass)
        required_votes = 3
        logging.info(f"\n   ⚖️ [ORCHESTRATOR]: Approvals: {approvals}/{len(self.agents)}. Required: {required_votes}")
        
        if approvals >= required_votes:
            logging.info("   🏆 [RESULT]: Proposal PASSED by Supermajority.")
        else:
            logging.warning("   🛑 [RESULT]: Proposal FAILED. Deadlock detected.")
            logging.info("   👔 [TIE-BREAKER AGENT]: Intervening... Forcing rejection due to high risk.")

def run_voting_demo():
    print("\n" + "=" * 50)
    print("🚀 VOTING & DEBATE TOPOLOGY (TOWN HALL)")
    print("=" * 50)
    
    # We have 4 Agents. It will result in a 2-2 Tie (Deadlock).
    agents = [
        TownHallAgent("Agent_A", will_approve=True),
        TownHallAgent("Agent_B", will_approve=True),
        TownHallAgent("Agent_C", will_approve=False),
        TownHallAgent("Agent_D", will_approve=False)
    ]
    
    orchestrator = TownHallOrchestrator(agents)
    orchestrator.run_town_hall("Migrate entire database to NoSQL.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("For high-stakes decisions, use the Town Hall topology. Force the agents")
    print("to critique the proposal, revise it, and then cast a formal JSON Vote.")
    print("However, because even-numbered swarms can tie, you must program a")
    print("Tie-Breaker mechanism (a Judge Agent, or a simple fallback to a Human)")
    print("to prevent the Swarm from debating in an infinite loop.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-15: VOTING & DEBATE ===\n")
    run_voting_demo()
