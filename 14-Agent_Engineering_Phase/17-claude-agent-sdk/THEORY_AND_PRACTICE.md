# Topic 17: Claude Agent SDK

## 1. High-Level Theory: Native Tool Use
When Anthropic released Claude 3.5 Sonnet, they didn't just release an LLM. They heavily pushed a specific architectural pattern for how Claude should interact with tools natively via their SDK.

Unlike LangChain which abstracts the model away, or OpenAI which leans toward the Swarm handoff pattern, the **Claude Agent SDK** focuses heavily on **Computer Use** and **Bash Execution**.

### The Claude Paradigm
Anthropic believes agents are most effective when given raw, un-sandboxed access to a Linux terminal (safely inside a Docker container, of course) rather than giving them hundreds of highly specific, narrow API tools.
Instead of building a `create_jira_ticket()` tool, the Claude Agent SDK gives Claude a `bash_execute()` tool. Claude writes a Python script using the `requests` library to hit the Jira API, and executes it via bash.

### Why this matters
This requires significantly less engineering upfront. You don't have to write 50 Pydantic/Zod schemas. You just give Claude bash access and let it figure out how to solve the problem by writing its own code on the fly.

## 2. Industry Standard Frameworks
- **Anthropic Computer Use API:** The underlying endpoint that supports this raw execution.
- **Claude SDK:** Used directly, bypassing LangChain for maximum control over the tool loop.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Zombie Process Burn**
> If Claude writes a bash script containing an infinite loop (e.g., `while True: pass`) and executes it using the `bash_execute()` tool, the process will run forever. Claude will sit there waiting for a response that will never come, and the Agent will lock up completely.
> **Production Fix:** Any `bash_execute` tool MUST have a strict `timeout` parameter (e.g., 30 seconds). If the bash process doesn't exit, the tool must forcefully kill it (`SIGKILL`) and return a timeout error string back to Claude.

## 4. Practice Lab
The `production_claude_sdk.py` file demonstrates the Claude SDK pattern, showing an Agent dynamically writing and executing Python scripts via a single generalized "bash" tool rather than relying on pre-built API wrappers.
