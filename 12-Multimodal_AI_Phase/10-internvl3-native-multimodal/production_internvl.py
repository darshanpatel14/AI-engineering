import logging

# --- PREREQUISITES ---
# (We simulate the architectural difference between Late Fusion and Early Fusion)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_late_fusion(image: str, text: str):
    """
    Simulates LLaVA. 3 distinct networks.
    """
    logging.info("   ▶️ [PIPELINE: LATE FUSION (The Frankenstein Approach)]")
    
    # 1. Vision Model processes Image
    vit_output = f"Processed_{image}_via_CLIP"
    logging.info("      1. Vision Model encoded the image.")
    
    # 2. Bridge translates Vision to Text
    bridge_output = f"Translated_to_TextSpace({vit_output})"
    logging.info("      2. Bridge Network translated visual math into text math.")
    
    # 3. LLM processes everything
    final_output = f"LLM_Output({text} + {bridge_output})"
    logging.info("      3. Language Model generated the final answer.")
    
    return final_output

def simulate_early_fusion(image: str, text: str):
    """
    Simulates InternVL-3 or GPT-4o. A single unified network.
    """
    logging.info("   ▶️ [PIPELINE: EARLY FUSION (Native Multimodal)]")
    
    # 1. A single massive Transformer takes in BOTH raw inputs simultaneously
    logging.info("      1. Single Unified Transformer processes Text and Image simultaneously.")
    final_output = f"Unified_Output({text}, {image})"
    
    return final_output

def run_native_multimodal_demo():
    print("\n" + "=" * 50)
    print("🚀 INTERNVL-3 (NATIVE MULTIMODALITY)")
    print("=" * 50)
    
    image_data = "Chart_Data.png"
    text_data = "Explain this chart."
    
    # Run Late Fusion
    simulate_late_fusion(image_data, text_data)
    
    print("\n")
    
    # Run Early Fusion
    simulate_early_fusion(image_data, text_data)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Most open-source VLMs are 'Late Fusion' (gluing two pre-trained models")
    print("together). This is cheap to build but has an artificial bottleneck at the")
    print("bridge. Next-generation models like InternVL-3 and GPT-4o are 'Early Fusion'.")
    print("They are trained from day one as a single giant brain that natively understands")
    print("pixels and text at the exact same time, leading to vastly superior reasoning.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-10: INTERNVL-3 ===\n")
    run_native_multimodal_demo()
