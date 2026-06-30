# Topic 02: Few-Shot CoT (Chain of Thought)

## 1. High-Level Theory: Show, Don't Tell
LLMs are pattern-matching engines. If you give them a complex logic puzzle and just say "Solve this", they might fail. 
However, if you provide them with 3 examples of *how* to solve similar puzzles step-by-step, their success rate skyrockets.

This is a combination of two techniques:
1. **Few-Shot Prompting:** Giving the model a "few" examples of the Input/Output format.
2. **Chain of Thought (CoT):** Forcing the model to explain its reasoning step-by-step *before* it outputs the final answer. (Usually triggered by the magic phrase: "Let's think step by step").

### The Math behind it
Because LLMs generate tokens autoregressively (one by one), they cannot "think" internally before outputting text. If you force an LLM to immediately output the answer, it has 1 compute cycle to get it right. If you force it to write out its reasoning first, it gets hundreds of compute cycles to arrive at the right answer.

## 2. Industry Impact
OpenAI's o1 (Strawberry) model is essentially a massive, hidden Chain-of-Thought loop. It generates thousands of tokens of reasoning before it shows you the final answer.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Context Window Flooding**
> Providing 20 Few-Shot examples makes the prompt incredibly long. This burns through your token budget, increases latency, and can confuse the model if the examples contradict each other.
> **Production Fix:** Only use 1 to 3 highly representative examples (One-Shot or Few-Shot).

## 4. Practice Lab
The `production_few_shot.py` file demonstrates how to build a prompt that forces Chain-of-Thought reasoning by providing an explicit Few-Shot example.
