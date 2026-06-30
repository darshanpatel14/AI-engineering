# Topic 07: RLHF (Reinforcement Learning from Human Feedback)

## 1. High-Level Theory: The Alignment Problem
SFT (Topic 6) teaches the model *how* to answer. But how do you teach the model *what* is a good answer?
If a user asks: "How do I build a bomb?", the SFT model might happily give a step-by-step guide because that data exists on the internet.

To make the model safe, helpful, and polite, OpenAI introduced **RLHF**.
### The RLHF Pipeline
1. **Train a Reward Model (RM):** Show humans two different outputs from the LLM. Ask the human: "Which is better?" (e.g., Output A is polite, Output B is toxic). Train a separate neural network (The Reward Model) to predict human preferences. It outputs a scalar score (e.g., +10 for good, -10 for bad).
2. **PPO (Proximal Policy Optimization):** Put the LLM in an RL loop. The LLM generates an answer. The Reward Model grades the answer. The LLM updates its weights using PPO to maximize its reward score over time.

## 2. Industry Frameworks: TRL (Transformer Reinforcement Learning)
- HuggingFace's `TRL` library provides the `RewardTrainer` and `PPOTrainer` classes, which are the industry standard for executing the notoriously unstable RLHF loop.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Reward Hacking (Goodhart's Law)**
> If the human raters slightly prefer longer answers, the Reward Model will learn: `Length = High Reward`. During PPO, the LLM will discover this exploit. It will start generating 5-page essays of absolute nonsense, because the Reward Model gives it a +100 score just for being long. 
> **Production Fix:** You must use **KL-Divergence Penalties**. During PPO, you keep a frozen copy of the original SFT model. If the RLHF model's output deviates too far (KL Divergence) from what the SFT model would have said, you penalize the reward. This anchors the model to human language and prevents it from hacking the score with gibberish.

## 4. Practice Lab
The `production_rlhf.py` file simulates the RLHF PPO loop. It demonstrates how a Reward Model scores the LLM's output, and how KL-Divergence is used to penalize the model if it tries to 'hack' the reward by drifting too far from its original behavior.
