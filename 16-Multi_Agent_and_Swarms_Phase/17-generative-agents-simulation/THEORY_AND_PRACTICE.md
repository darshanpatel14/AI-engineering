# Topic 17: Generative Agents & Simulation

## 1. High-Level Theory: Westworld in Silicon
In 2023, Stanford and Google published the famous "Generative Agents: Interactive Simulacra of Human Behavior" paper.
They built a 2D RPG game (like Stardew Valley) and populated it with 25 AI Agents. 

The Agents were not hardcoded NPCs. They were LLMs connected to a specific architecture:
1. **Observation:** "I see Alice walking to the cafe."
2. **Memory Stream:** A database of everything the Agent has ever seen or done.
3. **Reflection:** "I have seen Alice at the cafe 5 times. Alice must like coffee."
4. **Planning:** "I will go to the cafe at 9 AM to talk to Alice about coffee."

### Emergent Behavior
Because these agents had Memory and Reflection, they exhibited *emergent social behavior*. One agent decided to throw a Valentine's Day party. It sent out invitations. Other agents checked their schedules, remembered if they liked the host, and decided whether to attend. The researchers didn't program a party; it happened autonomously.

### Why this matters
Simulations aren't just for video games. Companies use Generative Agents to simulate economies, test pricing strategies, or simulate how a target demographic might react to a new social media algorithm *before* deploying it to real humans.

## 2. Industry Standard Frameworks
- **AgentVerse / Simulacra:** Frameworks designed to spin up hundreds of persistent Generative Agents in simulated environments to observe emergent behavior.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Memory Infinite Loop**
> An Agent remembers every step it took today: "I took a step. I took another step." The Memory Stream hits 100,000 items. When the Agent tries to use RAG to recall what happened today, it is overwhelmed by useless noise and misses the important fact that it was invited to a party.
> **Production Fix:** Generative Agents require **Importance Scoring**. When an event happens, an LLM rates the event from 1 (routine) to 10 (life-changing). Only high-importance events (or frequently retrieved low-importance events) are kept in the active context window.

## 4. Practice Lab
The `production_simulation.py` file demonstrates a Generative Agent loop, showing how an Agent Observes an event, stores it in Memory, reflects on its Importance, and plans a future action based on that reflection.
