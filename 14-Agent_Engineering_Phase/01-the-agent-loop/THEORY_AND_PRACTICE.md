# Topic 01: The Agent Loop (Reason-Act-Observe)

## 1. High-Level Theory: The `while(true)` of AI
In Phase 13, we learned how an LLM outputs a single JSON tool call, and the backend executes it. 
But what if the task requires 5 different steps? 
What if the first tool fails, and the LLM needs to try a different tool?

You need an **Agent Reasoning Loop**.
At its core, an Autonomous Agent is just an LLM wrapped in a `while` loop.

### The Standard Loop:
1. **Observe:** The LLM looks at the user prompt and the conversation history.
2. **Think (Reason):** The LLM decides what to do next.
3. **Act:** The LLM outputs a Tool Call JSON.
4. **Execute:** The backend executes the tool and appends the result to the conversation history.
5. **Loop:** The `while` loop restarts. The LLM observes the new history containing the tool result, thinks again, and acts again.
6. **Terminate:** The LLM decides it has finished the task and outputs standard English instead of a Tool Call. The `while` loop breaks.

## 2. Industry Standard Frameworks
- **LangGraph:** The most powerful framework for building complex agent loops using state machines.
- **Vercel AI SDK Core:** Provides a simple `maxSteps` parameter to automatically loop tool calls.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Infinite Hallucination Loop**
> If an LLM calls `fetch_url("http://broken-link.com")` and it returns "404 Not Found", a bad LLM might just keep calling the exact same URL 100 times in a row, burning through your API credits.
> **Production Fix:** You must *always* hardcode a `max_iterations` ceiling (e.g., `if loop_count > 10: break`). Additionally, inject a "System Prompt Injection" saying: "If a tool fails twice, you MUST stop and ask the user for help."

## 4. Practice Lab
The `production_agent_loop.py` file demonstrates a raw `while` loop that powers all Autonomous Agents, showing how the LLM iteratively builds context until a task is complete.
