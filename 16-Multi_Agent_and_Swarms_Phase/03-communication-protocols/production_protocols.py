import logging

# --- PREREQUISITES ---
# (Simulating a Star Topology / Supervisor Protocol)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class WorkerAgent:
    def __init__(self, name: str, specialty: str):
        self.name = name
        self.specialty = specialty
        
    def process(self, query: str):
        logging.info(f"      -> ⚙️ [{self.name}]: Processing query regarding {self.specialty}...")
        return f"[{self.name} Response]: Here is the info on {self.specialty}."

class SupervisorAgent:
    """The central hub in the Star Topology."""
    def __init__(self):
        self.billing = WorkerAgent("Billing_Bot", "invoices")
        self.tech = WorkerAgent("Tech_Bot", "server crashes")
        
    def handle_customer(self, query: str):
        logging.info(f"   👔 [SUPERVISOR]: Analyzing customer query: '{query}'")
        
        # The Supervisor talks to the workers. The workers NEVER talk to each other.
        if "invoice" in query.lower() or "pay" in query.lower():
            logging.info("   👔 [SUPERVISOR]: Routing to Billing via direct channel.")
            response = self.billing.process(query)
            return response
            
        elif "crash" in query.lower() or "bug" in query.lower():
            logging.info("   👔 [SUPERVISOR]: Routing to Tech Support via direct channel.")
            response = self.tech.process(query)
            return response
            
        else:
            return "👔 [SUPERVISOR]: I cannot help with that."

def run_protocols_demo():
    print("\n" + "=" * 50)
    print("🚀 COMMUNICATION PROTOCOLS (STAR TOPOLOGY)")
    print("=" * 50)
    
    supervisor = SupervisorAgent()
    
    # 1. Customer asks about billing
    logging.info("▶️ [SCENARIO 1: Billing Query]")
    resp = supervisor.handle_customer("I need to pay my invoice.")
    logging.info(f"   ✅ [FINAL TO CUSTOMER]: {resp}")
    
    print("")
    
    # 2. Customer asks about a crash
    logging.info("▶️ [SCENARIO 2: Tech Query]")
    resp2 = supervisor.handle_customer("The server crashed!")
    logging.info(f"   ✅ [FINAL TO CUSTOMER]: {resp2}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not put all your Agents in a single group chat (Mesh Topology).")
    print("It causes chaos, hallucinations, and massive token costs. Instead,")
    print("explicitly define the Communication Protocol. The 'Star Topology' (or")
    print("Supervisor pattern) is the most reliable for complex apps. The Supervisor")
    print("acts as a Router, passing data to isolated Worker agents who only ever")
    print("talk back to the Supervisor.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-03: PROTOCOLS ===\n")
    run_protocols_demo()
