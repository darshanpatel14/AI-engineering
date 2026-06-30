import logging

# --- PREREQUISITES ---
# (We simulate the architectural recipe for building a custom VLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class CustomVLMRecipe:
    """
    Simulates the 3-part recipe for building a modern Vision-Language Model.
    JS Analogy: Imagine this as composing three separate NPM modules together.
    """
    def __init__(self, vision_encoder: str, llm_backend: str):
        self.vision = vision_encoder
        self.llm = llm_backend
        self.bridge = "2-Layer MLP (Multi-Layer Perceptron)"
        
    def train_phase_1(self):
        """Phase 1: Feature Alignment (Teaching them to talk to each other)"""
        logging.info("   ▶️ [PHASE 1: FEATURE ALIGNMENT]")
        logging.info(f"      Freezing {self.vision} (Weights locked)")
        logging.info(f"      Freezing {self.llm} (Weights locked)")
        logging.info(f"      Training ONLY the {self.bridge} on 600k image-text pairs.")
        
    def train_phase_2(self):
        """Phase 2: Visual Instruction Tuning (Teaching it to be an assistant)"""
        logging.info("   ▶️ [PHASE 2: INSTRUCTION TUNING]")
        logging.info(f"      Keeping {self.vision} frozen.")
        logging.info(f"      Unfreezing {self.llm} and the {self.bridge}.")
        logging.info("      Training on 150k conversational QA pairs.")
        
    def build(self):
        logging.info(f"   ✅ [MODEL BUILT]: A custom VLM using {self.vision} + {self.llm}")

def run_recipe_demo():
    print("\n" + "=" * 50)
    print("🚀 OPEN WEIGHT VLM RECIPES")
    print("=" * 50)
    
    logging.info("\n--- RECIPE A: Classic LLaVA 1.5 ---")
    recipe_a = CustomVLMRecipe("OpenAI CLIP-ViT-L/14", "Meta Llama-2-13B")
    recipe_a.train_phase_1()
    recipe_a.train_phase_2()
    recipe_a.build()
    
    logging.info("\n--- RECIPE B: Custom French Coding VLM ---")
    # Because it's open source, we can swap ingredients!
    recipe_b = CustomVLMRecipe("SigLIP (Google)", "Mistral-Codestral-7B")
    recipe_b.train_phase_1()
    recipe_b.train_phase_2()
    recipe_b.build()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You don't need a supercomputer to build a Multimodal AI. The modern")
    print("recipe relies on taking massive pre-trained open-source models, freezing")
    print("them, and only training a tiny 'Bridge' network to connect them. By")
    print("understanding this recipe, you can swap out the LLM backend for specialized")
    print("models (like Medical LLMs or Coding LLMs) to create highly-specialized VLMs.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-07: VLM RECIPES ===\n")
    run_recipe_demo()
