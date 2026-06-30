import logging
import time

# --- PREREQUISITES ---
# (We simulate a Vision-Language-Action (VLA) Model controlling a robot)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_vla_prediction(camera_feed: str, user_command: str):
    """
    Simulates a VLA model. It doesn't output english. It outputs motor coordinates.
    """
    logging.info(f"   📷 [ROBOT EYES]: {camera_feed}")
    logging.info(f"   👤 [USER]: '{user_command}'")
    
    # The Transformer predicts the next ACTION tokens based on the visual context
    # (JS: `return ["MOVE_Z_-10", "GRIPPER_CLOSE", "MOVE_Z_+10"]`)
    if "apple" in user_command.lower():
        return [
            "<ACTION_MOVE_ARM_X:45_Y:20_Z:-10>",
            "<ACTION_CLOSE_GRIPPER_50%>",
            "<ACTION_MOVE_ARM_Z:+20>"
        ]
    return ["<ACTION_STAY_IDLE>"]

def run_vla_demo():
    print("\n" + "=" * 50)
    print("🚀 EMBODIED VLAs (VISION-LANGUAGE-ACTION)")
    print("=" * 50)
    
    # 1. Prediction Phase (The Brain)
    logging.info("▶️ [PHASE 1: VLA INFERENCE]")
    action_tokens = simulate_vla_prediction("Table with a red apple and a cup", "Pick up the apple")
    
    # 2. Execution Phase (The Body)
    logging.info("\n▶️ [PHASE 2: MOTOR EXECUTION]")
    for token in action_tokens:
        logging.info(f"   ⚙️ Executing Hardware Command: {token}")
        time.sleep(0.5) # Simulate physical movement time

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Robotics has fundamentally changed. Instead of writing complex inverse")
    print("kinematics math in C++, we just collect thousands of hours of video of")
    print("humans moving robot arms, convert those movements into discrete 'Action Tokens',")
    print("and train a standard LLM to predict the next Action Token. The AI learns")
    print("physics and spatial reasoning purely through Next-Token Prediction.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-21: EMBODIED VLAs ===\n")
    run_vla_demo()
