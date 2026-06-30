# Topic 07: Open Weight VLM Recipes

## 1. High-Level Theory: Cooking up a Multimodal AI
Training a Vision-Language Model from scratch is almost impossible for an indie developer or a small startup. It requires millions of dollars in compute.
Instead, the industry relies on **Recipes**.

A Recipe is a proven architectural blueprint and training pipeline for stitching together open-weight models.
For example, the classic LLaVA recipe:
1. **Take a frozen Vision Model:** OpenAI's CLIP-ViT-L/14.
2. **Take a frozen Language Model:** Meta's Llama 2 (or 3).
3. **Build the Bridge:** Add a simple 2-layer Multi-Layer Perceptron (MLP) between them.
4. **Phase 1 Training (Feature Alignment):** Freeze the Vision and LLM. Only train the Bridge using 600k Image-Text pairs so they learn to speak the same language. (Takes a few hours on 8 GPUs).
5. **Phase 2 Training (Instruction Tuning):** Unfreeze the LLM slightly, and train it on GPT-4 conversational data so it learns to act as an assistant.

### Why this matters
Because these recipes are open-source, any developer can swap out the ingredients!
Want a coding assistant that can read UI wireframes? Swap Llama 3 for DeepSeek-Coder.
Want a VLM that speaks fluent French? Swap Llama for Mistral.

## 2. Industry Standard Frameworks
- **HuggingFace PEFT:** Allows you to train the Bridge without needing massive VRAM.
- **Qwen-VL Recipe:** Qwen uses a slightly more complex bridge (a lightweight ViT) but follows the same 2-stage training paradigm.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Ingredient Mismatch (Tokenizer Corruption)**
> If you swap out Llama for Mistral, but forget to update the Tokenizer mapping in your code, the Vision Bridge will output mathematical coordinates that correspond to the word "Apple" in Llama, but translate to "Giraffe" in Mistral.
> **Production Fix:** Always ensure the Vision Projector is strictly mapped to the exact Vocabulary Size and Tokenizer of your specific LLM backend.

## 4. Practice Lab
The `production_vlm_recipes.py` file demonstrates how the LLaVA recipe works in code, simulating the swapping of different open-source components into the architecture.
