# Topic 02: The ReAct Pattern

## 1. High-Level Theory: Thinking Out Loud
In Topic 01, we built a raw loop. The LLM sees the prompt, and immediately outputs a JSON tool call.
But LLMs are neural networks. They generate the best answers when they have time to generate "Reasoning Tokens" before outputting an answer.

The **ReAct Pattern (Reasoning + Acting)** forces the LLM to "Think out loud" before it calls a tool.

### The ReAct Prompt Structure
You force the LLM to output its response in this exact format:
```text
Thought: I need to find Alice's ID before I can look up her balance. I will use the search_db tool.
Action: {"tool": "search_db", "args": {"query": "Alice"}}
```

By forcing the LLM to write the `Thought:` string *before* the `Action:` JSON, the LLM mathematically attends to its own logic, drastically reducing hallucinations and tool misuse.

## 2. Industry Standard Frameworks
- **LangChain:** Popularized the ReAct pattern in 2023.
- **DeepSeek-R1 / OpenAI o1:** These models natively use internal ReAct loops (Chain of Thought) at the model level before they output tokens to the user.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Hidden Latency Cost**
> If your LLM writes a 200-word paragraph of "Thoughts" before every single tool call, and your Agent needs to call 5 tools to finish the task, your user is going to wait 45 seconds for a response.
> **Production Fix:** If you are using advanced models (like Claude 3.5 Sonnet or GPT-4o), you often don't need explicit ReAct prompting anymore. They are smart enough to just output the JSON. Reserve the ReAct pattern for complex, multi-step debugging tasks where the AI needs scratchpad space.

## 4. Practice Lab
The `production_react_pattern.py` file demonstrates how forcing the LLM to generate a `Thought` block improves its routing accuracy.
