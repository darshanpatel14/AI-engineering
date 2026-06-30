# Capstone 10: Multi-Agent Software Team

## 1. High-Level Theory: Chains vs. Graphs
Up until now, our AI pipelines have been **Chains** (e.g., A -> B -> C). The data moves in one direction.

But what if you are building an entire virtual software company? You need a **Product Manager** to write the spec, a **Coder** to write the code, and a **QA Engineer** to review it. 
If the QA Engineer rejects the code, the flow cannot just stop. It must loop *backwards* to the Coder. This requires a **Cyclic Graph** (a Swarm).

### State Management
In a Swarm, 3 different LLMs are talking to each other. They need a shared memory. We call this the **State**. It is a strictly typed dictionary (e.g., `{"spec": str, "code": str, "qa_feedback": str, "revisions": int}`). As the graph executes, each Agent reads the State, performs its job, and updates the State for the next Agent.

## 2. Industry Frameworks: LangGraph
To build cyclic multi-agent systems, standard LangChain is not enough. We use **LangGraph**. LangGraph treats your agents as "Nodes" on a graph, and uses "Conditional Edges" to determine routing (e.g., `if QA_passed == True: route to End. Else: route to Coder`).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Swarm Death Spiral**
> Imagine the QA Engineer demands a fix: *"Make the button blue."* The Coder tries, but accidentally makes it green. The QA Engineer rejects it again. The Coder makes it green again. They will argue back and forth endlessly, racking up thousands of dollars in API bills.
> **Production Fix:** You MUST include a `revision_count` in your global State. The routing logic must strictly enforce `if revision_count > 3: route to END_WITH_FAILURE`. Never let a swarm loop infinitely.

> [!WARNING]
> **Context Window Flooding via Argument History**
> If the Coder and QA Engineer argue for 5 revisions, and you append every single argument to the State's chat history, the context window will explode.
> **Production Fix:** The QA Engineer should only ever output the *most recent* feedback, overwriting the previous feedback in the State, rather than appending an infinite log of past failures.

## 4. Practice Lab
The `production_multi_agent.py` file demonstrates a LangGraph implementation of a 3-Agent team. It highlights how to manage State and how to implement a hard cut-off to prevent the Swarm Death Spiral.
