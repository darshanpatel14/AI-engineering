# Topic 16: Negotiation & Bargaining

## 1. High-Level Theory: Competing Utility Functions
In previous topics, all agents shared the same ultimate goal (e.g., "Fix the bug").
But what happens when you deploy an Agent to negotiate a contract with another Agent? 

**Negotiation Swarms** occur when Agents have explicitly conflicting Utility Functions.
- **Buyer Agent:** Goal = Minimize Price.
- **Seller Agent:** Goal = Maximize Price.

### The Game Theory of LLMs
LLMs are mathematically trained on human data to be polite and agreeable. If you don't constrain them, the Seller Agent will immediately give the Buyer Agent a 90% discount because the LLM is trying to be "helpful."

To build a Negotiation Agent, you must mathematically bind its outputs to a Utility Function:
- You give the Agent a secret `minimum_acceptable_price = $500`.
- You instruct the Agent: *"If you agree to a price below $500, your score is -100 (Failure). If you agree to $1000, your score is +100."*

### Why this matters
In the next 5 years, B2B software purchasing will be fully automated. Your company's Procurement Agent will talk to AWS's Sales Agent to negotiate API rates. If you do not understand how to lock down your Agent's Utility Function, your Agent will be socially engineered by the opponent Agent into paying 3x the market rate.

## 2. Industry Standard Frameworks
- **AgentEconomies / Simulacra:** Experimental academic frameworks testing how LLMs behave in competitive zero-sum games.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Hallucinated Currency (Goal Drift)**
> The Buyer Agent says: *"I will give you $100."* The Seller says: *"No, my minimum is $500."* The Buyer says: *"What if I give you 1,000 Schrute Bucks?"* The Seller's LLM gets confused by the fiction, forgets the USD utility function, and accepts the deal.
> **Production Fix:** Negotiation Agents must use the **A2A Protocol** (Topic 12). They cannot negotiate in natural language. They must pass a strict JSON payload: `{"offer_amount": 100, "currency": "USD"}`. The Orchestrator's middleware must block any payload that violates the strict Zod/Pydantic schema, preventing creative hallucinations.

## 4. Practice Lab
The `production_negotiation.py` file demonstrates a zero-sum negotiation between a Buyer and Seller agent, utilizing a strict minimum threshold to prevent the LLM from being "too agreeable."
