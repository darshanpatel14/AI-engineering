import logging
import time

# --- PREREQUISITES ---
# (We simulate the Mem0 conflict-resolution engine)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class HybridMemoryLayer:
    """Simulates Mem0's smart update/delete functionality."""
    def __init__(self):
        # We store memories as dictionaries to simulate metadata
        self.memories = []
        
    def add(self, user_id: str, new_fact: str):
        logging.info(f"   🧠 [MEM0]: Processing new input: '{new_fact}'")
        time.sleep(1)
        
        # Simulated LLM Conflict Detection
        if "diet" in new_fact.lower() or "eat" in new_fact.lower() or "vegetarian" in new_fact.lower():
            # Search for existing dietary memories for THIS user
            for mem in self.memories:
                if mem['user_id'] == user_id and ("diet" in mem['fact'] or "eat" in mem['fact'] or "vegetarian" in mem['fact']):
                    logging.warning(f"      ⚠️ [MEM0 ALERT]: Conflict detected with old memory '{mem['fact']}'")
                    logging.info("      🗑️ [MEM0 ACTION]: Deleting old memory.")
                    self.memories.remove(mem)
                    break
                    
        # Add the new memory
        self.memories.append({"user_id": user_id, "fact": new_fact, "timestamp": time.time()})
        logging.info(f"      💾 [MEM0 ACTION]: Inserted new memory -> '{new_fact}'")
        
    def get_all(self, user_id: str) -> list[str]:
        # [ENTERPRISE COMPONENT]: Strict Tenant Isolation
        return [m['fact'] for m in self.memories if m['user_id'] == user_id]

def run_mem0_demo():
    print("\n" + "=" * 50)
    print("🚀 HYBRID MEMORY (MEM0 SIMULATION)")
    print("=" * 50)
    
    memory = HybridMemoryLayer()
    
    user = "user_123"
    
    # 1. 2023: User states a fact
    logging.info("\n--- YEAR 2023 ---")
    memory.add(user, "I am a strict vegetarian.")
    
    print(f"\n   Current Context for Agent: {memory.get_all(user)}")
    
    # 2. 2024: User changes their mind. A standard Vector DB would fail here.
    logging.info("\n--- YEAR 2024 ---")
    memory.add(user, "I eat meat now. I love steak.")
    
    print(f"\n   Current Context for Agent: {memory.get_all(user)}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Standard RAG would return BOTH 'I am vegetarian' and 'I eat meat'.")
    print("A dedicated Memory Layer (like Mem0) uses LLMs to detect state changes")
    print("and explicitly UPDATE or DELETE old records, ensuring the Agent's context")
    print("window is always accurate and conflict-free.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-09: HYBRID MEMORY MEM0 ===\n")
    run_mem0_demo()
