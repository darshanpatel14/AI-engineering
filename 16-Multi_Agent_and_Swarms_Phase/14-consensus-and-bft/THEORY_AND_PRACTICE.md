# Topic 14: Consensus and BFT (Byzantine Fault Tolerance)

## 1. High-Level Theory: Agents that lie
In computer science, a **Byzantine Fault** occurs when a component of a system doesn't just crash, but actively outputs incorrect or malicious data. 

In a Swarm of LLMs, Byzantine Faults are common. If you have 3 QA Agents reviewing a PR, Agent 1 might hallucinate that a perfectly valid JavaScript array method is deprecated. If the Orchestrator blindly trusts Agent 1, the PR is rejected.

### BFT in Swarms
To achieve BFT, we borrow from Distributed Systems (like Blockchain):
1. **Redundancy:** You never rely on a single Agent for a critical decision. You spin up 5 heterogeneous Agents (using different models and temperature settings).
2. **Consensus Algorithm:** You ask all 5 Agents the same question: "Is this code safe to merge?"
3. **The Vote:** If 4 Agents say "Yes" and 1 Agent says "No", the Orchestrator executes a `Majority Vote` algorithm, overriding the hallucinating Byzantine Agent.

### Why this matters
LLMs will always hallucinate at some percentage rate (e.g., 2%). If you chain 5 Agents together sequentially, the math says $0.98^5 = 0.90$. You just dropped your reliability to 90%. By using BFT Consensus, you use math to *increase* reliability above the baseline of a single LLM.

## 2. Industry Standard Frameworks
- **Ensemble Evals:** A standard testing methodology where multiple LLMs act as a jury to evaluate the safety of a response.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Sybil Attack (Uniform Hallucination)**
> You spin up 5 Agents. But they are all running the exact same version of Llama-3 with the exact same system prompt. They all share the exact same blind spot. They all hallucinate the exact same wrong answer. The vote is 5-0 for the wrong answer.
> **Production Fix:** BFT only works if the actors are statistically independent. You MUST use **Heterogeneous Models** (1x GPT-4, 1x Claude-3, 1x Gemini, 2x Open-Source). A hallucination in GPT-4 is rarely shared by Gemini.

## 4. Practice Lab
The `production_consensus.py` file demonstrates a Byzantine Fault Tolerant voting mechanism, overriding a hallucinating agent through majority consensus.
