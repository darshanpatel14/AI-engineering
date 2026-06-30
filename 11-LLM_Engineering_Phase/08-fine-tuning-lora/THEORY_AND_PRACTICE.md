# Topic 08: Fine-Tuning (LoRA)

## 1. High-Level Theory: Teaching an Old Dog New Tricks
Prompt Engineering and RAG are great for injecting *Knowledge* (e.g., "Here is a PDF, answer questions about it").
But what if you want to change the model's *Behavior* or *Tone*? (e.g., "I want the LLM to write exactly like Shakespeare", or "I want the LLM to output valid SQL queries").

You cannot do this reliably with prompts. You must **Fine-Tune**.
Fine-tuning means physically changing the weights (the math) inside the neural network by showing it thousands of examples of what you want.

### The Problem with Fine-Tuning
Training a 70B parameter model requires 8x H100 GPUs and costs thousands of dollars. It takes days.

### The Solution: LoRA (Low-Rank Adaptation)
Instead of changing all 70 Billion weights, LoRA freezes the main model. It then inserts tiny "Adapter" modules (maybe 10 Million weights total) next to the main layers. You only train these tiny adapters.
- **Cost:** Drops from $5,000 to $5.
- **Hardware:** Fits on a single consumer GPU (like an RTX 4090).
- **Flexibility:** You can swap adapters in and out instantly without reloading the massive 70B model!

## 2. Industry Standard Frameworks
- **PEFT (Parameter-Efficient Fine-Tuning):** The HuggingFace library that implements LoRA and QLoRA (Quantized LoRA).
- **Unsloth:** The current absolute best library for training LoRAs extremely fast on consumer hardware.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Catastrophic Forgetting**
> If you aggressively fine-tune a model to only write Python code, it will physically "forget" how to speak English or answer normal questions.
> **Production Fix:** Only use small learning rates, train for just 1-3 Epochs, and use LoRA (which protects the base model's knowledge).

## 4. Practice Lab
The `production_lora.py` file simulates the math of how a tiny LoRA adapter modifies the output of a massive frozen base model.
