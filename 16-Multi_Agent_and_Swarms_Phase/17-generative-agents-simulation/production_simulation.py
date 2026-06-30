import logging
import time

# --- PREREQUISITES ---
# (Simulating a Generative Agent with Observation, Memory, and Reflection)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class GenerativeAgent:
    def __init__(self, name: str):
        self.name = name
        self.memory_stream = []
        
    def observe(self, event: str):
        logging.info(f"   👀 [{self.name}]: Observes '{event}'")
        
        # Determine Importance (1-10). In production, an LLM does this.
        importance = 2 if "walked" in event else 9
        
        memory_object = {"event": event, "importance": importance}
        self.memory_stream.append(memory_object)
        
    def reflect_and_plan(self):
        logging.info(f"   🧠 [{self.name}]: Reflecting on high-importance memories...")
        time.sleep(0.5)
        
        # Filter for important memories
        important_memories = [m for m in self.memory_stream if m["importance"] >= 8]
        
        if important_memories:
            core_memory = important_memories[0]["event"]
            logging.info(f"      -> Recalled: '{core_memory}'")
            return f"[{self.name} PLAN]: I will RSVP to the party because of what I remembered."
        else:
            return f"[{self.name} PLAN]: I will just go to work."

def run_simulation_demo():
    print("\n" + "=" * 50)
    print("🚀 GENERATIVE AGENTS (SIMULATION)")
    print("=" * 50)
    
    agent = GenerativeAgent("Bob")
    
    # 1. Routine Observation
    agent.observe("A bird flew by.")
    
    # 2. High-Importance Observation
    agent.observe("Alice invited me to a party tomorrow.")
    
    # 3. Reflection
    plan = agent.reflect_and_plan()
    logging.info(f"\n   📝 {plan}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Generative Agents simulate human behavior using a specific cognitive loop:")
    print("Observe -> Save to Memory Stream -> Score Importance -> Reflect -> Plan.")
    print("By giving Agents persistent memory and letting them interact in a sandbox,")
    print("you can simulate complex social or economic scenarios. The key engineering")
    print("challenge is managing the Memory Stream using Vector Databases and Importance")
    print("Scoring so the Agent doesn't drown in trivial memories.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-17: GENERATIVE AGENTS ===\n")
    run_simulation_demo()
