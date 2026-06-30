import logging
import time

# --- PREREQUISITES ---
# (Simulating LLM-based Speaker Selection in a Group Chat)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class GroupChatManager:
    def __init__(self, agents: list):
        self.agents = agents
        
    def select_next_speaker(self, last_message: str):
        logging.info("   🧠 [MANAGER]: Analyzing chat history to select next speaker...")
        time.sleep(0.5)
        
        # Simulate LLM Routing Logic based on keywords
        if "data" in last_message.lower() or "metrics" in last_message.lower():
            return "Data_Analyst"
        elif "design" in last_message.lower() or "blue" in last_message.lower():
            return "UI_Designer"
        else:
            return "Copywriter"

def run_speaker_demo():
    print("\n" + "=" * 50)
    print("🚀 GROUP CHAT SPEAKER SELECTION")
    print("=" * 50)
    
    manager = GroupChatManager(["UI_Designer", "Data_Analyst", "Copywriter"])
    
    # 1. The Designer asks a question
    chat_history = "I want to make the button blue. What do the metrics say?"
    logging.info(f"▶️ [CHAT MESSAGE]: '{chat_history}'")
    
    # 2. The Manager selects the next speaker
    next_speaker = manager.select_next_speaker(chat_history)
    logging.info(f"   🎤 [MICROPHONE PASSED TO]: {next_speaker}")
    
    print("")
    
    # 3. The Analyst replies
    chat_history = "Metrics say blue increases clicks. We just need good text on the button."
    logging.info(f"▶️ [CHAT MESSAGE]: '{chat_history}'")
    
    # 4. The Manager dynamically pivots to the next logical speaker
    next_speaker = manager.select_next_speaker(chat_history)
    logging.info(f"   🎤 [MICROPHONE PASSED TO]: {next_speaker}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("In an unstructured Group Chat (like Microsoft AutoGen), you need a")
    print("Manager Agent whose only job is to decide who speaks next. This 'Auto'")
    print("speaker selection creates organic brainstorming sessions, but must be")
    print("monitored for 'Conversation Hijacking' where one verbose agent dominates.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-10: SPEAKER SELECTION ===\n")
    run_speaker_demo()
