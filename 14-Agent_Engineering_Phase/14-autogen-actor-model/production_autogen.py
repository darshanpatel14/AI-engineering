import logging
import time

# --- PREREQUISITES ---
# (We simulate the AutoGen Conversational 'Actor' Model)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ConversationalAgent:
    """An autonomous actor that communicates via raw messages."""
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role

    def receive(self, sender_name: str, message: str, chat_room: list):
        logging.info(f"   💬 [{sender_name} -> {self.name}]: {message}")
        
        # Simulate LLM reacting to the message
        if self.role == "Coder" and "Write a script" in message:
            time.sleep(1)
            reply = "```python\nprint('Hello World')\n```"
            return reply
            
        if self.role == "Executor" and "```python" in message:
            time.sleep(1)
            logging.info(f"   ⚙️ [{self.name}]: (Executing code block inside Docker sandbox...)")
            reply = "Execution successful. Output: Hello World. TERMINATE"
            return reply
            
        return None

def run_autogen_demo():
    print("\n" + "=" * 50)
    print("🚀 AUTOGEN (CONVERSATIONAL ACTOR MODEL)")
    print("=" * 50)
    
    coder = ConversationalAgent("Assistant", "Coder")
    proxy = ConversationalAgent("UserProxy", "Executor")
    
    chat_history = []
    
    # The initial trigger
    msg_1 = "Write a script to print Hello World."
    chat_history.append(msg_1)
    
    # 1. Proxy sends to Coder
    reply_1 = coder.receive(proxy.name, msg_1, chat_history)
    chat_history.append(reply_1)
    
    # 2. Coder sends code back to Proxy
    reply_2 = proxy.receive(coder.name, reply_1, chat_history)
    chat_history.append(reply_2)
    
    # 3. Proxy ends the conversation
    if "TERMINATE" in reply_2:
        logging.info("\n   ✅ [SYSTEM]: Conversation Terminated Successfully.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Unlike LangGraph (which uses rigid State graphs), AutoGen treats Agents")
    print("as independent people in a chat room. A Coder writes code, an Executor")
    print("reads the chat, rips the code out, runs it in a Docker container, and")
    print("pastes the terminal output back into the chat. It is highly flexible")
    print("but requires strict 'TERMINATE' keywords to prevent endless chatting.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-14: AUTOGEN ===\n")
    run_autogen_demo()
