import logging

# --- PREREQUISITES ---
# (We simulate Flamingo's Gated Cross-Attention mechanism)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedFlamingoLayer:
    def __init__(self):
        # The Tanh Gate starts exactly at 0.0! 
        # This means the vision injection is completely turned off initially.
        self.gate_value = 0.0
        
    def process_text_and_vision(self, text_features: str, vision_features: str, training_step: int):
        """Simulates how text and vision are mixed inside an LLM layer."""
        
        # Simulate the gate slowly opening as training progresses
        # (The neural network learns that visual data is useful)
        if training_step > 0:
            self.gate_value = min(1.0, training_step * 0.1) # Slowly increases to 1.0
            
        logging.info(f"   ⚙️ [GATE VALUE]: {self.gate_value:.2f}")
        
        # The Math: Final = Text + (Gate * Vision)
        # JS Analogy: `const final = text + (gate * vision)`
        if self.gate_value == 0.0:
             logging.info("      Gate is closed! Vision is ignored. LLM acts normally.")
             return f"Processing purely: {text_features}"
        else:
             logging.info("      Gate is open! Vision is being injected into the text stream.")
             return f"Mixing: {text_features} + [{self.gate_value * 100}% of {vision_features}]"

def run_flamingo_demo():
    print("\n" + "=" * 50)
    print("🚀 FLAMINGO (GATED CROSS-ATTENTION)")
    print("=" * 50)
    
    flamingo_layer = SimulatedFlamingoLayer()
    
    text_data = "The user is asking about the animal."
    vision_data = "IMAGE_OF_BIRD"
    
    logging.info("▶️ [STEP 0: START OF TRAINING]")
    # At step 0, if the gate wasn't 0, the random visual noise would break the LLM.
    flamingo_layer.process_text_and_vision(text_data, vision_data, training_step=0)
    
    logging.info("\n▶️ [STEP 5: MID-TRAINING]")
    # The gate is partially open.
    flamingo_layer.process_text_and_vision(text_data, vision_data, training_step=5)
    
    logging.info("\n▶️ [STEP 10: FULLY TRAINED]")
    # The gate is fully open, seamlessly mixing vision and text.
    flamingo_layer.process_text_and_vision(text_data, vision_data, training_step=10)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("If you insert brand new, untrained layers into a massive, fully-trained")
    print("LLM, the random math will destroy the LLM's brain instantly. Flamingo")
    print("solved this by adding a 'Gate' (a multiplier) set exactly to 0.0. The")
    print("new vision layers are physically there, but mathematically muted. As the")
    print("model trains, it safely learns to open the gate and mix the data.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-04: FLAMINGO ===\n")
    run_flamingo_demo()
