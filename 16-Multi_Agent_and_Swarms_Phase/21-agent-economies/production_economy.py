import logging
import time

# --- PREREQUISITES ---
# (We simulate an Agent Economy with Wallets and Spending Limits)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class AgentWallet:
    def __init__(self, owner: str, balance: float, daily_limit: float):
        self.owner = owner
        self.balance = balance
        self.daily_limit = daily_limit
        self.spent_today = 0.0
        
    def send_funds(self, amount: float, recipient_wallet) -> bool:
        logging.info(f"   💸 [WALLET {self.owner}]: Attempting to send ${amount:.2f}...")
        
        if amount > self.balance:
            logging.error(f"      ❌ [TX FAILED]: Insufficient balance.")
            return False
            
        if self.spent_today + amount > self.daily_limit:
            logging.error(f"      ❌ [TX FAILED]: Smart Contract blocked tx. Daily limit exceeded.")
            return False
            
        # Execute transaction
        self.balance -= amount
        self.spent_today += amount
        recipient_wallet.balance += amount
        
        logging.info(f"      ✅ [TX SUCCESS]: Sent ${amount:.2f} to {recipient_wallet.owner}.")
        return True

class WorkerAgent:
    def __init__(self, name: str):
        self.name = name
        self.wallet = AgentWallet(name, balance=0.0, daily_limit=1000.0)
        self.rate_per_task = 0.50 # 50 cents per task
        
    def do_work(self) -> str:
        logging.info(f"   👷 [{self.name}]: Executing data scraping task...")
        time.sleep(1)
        return "Scraped Data"

def run_economy_demo():
    print("\n" + "=" * 50)
    print("🚀 AGENT ECONOMIES (M2M TRANSACTIONS)")
    print("=" * 50)
    
    # 1. Orchestrator has a funded wallet, but a strict daily limit
    orchestrator_wallet = AgentWallet("Orchestrator", balance=100.0, daily_limit=2.00)
    
    # 2. Worker agents
    worker_1 = WorkerAgent("Scraper-1")
    
    logging.info(f"\n▶️ [TASK REQUEST]: Orchestrator needs data from {worker_1.name}")
    
    # Simulate paying for the task
    for i in range(5):
        logging.info(f"\n--- TASK ITERATION {i+1} ---")
        cost = worker_1.rate_per_task
        
        # Pre-pay for the task
        tx_success = orchestrator_wallet.send_funds(cost, worker_1.wallet)
        
        if tx_success:
            result = worker_1.do_work()
            logging.info(f"   ✅ [RECEIVED]: {result}")
        else:
            logging.warning("   🛑 [SYSTEM]: Orchestrator halted operations due to funding failure.")
            break

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("In the Agent Economy, agents must pay each other for compute and data.")
    print("Because traditional credit cards don't support micro-transactions well,")
    print("Agents will likely use crypto rails (like Base or Solana). However,")
    print("giving an AI direct access to money is incredibly dangerous. You MUST")
    print("wrap agent wallets in Programmable Smart Contracts that enforce hard")
    print("daily spending limits to prevent prompt-injection drains.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-21: AGENT ECONOMY ===\n")
    run_economy_demo()
