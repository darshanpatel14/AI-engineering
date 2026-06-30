# Topic 03: Reflexion (Verbal Reinforcement Learning)

## 1. High-Level Theory: Learning from Mistakes
If an LLM writes a Python script, runs it, and gets a `SyntaxError`, a standard Agent Loop will just rewrite the script and try again. 
Often, it will just make the *exact same mistake* because LLMs are heavily biased toward their initial outputs.

**Reflexion** fixes this. It acts as "Verbal Reinforcement Learning".
Instead of just feeding the `SyntaxError` back to the LLM and saying "Fix this", you force the LLM to write a **Reflective Critique** of its own failure *before* it tries again.

### How it works:
1. **Act:** The Agent writes code.
2. **Evaluate:** The code fails (e.g., `IndexError`).
3. **Reflect:** The Agent explicitly writes: *"I failed because I tried to access index 5 of an array that only has 3 items. Next time, I must check `len(array)` before accessing it."*
4. **Store:** This reflection is saved to the agent's short-term memory.
5. **Retry:** When the Agent tries again, it sees its own explicit instructions on *what not to do*, breaking the hallucination loop.

### Why this matters
Reflexion drastically improves the success rate of Coding Agents (like SWE-Agent or Devin) because it forces the LLM to update its internal context dynamically based on environmental feedback.

## 2. Industry Standard Frameworks
- **LangChain / LangGraph:** Easy to implement as a dedicated `ReflectNode` in a state graph.
- **AutoGPT:** Uses self-reflection heavily to course-correct when browsing the web.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Window Saturation**
> If an agent fails 15 times, and writes 15 paragraphs of Reflections, the context window will fill up with garbage. The LLM will get confused by seeing 15 different ways *not* to solve the problem, and will forget the original goal.
> **Production Fix:** Summarize reflections. If an agent fails more than 3 times, take the 3 reflections, feed them to a cheap LLM (GPT-4o-mini), and ask it to output a single, dense 2-sentence "Lesson Learned" to replace the verbose logs.

## 4. Practice Lab
The `production_reflexion.py` file demonstrates how forcing an LLM to critique its own failures breaks it out of repetitive hallucination loops.
