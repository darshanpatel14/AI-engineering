import logging
import time

# --- PREREQUISITES ---
# (We simulate a Systemic Risk Circuit Breaker monitoring multiple agents)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SystemicRiskMonitor:
    """Monitors aggregate agent behavior for societal/economic risk."""
    def __init__(self):
        self.total_orders_last_hour = 0
        self.normal_hourly_volume = 100
        
    def log_agent_action(self, agent_id: str, order_volume: int) -> bool:
        self.total_orders_last_hour += order_volume
        logging.info(f"   📊 [MACRO MONITOR]: Agent {agent_id} ordered {order_volume} units. Total: {self.total_orders_last_hour}")
        
        # [ENTERPRISE COMPONENT]: The Circuit Breaker
        # If aggregate volume exceeds 3x normal, trigger a global halt
        if self.total_orders_last_hour > self.normal_hourly_volume * 3:
            logging.error("\n   🚨 [CAISI ALERT]: SYSTEMIC FLASH CRASH DETECTED!")
            logging.error(f"      Aggregate agent behavior has exceeded 300% of normal bounds.")
            logging.error("      ENGAGING GLOBAL MACRO CIRCUIT BREAKER.")
            return False
            
        return True

def run_societal_risk_demo():
    print("\n" + "=" * 50)
    print("🚀 CAIS & SOCIETAL RISK (CIRCUIT BREAKERS)")
    print("=" * 50)
    
    monitor = SystemicRiskMonitor()
    
    logging.info("\n▶️ [SCENARIO]: 3 Autonomous Supply Chain Agents react to fake news.")
    
    # A hallucination causes Agents to panic-buy
    panic_volume = 120 
    
    agents = ["Agent-Alpha", "Agent-Beta", "Agent-Gamma"]
    
    for agent in agents:
        time.sleep(1)
        is_safe = monitor.log_agent_action(agent, panic_volume)
        
        if not is_safe:
            logging.warning("   🛑 [SYSTEM]: Trading suspended. Human intervention required.")
            break
            
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("As Agents scale, they pose systemic societal risks (economic flash")
    print("crashes, synchronized disinformation). You must build 'Macro Monitors'")
    print("that look beyond individual agent safety and enforce global Circuit")
    print("Breakers when the aggregate swarm behavior deviates from statistical")
    print("norms.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-22: SOCIETAL RISK ===\n")
    run_societal_risk_demo()
