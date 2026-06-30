# Topic 14: AutoGen & The Actor Model

## 1. High-Level Theory: Conversational Programming
LangGraph (Topic 13) treats Agents as rigid State Machines. It is highly deterministic, but can feel overly complex to set up.

**AutoGen (by Microsoft)** takes a completely different approach based on the **Actor Model**.
In AutoGen, Agents are completely isolated entities. They do not share a global "State". Instead, they achieve goals simply by **talking to each other in a chat room**.

### How it works:
1. You create an `AssistantAgent` (writes code) and a `UserProxyAgent` (executes code on a local terminal).
2. You throw them into a "Chat Room" (a GroupChat).
3. You give the initial prompt: "Write a script to plot Apple's stock."
4. The Assistant outputs Python code. The UserProxy reads the chat, sees the code block, physically executes it on your Macbook, and pastes the terminal error back into the chat. The Assistant reads the error, posts a fix, and the loop continues.

### Why this matters
AutoGen heavily utilizes Local Execution. It is designed to act as a "Swarm of Developers" that can actually run bash commands, install pip packages, and manipulate the host filesystem via chat interactions.

## 2. Industry Standard Frameworks
- **Microsoft AutoGen:** The pioneer of conversational Multi-Agent systems.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Local Execution Virus**
> If you give an AutoGen `UserProxyAgent` the ability to run bash scripts on your local laptop, and the LLM hallucinates `rm -rf /`, your laptop is dead.
> **Production Fix:** AutoGen execution agents MUST ALWAYS be containerized. Never run a UserProxyAgent on bare metal. Always configure `code_execution_config={"use_docker": True}` to sandbox the agent's actions.

## 4. Practice Lab
The `production_autogen.py` file simulates the AutoGen conversational pattern, showing how an Assistant and a Proxy agent solve a problem purely through passing messages back and forth.
