import logging
import time

# --- PREREQUISITES ---
# (Simulating CTDE: Centralized Training, Decentralized Execution in MARL)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MARLAgent:
    def __init__(self, name: str):
        self.name = name
        self.learned_policy = None
        
    def execute_in_production(self, local_observation: str):
        # In production, the Agent cannot see the whole board. It only sees its local view.
        logging.info(f"   🤖 [{self.name}]: Sees '{local_observation}'.")
        time.sleep(0.5)
        if self.learned_policy == "COOPERATE":
            return "Passes the ball."
        return "Shoots blindly."

class CentralizedCritic:
    """The 'God View' used ONLY during training in the lab."""
    def train_agents(self, agents: list):
        logging.info("   🧠 [CENTRAL CRITIC]: Training agents using Global State (All positions known).")
        # The Critic figures out that cooperation yields the highest global reward
        for agent in agents:
            agent.learned_policy = "COOPERATE"
        logging.info("      -> Agents successfully trained to cooperate.")

def run_marl_demo():
    print("\n" + "=" * 50)
    print("🚀 MARL (CENTRALIZED TRAINING / DECENTRALIZED EXECUTION)")
    print("=" * 50)
    
    agent_1 = MARLAgent("Drone_1")
    agent_2 = MARLAgent("Drone_2")
    
    logging.info("▶️ [PHASE 1: TRAINING IN THE LAB]")
    critic = CentralizedCritic()
    critic.train_agents([agent_1, agent_2])
    
    print("")
    logging.info("▶️ [PHASE 2: DEPLOYED IN THE REAL WORLD (No Critic)]")
    
    # In the real world, they can't communicate with the central server,
    # but they execute the cooperative policy they learned in the lab.
    action_1 = agent_1.execute_in_production("Target is 50ft away")
    logging.info(f"      -> Action: {action_1}")
    
    action_2 = agent_2.execute_in_production("Target is blocked")
    logging.info(f"      -> Action: {action_2}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Multi-Agent Reinforcement Learning (MARL) is used for robotics, drones,")
    print("and trading. Because a multi-agent environment is chaotic, you use CTDE")
    print("(Centralized Training, Decentralized Execution). You train the neural")
    print("networks on a supercomputer that can see the whole map. When you deploy")
    print("them to the real world, the agents can only see a few feet in front of")
    print("them, but they magically coordinate based on their training.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-20: MARL ===\n")
    run_marl_demo()
