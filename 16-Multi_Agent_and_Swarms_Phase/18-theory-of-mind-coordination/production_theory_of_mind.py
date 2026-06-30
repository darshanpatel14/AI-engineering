import logging
import time

# --- PREREQUISITES ---
# (Simulating Theory of Mind (ToM) in Agent Coordination)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ToMAgent:
    def __init__(self, role: str):
        self.role = role
        
    def predict_partner(self, partner_role: str):
        logging.info(f"   🧠 [{self.role}]: Running ToM prediction on {partner_role}...")
        time.sleep(0.5)
        
        if partner_role == "Backend Python Dev":
            prediction = "They will likely use snake_case for JSON keys."
            logging.info(f"      -> Predicted Intent: {prediction}")
            return "snake_case"
        return "camelCase"
        
    def write_code(self, partner_prediction: str):
        logging.info(f"   💻 [{self.role}]: Writing code adapted to partner's predicted behavior...")
        if partner_prediction == "snake_case":
            return "const data = response.data.user_first_name;"
        return "const data = response.data.userFirstName;"

def run_tom_demo():
    print("\n" + "=" * 50)
    print("🚀 THEORY OF MIND & COORDINATION")
    print("=" * 50)
    
    frontend = ToMAgent("Frontend React Dev")
    
    # 1. Frontend predicts backend without asking them
    prediction = frontend.predict_partner("Backend Python Dev")
    
    # 2. Frontend writes code that magically integrates
    code = frontend.write_code(prediction)
    
    logging.info(f"\n   ✅ [RESULT]: Generated Code: {code}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Theory of Mind allows an Agent to model the internal state and likely")
    print("actions of other Agents. By prompting an Agent to explicitly predict")
    print("what its partner is doing ('Based on their persona, what will they do?'),")
    print("you can drastically reduce the number of messages they need to send back")
    print("and forth to coordinate, saving tokens and time.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-18: THEORY OF MIND ===\n")
    run_tom_demo()
