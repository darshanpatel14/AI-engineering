# Deep Dive Concepts: Finetuning

This document breaks down the different phases and methods of updating a model's weights.

## 1. The Two Phases of Finetuning
Modern Foundation Models go through two distinct finetuning phases after their initial pre-training.

### A. Supervised Finetuning (SFT)
*   **The Goal:** Teach the model *how* to answer. 
*   **The Method:** You provide thousands of high-quality examples of a user asking a question and the AI giving the perfect answer.
*   **The Result:** The model stops acting like a document-completion engine and starts acting like an assistant.

### B. Alignment / Preference Finetuning
*   **The Goal:** Teach the model what answers humans *prefer* (safety, politeness, brevity).
*   **RLHF (Reinforcement Learning from Human Feedback):** You give the model a prompt and have it generate two different answers. A human labeler clicks which one is better. A "Reward Model" learns what the human likes, and then trains the main model to maximize that reward.
*   **DPO (Direct Preference Optimization):** A newer, much more mathematically efficient way to do RLHF without needing to train a separate Reward Model. It is quickly becoming the industry standard.

## 2. Parameter-Efficient Fine-Tuning (PEFT)
Full finetuning requires loading the model's weights, gradients, and optimizer states into GPU VRAM. A 7 Billion parameter model might require over 100GB of VRAM to finetune—which means renting expensive server clusters.

### LoRA (Low-Rank Adaptation)
LoRA solves this VRAM bottleneck.
*   **How it works:** It *freezes* the original, massive model. It then inserts two tiny matrices (the "adapter") alongside the frozen layers. During training, only the tiny adapter is updated.
*   **Why it's amazing for Backend Devs:** You only have to save the tiny adapter file (often just 50MB) instead of duplicating a 30GB model. You can hot-swap these 50MB adapter files at runtime to make the same base model act like a SQL expert one second, and a customer support agent the next.

## 3. Dataset Engineering for SFT
To run SFT, you must format your data into a specific structure, almost always **JSONL** (JSON Lines), where every line is a completely independent JSON object representing a single conversation.

*Example format:*
`{"messages": [{"role": "system", "content": "You are a helpful bot."}, {"role": "user", "content": "Hello!"}, {"role": "assistant", "content": "Hi there!"}]}`
