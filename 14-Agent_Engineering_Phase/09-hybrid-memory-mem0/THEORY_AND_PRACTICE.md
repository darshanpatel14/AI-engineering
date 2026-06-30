# Topic 09: Hybrid Memory & Mem0

## 1. High-Level Theory: Graph + Vector
In Topic 07, we talked about "Core Memory" (a raw block of text like `"User likes Python"`). 
In the real world, standard text blocks don't scale well when a user has thousands of complex preferences.

**Hybrid Memory** combines Vector Databases (for fuzzy semantic search) with Knowledge Graphs (for hard relational logic).
- **Vector DB:** "Find conversations similar to when the user talked about dogs."
- **Knowledge Graph:** `(User) -[OWNS]-> (Dog) -[NAMED]-> (Rex)`.

**Mem0 (formerly Embedchain)** is the leading framework for this. It provides an abstraction layer where the Agent just calls `mem0.add("I have a dog named Rex")`. Behind the scenes, Mem0 updates both the Vector DB and a neo4j/GraphDB, extracting entities and relationships automatically.

### Why this matters
When an Agent needs to recall a memory, Vector DBs alone often hallucinate because they lack structural context. By querying a Knowledge Graph first, the Agent gets deterministic, logical facts, and falls back to the Vector DB for fuzzy context.

## 2. Industry Standard Frameworks
- **Mem0 (mem0.ai):** The memory layer for personalized AI assistants.
- **Neo4j + LangChain GraphQA:** Standard tooling for extracting Knowledge Graphs from chat logs.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Contradiction Bug**
> User says: "I live in NYC." (Graph: `User -[LIVES_IN]-> NYC`).
> Six months later, User says: "I moved to London."
> If the Graph just appends the new fact, the Agent will think the User lives in NYC *and* London simultaneously.
> **Production Fix:** Memory Layers must have Conflict Resolution. When `mem0.add()` runs, it must first query the graph for existing `[LIVES_IN]` relationships, explicitly delete the NYC edge, and create the London edge.

## 4. Practice Lab
The `production_hybrid_memory.py` file simulates a Hybrid Memory layer, demonstrating how facts are resolved into Graph relationships to prevent contradiction hallucinations.
