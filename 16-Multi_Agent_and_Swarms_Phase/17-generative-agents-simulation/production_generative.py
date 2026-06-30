import logging
import time

# --- PREREQUISITES ---
# (We simulate the Memory and Reflection loop of a Generative Agent)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Memory:
    def __init__(self, text: str, importance: int):
        self.text = text
        self.importance = importance
        self.timestamp = time.time()

class GenerativeAgent:
    def __init__(self, name: str):
        self.name = name
        self.memory_stream = []
        self.reflections = []
        
    def observe(self, observation: str, importance: int = 5):
        logging.info(f"   👀 [{self.name} OBSERVES]: {observation}")
        self.memory_stream.append(Memory(observation, importance))
        
        # Trigger reflection if memory stream gets large (simulated here)
        if len(self.memory_stream) >= 3:
            self.reflect()
            
    def reflect(self):
        logging.info(f"\n   🧠 [{self.name} REFLECTS]: Analyzing recent memories...")
        time.sleep(1)
        
        # In production, an LLM synthesizes these memories.
        # We simulate the synthesis here.
        mem_texts = [m.text for m in self.memory_stream[-3:]]
        
        if any("Alice" in t for t in mem_texts) and any("party" in t for t in mem_texts):
            insight = "Alice is organizing a party."
            logging.info(f"   💡 [INSIGHT GENERATED]: {insight}")
            self.reflections.append(Memory(insight, importance=9))
            
            # Clear raw memories to save context (Archiving)
            self.memory_stream = []

    def act(self) -> str:
        logging.info(f"\n   🏃 [{self.name} ACTS]: Deciding what to do next based on Reflections...")
        time.sleep(0.5)
        
        if any("Alice is organizing a party" in r.text for r in self.reflections):
            return "I should go buy a gift for Alice."
        return "I will continue my routine."

def run_generative_demo():
    print("\n" + "=" * 50)
    print("🚀 GENERATIVE AGENTS (SIMULATION)")
    print("=" * 50)
    
    agent = GenerativeAgent("Bob")
    
    # Simulate a chronological day
    agent.observe("I woke up at 7 AM.", importance=2)
    time.sleep(0.1)
    agent.observe("Alice bought balloons.", importance=6)
    time.sleep(0.1)
    agent.observe("Alice bought a cake.", importance=7) # Triggers reflection
    
    action = agent.act()
    logging.info(f"   ✅ [FINAL ACTION]: {action}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Generative Agents (like those in the Stanford Smallville paper) are")
    print("not driven by immediate tasks, but by an internal 'Memory Stream'.")
    print("To prevent context collapse, the Agent must periodically run a")
    print("'Reflection' loop, where an LLM synthesizes dozens of low-level")
    print("observations into a single, high-level behavioral insight.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-17: GENERATIVE AGENTS ===\n")
    run_generative_demo()
