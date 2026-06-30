# Chapter 6: Visuals & Architecture Diagrams

This document illustrates RAG and Agent workflows using Mermaid.

## 1. RAG with Tabular Data (Text-to-SQL)
How to use RAG on a relational database without blowing up the context window. (Based on Figure 6-7).

```mermaid
flowchart TD
    User["User Query: <br/> 'How many Fedora hats were sold last week?'"] --> AI_SQL["AI Model (Text-to-SQL)"]
    
    DB_Schema[("Database Schema <br/> (Table: Sales)")] --> AI_SQL
    
    AI_SQL -->|Generates: SELECT sum(units) FROM Sales...| Backend["Backend Execution"]
    
    Backend -->|Queries| DB[("PostgreSQL Database")]
    DB -->|Returns: 18 units| Backend
    
    Backend -->|Injects result into prompt| AI_Gen["AI Model (Generator)"]
    User --> AI_Gen
    
    AI_Gen --> Output["Final Response: <br/> 'We sold 18 Fedora hats last week.'"]
```

## 2. Decoupling Planning and Execution (Figure 6-9)
An advanced Agentic pattern that prevents the AI from getting stuck in infinite, expensive loops by validating plans using deterministic backend code before executing them.

```mermaid
flowchart LR
    Query["User Query"] --> Planner["AI Planner"]
    Planner --> Plan["Generated Plan (JSON)"]
    
    Plan --> Eval{"Backend Evaluator <br/> (Are tools valid?)"}
    Eval -->|Invalid| Planner
    
    Eval -->|Valid| Exec["Tool Executor"]
    
    Exec <--> Tools[("External APIs / DBs")]
    
    Exec --> Res{"Goal Met?"}
    Res -->|No (Reflection)| Planner
    Res -->|Yes| Finish["Final Output"]
```

## 3. The ReAct Framework (Figure 6-12)
How an Agent loops through reasoning and actions to solve a multi-step problem.

```mermaid
graph TD
    Start["User: 'Find Apple Remote's software and tell me what it controls.'"] --> T1["Thought 1: I need to search for Apple Remote."]
    
    T1 --> A1["Action 1: Search(Apple Remote)"]
    A1 --> O1["Observation 1: It controls Front Row media center..."]
    
    O1 --> T2["Thought 2: Now I need to search for Front Row to see what device controls it."]
    T2 --> A2["Action 2: Search(Front Row)"]
    A2 --> O2["Observation 2: Controlled by Apple Remote keyboard function keys."]
    
    O2 --> T3["Thought 3: I have the answer."]
    T3 --> A3["Action 3: Finish('keyboard function keys')"]
```
