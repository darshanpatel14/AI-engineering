import logging

# --- PREREQUISITES ---
# (We simulate a Hybrid Memory Layer resolving Graph Conflicts)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedMem0:
    """A hybrid memory layer abstracting Vector and Graph logic."""
    def __init__(self):
        # The Knowledge Graph (Deterministic Relationships)
        self.knowledge_graph = {
            "User": {"LIVES_IN": "New York"}
        }
        
    def add_memory(self, fact: str):
        logging.info(f"   ⚙️ [MEM0]: Processing new raw fact: '{fact}'")
        
        # 1. LLM extracts the Triple (Entity - Relationship - Target)
        # We simulate the LLM extracting: User -> LIVES_IN -> London
        if "moved to" in fact:
            new_target = fact.split("moved to ")[1].strip(".")
            
            # 2. Conflict Resolution!
            old_target = self.knowledge_graph["User"].get("LIVES_IN")
            if old_target and old_target != new_target:
                logging.warning(f"      🚨 Conflict detected! User already lives in {old_target}.")
                logging.warning(f"      🔄 Updating Graph: Deleting {old_target}, inserting {new_target}.")
                
            # 3. Update Graph
            self.knowledge_graph["User"]["LIVES_IN"] = new_target
            
    def get_user_location(self):
        return self.knowledge_graph["User"].get("LIVES_IN")

def run_hybrid_memory_demo():
    print("\n" + "=" * 50)
    print("🚀 HYBRID MEMORY & CONFLICT RESOLUTION (MEM0)")
    print("=" * 50)
    
    memory_layer = SimulatedMem0()
    
    logging.info("▶️ [INITIAL GRAPH STATE]")
    logging.info(f"   User -[LIVES_IN]-> {memory_layer.get_user_location()}\n")
    
    # User provides new conflicting data
    logging.info("👤 [USER]: 'I just moved to London.'")
    memory_layer.add_memory("User moved to London.")
    
    logging.info("\n▶️ [FINAL GRAPH STATE]")
    logging.info(f"   User -[LIVES_IN]-> {memory_layer.get_user_location()}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Raw text memory is not enough for long-term Agents. You must use")
    print("Knowledge Graphs (like Mem0 or Neo4j). When a user provides new")
    print("information, the Agent must explicitly check the graph for existing")
    print("relationships and overwrite them to prevent logical contradictions.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-09: HYBRID MEMORY ===\n")
    run_hybrid_memory_demo()
