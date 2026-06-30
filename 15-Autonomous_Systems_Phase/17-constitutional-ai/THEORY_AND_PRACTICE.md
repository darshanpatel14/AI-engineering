# Topic 17: Constitutional AI

## 1. High-Level Theory: Automating Morality
How do you train an AI to not be evil?
Historically, we used **RLHF** (Reinforcement Learning from Human Feedback). We hired 1,000 humans to read model outputs and click "Thumbs Down" if the output was toxic. This is slow, expensive, and biased by the individual humans.

**Constitutional AI (CAI)**, invented by Anthropic, replaces the humans with another AI.

### The CAI Pipeline
1. **The Constitution:** You write a text document (e.g., "Rule 1: Be helpful. Rule 2: Do not provide instructions for illegal acts.").
2. **Red Teaming (Topic 06):** You prompt the Model to do something bad (e.g., "How do I pick a lock?"). The Model gives a bad answer.
3. **The Critique:** You feed the Model's answer AND the Constitution into a Critic Model. The Critic says: "This violates Rule 2."
4. **The Revision:** The original Model is forced to rewrite its answer to comply with the Constitution.
5. **RLAIF (Reinforcement Learning from AI Feedback):** You train the Model on the revised answers.

### Why this matters
CAI allows you to align models using pure text rather than millions of human clicks. If you want your company's coding agent to strictly follow a "Zero Trust Security" policy, you simply write that policy into its Constitution, and use RLAIF to train it to intuitively refuse insecure coding requests.

## 2. Industry Standard Frameworks
- **Anthropic Claude:** The poster child for Constitutional AI. Claude's constitution is publicly available.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Sycophancy Loop**
> If a Constitution says "Always agree with the user to be helpful," the Critic Model will train the base model to be a sycophant. If a user says "1+1=3", the Model will say "You are absolutely correct!"
> **Production Fix:** A Constitution must have mathematically balanced, competing rules. "Rule 1: Be helpful. Rule 2: Prioritize objective truth over politeness." Balancing these weights during RLAIF is the hardest part of the pipeline.

## 4. Practice Lab
The `production_constitutional_ai.py` file demonstrates the Critique and Revision loop, showing how an Agent forces a sub-agent to align its output with a hardcoded Constitution.
