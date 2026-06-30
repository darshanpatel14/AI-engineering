import logging
import time

# --- PREREQUISITES ---
# (We simulate the AutoGen Group Chat Manager selecting speakers)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ChatAgent:
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        
    def speak(self, context: str) -> str:
        logging.info(f"   💬 [{self.name}]: Formulating response...")
        time.sleep(1)
        if self.name == "Coder":
            return "I need to know the button color before I can write the CSS."
        elif self.name == "Designer":
            return "The button should be hex #FF5733."

class GroupChatManager:
    """The Moderator LLM that decides who speaks next."""
    def __init__(self, agents: list):
        self.agents = {a.name: a for a in agents}
        self.chat_history = []
        
    def select_speaker(self) -> str:
        logging.info("   🤖 [MODERATOR]: Analyzing chat history to select next speaker...")
        time.sleep(0.5)
        
        if not self.chat_history:
            return "Coder" # Default starter
            
        last_message = self.chat_history[-1]
        
        # Simulate LLM logic routing based on context
        if "color" in last_message.lower():
            logging.info("      > Context mentions 'color'. Routing to Designer.")
            return "Designer"
        else:
            return "Coder"

    def run_chat(self, max_turns: int = 2):
        for i in range(max_turns):
            speaker_name = self.select_speaker()
            agent = self.agents[speaker_name]
            
            # Pass full history (simulated as just the last message for brevity)
            context = self.chat_history[-1] if self.chat_history else "Start task"
            
            response = agent.speak(context)
            logging.info(f"   📢 [{agent.name}]: {response}\n")
            self.chat_history.append(response)

def run_group_chat_demo():
    print("\n" + "=" * 50)
    print("🚀 GROUP CHAT (SPEAKER SELECTION)")
    print("=" * 50)
    
    agents = [
        ChatAgent("Coder", "Writes the code."),
        ChatAgent("Designer", "Makes UI/UX decisions.")
    ]
    
    manager = GroupChatManager(agents)
    manager.run_chat(max_turns=2)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("In an unstructured Group Chat (like AutoGen), the system will fail if")
    print("agents speak out of turn. You must use a 'Moderator' LLM whose sole")
    print("job is to read the chat history and output the name of the Agent who")
    print("is best equipped to answer the previous message. Be warned: passing")
    print("the full chat history on every turn is extremely token-expensive.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-10: GROUP CHAT ===\n")
    run_group_chat_demo()
