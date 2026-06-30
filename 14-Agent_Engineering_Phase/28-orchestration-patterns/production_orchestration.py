import logging
import time

# --- PREREQUISITES ---
# (We simulate the Supervisor Orchestrator Pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class WorkerAgent:
    def __init__(self, name: str, specialty: str):
        self.name = name
        self.specialty = specialty
        
    def execute(self, payload: str):
        logging.info(f"      ⚙️ [{self.name}]: Working on '{payload}'...")
        time.sleep(1)
        return f"{self.name} resolved: {payload}"

class SupervisorAgent:
    def __init__(self):
        self.workers = {
            "billing": WorkerAgent("BillingBot", "finance"),
            "tech": WorkerAgent("TechBot", "code")
        }
        
    def orchestrate(self, user_prompt: str):
        logging.info(f"   👮 [SUPERVISOR]: Analyzing request: '{user_prompt}'")
        
        # 1. Routing & Splitting Logic (Simulated LLM logic)
        tasks = []
        if "bill" in user_prompt:
            tasks.append(("billing", "Analyze billing history"))
        if "code" in user_prompt or "bug" in user_prompt:
            tasks.append(("tech", "Debug python script"))
            
        # 2. Parallel Delegation
        results = []
        for worker_key, payload in tasks:
            logging.info(f"   👮 [SUPERVISOR]: Routing to -> {worker_key}")
            result = self.workers[worker_key].execute(payload)
            results.append(result)
            
        # 3. Aggregation
        logging.info("   👮 [SUPERVISOR]: Aggregating results...")
        final_answer = " | ".join(results)
        return final_answer

def run_orchestration_demo():
    print("\n" + "=" * 50)
    print("🚀 ORCHESTRATION PATTERNS (THE SUPERVISOR)")
    print("=" * 50)
    
    supervisor = SupervisorAgent()
    
    # User asks a complex, multi-domain question
    final_output = supervisor.orchestrate("Why is my bill so high, and also how do I fix this python bug?")
    
    logging.info(f"\n   ✅ [FINAL OUTPUT]: {final_output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not build 'God Agents' with 50 tools. Build 5 'Micro-Agents' with")
    print("10 tools each, and put a 'Supervisor Agent' in front of them. The")
    print("Supervisor's only job is to read the user prompt, figure out which")
    print("Micro-Agent should handle it, route the payload, and combine the answers.")
    print("This makes debugging easier and prevents context window hallucinations.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-28: ORCHESTRATION ===\n")
    run_orchestration_demo()
