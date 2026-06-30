# Capstone 07: End-to-End Fine-Tuning Pipeline

## 1. High-Level Theory: Why Fine-Tune?
RAG (Retrieval-Augmented Generation) teaches an LLM *facts*. Fine-Tuning teaches an LLM *behavior*. 
If you want the LLM to know your company's Q3 revenue, use RAG. If you want the LLM to speak exactly like Shakespeare or output strict GraphQL queries, you must Fine-Tune it.

### Full-Parameter vs. LoRA
Historically, Fine-Tuning meant updating every single weight in a neural network. If the model has 8 Billion parameters, you need a massive cluster of A100 GPUs just to store the optimizer states. This is called **Full-Parameter Fine-Tuning**.

Today, the industry standard is **LoRA (Low-Rank Adaptation)**. Instead of modifying the original 8 billion parameters, we freeze them completely. We then attach tiny "adapter" matrices to the model. We only train these tiny adapters (which might only be 20 million parameters). This requires 90% less VRAM and allows you to fine-tune on a single consumer GPU!

## 2. Industry Frameworks: HuggingFace `peft` and `trl`
In production, we use HuggingFace's ecosystem. 
- `transformers` to load the base model.
- `peft` (Parameter-Efficient Fine-Tuning) to inject the LoRA adapters.
- `trl` (Transformer Reinforcement Learning) which provides the `SFTTrainer` (Supervised Fine-Tuning Trainer) to run the training loop automatically.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Catastrophic Forgetting**
> If you fine-tune an LLM on 10,000 examples of Python code, the model will get very good at Python. However, it might completely "forget" how to speak French or solve basic math problems because you overwrote its underlying logic pathways.
> **Production Fix:** Always include a mix of the original training data (e.g., general knowledge questions) alongside your specific fine-tuning dataset to anchor the model's intelligence.

> [!WARNING]
> **The OOM (Out Of Memory) Crash**
> Even with LoRA, setting your `batch_size` too high will instantly crash your GPU with a CUDA OutOfMemoryError.
> **Production Fix:** Use `per_device_train_batch_size=1` and set `gradient_accumulation_steps=4`. This simulates a batch size of 4 without using the VRAM required to hold 4 massive tensors in memory simultaneously.

## 4. Practice Lab
The `production_finetuning_pipeline.py` file demonstrates a complete Supervised Fine-Tuning (SFT) script using LoRA. It shows how to safely load a model, configure the adapters, and run a training loop without melting your GPU.
