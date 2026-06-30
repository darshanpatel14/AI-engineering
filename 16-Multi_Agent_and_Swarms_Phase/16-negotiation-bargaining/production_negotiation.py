import logging
import time

# --- PREREQUISITES ---
# (Simulating a Zero-Sum Negotiation between two Agents with Conflicting Goals)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class NegotiatorAgent:
    def __init__(self, role: str, min_price: int, max_price: int):
        self.role = role
        self.min_price = min_price
        self.max_price = max_price
        
    def evaluate_offer(self, offer: int):
        time.sleep(0.5)
        
        if self.role == "BUYER":
            if offer <= self.max_price:
                logging.info(f"   🤝 [{self.role}]: Offer ${offer} is below my max (${self.max_price}). I ACCEPT.")
                return True, offer
            else:
                counter = offer - 200
                logging.info(f"   🗣️ [{self.role}]: Offer ${offer} is too high! I counter with ${counter}.")
                return False, counter
                
        if self.role == "SELLER":
            if offer >= self.min_price:
                logging.info(f"   🤝 [{self.role}]: Offer ${offer} meets my minimum (${self.min_price}). I ACCEPT.")
                return True, offer
            else:
                # LLM might want to be helpful, but we hardcode the anti-sycophancy logic!
                counter = offer + 200
                logging.info(f"   🗣️ [{self.role}]: Offer ${offer} is below my bottom line! I counter with ${counter}.")
                return False, counter

def run_negotiation_demo():
    print("\n" + "=" * 50)
    print("🚀 NEGOTIATION & BARGAINING")
    print("=" * 50)
    
    # Conflicting Goals!
    buyer = NegotiatorAgent("BUYER", min_price=0, max_price=600)
    seller = NegotiatorAgent("SELLER", min_price=500, max_price=1000)
    
    # 1. Seller opens
    current_offer = 800
    logging.info(f"▶️ [SELLER]: I propose a starting price of ${current_offer}.")
    
    # 2. Negotiation Loop
    for turn in range(5):
        logging.info(f"\n--- Turn {turn+1} ---")
        
        # Buyer evaluates
        accepted, current_offer = buyer.evaluate_offer(current_offer)
        if accepted: break
        
        # Seller evaluates
        accepted, current_offer = seller.evaluate_offer(current_offer)
        if accepted: break

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("When building Agents that interact with external corporate Agents (B2B),")
    print("you must protect them against their own 'Helpful' alignment. You must")
    print("hardcode a Utility Function (e.g., minimum acceptable price) and enforce")
    print("strict JSON A2A payloads. If you let your Agent negotiate using raw text,")
    print("the opposing Agent will social-engineer your Agent into giving them a discount.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-16: NEGOTIATION ===\n")
    run_negotiation_demo()
