import logging
import time

# --- PREREQUISITES ---
# (We orchestrate the 5-step lifecycle of building an LLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class LLMBuilderPipeline:
    def __init__(self, model_name: str):
        # Python's `self` is exactly like JS's `this`.
        self.model_name = model_name
        self.status = "Initializing..."
        
    def step_1_data_and_tokenization(self):
        logging.info("▶️ [STEP 1]: Crawling internet and training BPE Tokenizer...")
        time.sleep(0.5)
        self.status = "Pre-Training Data Ready"
        logging.info("   ✅ BPE Vocab size: 100,000. Data: 10 Trillion Tokens.")

    def step_2_pre_training(self):
        logging.info("\n▶️ [STEP 2]: Pre-Training Base Model (Next-Token Prediction)...")
        time.sleep(0.5)
        self.status = "Base Model (Un-aligned)"
        logging.info("   ✅ Model learned world knowledge, but only auto-completes text.")
        
    def step_3_sft_alignment(self):
        logging.info("\n▶️ [STEP 3]: Supervised Fine-Tuning (SFT)...")
        time.sleep(0.5)
        self.status = "Chat Model (Polite)"
        logging.info("   ✅ Model learned the ChatML format and stops rambling.")
        
    def step_4_dpo_alignment(self):
        logging.info("\n▶️ [STEP 4]: Direct Preference Optimization (DPO)...")
        time.sleep(0.5)
        self.status = "Chat Model (Safe & Aligned)"
        logging.info("   ✅ Model learned human preferences (refuses toxic prompts).")
        
    def step_5_deployment(self):
        logging.info("\n▶️ [STEP 5]: Quantization & vLLM Deployment...")
        time.sleep(0.5)
        self.status = "Deployed (INT4 via vLLM)"
        logging.info("   ✅ Model compressed to INT4 and loaded into PagedAttention KV Cache.")

def run_pipeline_demo():
    print("\n" + "=" * 50)
    print("🚀 THE COMPLETE LLM PIPELINE")
    print("=" * 50)
    
    # Instantiate the class (JS: `const pipeline = new LLMBuilderPipeline("Antigravity-7B")`)
    pipeline = LLMBuilderPipeline("Antigravity-7B")
    
    pipeline.step_1_data_and_tokenization()
    pipeline.step_2_pre_training()
    pipeline.step_3_sft_alignment()
    pipeline.step_4_dpo_alignment()
    pipeline.step_5_deployment()
    
    logging.info(f"\n🎉 [SUCCESS]: {pipeline.model_name} is now {pipeline.status}")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Building a modern LLM is an industrial pipeline. The 'Pre-Training'")
    print("phase costs 99% of the budget and injects raw knowledge. The 'SFT/DPO'")
    print("phases cost 1% of the budget and act as the steering wheel, turning a")
    print("wild autocomplete engine into a helpful, polite, and safe chatbot.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-13: THE PIPELINE ===\n")
    run_pipeline_demo()
