# Topic 06: Tool Use and Function Calling in Agents

## 1. High-Level Theory: The Engine of Action
We covered Function Calling at a protocol level in Phase 13, but in Phase 14 (Agent Engineering), we must look at how an Agent *manages* its tools over time.

An Agent doesn't just call a tool once. It must:
1. **Discover:** Read the schema to understand what the tool does.
2. **Execute:** Call the tool with JSON arguments.
3. **Parse:** Read the output. If the output is a massive 10MB JSON file, the Agent's context window will instantly crash.
4. **Recover:** If the tool throws a 500 Server Error, the Agent must gracefully handle it instead of panicking.

### The Tool Abstraction Layer
In Agent Engineering, you never let the LLM execute tools directly. You build a "Tool Abstraction Layer" (often provided by LangChain or Vercel AI SDK). 
If a tool returns too much data, the abstraction layer truncates it (e.g., `result[:2000] + "... [TRUNCATED]"`). If the tool fails, the abstraction layer returns a polite error string (e.g., `Error: Network timeout. Please try again.`) so the LLM can read the string and formulate a backup plan.

## 2. Industry Standard Frameworks
- **Vercel AI SDK:** Provides robust tool execution handling, including truncation and error catching.
- **LangChain `@tool` decorator:** Automatically handles error bubbling so the Agent doesn't crash on Python exceptions.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Explosion via Tool Result**
> If an Agent calls `execute_sql("SELECT * FROM massive_table")` and the database returns 50,000 rows, inserting that raw result back into the Agent's prompt will exceed the 128k token limit, instantly crashing the loop.
> **Production Fix:** Tool results must be strictly sanitized. If the result is larger than 10,000 characters, automatically summarize it, truncate it, or save it to a temporary file and return the filepath to the LLM instead of the raw data.

## 4. Practice Lab
The `production_function_calling.py` file demonstrates how to build a safe Tool Abstraction Layer that protects the Agent from context explosions and hard crashes.
