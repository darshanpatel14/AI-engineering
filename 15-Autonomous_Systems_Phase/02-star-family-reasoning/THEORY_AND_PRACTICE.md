# Topic 02: STaR (Self-Taught Reasoner)

## 1. High-Level Theory: Bootstrapping Intelligence
How do you make an LLM smarter without humans labeling 100,000 new math problems?
You use **STaR (Self-Taught Reasoner)**, a technique invented at Stanford, which heavily inspired OpenAI's o1 model (Strawberry).

STaR is an autonomous algorithm that allows an Agent to generate its own training data and fine-tune itself over time.

### The STaR Loop
1. **Generate:** Give the Agent a math problem and the correct answer. Ask it to generate the intermediate reasoning (Chain of Thought).
2. **Filter:** Did the Agent's reasoning lead to the correct answer? If yes, save the Reasoning Trace to a database. If no, discard it.
3. **Rationalize (The Magic):** For the problems it failed, give it the correct answer as a hint, and ask it to "work backwards" to figure out *why* that's the answer.
4. **Fine-Tune:** Take all the successful reasoning traces and Fine-Tune the base LLM on them.

The model just got smarter. Repeat the loop. It gets smarter again.

### JS Developer Context
In the JS ecosystem, this means setting up a Node script that hits the OpenAI API to generate traces, validates the math using `mathjs`, writes the successful traces to a `.jsonl` file, and uses the `openai api fine_tunes.create` endpoint to automatically trigger a training job overnight.

## 2. Mathematical Concept: Rejection Sampling & Policy Gradients
STaR relies on **Rejection Sampling**. Let $\pi_\theta(a|s)$ be our LLM policy. We generate multiple reasoning paths $a_1, a_2, ..., a_k$.
We have a deterministic evaluator function $E(a)$.
If $E(a_i) = 1$ (correct), we keep it. If $E(a_i) = 0$, we reject it.
We then use standard Cross-Entropy Loss to maximize the log-likelihood of only the successful reasoning paths, pulling the model's weights toward logical behavior.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Mode Collapse (The Echo Chamber)**
> If you run STaR for too many iterations, the model learns to "hack" the evaluator. It might learn that saying "Therefore, the answer is X" always gets approved, so it starts outputting nonsense followed by the correct answer.
> **Production Fix:** You must include a diverse validation set that the model is *not* trained on. If validation performance drops while training performance goes up, you have hit Mode Collapse and must stop fine-tuning.

## 4. Practice Lab
The `production_star_reasoning.py` file simulates the STaR generation and rejection sampling loop, demonstrating how an Agent filters its own thoughts to build a high-quality fine-tuning dataset.
