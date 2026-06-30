import logging

# --- PREREQUISITES ---
# (We simulate Sleep Time Compute [Offline Memory Consolidation])

logging.basicConfig(level=logging.INFO, format='%(message)s')

class OfflineMemorySystem:
    def __init__(self):
        # The persistent memory block used in the System Prompt
        self.core_memory = "User likes Python. User lives in NYC."
        
        # The raw, messy logs from the day
        self.daily_chat_logs = [
            "User: Hi!",
            "Agent: Hello!",
            "User: I just bought a new car, a Tesla.",
            "Agent: That's great!",
            "User: Yeah, it's red."
        ]
        
    def simulate_nightly_cron_job(self):
        """Runs at 3:00 AM. Does not affect user latency."""
        logging.info("   🌙 [CRON JOB]: 3:00 AM. Starting Sleep Time Compute...")
        logging.info(f"   🌙 [CRON JOB]: Loading {len(self.daily_chat_logs)} raw messages from today.")
        
        # We pass the CURRENT memory and the NEW logs to the LLM to merge them.
        logging.info("   🧠 [BACKGROUND LLM]: Extracting facts and merging with Core Memory...")
        
        new_fact = "User owns a red Tesla."
        
        # We update the Core Memory block
        self.core_memory += f" {new_fact}"
        
        # We clear the daily logs (they are now safe in Archival Storage)
        self.daily_chat_logs = []
        
        logging.info(f"   🌙 [CRON JOB]: Memory consolidation complete.")

    def wake_up(self):
        """The next morning, the Agent has updated context."""
        logging.info(f"\n   ☀️ [MORNING]: Agent is online.")
        logging.info(f"   🖥️ [SYSTEM PROMPT]: '{self.core_memory}'")

def run_sleep_compute_demo():
    print("\n" + "=" * 50)
    print("🚀 MEMORY BLOCKS (SLEEP TIME COMPUTE)")
    print("=" * 50)
    
    system = OfflineMemorySystem()
    
    logging.info("▶️ [DAYTIME (Real-time)]")
    logging.info("   User is chatting. System is just logging raw text to DB.")
    logging.info("   Zero latency overhead. No summarization happening.")
    
    print("")
    # The user goes to sleep. The background worker kicks in.
    system.simulate_nightly_cron_job()
    
    # The next day
    system.wake_up()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not force your AI Agent to summarize and update its memory graph")
    print("while the user is waiting for a reply. It adds massive latency and cost.")
    print("Instead, use 'Sleep Time Compute'. Dump raw chats into a database during")
    print("the day, and run a heavy asynchronous cron job at night to parse,")
    print("summarize, and update the Agent's Core Memory blocks for the next day.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-08: SLEEP TIME COMPUTE ===\n")
    run_sleep_compute_demo()
