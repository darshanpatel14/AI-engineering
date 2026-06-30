# Topic 11: Handoffs and Routines

## 1. High-Level Theory: Standard Operating Procedures (SOPs)
In Topic 04, we introduced the concept of a "Handoff" (returning another Agent instead of a string).
But what happens when you hand off a customer to a Support Agent? Does the Support Agent just guess what to do? No.

In a real company, when an employee is hired, they are given a **Routine** (or Standard Operating Procedure).
- *Support Routine:* "First, ask for the order number. Second, query the database. Third, offer a refund."

### Combining Agents and Routines
An Agent is the brain. A Routine is the instruction manual.
When the `ReceptionistAgent` hands off the user to the `RefundAgent`, it passes a specific Routine payload along with the chat history. The Orchestrator forces the `RefundAgent` to execute the steps in the Routine sequentially.

### Why this matters
LLMs are highly creative, which is terrible for enterprise compliance. You don't want a Support Agent getting creative with a refund policy. By combining Handoffs with rigid Routines, you get the best of both worlds: the natural language understanding of an LLM, constrained by the deterministic step-by-step logic of traditional software.

## 2. Industry Standard Frameworks
- **OpenAI Swarm:** Routines are natively implemented as lists of instructions appended to the Agent's base persona upon a handoff.
- **MetaGPT:** Enforces strict SOPs (Standard Operating Procedures) for every agent role.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Routine Deadlock**
> A Routine says: "Step 1: Ask for Order ID. Step 2: Refund." The user says: "I don't have an order ID, my card was charged fraudulently." The Agent insists on Step 1: "I need an Order ID." The user repeats themselves. The Agent repeats itself. Deadlock.
> **Production Fix:** A Routine MUST have an **Escape Hatch**. Every Routine must include a tool called `escalate_to_human()` or `handoff_back_to_reception()`. If an Agent fails to complete a step 3 times, the Orchestrator must automatically trigger the escape hatch.

## 4. Practice Lab
The `production_routines.py` file demonstrates a Swarm where an Agent is bound by a strict Routine, and uses an Escape Hatch when the Routine fails.
