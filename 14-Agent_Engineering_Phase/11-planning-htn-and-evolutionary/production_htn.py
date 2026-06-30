import logging

# --- PREREQUISITES ---
# (We simulate Hierarchical Task Networks & Evolutionary Planning)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class HTNAgent:
    def __init__(self):
        # A LIFO stack representing the Task Hierarchy
        self.task_stack = ["Build Fullstack App"]
        
    def run_agent_loop(self):
        while self.task_stack:
            current_task = self.task_stack.pop()
            logging.info(f"\n   🎯 [CURRENT GOAL]: {current_task}")
            
            # The LLM decides if the task is Atomic (executable) or High-Level (needs breakdown)
            if current_task == "Build Fullstack App":
                logging.info("      🧠 [LLM]: Too complex. Breaking it down (HTN)...")
                # Push sub-tasks onto the stack in reverse order so they execute left-to-right
                self.task_stack.append("Setup Backend")
                self.task_stack.append("Setup Frontend")
                
            elif current_task == "Setup Frontend":
                logging.info("      🧠 [LLM]: Too complex. Breaking it down (HTN)...")
                self.task_stack.append("Write index.html")
                self.task_stack.append("Run create-react-app")
                
            elif current_task == "Run create-react-app":
                logging.info("      ⚙️ [EXECUTE]: Running command: npx create-react-app...")
                
                # SIMULATE A FAILURE -> EVOLUTIONARY PLANNING
                logging.warning("      🚨 [SYSTEM]: Command failed! 'npm is not installed'.")
                logging.info("      🧠 [LLM]: Evolving the plan. Adding emergency sub-task.")
                
                # Push the original task back, but put the fix ON TOP of it
                self.task_stack.append("Run create-react-app")
                self.task_stack.append("Install NPM")
                
            else:
                # Atomic Task Execution
                logging.info(f"      ⚙️ [EXECUTE]: {current_task} completed successfully.")

def run_htn_demo():
    print("\n" + "=" * 50)
    print("🚀 HIERARCHICAL TASK NETWORKS (HTN)")
    print("=" * 50)
    
    agent = HTNAgent()
    agent.run_agent_loop()
    
    logging.info("\n   ✅ [SYSTEM]: All tasks complete. Stack is empty.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Complex tasks cannot be solved with a flat list. HTN (Hierarchical Task")
    print("Networks) allow an Agent to dynamically break high-level goals into smaller")
    print("sub-goals using a Stack or Queue. If a sub-goal fails, Evolutionary Planning")
    print("allows the Agent to insert a 'fix' step right into the middle of the Stack,")
    print("without losing track of the overarching mission.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-11: HTN & EVOLUTIONARY PLANNING ===\n")
    run_htn_demo()
