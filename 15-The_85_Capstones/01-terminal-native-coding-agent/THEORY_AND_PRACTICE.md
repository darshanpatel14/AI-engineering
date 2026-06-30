# Capstone 01: Terminal-Native Coding Agent

## 1. High-Level Theory: What is a Coding Agent?
A "Coding Agent" is an AI that doesn't just output code in a web browser; it lives in your terminal, writes the code to your hard drive, and actually runs it. If the code crashes, the Agent reads the error traceback, debugs itself, and tries again.

### The Architecture (ReAct Pattern)
Production coding agents typically use the **ReAct (Reason + Act)** pattern.
1. **Reason:** The AI thinks: *"The user wants a python script. I need to write the file, then execute it to test it."*
2. **Act:** The AI calls a `write_file` tool, then an `execute_command` tool.
3. **Observe:** The AI reads the output of the command. If it's a `SyntaxError`, it goes back to Step 1.

## 2. Industry Frameworks: LangChain
In the previous chapters, we wrote the dispatch loops manually. In production, we use **LangChain AgentExecutors**. LangChain handles the complex prompt parsing required to keep the ReAct loop stable. 

We also connect the Agent to a **PostgreSQL** database using `langchain-postgres` so that every terminal session, every crash, and every revision is permanently logged. This allows Engineering Managers to audit exactly what the AI did.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The RM -RF Catastrophe**
> If you give an AI the power to execute terminal commands, it has the same permissions as your current user. If the AI hallucinates or is maliciously prompt-injected, it could run `os.system('rm -rf /')` and destroy your entire machine. 
> **Production Fix:** Never run a terminal agent on bare metal. It MUST be sandboxed inside a Docker Container or a Firecracker MicroVM with no network access to your internal VPC.

> [!WARNING]
> **The Infinite Debug Loop**
> Sometimes an AI will write code that throws an error. It will read the error, rewrite the code, and get the exact same error. It will get stuck in this loop until it burns through $1000 of API credits.
> **Production Fix:** Implement `max_iterations` on the LangChain executor, and force a human-in-the-loop approval before executing destructive commands.

## 4. Practice Lab
The `production_agent.py` file contains the enterprise-grade implementation of this system. It includes extreme line-by-line comments explaining the framework mechanics.
