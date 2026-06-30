import logging

# --- PREREQUISITES ---
# (We simulate LLaVA's Visual Instruction Tuning behavior)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_behavior(image_data: str, user_prompt: str, is_instruction_tuned: bool):
    """
    Simulates the difference between a raw VLM and an Instruction-Tuned VLM (LLaVA).
    """
    logging.info(f"\n   🖼️ [IMAGE SCANNED]: {image_data}")
    logging.info(f"   👤 [USER ASKS]: '{user_prompt}'")
    
    if not is_instruction_tuned:
        # A raw model just describes what it sees, completely ignoring the user's question.
        # It was trained on (Image, Caption) pairs from the internet.
        return "A flat tire on a mountain bike."
        
    else:
        # An instruction-tuned model understands conversational intent.
        # It uses the image as context to answer the specific question.
        if "how" in user_prompt.lower() or "fix" in user_prompt.lower():
            return (
                "1. Remove the wheel using the quick-release lever.\n"
                "   2. Use tire levers to pry the tire off the rim.\n"
                "   3. Find the puncture in the inner tube and apply a patch."
            )
        else:
            return "That is a mountain bike with a flat front tire."

def run_llava_demo():
    print("\n" + "=" * 50)
    print("🚀 LLaVA (VISUAL INSTRUCTION TUNING)")
    print("=" * 50)
    
    image = "Photo of a bicycle with a flat front tire."
    question = "How do I fix this?"
    
    logging.info("▶️ [SCENARIO A: PRE-2023 RAW VLM]")
    # The old way: The model ignores the question and just captions the image.
    raw_response = simulate_llm_behavior(image, question, is_instruction_tuned=False)
    logging.info(f"   🤖 [RAW AI]: {raw_response} (Unhelpful)")
    
    logging.info("\n▶️ [SCENARIO B: LLaVA (Instruction-Tuned)]")
    # The LLaVA way: The model acts as an assistant, combining vision with helpful instructions.
    llava_response = simulate_llm_behavior(image, question, is_instruction_tuned=True)
    logging.info(f"   🤖 [LLaVA AI]:\n   {llava_response}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Connecting a camera to a brain isn't enough. If the brain was only")
    print("trained to describe what it sees, it will be a terrible assistant.")
    print("LLaVA proved that by generating thousands of fake Q&A conversations")
    print("about images using GPT-4, and fine-tuning the model on that data,")
    print("you can force the model to become a highly capable visual assistant.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-05: LLaVA ===\n")
    run_llava_demo()
