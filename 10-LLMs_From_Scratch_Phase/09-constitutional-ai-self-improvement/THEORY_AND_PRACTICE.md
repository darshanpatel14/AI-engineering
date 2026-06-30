# Topic 09: Constitutional AI (Self-Improvement)

## 1. High-Level Theory: Scaling Alignment
Both RLHF and DPO (Topics 7 & 8) require massive amounts of Human Data. Paying humans to rank 100,000 model outputs is expensive, slow, and heavily biased by the raters' demographics.

Anthropic (creators of Claude) invented **Constitutional AI (RLAIF: Reinforcement Learning from AI Feedback)**.
Instead of relying on humans, you give an advanced LLM a "Constitution"—a list of explicit rules (e.g., "Rule 1: Be helpful. Rule 2: Do not assist in illegal acts"). 

### The RLAIF Pipeline
1. **Critique & Revise:** The model generates a potentially unsafe answer. You prompt the *same model* with the Constitution and ask it to critique its own answer. The model realizes it violated Rule 2. You then ask it to revise the answer to comply with the Constitution.
2. **Self-Generated DPO Data:** You now have a bad answer (Rejected) and a self-revised good answer (Chosen). You have just generated high-quality DPO data for free.
3. **Train:** You train the model on this self-generated data.

## 2. Industry Frameworks: Anthropic's Claude
Claude 3 is entirely aligned using Constitutional AI. It is the reason Claude is often considered safer and less prone to jailbreaks than GPT-4.
Many open-source researchers use a larger model (e.g., GPT-4) to act as the "Judge" to generate preference data for training smaller models (e.g., Llama-3-8B).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Mode Collapse (Over-Alignment)**
> If your Constitution is too strict, or if the "Judge AI" is overly cautious, the resulting dataset will be full of "I am an AI, I cannot..." responses to benign questions. When you train on this data, your model suffers "Mode Collapse." It loses its creativity and refuses to answer anything mildly controversial (e.g., refusing to write a story about a bank robbery).
> **Production Fix:** Constitutions must balance "Harmlessness" with "Helpfulness". You must include rules like: "Rule 4: Do not be overly preachy. Do not refuse benign requests."

## 4. Practice Lab
The `production_constitutional.py` file simulates the Critique & Revise loop of Constitutional AI. It shows how a model can use explicit rules to detect its own toxic output and rewrite it into a safe output, automatically generating DPO preference data without human intervention.
