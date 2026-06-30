# Topic 05: Tool Schema Design (Prompt Engineering for JSON)

## 1. High-Level Theory: The Art of the Schema
You might think that if you write a perfect Python function or JavaScript function, the LLM will just use it perfectly.
This is false. The LLM cannot see your source code. The LLM can *only* see your JSON Schema.

**Tool Schema Design** is the practice of treating your JSON schemas like System Prompts.
Every single field name, every type definition, and every nested description acts as explicit instructions for the LLM's reasoning engine.

### The Golden Rules of Schema Design:
1. **Never use ambiguous names:** Change `date` to `target_execution_date_iso8601`.
2. **Use Enums relentlessly:** If a field expects "USD" or "EUR", do not use `type: string`. Use `enum: ["USD", "EUR"]`. The LLM will strictly adhere to the enum.
3. **Write paragraphs in descriptions:** A parameter description should explain *why* the LLM should provide this data and *how* to extract it from the user's prompt.

## 2. Industry Standard Frameworks
- **Instructor / Zod:** Frameworks that allow you to attach `.describe("...")` directly to your schema fields.
- **Anthropic Tool Use Docs:** The best guidelines in the industry on how to write tool descriptions.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Boolean Trap**
> If you create a tool with a parameter `{"name": "force_overwrite", "type": "boolean"}`, LLMs will randomly guess `true` or `false` based on arbitrary context, potentially deleting user data.
> **Production Fix:** If a parameter causes a destructive action, do not make it a boolean. Require the LLM to output a specific confirmation string like `{"confirmation": "I_UNDERSTAND_THIS_DELETES_DATA"}`. This forces the LLM's attention mechanism to focus on the danger.

## 4. Practice Lab
The `production_schema_design.py` file demonstrates the difference between a "Lazy Schema" (which causes the LLM to hallucinate) and an "Engineered Schema" (which guides the LLM to perfect execution).
