import logging

# --- PREREQUISITES ---
# (Simulating the failure of a God Agent vs the success of a Multi-Agent System)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class GodAgent:
    def execute(self, task: str):
        logging.info(f"   🤖 [GOD AGENT]: Processing '{task}'...")
        # The agent has too many rules and gets confused
        return "I researched the topic. Then I wrote some code. But I forgot to run the tests because my prompt was too long. The code might be broken."

class MultiAgentTeam:
    def __init__(self):
        self.researcher = lambda t: f"Research data for {t}"
        self.coder = lambda r: f"Code based on [{r}]"
        self.qa = lambda c: f"Verified [{c}] - Tests Pass"
        
    def execute(self, task: str):
        logging.info(f"   👔 [MANAGER AGENT]: Routing task to specialists...")
        
        logging.info("      -> 🔍 Calling Researcher...")
        research = self.researcher(task)
        
        logging.info("      -> 💻 Calling Coder...")
        code = self.coder(research)
        
        logging.info("      -> 🧪 Calling QA...")
        final_result = self.qa(code)
        
        return final_result

def run_multi_agent_demo():
    print("\n" + "=" * 50)
    print("🚀 WHY MULTI-AGENT?")
    print("=" * 50)
    
    task = "Build a web scraper."
    
    logging.info("▶️ [SCENARIO 1: The God Agent (Monolith)]")
    god_agent = GodAgent()
    god_result = god_agent.execute(task)
    logging.warning(f"   🚨 Result: {god_result}")
    
    print("")
    
    logging.info("▶️ [SCENARIO 2: The Multi-Agent Team]")
    team = MultiAgentTeam()
    team_result = team.execute(task)
    logging.info(f"   ✅ Result: {team_result}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never build a single Agent with 50 tools and a 10-page system prompt.")
    print("It will suffer from 'Context Collapse'. Instead, use the Multi-Agent")
    print("paradigm. Create narrow, highly-specialized Agents (Researcher, Coder, QA)")
    print("and use a Manager Agent to route data between them. Specialization")
    print("drastically reduces LLM hallucinations and improves code quality.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-01: WHY MULTI-AGENT ===\n")
    run_multi_agent_demo()
