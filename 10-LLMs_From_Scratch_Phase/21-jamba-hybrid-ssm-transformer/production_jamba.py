import logging

# --- PREREQUISITES ---
# (We simulate a Jamba Hybrid Block interleaving Mamba and Attention)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedMambaLayer:
    """
    A Mamba Layer (State Space Model).
    It processes data linearly O(N), which is incredibly fast for long context.
    It doesn't need a KV Cache (It compresses memory into a fixed size, like a Zip file).
    """
    def forward(self, x: list) -> list:
        # Mamba operates in O(N) time. It compresses the sequence into a hidden state.
        logging.info("   🟢 [MAMBA LAYER]: Processing sequence with O(N) linear time...")
        # Simulating state compression
        # Python list comprehension (JS: `x.map(item => "compressed_" + item)`)
        return [f"compressed_{item}" for item in x]

class SimulatedAttentionLayer:
    """
    A Transformer Attention Layer.
    It processes data quadratically O(N^2), which is slow but incredibly smart at reasoning.
    It requires a massive KV Cache in VRAM.
    """
    def forward(self, x: list) -> list:
        # Attention operates in O(N^2) time. It performs deep reasoning.
        logging.info("   🔴 [ATTENTION LAYER]: Processing sequence with O(N^2) quadratic time...")
        return [f"reasoned_{item}" for item in x]

class JambaHybridBlock:
    def __init__(self):
        # A typical Jamba ratio is 1 Attention layer for every 7 Mamba layers
        # By doing this, we drop the VRAM required by 87% while keeping the reasoning power!
        self.layers = [
            SimulatedMambaLayer(),
            SimulatedMambaLayer(),
            SimulatedMambaLayer(),
            SimulatedAttentionLayer() # The reasoning powerhouse inserted occasionally
        ]
        
    def process_sequence(self, sequence: list):
        current_state = sequence
        # Python `enumerate(array)` gives index and item (JS: `array.entries()`)
        for i, layer in enumerate(self.layers):
            logging.info(f"\n▶️ [BLOCK LAYER {i+1}]")
            # The data flows through Mamba -> Mamba -> Mamba -> Attention
            current_state = layer.forward(current_state)
            
        return current_state

def run_jamba_demo():
    print("\n" + "=" * 50)
    print("🚀 JAMBA (HYBRID SSM-TRANSFORMER)")
    print("=" * 50)
    
    model = JambaHybridBlock()
    
    input_sequence = ["Token1", "Token2", "Token3"]
    logging.info(f"▶️ [INPUT SEQUENCE]: {input_sequence}")
    
    final_output = model.process_sequence(input_sequence)
    
    logging.info(f"\n✅ [FINAL OUTPUT]: {final_output}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Transformers (Attention) scale quadratically. State Space Models (Mamba)")
    print("scale linearly but struggle with complex reasoning. Hybrid architectures")
    print("like Jamba interleave them. By using Mamba layers for 80% of the network,")
    print("they drastically reduce VRAM usage (no KV cache needed for Mamba). By")
    print("injecting Attention layers for the remaining 20%, they maintain the")
    print("complex reasoning capabilities of a Transformer.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-21: JAMBA (HYBRID) ===\n")
    run_jamba_demo()
