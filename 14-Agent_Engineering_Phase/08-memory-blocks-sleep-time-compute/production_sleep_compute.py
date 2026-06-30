import logging
import time
import json

# --- PREREQUISITES ---
# (We simulate an Agent processing memory in the background)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockDatabase:
    """Simulates our Enterprise Postgres Database."""
    def __init__(self):
        # Raw Chat Logs (Verbose, expensive to put in context window)
        self.raw_logs = [
            "User: Hi, I'm working on a Python project today.",
            "Agent: Great, what kind of project?",
            "User: It's a FastAPI backend. I really prefer FastAPI over Flask.",
            "Agent: I can help with that.",
            "User: I also need to use SQLAlchemy. I hate raw SQL.",
            "Agent: Understood, I'll use SQLAlchemy for the ORM."
        ]
        
        # Optimized Memory Blocks (Dense, injected into System Prompt)
        self.memory_blocks = []

class SleepTimeWorker:
    """The background chron job that runs while the user is offline."""
    def __init__(self, db: MockDatabase):
        self.db = db
        
    def consolidate_memory(self):
        logging.info("   🌙 [BACKGROUND WORKER]: User went offline. Waking up to process logs...")
        
        if not self.db.raw_logs:
            logging.info("   🌙 [BACKGROUND WORKER]: No new logs to process. Going back to sleep.")
            return
            
        logging.info(f"   🌙 [BACKGROUND WORKER]: Reading {len(self.db.raw_logs)} raw messages...")
        time.sleep(1)
        
        # 1. Simulate LLM extracting facts from the raw text
        logging.info("   🧠 [LLM]: Extracting semantic facts from conversation...")
        extracted_facts = [
            {"topic": "Language", "preference": "Python"},
            {"topic": "Framework", "preference": "FastAPI (Prefers over Flask)"},
            {"topic": "Database", "preference": "SQLAlchemy (Hates raw SQL)"}
        ]
        time.sleep(1)
        
        # 2. Append to persistent Memory Blocks
        for fact in extracted_facts:
            self.db.memory_blocks.append(fact)
            logging.info(f"      💾 [MEMORY DB]: Saved block -> {json.dumps(fact)}")
            
        # 3. Clear raw logs to save space and prevent reprocessing
        self.db.raw_logs.clear()
        logging.info("   🧹 [CLEANUP]: Cleared raw chat logs.")
        
        logging.info("   🌙 [BACKGROUND WORKER]: Consolidation complete. Going to sleep.")

def run_sleep_compute_demo():
    print("\n" + "=" * 50)
    print("🚀 MEMORY BLOCKS & SLEEP TIME COMPUTE")
    print("=" * 50)
    
    db = MockDatabase()
    worker = SleepTimeWorker(db)
    
    # Run the background chron job
    worker.consolidate_memory()
    
    print("\n" + "=" * 50)
    print("🌞 THE NEXT MORNING")
    print("=" * 50)
    
    # When the user logs in the next day, the Agent's system prompt is highly optimized
    logging.info(f"   [AGENT STARTUP]: Loading optimized System Prompt...")
    system_prompt = "You are an assistant. Facts about user:\n"
    for block in db.memory_blocks:
        system_prompt += f"- {block['topic']}: {block['preference']}\n"
        
    logging.info(f"\n{system_prompt}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("By shifting Memory Consolidation to a background 'Sleep Time' process,")
    print("the user experiences zero latency during active conversation, but the")
    print("Agent still achieves perfect long-term memory over time.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-08: SLEEP TIME COMPUTE ===\n")
    run_sleep_compute_demo()
